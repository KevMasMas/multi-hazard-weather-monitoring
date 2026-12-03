"""Offline publication of recorded audit context alongside unchanged Spark Gold.

This packaging/enrichment step does not replace the Spark aggregation or assert
an Airflow run. Only explicitly checksum-registered local receipts are read.
"""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import tempfile

import pandas as pd
import pyarrow.parquet as pq

from .dashboard_gold import (SCHEMA, GoldValidationError, contained, digest,
                             load_manifest, load_portable, read_bytes, signature)


def recorded_context(config, root, base):
    """Normalize recorded receipts; never confuse replay state with live state."""
    evidence = {}
    loaded = {}
    for item in config['receipts']:
        body = read_bytes(contained(root, item['path']))
        if digest(body) != item['sha256']:
            raise GoldValidationError('receipt_hash_mismatch')
        evidence[item['path']] = item['sha256']
        loaded[item['path']] = json.loads(body)
    runs = []
    seen = set()
    for item in config['receipts']:
        if item['kind'] != 'historical_runs':
            continue
        for run in loaded[item['path']]['runs']:
            run_id = run['silver_run_id']
            if run_id in seen:
                raise GoldValidationError('duplicate_recorded_run')
            seen.add(run_id)
            m = run['output']['metrics']
            runs.append(dict(source=run['output']['silver']['source'], run_id=run_id,
                started_at_utc=run['silver']['start_date'],
                finished_at_utc=run['silver']['end_date'], rows_read=m['read'],
                rows_accepted=m['accepted'], rows_unchanged=m['unchanged'],
                rows_rejected=m['rejected'], status=run['silver']['state'],
                evidence_path=item['path'], evidence_sha256=item['sha256'],
                data_mode='saved_receipt_subset', batch_id=base.batch_id))
    health = []
    for item in config['receipts']:
        if item['kind'] != 'incremental_replay':
            continue
        data = loaded[item['path']]
        states = {(x['source_id'], x['namespace'], x['scope']): x
                  for x in data['after']['states']}
        latest = {}
        for poll in data['after']['recent_polls']:
            key = (poll['source_id'], poll['namespace'], poll['scope'])
            if key not in latest or poll['poll_id'] > latest[key]['poll_id']:
                latest[key] = poll
        for key, poll in latest.items():
            state = states.get(key, {})
            health.append(dict(source=key[0], namespace=key[1], scope=key[2],
                recorded_at_utc=data['executed_at_utc'],
                last_successful_query_at_utc=state.get('last_successful_query_at_utc'),
                last_recorded_query_at_utc=poll['queried_at_utc'],
                coverage_complete=poll['coverage_complete'],
                health_status='recorded_replay_only', evidence_path=item['path'],
                evidence_sha256=item['sha256'], batch_id=base.batch_id))
    metrics = sorted(base.frame('governance').metric.unique())
    policy = pd.DataFrame(dict(metric=metrics,
        threshold_value=pd.Series([float('nan')] * len(metrics), dtype='float64'),
        threshold_operator=pd.Series([None] * len(metrics), dtype='string'),
        policy_status='unconfigured', policy_version='unconfigured-v1',
        reason='No reviewed numerical acceptance threshold is recorded.',
        batch_id=base.batch_id))
    if config.get('policy_mode') == 'technical_invariants':
        for name, value, operator in [('canonical_duplicate_key_fraction', 0.0, '<='),
                                      ('schema_compliance_fraction', 1.0, '>=')]:
            mask = policy.metric == name
            policy.loc[mask, ['threshold_value', 'threshold_operator', 'policy_status',
                              'policy_version', 'reason']] = [value, operator, 'technical_invariant',
                'technical-invariants-v1', 'Existing canonical-key/structural validation invariant; not a meteorological threshold.']
    return {'ingestion_runs': pd.DataFrame(runs),
            'source_health': pd.DataFrame(health), 'quality_policy': policy}, evidence


def publish_context(root, config_path='config/workshop4_gold.json', base_manifest_path=None):
    root = Path(root).resolve()
    config_file = contained(root, config_path)
    config_body = read_bytes(config_file)
    config = json.loads(config_body)
    if base_manifest_path is None:
        base = load_portable(root, config['base_index'], config['base_index_sha256'])
        original = json.loads(read_bytes(contained(root, config['base_manifest'])))
        if digest(read_bytes(contained(root, config['base_manifest']))) != base.manifest_sha256:
            raise GoldValidationError('base_manifest_mismatch')
        index = json.loads(read_bytes(contained(root, config['base_index'])))
    else:
        base_path = contained(root, base_manifest_path)
        if not base_path.is_relative_to(root / 'datalake_gold'):
            raise GoldValidationError('pipeline_base_outside_gold')
        base = load_manifest(root, base_manifest_path)
        original = json.loads(read_bytes(base_path))
        index = dict(outputs={n: dict(v, sample_path=v['path'])
                              for n, v in original['outputs'].items()})
    extras, evidence = recorded_context(config, root, base)
    identity = dict(batch_id=base.batch_id,
        config={'schema_version': SCHEMA, 'kind': 'recorded_dashboard_context'},
        base_manifest_sha256=base.manifest_sha256,
        base_signature=original['signature'],
        config_sha256=digest(config_body), receipts=evidence,
        implementation_sha256=digest(Path(__file__).read_bytes()))
    token = signature(identity)
    folder = contained(root, config['output_folder'])
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / ('dashboard_context_' + token[:12].lower())
    relative = lambda p: p.relative_to(root).as_posix()
    if target.exists():
        snapshot = load_manifest(root, relative(target / 'manifest.json'))
        manifest = json.loads((target / 'manifest.json').read_text())
        if manifest['signature'] != token:
            raise GoldValidationError('existing_publication_conflict')
        return target / 'manifest.json', snapshot
    staging = Path(tempfile.mkdtemp(prefix='.pending_context_', dir=folder))
    try:
        outputs = {}
        for name, item in index['outputs'].items():
            filename = name + '.parquet'
            frame = base.frame(name)
            columns = {field['name'] for field in item['schema']['fields']}
            if item['rows'] != len(frame) or columns != set(frame):
                # A verified older batch can contain fields outside today's published contract.
                extras[name] = frame
                continue
            body = read_bytes(contained(root, item['sample_path']))
            (staging / filename).write_bytes(body)
            outputs[name] = dict(item, path=relative(target / filename))
            outputs[name].pop('sample_path', None)
        for name, frame in extras.items():
            filename = name + '.parquet'
            frame.to_parquet(staging / filename, index=False)
            schema = pq.read_schema(staging / filename)
            outputs[name] = dict(path=relative(target / filename), rows=len(frame),
                bytes=(staging / filename).stat().st_size,
                sha256=digest((staging / filename).read_bytes()),
                schema={'type': 'arrow', 'fields': [dict(name=f.name, type=str(f.type),
                                                       nullable=f.nullable) for f in schema]})
        manifest = dict(signature=token, identity=identity, outputs=outputs,
            generated_at_utc=datetime.now(timezone.utc).isoformat(),
            parent_gold_generated_at_utc=base.generated_at_utc,
            limitations=[('Context follows the selected new Spark Gold manifest; see the Airflow receipt.'
                          if base_manifest_path else 'Offline context publication; not a new Spark/Airflow run.'),
                         'Ingestion chart covers selected recorded runs only.',
                         'Replay health is not live source freshness.',
                         ('Two existing technical invariants are configured; other limits remain unconfigured.'
                          if config.get('policy_mode') == 'technical_invariants' else
                          'Thresholds are explicitly unconfigured; no automatic pass/fail.'),
                         'County, live conditions, CHI and record drill-down are outside the publication.'])
        (staging / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n',
                                              encoding='utf-8', newline='\n')
        # Validate all bytes before publication using staging paths.
        from .dashboard_gold import _load
        _load(root, (staging / 'manifest.json').read_bytes(),
              {name: relative(staging / (name + '.parquet')) for name in outputs})
        os.replace(staging, target)
        return target / 'manifest.json', load_manifest(root, relative(target / 'manifest.json'))
    finally:
        if staging.exists():
            shutil.rmtree(staging)
