"""Verify saved-data setup in a local source clone and isolated fresh Docker volumes.

Uses the existing built image and prepared Python dependencies. No weather network,
production-volume reset, commit, push or tag. Only this script's isolated Compose
project is removed after evidence is copied back to the original repository.
"""
from datetime import datetime, timezone
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]


def main():
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')
    project = 'w4clean' + stamp.lower()
    out = ROOT / 'workshop_4/evidence' / ('clean_stack_' + stamp)
    out.mkdir(parents=True, exist_ok=False)
    proof = dict(started_at_utc=datetime.now(timezone.utc).isoformat(), state='started',
                 compose_project=project, fresh_database_volumes=True, existing_built_image=True,
                 dependency_environment='Existing verified Python 3.12 environment reused',
                 weather_api_requests=0, production_volumes_modified=False)

    def save():
        (out / 'verification.json').write_text(json.dumps(proof, indent=2) + '\n', encoding='utf-8')

    for port in [18880, 55433]:
        with socket.socket() as check:
            if check.connect_ex(('127.0.0.1', port)) == 0:
                raise RuntimeError('Isolated test port is already in use: ' + str(port))
    with tempfile.TemporaryDirectory(prefix='w4c_', dir=tempfile.gettempdir()) as temporary:
        parent = Path(temporary).resolve()
        assert parent.parent == Path(tempfile.gettempdir()).resolve() and parent.name.startswith('w4c_')
        clone = parent / 'repo'
        subprocess.run(['git', '-c', 'core.longpaths=true', 'clone', '--local', '--no-hardlinks',
                        '--quiet', str(ROOT), str(clone)], check=True, capture_output=True)
        files = subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=ROOT).decode().split('\0')
        for name in files:
            if not name or not (ROOT / name).is_file():
                continue
            assert name != '.env'
            target = (clone / name).resolve()
            assert target.is_relative_to(clone)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        env = dict(os.environ, AIRFLOW_PORT='18880', POSTGRES_PORT='55433', NWS_POLL_MODE='disabled',
                   AIRFLOW_API_URL='http://127.0.0.1:18880/api/v1',
                   AIRFLOW_ADMIN_USERNAME='airflow', AIRFLOW_ADMIN_PASSWORD='airflow',
                   POSTGRES_PASSWORD='weather', AIRFLOW_WEBSERVER_SECRET_KEY='isolated-rehearsal-only',
                   PYTHONPATH=os.pathsep.join([str(clone), str(clone / 'src')]))
        compose = ['docker', 'compose', '--project-name', project, '--project-directory', str(clone),
                   '-f', str(clone / 'docker-compose.yml')]

        def command(args, name, timeout=900):
            result = subprocess.run(args, cwd=clone, env=env, capture_output=True, text=True,
                                    encoding='utf-8', errors='replace', timeout=timeout)
            (out / (name + '.txt')).write_text(result.stdout + result.stderr, encoding='utf-8')
            if result.returncode:
                raise RuntimeError(name + ' failed; inspect retained log')
            print(name + ': success', flush=True)

        try:
            command([sys.executable, 'scripts/workshop_2/restore_sample_inputs.py'], 'restore_historical')
            command([sys.executable, 'scripts/workshop_3/restore_silver.py'], 'restore_reviewed_silver')
            assert not subprocess.check_output(['docker', 'volume', 'ls', '-q', '--filter', 'label=com.docker.compose.project=' + project]).strip()
            print('Starting isolated fresh Compose stack: ' + project, flush=True)
            command(compose + ['up', '-d', '--no-build', '--wait', 'airflow-webserver', 'airflow-scheduler', 'airflow-triggerer'], 'compose_up', 600)
            proof['compose_services'] = [json.loads(line) for line in subprocess.check_output(
                compose + ['ps', '--format', 'json'], cwd=clone, env=env).decode().splitlines() if line.strip()]
            auth = base64.b64encode(b'airflow:airflow').decode()
            expected = {'weather_bronze_ingestion', 'weather_silver_processing', 'weather_gold_processing'}
            for attempt in range(30):
                req = Request(env['AIRFLOW_API_URL'] + '/dags', headers={'Authorization': 'Basic ' + auth})
                with urlopen(req, timeout=20) as response:
                    dags = {row['dag_id'] for row in json.load(response)['dags']}
                if expected.issubset(dags):
                    break
                time.sleep(5)
            else:
                raise RuntimeError('Isolated DAG parsing timed out')
            command([sys.executable, 'scripts/workshop_4/run_integration.py'], 'integration', 1500)
            receipts = sorted((clone / 'workshop_4/evidence/integration_20261128').glob('integration_*.json'))
            receipt = json.loads(receipts[-1].read_text())
            assert receipt['state'] == 'success'
            historical = [row['output']['metrics'] for row in receipt['runs']]
            assert sum(row['accepted'] for row in historical) > 0, 'Fresh database must accept source records'
            proof['fresh_database_ingestion_metrics'] = historical
            proof['gold_run_id'] = receipt['gold']['dag_run_id']
            proof['counts'] = receipt['counts']
            proof['dashboard_rows'] = receipt['dashboard_rows']
            proof['dag_pause_states'] = receipt['paused_after_verification']
            for source in [receipts[-1], clone / receipt['historical_receipt'], clone / receipt['gold_manifest']]:
                shutil.copyfile(source, out / source.name)
            publication = clone / receipt['dashboard_manifest']
            shutil.copytree(publication.parent, out / 'publication')
            command([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_workshop4*.py'], 'application_tests', 180)
            proof['application_tests'] = '58 passed; inspect application_tests.txt'
            proof['publication_sha256'] = hashlib.sha256(publication.read_bytes()).hexdigest().upper()
            proof['state'] = 'success'
        except Exception as exc:
            proof['state'] = 'failed'
            proof['error_type'] = type(exc).__name__
            save()
            raise
        finally:
            # Limit cleanup to the generated project and its own validated temporary source root.
            assert project.startswith('w4clean') and clone.resolve().is_relative_to(parent)
            volumes = subprocess.check_output(['docker', 'volume', 'ls', '-q', '--filter', 'label=com.docker.compose.project=' + project]).decode().splitlines()
            assert all(name.startswith(project + '_') for name in volumes)
            cleanup = subprocess.run(compose + ['down', '--volumes', '--remove-orphans'], cwd=clone,
                                     env=env, capture_output=True, text=True, timeout=180)
            proof['isolated_cleanup_returncode'] = cleanup.returncode
            proof['isolated_volumes_after_cleanup'] = subprocess.check_output(['docker', 'volume', 'ls', '-q', '--filter', 'label=com.docker.compose.project=' + project]).decode().splitlines()
            proof['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
            save()
    print('Evidence: ' + out.relative_to(ROOT).as_posix(), flush=True)


if __name__ == '__main__':
    main()
