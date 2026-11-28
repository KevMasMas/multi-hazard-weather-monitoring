"""Gold loader failure/recovery tests using isolated copies of real W3 outputs."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import pandas as pd
import pyarrow.parquet as pq

from multi_hazard_weather_monitoring.dashboard_gold import (
    GoldValidationError, SnapshotStore, digest, load_configured, load_manifest, load_portable,
    signature,
)
from multi_hazard_weather_monitoring.dashboard_publication import publish_context, recorded_context

ROOT = Path(__file__).resolve().parents[1]
INDEX = 'workshop_3/evidence/eda_20261124/gold_samples.json'


class GoldLoaderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.index = json.loads((ROOT / INDEX).read_text())
        self.manifest = json.loads((ROOT / 'workshop_3/samples/eda_20261124/gold_manifest.json').read_text())
        for name, item in self.index['outputs'].items():
            target = self.root / (name + '.parquet')
            target.write_bytes((ROOT / item['sample_path']).read_bytes())
            self.manifest['outputs'][name]['path'] = target.name
        self.path = self.root / 'manifest.json'
        self.save()

    def save(self):
        self.path.write_text(json.dumps(self.manifest), encoding='utf-8')

    def load(self):
        return load_manifest(self.root, 'manifest.json')

    def mutate(self, name, change):
        path = self.root / (name + '.parquet')
        frame = pd.read_parquet(path)
        frame = change(frame)
        frame.to_parquet(path, index=False)
        schema = pq.read_schema(path)
        spec = self.manifest['outputs'][name]
        spec.update(rows=len(frame), sha256=digest(path.read_bytes()),
            schema={'type': 'arrow', 'fields': [dict(name=f.name, type=str(f.type),
                                                   nullable=f.nullable) for f in schema]})
        self.save()

    def test_real_saved_snapshot_reconciles(self):
        s = self.load()
        self.assertEqual(len(s.frame('governance')), 650)
        self.assertEqual(int(s.frame('storytelling').record_count.sum()), 19039)

    def test_portable_snapshot_requires_pinned_index(self):
        with self.assertRaisesRegex(GoldValidationError, 'index_hash_mismatch'):
            load_portable(ROOT, INDEX, '0' * 64)
        s = load_portable(ROOT, INDEX, digest((ROOT / INDEX).read_bytes()))
        self.assertEqual(s.batch_id, self.manifest['identity']['batch_id'])

    def test_frame_copy_does_not_mutate_cached_snapshot(self):
        s = self.load()
        f = s.frame('governance')
        f.loc[:, 'value'] = -999
        self.assertFalse((s.frame('governance').value == -999).all())

    def test_corrupt_parquet_rejected_before_read(self):
        (self.root / 'governance.parquet').write_bytes(b'corrupt test bytes')
        with self.assertRaisesRegex(GoldValidationError, 'output_hash_mismatch'):
            self.load()

    def test_missing_file_reports_safe_code(self):
        (self.root / 'governance.parquet').unlink()
        with self.assertRaisesRegex(GoldValidationError, 'file_unavailable'):
            self.load()

    def test_manifest_hash_pin_is_enforced(self):
        with self.assertRaisesRegex(GoldValidationError, 'manifest_hash_mismatch'):
            load_manifest(self.root, 'manifest.json', '0' * 64)

    def test_identity_signature_is_enforced(self):
        self.manifest['identity']['batch_id'] = 'tampered_fixture'
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'identity_signature_mismatch'):
            self.load()

    def test_unsupported_version_rejected_even_with_valid_checksum(self):
        self.manifest['identity']['config']['schema_version'] = 'unsupported-fixture'
        self.manifest['signature'] = signature(self.manifest['identity'])
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'unsupported_schema'):
            self.load()

    def test_path_traversal_rejected(self):
        self.manifest['outputs']['governance']['path'] = '../outside.parquet'
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'path_outside_root'):
            self.load()

    def test_absolute_path_rejected(self):
        self.manifest['outputs']['governance']['path'] = str(self.root / 'governance.parquet')
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'absolute_path_forbidden'):
            self.load()

    def test_missing_dataset_role_rejected(self):
        del self.manifest['outputs']['storytelling']
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'dataset_roles_mismatch'):
            self.load()

    def test_row_count_mismatch_rejected(self):
        self.manifest['outputs']['governance']['rows'] += 1
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'row_count_mismatch'):
            self.load()

    def test_physical_type_mismatch_rejected(self):
        field = self.manifest['outputs']['governance']['schema']['fields'][0]
        field['type'] = 'long'
        self.save()
        with self.assertRaisesRegex(GoldValidationError, 'physical_type_mismatch'):
            self.load()

    def test_mixed_batch_rejected_after_hash_verification(self):
        self.mutate('storytelling', lambda f: f.assign(batch_id='other-fixture-batch'))
        with self.assertRaisesRegex(GoldValidationError, 'mixed_batch'):
            self.load()

    def test_duplicate_business_grain_rejected(self):
        self.mutate('storytelling', lambda f: pd.concat([f, f.iloc[[0]]], ignore_index=True))
        with self.assertRaisesRegex(GoldValidationError, 'duplicate_gold_key'):
            self.load()

    def test_source_counts_must_reconcile(self):
        def change(f):
            f.loc[0, 'record_count'] += 1
            return f
        self.mutate('storytelling', change)
        with self.assertRaisesRegex(GoldValidationError, 'source_count_reconciliation_failed'):
            self.load()

    def test_tone_population_is_validated(self):
        def change(f):
            i = f.index[f.text_record_count > 0][0]
            f.loc[i, 'positive_count'] += 1
            return f
        self.mutate('storytelling', change)
        with self.assertRaisesRegex(GoldValidationError, 'invalid_text_population'):
            self.load()

    def test_keyword_json_is_validated(self):
        def change(f):
            f.loc[f.index[f.top_keywords_json.notna()][0], 'top_keywords_json'] = '{broken fixture'
            return f
        self.mutate('storytelling', change)
        with self.assertRaisesRegex(GoldValidationError, 'invalid_keyword_json'):
            self.load()

    def test_fraction_range_is_validated(self):
        def change(f):
            f.loc[f.metric == 'canonical_duplicate_key_fraction', 'value'] = 1.5
            return f
        self.mutate('governance', change)
        with self.assertRaisesRegex(GoldValidationError, 'fraction_out_of_range'):
            self.load()

    def test_failed_refresh_preserves_last_good_and_exposes_error(self):
        store = SnapshotStore(self.load)
        self.assertTrue(store.refresh())
        previous = store.snapshot
        (self.root / 'storytelling.parquet').write_bytes(b'bad fixture')
        self.assertFalse(store.refresh())
        self.assertIs(store.snapshot, previous)
        self.assertEqual(store.last_error, 'output_hash_mismatch')

    def test_initial_refresh_failure_has_no_snapshot(self):
        (self.root / 'manifest.json').write_text('bad fixture')
        store = SnapshotStore(self.load)
        self.assertFalse(store.refresh())
        self.assertIsNone(store.snapshot)
        self.assertEqual(store.last_error, 'invalid_json')

    def test_recorded_context_is_bounded_and_not_live(self):
        config = json.loads((ROOT / 'config/workshop4_gold.json').read_text())
        extras, _ = recorded_context(config, ROOT, self.load())
        self.assertEqual(len(extras['ingestion_runs']), 12)
        self.assertEqual(set(extras['source_health'].namespace), {'replay'})
        self.assertTrue(extras['quality_policy'].threshold_value.isna().all())
        partial = extras['source_health'].query('coverage_complete == False')
        self.assertTrue(partial.last_successful_query_at_utc.isna().all())

    def test_changed_recorded_receipt_is_rejected(self):
        config = copy.deepcopy(json.loads((ROOT / 'config/workshop4_gold.json').read_text()))
        config['receipts'][0]['sha256'] = '0' * 64
        with self.assertRaisesRegex(GoldValidationError, 'receipt_hash_mismatch'):
            recorded_context(config, ROOT, self.load())

    def prepare_publication(self):
        config = json.loads((ROOT / 'config/workshop4_gold.json').read_text())
        paths = [INDEX, config['base_manifest']]
        paths += [v['sample_path'] for v in self.index['outputs'].values()]
        paths += [v['path'] for v in config['receipts']]
        for name in paths:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / name).read_bytes())
        config['output_folder'] = 'published'
        target = self.root / 'config/workshop4_gold.json'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(config))

    def test_publication_adds_context_without_changing_spark_outputs(self):
        self.prepare_publication()
        path, snapshot = publish_context(self.root)
        self.assertEqual(set(snapshot.datasets), {'governance', 'storytelling',
            'ingestion_runs', 'source_health', 'quality_policy'})
        m = json.loads(path.read_text())
        self.assertEqual(m['outputs']['governance']['sha256'],
                         self.index['outputs']['governance']['sha256'])
        self.assertEqual(m['outputs']['storytelling']['sha256'],
                         self.index['outputs']['storytelling']['sha256'])

    def test_publication_retry_reuses_verified_bytes(self):
        self.prepare_publication()
        first, _ = publish_context(self.root)
        body = first.read_bytes()
        second, _ = publish_context(self.root)
        self.assertEqual(first, second)
        self.assertEqual(body, second.read_bytes())

    def test_failed_publication_never_leaves_ready_manifest(self):
        self.prepare_publication()
        with patch.object(pd.DataFrame, 'to_parquet', side_effect=OSError('fixture disk error')):
            with self.assertRaises(OSError):
                publish_context(self.root)
        self.assertEqual(list((self.root / 'published').iterdir()), [])

    def test_publication_refuses_changed_receipt(self):
        self.prepare_publication()
        config = json.loads((self.root / 'config/workshop4_gold.json').read_text())
        (self.root / config['receipts'][0]['path']).write_text('changed test receipt')
        with self.assertRaisesRegex(GoldValidationError, 'receipt_hash_mismatch'):
            publish_context(self.root)
        self.assertFalse((self.root / 'published').exists())

    def test_refresh_recovers_and_clears_error(self):
        store = SnapshotStore(self.load)
        self.assertTrue(store.refresh())
        path = self.root / 'storytelling.parquet'
        original = path.read_bytes()
        path.write_bytes(b'bad fixture')
        self.assertFalse(store.refresh())
        path.write_bytes(original)
        self.assertTrue(store.refresh())
        self.assertIsNone(store.last_error)

    def test_malformed_pinned_index_reports_safe_error(self):
        path = self.root / 'bad-index.json'
        path.write_text('{}')
        with self.assertRaisesRegex(GoldValidationError, 'invalid_sample_index'):
            load_portable(self.root, path.name, digest(path.read_bytes()))

    def latest_config(self):
        path = self.root / 'config.json'
        path.write_text(json.dumps({'mode': 'latest', 'folder': 'batches'}))
        folder = self.root / 'batches'
        folder.mkdir()
        return folder

    def test_latest_uses_published_manifests_and_ignores_staging(self):
        folder = self.latest_config()
        for name, date in [('older', '2026-01-01T00:00:00Z'),
                           ('newer', '2026-02-01T00:00:00Z')]:
            p = folder / name
            p.mkdir()
            manifest = copy.deepcopy(self.manifest)
            manifest['generated_at_utc'] = date
            (p / 'manifest.json').write_text(json.dumps(manifest))
        pending = folder / '.pending_fixture'
        pending.mkdir()
        (pending / 'manifest.json').write_text('not a ready fixture')
        self.assertEqual(load_configured(self.root, 'config.json').generated_at_utc,
                         '2026-02-01T00:00:00Z')

    def test_latest_corrupt_candidate_does_not_silently_fallback(self):
        folder = self.latest_config()
        for name in ['older', 'newer']:
            p = folder / name
            p.mkdir()
            manifest = copy.deepcopy(self.manifest)
            manifest['generated_at_utc'] = ('2026-01-01T00:00:00Z' if name == 'older'
                                            else '2026-02-01T00:00:00Z')
            if name == 'newer':
                manifest['outputs']['governance']['sha256'] = '0' * 64
            (p / 'manifest.json').write_text(json.dumps(manifest))
        with self.assertRaisesRegex(GoldValidationError, 'output_hash_mismatch'):
            load_configured(self.root, 'config.json')

    def test_no_ready_manifest_has_explicit_state(self):
        self.latest_config()
        with self.assertRaisesRegex(GoldValidationError, 'no_published_batch'):
            load_configured(self.root, 'config.json')

    def test_configured_snapshot_pins_manifest(self):
        config = self.root / 'config.json'
        config.write_text(json.dumps({'mode': 'published', 'manifest_path': 'manifest.json',
                                      'manifest_sha256': digest(self.path.read_bytes())}))
        self.assertEqual(load_configured(self.root, config.name).batch_id,
                         self.manifest['identity']['batch_id'])
        self.path.write_text('changed fixture')
        with self.assertRaisesRegex(GoldValidationError, 'manifest_hash_mismatch'):
            load_configured(self.root, config.name)

    def change_context(self, name, change):
        self.prepare_publication()
        path, _ = publish_context(self.root)
        manifest = json.loads(path.read_text())
        spec = manifest['outputs'][name]
        output = self.root / spec['path']
        change(pd.read_parquet(output)).to_parquet(output, index=False)
        spec['sha256'] = digest(output.read_bytes())
        path.write_text(json.dumps(manifest))
        return path.relative_to(self.root).as_posix()

    def test_unreviewed_numeric_threshold_cannot_be_claimed_configured(self):
        path = self.change_context('quality_policy', lambda f: f.assign(threshold_value=0.1))
        with self.assertRaisesRegex(GoldValidationError, 'unsupported_threshold_policy'):
            load_manifest(self.root, path)

    def test_replay_context_cannot_be_relabelled_live(self):
        path = self.change_context('source_health', lambda f: f.assign(namespace='live'))
        with self.assertRaisesRegex(GoldValidationError, 'invalid_replay_health'):
            load_manifest(self.root, path)

    def test_ingestion_count_arithmetic_is_validated(self):
        path = self.change_context('ingestion_runs', lambda f: f.assign(rows_rejected=999))
        with self.assertRaisesRegex(GoldValidationError, 'invalid_ingestion_counts'):
            load_manifest(self.root, path)

    def test_pipeline_publication_uses_actual_new_gold_manifest(self):
        self.prepare_publication()
        config_path = self.root / 'config/workshop4_gold.json'
        config = json.loads(config_path.read_text())
        config['policy_mode'] = 'technical_invariants'
        config_path.write_text(json.dumps(config))
        base = copy.deepcopy(self.manifest)
        gold = self.root / 'datalake_gold' / 'new_fixture'
        gold.mkdir(parents=True)
        (gold / 'manifest.json').write_text(json.dumps(base))
        path, snapshot = publish_context(self.root, base_manifest_path='datalake_gold/new_fixture/manifest.json')
        policy = snapshot.frame('quality_policy')
        self.assertEqual(int(policy.threshold_value.notna().sum()), 2)
        self.assertTrue(path.exists())

    def test_pipeline_base_cannot_be_raw_or_silver(self):
        self.prepare_publication()
        with self.assertRaisesRegex(GoldValidationError, 'pipeline_base_outside_gold'):
            publish_context(self.root, base_manifest_path='manifest.json')


if __name__ == '__main__':
    unittest.main()
