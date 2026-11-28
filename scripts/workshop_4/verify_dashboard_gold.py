"""Smoke-test the shared data entry point and preserve a verification receipt."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'src'))

from dashboard.data import create_store
from multi_hazard_weather_monitoring.dashboard_publication import publish_context


def main():
    first, _ = publish_context(ROOT)
    before = first.read_bytes()
    second, _ = publish_context(ROOT)
    assert first == second and before == second.read_bytes(), 'publication_not_idempotent'
    store = create_store()
    assert store.refresh(), store.last_error
    snap = store.snapshot
    runs = snap.frame('ingestion_runs')
    health = snap.frame('source_health')
    policy = snap.frame('quality_policy')
    original = json.loads((ROOT / 'workshop_3/evidence/eda_20261124/final_review.json').read_text())
    for name, expected in original['artifacts'].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest().upper() == expected, name
    manifest = json.loads(first.read_text())
    pinned = json.loads((ROOT / 'workshop_3/evidence/eda_20261124/gold_samples.json').read_text())
    for name in ['governance', 'storytelling']:
        assert manifest['outputs'][name]['sha256'] == pinned['outputs'][name]['sha256']
    assert snap.data_generated_at_utc != snap.generated_at_utc
    receipt = dict(verified_at_utc=datetime.now(timezone.utc).isoformat(),
        manifest_path=first.relative_to(ROOT).as_posix(), manifest_sha256=snap.manifest_sha256,
        batch_id=snap.batch_id, schema=snap.schema_version, data_mode=snap.data_mode,
        context_generated_at_utc=snap.generated_at_utc,
        spark_gold_generated_at_utc=snap.data_generated_at_utc,
        rows={n: len(snap.frame(n)) for n in snap.datasets},
        saved_run_time_range=[runs.started_at_utc.min(), runs.finished_at_utc.max()],
        saved_run_read_rows=int(runs.rows_read.sum()),
        replay_only=bool((health.namespace == 'replay').all()),
        numeric_thresholds_configured=int(policy.threshold_value.notna().sum()),
        idempotent_retry=True, original_w3_artifacts_verified=len(original['artifacts']),
        source_hashes={n: hashlib.sha256((ROOT / n).read_bytes()).hexdigest().upper()
                      for n in ['dashboard/data.py', 'scripts/workshop_4/verify_dashboard_gold.py',
                                'src/multi_hazard_weather_monitoring/dashboard_gold.py',
                                'src/multi_hazard_weather_monitoring/dashboard_publication.py']},
        weather_api_requests=0, airflow_runs=0, dash_app_runs=0)
    out = ROOT / 'workshop_4/evidence/loader_20261127/verification.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
