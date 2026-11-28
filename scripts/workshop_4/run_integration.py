"""Rehearse saved Bronze/Silver -> Spark Gold -> dashboard publication in Airflow.

Only the local Airflow API is contacted; ingestion uses registered saved captures.
All demonstrated DAGs are left paused. No database/volume reset is performed.
"""
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
import time
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'workshop_4/evidence/integration_20261128'


def write(path, value):
    path.write_text(json.dumps(value, indent=2, default=str) + '\n', encoding='utf-8', newline='\n')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    base = os.environ.get('AIRFLOW_API_URL', 'http://127.0.0.1:8080/api/v1').rstrip('/')
    endpoint = urlsplit(base)
    if endpoint.scheme != 'http' or endpoint.hostname not in {'localhost', '127.0.0.1', '::1'}:
        raise ValueError('Integration verification requires a loopback Airflow endpoint')
    auth = base64.b64encode((os.environ.get('AIRFLOW_ADMIN_USERNAME', 'airflow') + ':' +
        os.environ.get('AIRFLOW_ADMIN_PASSWORD', 'airflow')).encode()).decode()

    def api(path, value=None, method=None):
        request = Request(base + path,
            data=json.dumps(value).encode() if value is not None else None,
            headers={'Authorization': 'Basic ' + auth, 'Content-Type': 'application/json'}, method=method)
        with urlopen(request, timeout=30) as response:
            return json.load(response)

    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')
    proof = dict(started_at_utc=datetime.now(timezone.utc).isoformat(),
                 weather_network=False, state='started')
    dags = ['weather_bronze_ingestion', 'weather_silver_processing', 'weather_gold_processing']
    proof['initial_paused_state'] = {d: api('/dags/' + d)['is_paused'] for d in dags}
    receipt = OUT / ('integration_' + stamp + '.json')
    try:
        tasks = {t['task_id'] for t in api('/dags/weather_gold_processing/tasks')['tasks']}
        if 'publish_dashboard_context' not in tasks:
            raise RuntimeError('Updated Gold DAG is not parsed yet; retry after scheduler parsing.')
        history = OUT / ('historical_' + stamp + '.json')
        original_argv = sys.argv[:]
        try:
            sys.argv = ['run_airflow_verification.py', 'OK_2021', 'USW00013967_2021_full',
                        '--receipt', history.relative_to(ROOT).as_posix(), '--timeout', '900']
            runpy.run_path(str(ROOT / 'scripts/workshop_2/run_airflow_verification.py'), run_name='__main__')
        finally:
            sys.argv = original_argv
        historical = json.loads(history.read_text())
        proof['historical_receipt'] = history.relative_to(ROOT).as_posix()
        proof['runs'] = historical['runs']
        config_path = ROOT / 'config/workshop4_pipeline_gold.json'
        config = json.loads(config_path.read_text())
        config['receipts'] = [x for x in config['receipts']
                              if not x['path'].startswith('workshop_4/evidence/integration_')]
        config['receipts'].append(dict(kind='historical_runs', path=history.relative_to(ROOT).as_posix(),
            sha256=hashlib.sha256(history.read_bytes()).hexdigest().upper()))
        write(config_path, config)
        dag = '/dags/weather_gold_processing'
        api(dag, {'is_paused': False}, 'PATCH')
        run_id = 'w4_integration_gold_' + stamp
        api(dag + '/dagRuns', {'dag_run_id': run_id})
        run_path = dag + '/dagRuns/' + quote(run_id, safe='')
        deadline = time.monotonic() + 1500
        while True:
            run = api(run_path)
            tasks = api(run_path + '/taskInstances')['task_instances']
            proof['gold'] = {k: run[k] for k in ['dag_id', 'dag_run_id', 'state', 'start_date', 'end_date']}
            proof['gold']['tasks'] = [{k: t[k] for k in
                ['task_id', 'state', 'try_number', 'start_date', 'end_date']} for t in tasks]
            write(receipt, proof)
            print('W4 Gold: ' + run['state'], flush=True)
            if run['state'] in ['success', 'failed']:
                break
            if time.monotonic() > deadline:
                raise TimeoutError('Gold timeout; receipt retained.')
            time.sleep(5)
        if run['state'] != 'success':
            raise RuntimeError('Gold DAG failed; inspect retained task evidence.')
        for task, key in [('summarize_silver', 'gold_manifest'),
                          ('publish_dashboard_context', 'dashboard_manifest')]:
            value = api(run_path + '/taskInstances/' + task + '/xcomEntries/return_value')['value']
            if isinstance(value, str) and value.startswith('"'):
                value = json.loads(value)
            path = (ROOT / value.removeprefix('/opt/weather/')).resolve()
            if not path.is_relative_to(ROOT):
                raise RuntimeError('Unexpected published path')
            proof[key] = path.relative_to(ROOT).as_posix()
            proof[key + '_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest().upper()
        core = ROOT / proof['gold_manifest']
        (OUT / ('gold_manifest_' + stamp + '.json')).write_bytes(core.read_bytes())
        proof['counts'] = json.loads(core.read_text())['counts']
        proof['dashboard_rows'] = {n: x['rows'] for n, x in
            json.loads((ROOT / proof['dashboard_manifest']).read_text())['outputs'].items()}
        write(ROOT / 'config/workshop4_dashboard.json', {'mode': 'latest', 'folder': 'workshop_4/samples'})
        proof['state'] = 'success'
    except Exception as exc:
        proof['state'] = 'failed'
        proof['error_type'] = type(exc).__name__
        raise
    finally:
        for dag in dags:
            api('/dags/' + dag, {'is_paused': True}, 'PATCH')
        proof['paused_after_verification'] = {d: api('/dags/' + d)['is_paused'] for d in dags}
        proof['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
        write(receipt, proof)
    print('Evidence: ' + receipt.relative_to(ROOT).as_posix())


if __name__ == '__main__':
    main()
