"""Validated Gold snapshots shared by both W4 dashboards.

No database, Silver or weather API fallback is allowed here. Manifest signatures
are reproducibility checksums, not authenticated digital signatures.
"""
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from threading import RLock

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

SCHEMA = 'weather-dashboard-gold-v1'
BASE_SCHEMA = 'weather-gold-v2-course-eda'
GOV_KEY = ['source', 'station', 'population', 'period', 'variable', 'unit', 'metric']
STORY_KEY = ['source', 'station', 'period', 'event_type', 'severity_unit']
GOV_FIELDS = GOV_KEY + ['value', 'numerator', 'denominator', 'method', 'status', 'batch_id']
STORY_FIELDS = STORY_KEY + ['geographic_scope', 'record_count', 'measured_count',
    'mean_value', 'min_value', 'max_value', 'observed_dates', 'missing_point_count',
    'precipitation_total_mm', 'batch_id', 'analysis_type', 'text_record_count',
    'mean_sentiment_score', 'positive_count', 'neutral_count', 'negative_count',
    'top_keywords_json']
EXTRA_FIELDS = {
    'ingestion_runs': ['source', 'run_id', 'started_at_utc', 'finished_at_utc',
        'rows_read', 'rows_accepted', 'rows_unchanged', 'rows_rejected',
        'status', 'evidence_path', 'evidence_sha256', 'data_mode', 'batch_id'],
    'source_health': ['source', 'scope', 'namespace', 'recorded_at_utc',
        'last_successful_query_at_utc', 'last_recorded_query_at_utc',
        'coverage_complete', 'health_status', 'evidence_path', 'evidence_sha256',
        'batch_id'],
    'quality_policy': ['metric', 'threshold_value', 'threshold_operator',
        'policy_status', 'policy_version', 'reason', 'batch_id'],
}


class GoldValidationError(ValueError):
    """A safe, machine-readable error code for the UI."""


def digest(body):
    return sha256(body).hexdigest().upper()


def signature(identity):
    # Same canonicalization as the existing W3 Spark Gold producer.
    return digest(json.dumps(identity, sort_keys=True).encode())


def contained(root, relative):
    root = Path(root).resolve()
    if Path(relative).is_absolute():
        raise GoldValidationError('absolute_path_forbidden')
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise GoldValidationError('path_outside_root')
    return path


def read_bytes(path):
    try:
        return path.read_bytes()
    except OSError as exc:
        raise GoldValidationError('file_unavailable') from exc


def read_json(body):
    try:
        value = json.loads(body)
        if not isinstance(value, dict):
            raise ValueError('object required')
        return value
    except (ValueError, UnicodeError) as exc:
        raise GoldValidationError('invalid_json') from exc


@dataclass(frozen=True)
class GoldSnapshot:
    batch_id: str
    schema_version: str
    generated_at_utc: str
    manifest_sha256: str
    data_generated_at_utc: str
    data_mode: str
    _frames: dict

    @property
    def datasets(self):
        return tuple(self._frames)

    def frame(self, name):
        """Callbacks receive their own copy; filters cannot mutate the cache."""
        return self._frames[name].copy(deep=True)


def _check_schema(body, expected):
    actual = pq.read_schema(BytesIO(body))
    if actual.names != [f['name'] for f in expected['fields']]:
        raise GoldValidationError('columns_mismatch')
    for column, field in zip(actual, expected['fields']):
        kind = field['type']
        checks = {'string': pa.types.is_string, 'long': pa.types.is_int64,
                  'double': pa.types.is_float64}
        if expected.get('type') == 'struct':
            matches = kind in checks and checks[kind](column.type)
        else:
            matches = str(column.type) == kind
        if not matches:
            raise GoldValidationError('physical_type_mismatch')


def _validate_values(frames):
    gov, story = frames['governance'], frames['storytelling']
    if not set(GOV_FIELDS).issubset(gov) or not set(STORY_FIELDS).issubset(story):
        raise GoldValidationError('required_fields_missing')
    if gov.duplicated(GOV_KEY).any() or story.duplicated(STORY_KEY).any():
        raise GoldValidationError('duplicate_gold_key')
    if gov[['source', 'metric', 'population', 'status']].isna().any().any():
        raise GoldValidationError('required_identity_missing')
    if story[['source', 'period', 'event_type', 'geographic_scope']].isna().any().any():
        raise GoldValidationError('required_identity_missing')
    for name in ['record_count', 'measured_count', 'observed_dates', 'missing_point_count']:
        if story[name].isna().any() or (story[name] < 0).any():
            raise GoldValidationError('invalid_count')
    for name in ['measured_count', 'observed_dates', 'missing_point_count']:
        if (story[name] > story.record_count).any():
            raise GoldValidationError('count_exceeds_population')
    unique = gov[gov.metric == 'unique_records']
    if unique.source.duplicated().any() or unique.value.isna().any():
        raise GoldValidationError('invalid_unique_record_metric')
    if unique.set_index('source').value.to_dict() != story.groupby('source').record_count.sum().to_dict():
        raise GoldValidationError('source_count_reconciliation_failed')
    fractions = gov[gov.metric.str.endswith('_fraction')]
    values = fractions.value.dropna()
    if ((values < 0) | (values > 1)).any():
        raise GoldValidationError('fraction_out_of_range')
    if gov.loc[gov.status == 'available', 'value'].isna().any():
        raise GoldValidationError('available_metric_missing_value')
    text = story[story.text_record_count.fillna(0) > 0]
    cols = ['positive_count', 'neutral_count', 'negative_count']
    if (text[cols].isna().any().any() or (text[cols] < 0).any().any()
            or not (text[cols].sum(axis=1) == text.text_record_count).all()
            or text.mean_sentiment_score.isna().any()
            or (text.mean_sentiment_score.abs() > 1).any()
            or (text.text_record_count > text.record_count).any()):
        raise GoldValidationError('invalid_text_population')
    for value in story.top_keywords_json.dropna():
        try:
            terms = json.loads(value)
            if not isinstance(terms, list) or len(terms) > 5:
                raise ValueError()
            for term in terms:
                if (set(term) != {'keyword', 'frequency', 'mean_keyword_sentiment'}
                        or not isinstance(term['keyword'], str)
                        or not isinstance(term['frequency'], int) or term['frequency'] <= 0
                        or not -1 <= term['mean_keyword_sentiment'] <= 1):
                    raise ValueError()
        except (ValueError, TypeError, KeyError) as exc:
            raise GoldValidationError('invalid_keyword_json') from exc
    for name, columns in EXTRA_FIELDS.items():
        if name in frames and set(frames[name]) != set(columns):
            raise GoldValidationError('context_fields_mismatch')
    if 'ingestion_runs' in frames:
        runs = frames['ingestion_runs']
        counts = ['rows_read', 'rows_accepted', 'rows_unchanged', 'rows_rejected']
        if (runs.run_id.duplicated().any() or runs[counts].isna().any().any()
                or (runs[counts] < 0).any().any()
                or not (runs.rows_read == runs[counts[1:]].sum(axis=1)).all()):
            raise GoldValidationError('invalid_ingestion_counts')
        for row in runs.itertuples():
            start, end = pd.Timestamp(row.started_at_utc), pd.Timestamp(row.finished_at_utc)
            if (pd.isna(start) or pd.isna(end) or start.tzinfo is None
                    or end.tzinfo is None or end < start):
                raise GoldValidationError('invalid_ingestion_time')
        if not (runs.data_mode == 'saved_receipt_subset').all():
            raise GoldValidationError('invalid_recorded_context_mode')
    if 'source_health' in frames:
        health = frames['source_health']
        if (not (health.namespace == 'replay').all()
                or not (health.health_status == 'recorded_replay_only').all()
                or health.duplicated(['source', 'namespace', 'scope']).any()
                or health.loc[~health.coverage_complete,
                              'last_successful_query_at_utc'].notna().any()):
            raise GoldValidationError('invalid_replay_health')
    if 'quality_policy' in frames:
        policy = frames['quality_policy']
        if policy.metric.duplicated().any() or set(policy.metric) != set(gov.metric):
            raise GoldValidationError('unsupported_threshold_policy')
        for row in policy.itertuples():
            if row.policy_status == 'unconfigured':
                if pd.notna(row.threshold_value) or pd.notna(row.threshold_operator):
                    raise GoldValidationError('unsupported_threshold_policy')
            elif row.policy_status == 'technical_invariant':
                allowed = {'canonical_duplicate_key_fraction': (0.0, '<='),
                           'schema_compliance_fraction': (1.0, '>=')}
                if ((row.threshold_value, row.threshold_operator) != allowed.get(row.metric)
                        or row.policy_version != 'technical-invariants-v1'):
                    raise GoldValidationError('unsupported_threshold_policy')
            else:
                raise GoldValidationError('unsupported_threshold_policy')


def _load(root, body, overrides=None):
    try:
        manifest = read_json(body)
        identity = manifest['identity']
        if signature(identity) != manifest['signature']:
            raise GoldValidationError('identity_signature_mismatch')
        version = identity['config']['schema_version']
        if version not in {BASE_SCHEMA, SCHEMA}:
            raise GoldValidationError('unsupported_schema')
        batch = identity['batch_id']
        if not isinstance(batch, str) or not batch:
            raise GoldValidationError('invalid_batch_id')
        moment = pd.Timestamp(manifest['generated_at_utc'])
        if pd.isna(moment) or moment.tzinfo is None:
            raise GoldValidationError('generation_time_requires_timezone')
        roles = {'governance', 'storytelling'}
        if version == SCHEMA:
            roles |= set(EXTRA_FIELDS)
        if set(manifest['outputs']) != roles:
            raise GoldValidationError('dataset_roles_mismatch')
        frames = {}
        for name, spec in manifest['outputs'].items():
            path = contained(root, overrides[name] if overrides else spec['path'])
            if path.suffix != '.parquet':
                raise GoldValidationError('parquet_required')
            data = read_bytes(path)
            if digest(data) != spec['sha256']:
                raise GoldValidationError('output_hash_mismatch')
            _check_schema(data, spec['schema'])
            frame = pd.read_parquet(BytesIO(data))
            if len(frame) != spec['rows'] or frame.empty:
                raise GoldValidationError('row_count_mismatch')
            if 'batch_id' not in frame or frame.batch_id.isna().any() or set(frame.batch_id) != {batch}:
                raise GoldValidationError('mixed_batch')
            for field in spec['schema']['fields']:
                if not field.get('nullable', True) and frame[field['name']].isna().any():
                    raise GoldValidationError('required_field_null')
            frames[name] = frame
        _validate_values(frames)
        data_time = manifest.get('parent_gold_generated_at_utc', manifest['generated_at_utc'])
        return GoldSnapshot(batch_id=batch, schema_version=version,
            generated_at_utc=manifest['generated_at_utc'], manifest_sha256=digest(body),
            data_generated_at_utc=data_time, data_mode='historical_snapshot', _frames=frames)
    except GoldValidationError:
        raise
    except (KeyError, TypeError, ValueError, pa.ArrowException) as exc:
        raise GoldValidationError('invalid_manifest_or_parquet') from exc


def load_manifest(root, manifest_path, expected_sha256=None):
    """Load one explicitly selected published manifest, never independent globs."""
    body = read_bytes(contained(root, manifest_path))
    if expected_sha256 and digest(body) != expected_sha256:
        raise GoldValidationError('manifest_hash_mismatch')
    return _load(root, body)


def _load_portable(root, index_path, expected_index_sha256):
    """Read W3 sample copies only through a checksum-pinned index."""
    body = read_bytes(contained(root, index_path))
    if digest(body) != expected_index_sha256:
        raise GoldValidationError('index_hash_mismatch')
    index = read_json(body)
    if not {'manifest_sha256', 'outputs', 'dag_run_id'}.issubset(index):
        raise GoldValidationError('invalid_sample_index')
    # Original relative path is fixed by the W3 saved-sample contract.
    original = 'workshop_3/samples/eda_20261124/gold_manifest.json'
    manifest_body = read_bytes(contained(root, original))
    if digest(manifest_body) != index['manifest_sha256']:
        raise GoldValidationError('manifest_hash_mismatch')
    manifest = read_json(manifest_body)
    if index['dag_run_id'] != manifest['identity']['batch_id']:
        raise GoldValidationError('index_batch_mismatch')
    if set(index['outputs']) != set(manifest['outputs']):
        raise GoldValidationError('dataset_roles_mismatch')
    for name, spec in index['outputs'].items():
        if any(spec[k] != manifest['outputs'][name][k] for k in ['sha256', 'rows', 'schema']):
            raise GoldValidationError('index_output_mismatch')
    return _load(root, manifest_body, {n: v['sample_path'] for n, v in index['outputs'].items()})


def load_portable(root, index_path, expected_index_sha256):
    try:
        return _load_portable(root, index_path, expected_index_sha256)
    except GoldValidationError:
        raise
    except (KeyError, TypeError, ValueError) as exc:
        raise GoldValidationError('invalid_sample_index') from exc


def load_configured(root, config_path='config/workshop4_dashboard.json'):
    """Explicit saved snapshot or latest fully published same-manifest pair.

    A malformed/corrupt candidate fails refresh; it is never silently skipped in
    favor of an older apparently successful batch.
    """
    try:
        config = read_json(read_bytes(contained(root, config_path)))
        if config['mode'] == 'portable':
            return load_portable(root, config['index_path'], config['index_sha256'])
        if config['mode'] == 'published':
            return load_manifest(root, config['manifest_path'], config['manifest_sha256'])
        if config['mode'] == 'latest':
            folder = contained(root, config['folder'])
            if not folder.is_dir():
                raise GoldValidationError('no_published_batch')
            candidates = []
            for child in folder.iterdir():
                if not child.is_dir() or child.name.startswith('.'):
                    continue
                path = child / 'manifest.json'
                if not path.is_file():
                    continue
                relative = path.relative_to(Path(root).resolve()).as_posix()
                # Resolving the relative path also rejects external symlinks.
                value = read_json(read_bytes(contained(root, relative)))
                stamp = pd.Timestamp(value['generated_at_utc'])
                if pd.isna(stamp) or stamp.tzinfo is None:
                    raise GoldValidationError('generation_time_requires_timezone')
                candidates.append((stamp, relative))
            if not candidates:
                raise GoldValidationError('no_published_batch')
            return load_manifest(root, max(candidates)[1])
        raise GoldValidationError('unsupported_load_mode')
    except GoldValidationError:
        raise
    except (KeyError, TypeError, ValueError, OSError) as exc:
        raise GoldValidationError('invalid_dashboard_config') from exc


class SnapshotStore:
    """Atomic last-good cache for one app process; UI must expose last_error."""
    def __init__(self, loader):
        self._loader = loader
        self._snapshot = None
        self.last_error = None
        self._lock = RLock()

    @property
    def snapshot(self):
        with self._lock:
            return self._snapshot

    def refresh(self):
        # Serialize refreshes so an older concurrent refresh cannot win.
        with self._lock:
            try:
                candidate = self._loader()
            except GoldValidationError as exc:
                self.last_error = str(exc)
                return False
            self._snapshot = candidate
            self.last_error = None
            return True
