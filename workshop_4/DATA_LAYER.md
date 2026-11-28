# Shared dashboard Gold data layer

## Current publication - 2026-11-28

The earlier dated snapshot descriptions below remain historical. Gold now runs
`publish_dashboard_context` after `summarize_silver` in Airflow and produces
`workshop_4/samples/dashboard_context_5a1be3af49c6/manifest.json` for the successful
W4 integration run. Both apps default to the latest complete verified manifest
in `workshop_4/samples` (`config/workshop4_dashboard.json`). No raw/Silver reads
occur in application callbacks. The publication copies the exact new Spark Gold
files and adds 14 recorded audit rows, two saved-replay health rows and 25
policy rows. Two existing technical invariants are explicit: duplicate key
fraction <= 0 and structural compliance fraction >= 1. The remaining 23 are
unconfigured; these are not meteorological thresholds or personal approvals.
`config/workshop4_pipeline_gold.json` registers exact saved receipts and this
policy mode. Legacy frozen publication remains reproducible with its original
configuration. See the current delivery review and integration receipt.


Status (2026-11-27): implemented and verified locally; UI, Airflow integration
of this publication and personal cross-review remain pending. This extends the
W4-01 mapping without modifying the previous W3 delivery.

**Application follow-up:** both Dash interfaces are now implemented and verified;
see [DASHBOARDS.md](DASHBOARDS.md). The pending UI statement above describes the
original data-layer checkpoint. Airflow integration and monitoring gaps remain open.

## What was added

The existing Spark Gold files are preserved byte for byte and copied into a
small, separate dashboard publication. Three additional **Gold Parquet** tables
supply recorded context, so neither Dash application will need to open audit
JSON, raw/Silver files, a database or a weather API.

| Dataset | Rows in verified publication | Meaning |
| --- | ---: | --- |
| governance | 650 | Unchanged W3 numerical/text quality metrics. |
| storytelling | 607 | Unchanged W3 monthly weather and bounded narrative summaries. |
| ingestion_runs | 12 | Selected successful historical Silver execution receipts; includes actual UTC start/end and read/accepted/unchanged/rejected counts. |
| source_health | 2 | Recorded NWS replay state; no live health is implied. |
| quality_policy | 25 | One row per existing metric; thresholds explicitly unconfigured. |

Publication index: `config/workshop4_dashboard.json` pins one manifest and its
SHA-256. The manifest under `workshop_4/samples/dashboard_context_610823b55660/`
contains all five paths, schemas, row counts and hashes. Its schema is
`weather-dashboard-gold-v1`; the two original tables retain W3 v2 fields/types.
The parent batch remains `w3_runtime_gold_20261125T000455`. A new context timestamp
does not mean a new upstream weather/Spark batch was processed.

Producer configuration: `config/workshop4_gold.json` checksum-registers the W3
index and three existing audit receipts. No new source request occurs.

## New fields and chart use

`ingestion_runs`: source, run_id, started_at_utc, finished_at_utc, rows_read,
rows_accepted, rows_unchanged, rows_rejected, status, evidence_path,
evidence_sha256, data_mode, batch_id.

Use this table for the guide's ingestion-time volume chart: parse
`started_at_utc` in UTC, group by day/source and sum `rows_read` for processed
volume. Display accepted/unchanged/rejected separately. Sum of saved receipt
read counts is **21,458**, including repeated processing; it is not the 19,039
unique-record population or the 24,972 Silver-export snapshot volume. Caption:
"Processed rows in selected recorded historical runs." The selected receipts
are incomplete audit history, not an operational daily ingestion rate. Do not
fill days without a recorded receipt as proof that no ingestion happened.

`source_health`: source, scope, namespace, recorded_at_utc,
last_successful_query_at_utc, last_recorded_query_at_utc, coverage_complete,
health_status, evidence_path, evidence_sha256, batch_id.

Both rows are namespace `replay`, status `recorded_replay_only`, sourced from
the saved 2026-11-21 receipt. Alerts preserve their recorded state watermark;
KOKC has partial coverage and no complete-coverage watermark. Do not substitute
last_recorded_query for a missing successful watermark, calculate live freshness
from this replay, or claim that these rows describe today's NWS availability.

`quality_policy`: metric, threshold_value, threshold_operator, policy_status,
policy_version, reason, batch_id.

All 25 thresholds are null and `policy_status=unconfigured`. The existing IQR
multiplier 1.5 and Z-score threshold 3 are detection methods, not acceptable
outlier-rate thresholds. An unconfigured acceptance policy displays a reason,
never an invented limit, green pass or false rejection. A future reviewed policy
requires a deliberate contract/config change; this loader rejects silently
introduced numerical policies under the current publication version.

## Shared API and loading modes

Implementation: `src/multi_hazard_weather_monitoring/dashboard_gold.py`.
Both applications will import `create_store()` from `dashboard/data.py`.

```python
from dashboard.data import create_store

store = create_store()
if store.refresh():
    snapshot = store.snapshot
    governance = snapshot.frame("governance")
    storytelling = snapshot.frame("storytelling")
    ingestion = snapshot.frame("ingestion_runs")
else:
    error_code = store.last_error  # Show this alongside any retained last-good batch.
```

`frame()` returns a copy so UI filters cannot modify the cached snapshot.
Snapshot metadata exposes `batch_id`, `schema_version`, `manifest_sha256`,
`generated_at_utc` (context publication), `data_generated_at_utc` (upstream
Spark Gold time) and `data_mode=historical_snapshot`. None is the latest weather
observation timestamp or proof of current NWS health.

The shared configuration supports three explicit modes:

- **published:** `manifest_path` plus `manifest_sha256`; default saved-review mode.
- **portable:** checksum-pinned W3 index via `index_path` and `index_sha256`;
  supports the original two tables without silently inventing context tables.
- **latest:** `folder` containing fully published batch subdirectories; chooses
  one manifest by timezone-aware generation time and a deterministic path tie-break.
  Hidden staging directories and directories without a manifest are excluded.
  Corrupt/malformed candidates fail refresh; there is no silent fallback to an
  older apparently successful batch. The last-good cache remains visibly stale.

Example later integration configuration, only after context publication is
wired into the pipeline:

```json
{"mode": "latest", "folder": "workshop_4/samples"}
```

This example is not the default and does not implement an Airflow dependency.
Both independent apps must show selected batch ID and manifest hash; they cannot
claim synchronized refresh merely because they share loader code.

## Validation and failure behavior

The loader validates root-contained relative paths, the producer's canonical
identity checksum, allowed schema/version/roles, output SHA-256, physical schema,
row counts, required values, same batch, unique grains and per-source record
reconciliation. It validates fractions, text populations, keyword JSON, recorded
run arithmetic/timestamps, replay labeling and unconfigured policy semantics.

Identity signatures are unkeyed reproducibility checksums, not authentication.
The saved default manifest/index pins provide an additional review checkpoint.
The loader reads and verifies the same in-memory bytes that Pandas opens, avoiding
an intervening file reread. No direct API/DB/Silver fallback exists.

A refresh validates a candidate before swapping the snapshot under a lock.
On failure, `refresh()` returns False, keeps the last-good snapshot (if one
exists) and exposes `last_error`. The UI must show that failure and last-good
identity. Initial failure leaves no snapshot, not fabricated zero cards.

## Publication and reproducible data-only demonstration

Use Python 3.12 and `requirements-workshop4-data.txt` in an isolated environment.
The verified review used pandas 2.3.3 and pyarrow 18.1.0 in an ignored dependency
folder; it did not alter Airflow. The following normal setup commands are provided
for contributors, not evidence of a newly tested clean-clone/app environment:

```powershell
python -m venv .venv-w4
.\.venv-w4\Scripts\python.exe -m pip install -r requirements-workshop4-data.txt
$env:PYTHONPATH = (Resolve-Path src).Path
.\.venv-w4\Scripts\python.exe -m unittest discover -s tests -p test_workshop4_gold.py
.\.venv-w4\Scripts\python.exe scripts/workshop_4/publish_dashboard_gold.py
.\.venv-w4\Scripts\python.exe scripts/workshop_4/verify_dashboard_gold.py
```

The publication step is a bounded Pandas/Arrow context materialization from
already computed Spark Gold and recorded receipts; it is not a replacement for
PySpark, a new Spark aggregation or a successful Airflow run. It stages all files,
validates them before publishing and uses atomic directory replacement. An
identical retry verifies and reuses the manifest/output bytes. Input/config/code
changes get a different signature/path; no completed batch is overwritten.

The verification script exercises the actual shared entry point, idempotent
publication and original W3 hashes, writing a receipt. Current evidence:
[36 passing tests, zero skips](evidence/loader_20261127/tests.json) and
[actual data-layer verification](evidence/loader_20261127/verification.json).
No Dash service, screenshot, fresh-clone test or Airflow execution is claimed.

## Remaining work

Wire publication after successful Gold in orchestration, and test pipeline-to-app
refresh before claiming full W4 integration. Keep ingestion subset captions and
replay-only health in both applications. The actual dashboards, UI error states and chart checks are now implemented;
see DASHBOARDS.md. Pipeline-to-new-batch refresh remains pending.

County/current NWS Gold, full baseline coverage, validated CHI, exact global
keywords and record-level Gold lineage still need legitimate upstream work.
The template's second text-source comparison remains unsupported. The final
CourseProject database-read interface still needs its separate compatibility gate.
