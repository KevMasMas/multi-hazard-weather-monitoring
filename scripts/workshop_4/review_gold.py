"""Audit saved W3 Gold for dashboard planning; never query weather services.

Run from any directory with Python, pandas and pyarrow installed:
    python scripts/workshop_4/review_gold.py
Outputs only small planning inventories under workshop_4/evidence/.
"""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'workshop_4/evidence/gold_mapping_20261127'
INDEX = ROOT / 'workshop_3/evidence/eda_20261124/gold_samples.json'
MANIFEST = ROOT / 'workshop_3/samples/eda_20261124/gold_manifest.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main():
    index = json.loads(INDEX.read_text())
    manifest = json.loads(MANIFEST.read_text())
    if digest(MANIFEST) != index['manifest_sha256']:
        raise ValueError('manifest_hash_mismatch')
    batch = manifest['identity']['batch_id']
    if index['dag_run_id'] != batch:
        raise ValueError('index_manifest_batch_mismatch')
    frames, fields, outputs = {}, [], {}
    for kind, item in index['outputs'].items():
        path = (ROOT / item['sample_path']).resolve()
        if not path.is_relative_to(ROOT) or digest(path) != item['sha256']:
            raise ValueError(f'unsafe_or_changed_sample: {kind}')
        original = manifest['outputs'][kind]
        if original['sha256'] != item['sha256']:
            raise ValueError(f'original_output_hash_mismatch: {kind}')
        frame = pd.read_parquet(path)
        expected = [f['name'] for f in item['schema']['fields']]
        if list(frame.columns) != expected or len(frame) != item['rows']:
            raise ValueError(f'sample_shape_mismatch: {kind}')
        if frame['batch_id'].isna().any() or set(frame['batch_id']) != {batch}:
            raise ValueError(f'mixed_or_missing_batch: {kind}')
        physical = pq.read_schema(path)
        for column in frame:
            fields.append(dict(dataset=kind, field=column,
                               parquet_type=str(physical.field(column).type),
                               rows=len(frame), null_rows=int(frame[column].isna().sum())))
        frames[kind] = frame
        outputs[kind] = dict(path=item['sample_path'], sha256=digest(path),
                             rows=len(frame), columns=len(frame.columns))
    gov, story = frames['governance'], frames['storytelling']
    gkeys = ['source', 'station', 'population', 'period', 'variable', 'unit', 'metric']
    skeys = ['source', 'station', 'period', 'event_type', 'severity_unit']
    if gov.duplicated(gkeys).any() or story.duplicated(skeys).any():
        raise ValueError('duplicate_gold_grain')
    metrics = gov.groupby('metric', dropna=False).agg(
        rows=('metric', 'size'), available_values=('value', 'count')).reset_index()
    unique = gov[gov.metric == 'unique_records'].set_index('source').value
    totals = story.groupby('source').record_count.sum()
    if unique.to_dict() != totals.to_dict():
        raise ValueError('governance_story_source_counts_disagree')
    # Exported zero counts are present outside the narrative corpus too.
    # Non-null count fields do not by themselves establish text coverage.
    text = story[story.text_record_count.fillna(0) > 0].copy()
    if not (text[['positive_count', 'neutral_count', 'negative_count']].sum(axis=1)
            == text.text_record_count).all():
        raise ValueError('tone_counts_disagree_with_text_population')
    tokens = []
    for row in story[story.top_keywords_json.notna()].itertuples():
        terms = json.loads(row.top_keywords_json)
        if len(terms) > 5:
            raise ValueError('unexpected_keyword_limit')
        for term in terms:
            if set(term) != {'keyword', 'frequency', 'mean_keyword_sentiment'}:
                raise ValueError('keyword_shape_mismatch')
            tokens.append(term)
    inventory = dict(
        batch_id=batch, schema_version=manifest['identity']['config']['schema_version'],
        gold_generated_at_utc=manifest['generated_at_utc'],
        periods=[str(story.period.min()), str(story.period.max())],
        sources=sorted(story.source.unique().tolist()),
        stations=sorted(story.station.dropna().unique().tolist()),
        scope_counts={str(k): int(v) for k, v in story.geographic_scope.value_counts().items()},
        unique_source_records={k: int(v) for k, v in totals.items()},
        governance_status_rows={k: int(v) for k, v in gov.status.value_counts().items()},
        narrative=dict(rows_with_text=len(text), periods=sorted(text.period.unique().tolist()),
                       sources=sorted(text.source.unique().tolist()),
                       text_records=int(text.text_record_count.sum()),
                       positive=int(text.positive_count.sum()), neutral=int(text.neutral_count.sum()),
                       negative=int(text.negative_count.sum()), keyword_entries=len(tokens)),
        missing_capabilities=['county_geometry_and_allocation', 'current_nws_gold',
                              'current_seasonal_comparison', 'chi', 'live_source_health',
                              'exact_global_keyword_ranking', 'full_2010_2025_baseline'],
        outputs=outputs,
    )
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(fields).to_csv(OUT / 'gold_fields.csv', index=False, lineterminator='\n')
    metrics.to_csv(OUT / 'gold_metrics.csv', index=False, lineterminator='\n')
    (OUT / 'gold_inventory.json').write_text(json.dumps(inventory, indent=2) + '\n',
                                            encoding='utf-8', newline='\n')
    receipt = dict(verified_at_utc=datetime.now(timezone.utc).isoformat(),
                   index_sha256=digest(INDEX), manifest_sha256=digest(MANIFEST),
                   audit_script_sha256=digest(Path(__file__)),
                   pandas_version=pd.__version__,
                   checks=['original_manifest_hash', 'two_output_hashes', 'same_batch',
                           'row_counts_and_columns', 'unique_gold_grains',
                           'cross_dataset_source_counts', 'tone_count_reconciliation',
                           'keyword_json_shape'],
                   generated_files={p.name: digest(p) for p in OUT.iterdir()
                                    if p.name in {'gold_fields.csv', 'gold_metrics.csv',
                                                  'gold_inventory.json'}},
                   weather_api_requests=0, pipeline_or_app_runs=0)
    (OUT / 'gold_review.json').write_text(json.dumps(receipt, indent=2) + '\n',
                                         encoding='utf-8', newline='\n')
    print(json.dumps(inventory, indent=2))


if __name__ == '__main__':
    main()
