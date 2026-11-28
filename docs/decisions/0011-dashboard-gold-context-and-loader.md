# ADR 0011 - Recorded Gold context and shared dashboard loader

## Integration follow-up - 2026-11-28

The context publisher is now an actual dependent Gold task. Its production
configuration selects the new Spark manifest and two existing technical-invariant
policies; the remaining 23 thresholds remain unconfigured. The latest complete
verified publication under `workshop_4/samples` is the application default. The
legacy frozen mode remains available for its dated evidence. See the W4 delivery
review. This extends the implemented decision without inferring personal review.


- **Date:** 2026-11-27
- **Status:** implemented working direction at Kevin's request; personal cross-review pending.
- **Delivery:** W4-03/W4-04; branch feat/workshop-4-analytics-dashboard.

## Context

The workshop guide requires two independent Dash apps reading Gold Parquet only.
W3 Gold has weather/quality summaries but lacks ingestion-time chart fields,
recorded source-state context and explicit threshold-policy availability. Existing
historical/replay receipts provide bounded evidence; they cannot prove live health
or justify numerical acceptance limits. W3 submission artifacts must be preserved.

## Decision

Preserve and copy the original two Spark Parquets byte for byte. Publish three
additional small Gold context tables from checksum-registered local receipts:
ingestion_runs, source_health and quality_policy. Use a separate versioned
manifest/schema and an atomic, idempotent offline materialization step. Mark
partial receipt history, replay-only health and unconfigured thresholds explicitly.
This is not a new Spark/Airflow success or a replacement for the existing Spark job.

Both apps share one validated loader and last-good cache implementation. Validate
one manifest/pair, hashes, schema, grains, populations and context semantics before
swapping the cache. The default pins the saved publication; optional latest mode
selects one published manifest, never two independent latest-file globs.

## Alternatives

- Reading audit JSON/DB/raw files in callbacks would violate the W4 Gold-only read
  boundary and mix data access with UI logic.
- Editing old W3 outputs would invalidate prior delivery evidence.
- Guessing thresholds or declaring replay current would create unsupported results.
- Rewriting the whole Spark job is unnecessary for this bounded metadata step;
  later Airflow integration must nevertheless be implemented and verified.

## Consequences

The data layer is usable without APIs and preserves prior artifacts. Two timestamp
concepts remain explicit: context publication and underlying Spark data generation.
Unconfigured policy is not a pass/fail result. Actual apps, UI refresh, orchestration,
current/region/CHI coverage and final database-read compatibility remain pending.
See workshop_4/DATA_LAYER.md and the dated change log for exact checks/results.
