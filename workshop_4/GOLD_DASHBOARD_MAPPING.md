# Gold-to-dashboard contract - W4-01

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


Date: 2026-11-27. Status: evidence-backed mapping; personal cross-review pending.

**Implementation follow-up:** the [shared data layer](DATA_LAYER.md) now adds
recorded ingestion/replay/policy Gold context and a tested loader. Both actual
[Dash applications](DASHBOARDS.md) now use this mapping. Original W3
inventories below remain valid for their two unchanged tables. The initial design
receipt describes the pre-loader checkpoint, not current hashes of revised docs.
The only assignment board is WORK_BOARD. This document defines reads and chart
semantics; it does not implement a Dash application or modify W3 datasets.

## Verified input and grain

Audited original manifest and both saved Parquet files from
`workshop_3/evidence/eda_20261124/gold_samples.json`; original manifest copy:
`workshop_3/samples/eda_20261124/gold_manifest.json`.

- Batch: `w3_runtime_gold_20261125T000455`.
- Schema: `weather-gold-v2-course-eda`.
- Governance: 650 rows, 13 columns, 25 distinct metric names.
- Storytelling: 607 rows, 22 columns; 427 NOAA groups and 180 station groups.
- Unique source records: NOAA 13,561; GHCN 5,478. Their sum, 19,039, is not
  an independent storm count. Monthly storytelling sums reconcile by source.
- Observation periods: 2021-01 through 2025-12; one station USW00013967.
- Text-bearing groups: 85 NOAA groups in 2021, covering 1,324 selected narratives;
  445 positive / 456 neutral / 423 negative lexical-tone labels.
- Governance availability: 624 available rows, 16 unavailable-no-text and 10
  unavailable-zero/missing-scale. These are metric rows, not rejected records.

Evidence: [inventory](evidence/gold_mapping_20261127/gold_inventory.json),
[physical fields/null counts](evidence/gold_mapping_20261127/gold_fields.csv),
[metric inventory](evidence/gold_mapping_20261127/gold_metrics.csv),
[audit receipt](evidence/gold_mapping_20261127/gold_review.json).

Governance key: `(source, station, population, period, variable, unit, metric)`.
Storytelling key: `(source, station, period, event_type, severity_unit)`; scope is
`Oklahoma_state` for NOAA and `station_only` for GHCN. Neither dataset has a
county key, map geometry, current NWS conditions or CHI. See the original
[Gold contract](../workshop_3/GOLD_CONTRACT.md) for upstream methods.

## Governance application - port 8050

`G` denotes the selected governance frame, never raw/Silver. Null dimensions
are preserved, not replaced by invented stations/counties. Ready means fields
support implementation, not that the application is running.

| ID / component | Exact Gold selection and calculation | Scope/control | Status and caution |
| --- | --- | --- | --- |
| G01 Unique-record card | `metric=unique_records`, `period=all`, `population=unique_source_records`; sum selected sources' value once. | Source filter; full batch. | Ready. Do not sum all 650 metric rows. |
| G02 Missingness card | `metric=null_fraction`; choose one variable; display `sum(numerator)/sum(denominator)` across selected sources. | Source + field; full batch. | Ready. No single unqualified all-fields error rate. Expected source-specific missingness is explained. |
| G03 Duplicate-key card | `metric=canonical_duplicate_key_fraction`; ratio of summed numerators/denominators. | Source; full batch. | Ready. Post-selection business-key uniqueness; not cross-source event equivalence. |
| G04 Schema card | `metric=schema_compliance_fraction`; ratio of summed numerators/denominators. | Source; full batch. | Ready. Structural 18-field validation of input snapshot rows only; not all domain quality checks. |
| G05 Null-rate bars | `metric=null_fraction`; horizontal bars ordered by value, grouped/faceted by source/variable. | Field/source; no false date-range recalculation. | Ready. Multiply fractions by 100 only for display. Hover includes n/N and method. |
| G06 Monthly record volume | `metric=monthly_records`; period is YYYY-MM; one line/bar series per source, value=count. | Source + month range. | Observation-time view ready. Literal ingestion-time chart is now supported by the separate ingestion_runs Gold table (selected saved-run coverage only); see DATA_LAYER.md. |
| G07 Outlier review | `metric=iqr_review_fraction` or `zscore_review_fraction`; station, variable, unit, population, period selected explicitly. | GHCN only; all_days, positive_reported_precipitation or calendar_month. | Ready. Undefined IQR/scale stays unavailable; no averaging overlapping populations. |
| G08 Replay audit | `snapshot_rows`, `unique_records`, `repeated_snapshot_fraction` by source. | Full-batch source context. | Ready. Repeated exports are not independent duplicate events or rejected rows. |
| G09 Quality ledger | Applicable G rows with source/station, metric, population/period, variable/unit, value, numerator, denominator, method, status. | Separate technical filters. | Policy availability is now supplied by quality_policy Gold: all thresholds unconfigured. Numerical acceptance policy remains pending; no invented limits. |

Raw null-fraction values include not-applicable columns. A single average of the
14 rates obscures semantics and is not the proposed KPI. For a combined rate,
sum compatible numerator/denominator pairs, never average source percentages.
Quality flags are review prompts; high precipitation is not automatically bad data.

## Storytelling application - port 8051

`S` is the selected storytelling frame. NOAA and station series have different
populations and must not share a misleading severity axis.

| ID / component | Exact Gold selection and calculation | Scope/control | Status and caution |
| --- | --- | --- | --- |
| S01 Event-record card | NOAA `sum(record_count)` in selected months/types. | NOAA only. | Ready. Label reported event records; not independent storms. |
| S02 Station coverage card | Distinct non-null station identity and selected period; optionally GHCN `sum(record_count)` with measurement label. | GHCN station-only. | Ready. Not a statewide weather summary or a unique-day count. |
| S03 Narrative coverage card | Positive `text_record_count`; sum counts over selected groups. | Text availability independent of weather-view source control. | Ready. A non-null zero is not evidence of a narrative. |
| S04 Monitoring readiness | Explicit capability/coverage message; no numeric CHI until new validated Gold exists. | Current/county/CHI unavailable. | Blocked numeric output. Never render a zero-risk score. |
| S05 Event activity | NOAA record_count grouped by period/event_type; stacked bars or selected-type line. | Month range + type. | Ready. Count records, not total physical hazards. |
| S06 Station measurements | GHCN event_type TMAX/TMIN: monthly mean_value in its unit; PRCP: precipitation_total_mm. If pooling compatible groups, mean is weighted by measured_count. | One station and compatible variable/unit; separate temperature/rain views. | Ready. No sum of temperatures; missing mean is not zero. No daily extremes/current anomaly inferred from monthly means. |
| S07 Source comparison | Separate/faceted monthly record_count totals for each source. | Same date range; scope labels always shown. | Partial. Explains data volume, not relative hazard intensity. API/scraper sentiment comparison is unsupported, not fulfilled by this substitute. |
| S08 Tone donut | Sum positive_count / neutral_count / negative_count from groups with text_record_count > 0. | Actual 2021 NOAA text; selected month/type. | Ready. Three categories, labels and consistent colors. No tone for GHCN or later years. |
| S09 Tone timeline | By month: `sum(mean_sentiment_score * text_record_count) / sum(text_record_count)` on positive-text groups. | Text months/type only. | Ready. Weighted average; do not average group means unweighted or treat zero-text groups as neutral. |
| S10 Keywords | Parse top_keywords_json for one selected source/month/type/unit group; sort frequency descending with keyword tie-break; color by mean_keyword_sentiment using documented VADER boundaries. | Single group, not arbitrary pooled corpus. | Ready for group-level top five. Exact global top keywords require a new untruncated aggregate. |
| S11 Narrative summary | Deterministic wording from visible counts, date range and declared geography/measurement scope; list unavailable claims. | Consistent with corresponding chart controls. | Ready. No generated causal or future-hazard claim. |
| S12 Predictive perspective | Explicit explanatory text from the plan, visible with limitations. | No forecast chart/score. | Ready as explanation; no predictive model/result claimed. |

Storytelling has `observed_dates` per group, but summing it across event types or
variables would double-count dates. It cannot provide a general unique-day KPI.
`top_keywords_json` is truncated to five per group. Summing retained tokens may
omit globally frequent terms and must never be labeled an exact corpus ranking.

## Filters and layout semantics

Governance cards use source + full-batch metrics. The date control applies to
G06 only; other panels state their period. Distribution controls are station,
variable/unit, population and month-of-year when that population is selected.
Hide or disable inapplicable options instead of pooling unrelated groups.

Storytelling weather controls are month range, NOAA type or GHCN variable/view.
Text panels have a separate explicit NOAA narrative context. Selecting years
without text displays unavailable, not an empty positive/neutral/negative donut.
Keyword month/type/unit selection is single-group and is synchronized within
the text section; label it if narrower than the general weather date range.
Do not offer an operational county/current filter before valid data exists.

A calendar gap can mean missing coverage. Do not automatically fill every absent
event/type month with zero; only do so when a complete covered population and
absence-of-record semantics have been established upstream.

## Gold loading and refresh contract for W4-04

1. For the saved review snapshot, use the portable W3 index and original manifest
   copy, verifying index hash against a recorded checkpoint. Production later
   selects a fully published manifest under configured `datalake_gold/`, never
   independent latest governance/storytelling file globs.
2. Require the supported schema version and exactly the expected dataset roles;
   derive paths from the chosen manifest and enforce configured-root containment.
3. Verify manifest identity/signature using the producer's documented canonical
   serialization, row counts, physical columns/types, output SHA-256 and shared
   batch_id. The audit here verifies the recorded manifest hash; it does not
   implement a production signature verifier or claim a cryptographic signature.
4. Load both datasets in one validated snapshot object with provenance metadata.
   Require unique keys including null dimensions; reject mixed batches/conflicts.
5. Reconcile per-source storytelling record counts to governance unique_records;
   validate tone count/weight availability and JSON shape for text-bearing groups.
6. Refresh explicitly from a complete new manifest, validate off-screen and swap
   the snapshot atomically. Rebuild options/reset invalid filter selections.
7. On refresh failure, either show no data or retain the last verified snapshot
   with a prominent refresh-failed/last-good message; never silently claim success.
8. No-data, unsupported schema, hash failure, missing file, empty filter result,
   undefined metric and stale source are distinct states. Historical batch age
   is not operational NWS source freshness. Never reach raw/Silver/APIs to fill gaps.

The initial planning audit did not implement callbacks or a production loader.
The shared loader is now implemented and tested as documented in DATA_LAYER.md;
actual callbacks are now tested; synchronized pipeline-to-UI refresh remains
pending. Both apps must show
the selected batch/manifest so independent refreshes cannot imply synchronization.

## Requirement gaps and next Gold work (W4-03 / W4-07)

- **Ingestion-time volume:** now available in ingestion_runs for the 12 selected
  recorded runs. Keep that coverage caption; a full/live audit export is pending.
- **Quality thresholds:** policy availability now exists in quality_policy. All
  numerical thresholds remain unconfigured; reviewed limits still need justification.
- **Health/current inputs:** recorded replay state is now in source_health and
  historical accepted/rejected counts in ingestion_runs. These do not establish
  live freshness/current coverage; operational exports remain pending.
- **Regional analysis and CHI:** reviewed county/station allocation, comparable
  historical/current measurements, 2010-2025 target coverage, parameters/components,
  completeness and sensitivity remain missing. No scores/maps yet.
- **Text comparison:** no scraper or second narrative source exists in these Gold
  samples. Record this template mismatch; do not create a fake corpus.
- **Exact global keywords:** if needed, compute an untruncated Gold term table or
  global aggregation upstream, with documented frequency and score weighting.
- **Record-level evidence export:** these aggregate tables cannot reconstruct an
  individual source ID/hash/capture; expose a separately reviewed Gold lineage
  table before claiming W1 record-level drill-down is implemented.

## Workshop 1 story traceability

Source: `workshop_1/report/content.tex`; these are existing story descriptions,
not newly attributed W1 story IDs.

| Existing priority/story | Planned panels | Remaining gap |
| --- | --- | --- |
| Must: recent observations/alerts/events by county | S04 and future monitoring section | Current NWS Gold, county allocation, list/map. |
| Must: compare measurements with seasonal baseline | S06 context and G07 distribution review | Formal comparable baseline/current anomaly panel. |
| Must: trace a record to its source/capture | G09 batch provenance | Source-record Gold lineage/drill-down. |
| Should: hazard/time/county filters | S05/S06, date/type controls | County control unavailable until valid regional data exists. |
| Should: freshness/completeness | G05/G08/G09 and coverage banners | Operational freshness/state Gold. |
| Could: export filtered evidence | Later reviewed aggregate CSV download | Must label aggregate grain and preserve units/provenance. |

## Reproduce this audit

Use an environment with pandas and pyarrow (review used pyarrow 18.1.0), then:
`python scripts/workshop_4/review_gold.py`. It reads only saved files and emits
inventories/checksums under `workshop_4/evidence/gold_mapping_20261127/`.
This does not rerun the historical pipeline or the 55 W3 tests. The dated receipt
records the actual pandas version and eight named checks. Technical draft
completion is separate from personal cross-review and dashboard implementation.
