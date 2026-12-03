# Project Context

## Workshop 3–4 weather resubmission — 2026-12-02

Kevin requested that Workshops 3 and 4 cover weather data and quality only.
The active DAGs, Gold outputs, notebooks and dashboards follow that scope.
Prior files are retained as historical evidence under their original tags and
revisions. The final project presentation and published final PDFs retain
their submission version. See the current Workshop 3–4 delivery manifests.

The team uses **2026-III** in current project materials, as confirmed by Kevin
on 2 December 2026. Instructor handouts are cited by title and kept in their
original form. Earlier released submission bytes remain under `v1.0-workshop4`.

## Final publication direction — 2026-11-30

User requested IEEE LaTeX paper, poster, integrated report, slides for at most ten
minutes and the complete repository. All public material is English. A private
English/Spanish rehearsal aid is split between Kevin/Pablo and kept outside Git,
with each English intervention followed by its Spanish translation for practice
before Thursday 3 December. The current business-focused deck has eight slides and a 570-second estimate from word count and demo actions. Poster uses editable A1 portrait LaTeX, with a direct vector PDF.
The IEEE paper uses real IEEEtran conference mode. No extra venue template or
poster dimensions were provided; defaults are stated rather than attributed to
the professor. Final branch: `feat/final-project-delivery`, baseline `d71f2c7`.
No automatic commit/push/tag; no weather API calls. Final materials describe the
recorded historical prototype and retain material scientific/system limitations.
See `final_project/README.md` and the final requirement/evidence matrix.


## Verified delivery checkpoint - 2026-11-28

The final W4 submission files are generated on
`feat/workshop-4-analytics-dashboard`, with uncommitted work above `a47e745`.
Saved captures passed two Bronze runs, two Silver runs and the two-task Gold run
`w4_integration_gold_20261128T152829` (16 successful task instances).
Both browser interfaces refreshed to that exact publication. Gold contains
650 governance rows, 607 storytelling rows and 14 selected ingestion audits.
The 58 W4 application tests pass without failures, errors or skips; a fresh
local source clone with the current working-tree overlay also passes them using
the prepared dependency environment. A separate isolated clone with fresh database volumes also completed Bronze,
Silver, Gold and 58 application tests; its test containers/volumes were cleaned
up without altering the demonstration database. The built image and prepared
Python dependencies were reused.
Ten registered W3 delivery files retain their hashes.

The PDF, direct visual-documentation PDF/HTML and editable LaTeX sources are
indexed in `workshop_4/README.md` and the submission manifest. Classroom-style
YData HTML reports are linked from governance and remain unchanged as individual
repository files. The standalone visual HTML embeds screenshots of the real apps. No weather API call, commit, push, tag, upload or personal approval
is performed or inferred. This historical product does not calculate current NWS anomalies, county risk
or a validated CHI and does not directly query the database. Tone analysis applies
to NOAA only; NOAA/GHCN source comparison uses separate record volumes. Earlier dated checkpoints below are historical.

## Reopened W3 delivery and selected course methods - 2026-11-24

Kevin reported extra submission time and authorized revision using the latest
instructor EDA notebooks/slides. He explicitly selected the instructor's method
and removal of unrelated additions. Use SciPy skew/kurtosis as in class, Pandas
std/quantile, 1.5-IQR, absolute Z-score >3, basic bivariate review and automatic
profiling; no additional estimator comparison or predictive model is introduced.
Gold contract is now `weather-gold-v2-course-eda`, verified by a new actual
650/607 Airflow run, independent comparison and 55 passing Linux tests. Quality
and preview notebooks execute 16/6 code cells with zero errors. The previous
20 delivery artifacts are preserved in `workshop_3/archive/Workshop_3_Pre_EDA_20261124.zip`.
The current 10-page package is prepared for review under the extension; no
precise new deadline, final approval, commit/push or upload is inferred.

## Latest runtime verification - 2026-11-23

Pulled revision `6fa48a9` was exercised in Docker/Airflow: both revised historical
source paths and revised Gold succeeded. Gold has 650 governance / 607 storytelling
rows, independently reconciled with Pandas. Fifty-four Linux tests pass without
skips, including the previously omitted Spark/PostGIS cases. Numeric/text replay
snapshots are reconciled before counting source records. The independent text
verifier now tests and handles identical repeated exports while rejecting conflicts.
Kevin reported the document was already submitted; the PDF/LaTeX, notebooks,
submitted ZIPs/samples/manifest remain unchanged (20 checked hashes). No weather
API request, new approval, commit/push or W4 implementation was performed.
All four DAGs remain paused. Current handoff evidence and portable output index:
`workshop_3/evidence/runtime_20261123/README.md`.

## Workshop 3 guide decision and current revision - 2026-11-21

The team explicitly treats the supplied `Workshop_3.pdf` as the delivery guide
despite its 2026-I cover. The revised local pipeline profiles Bronze text coverage,
publishes source-bound NOAA narrative Silver, inventories every hash-checked
numeric Parquet in `datalake_silver/`, and writes Gold in `datalake_gold/`.
The registered 2021 Oklahoma CSV supplies 1,324 nonempty selected narratives;
VADER 3.3.2 (MIT) yields 445 positive, 456 neutral and 423 negative lexical-tone
labels. Other years' narrative metrics are unavailable. These labels do not
measure hazard severity or validated public opinion. A real local PySpark run
published 650 governance and 607 storytelling rows, reconciled independently.
Both revised notebooks executed. The new DAG code has not been rerun in Airflow;
the earlier 625-row Airflow success is historical version-specific evidence.
No new personal approval, commit, push or submission is inferred.

## Latest implemented checkpoint - 2026-11-21

Workshop 3 on `feat/workshop-3-quality-gold` now has verified historical Spark
Gold, two executed notebooks, NWS incremental/revision/state logic, real replay
DAG evidence and an English review PDF. Twelve incremental tests and 29 historical
regressions pass; eight Spark tests are recorded separately. Saved NWS replay is
238 alerts / 700 observations; announced live validation returned zero active OK
alerts / 903 KOKC records. Reprocessing captured bytes adds no records/versions.
The incremental DAG remains paused; automatic network mode defaults disabled.
Five replay associations are intra-NWS candidates, not independent/confirmed events.
The exact reviewed Silver inputs are available in a small offline reproduction ZIP.
See `workshop_3/README.md`, ADR 0008 and the current W3 change-log entry.
Personal W3 review/approval, professor discrepancy, reviewed county allocation,
match evaluation, broader baseline/stations, CHI and dashboard remain open.
No commit, push, merge or platform submission has been performed by this work.

## Purpose

This file is the durable context for Team 9's semester project. Update it when the professor changes a requirement or the team approves a material technical decision. Do not record unverified results as facts.

## Identity

- Course: Data Analysis Programming
- Semester: 2026-III
- Institution: Universidad Distrital Francisco Jose de Caldas
- Team: 9 (the only two-person team)
- Students: Pablo Garzon Gomez (20232020341) and Kevin David Rincon Valencia (20232020356)
- Assigned system: Multi-Hazard Weather Impact Monitoring
- Required analytical output: Compound Hazard Index per region
- Required geographic family: a region of the United States because the assigned NOAA/NWS sources are US services

## Objective

### Workshop 3 Gold slice (2026-11-21)

The technical Gold path now executes in Airflow 2.10.4 with PySpark 3.5.7 and
Java 17, reading the frozen 13-export Silver quality-review register. It publishes
625 governance rows and 607 monthly storytelling rows for 19,039 unique records.
Statistics/flags are explicit review aids, not deletion rules or predictions.
Independent Pandas reconciliation, eight new tests, 29 prior regression tests
and unchanged batch-replay evidence are under `workshop_3/evidence/`. Both review
notebooks execute successfully. The first real output attempt failed on Hadoop
chmod on the Windows mount; Linux temporary writes plus staged file copying
resolved it. Incremental integration, final Workshop 3 PDF and the later dashboard
remain open; no personal approval or pushed commit is inferred.

### Workshop 2 executed slice (2026-11-16)

The current technical delivery executes 2021-2025: 13,561 Oklahoma Storm Events
records and 5,478 measurements from GHCN station USW00013967. Ten genuine Airflow
Bronze/Silver batches, typed Parquet exports, 29 passing tests and unchanged
replay/restart evidence are recorded under `workshop_2/evidence/`. The prepared
PDF/sample ZIP are local artifacts awaiting personal review and commit selection;
no push or Moodle submission is inferred. This bounded slice does not replace
the accepted 2010-2025 semester target or establish statewide station/county
coverage. See ADR 0006 and the Workshop 2 change log. NWS incremental and CHI
implementation remain later milestones.

Design and implement a reproducible, multi-source data ingestion and analysis system that combines historical and periodically updated weather information, detects new or changed records, correlates multiple hazard types in time and space, and communicates current conditions relative to a historical baseline.

The system is for monitoring and correlation. It must not be presented as a hazard-prediction system.

## Assigned sources

The following sources are assigned starting points and must be validated during Workshop 1 before the team commits to detailed contracts:

| Role | Source | Expected access pattern | Official starting point |
| --- | --- | --- | --- |
| Historical 1 | NOAA Storm Events Database | Bulk yearly compressed CSV archives; multiple event types | <https://www.ncei.noaa.gov/stormevents/> |
| Historical 2 | GHCN-Daily through NCEI | NCEI Access Data Service; daily summaries in JSON or CSV | <https://www.ncei.noaa.gov/access/services/data/v1> |
| Incremental 1 | NWS Alerts API | Active alerts; GeoJSON/CAP; descriptive User-Agent required | <https://www.weather.gov/documentation/services-web-api> |
| Incremental 2 | NWS Station Observations | Latest or recent station observations through the NWS API | <https://www.weather.gov/documentation/services-web-api> |

No API availability, rate limit, license, field behavior, record volume, or cross-source overlap is considered verified merely because it appears in this file or in the assignment document. Workshop 1 requires empirical validation with real responses. Samples are captured for all four sources. The team accepted Oklahoma/counties after reviewing Denver/Colorado and Oklahoma evidence. The baseline is 2010-2025 complete years; current conditions are a rolling 24-hour window with separate seven-day operational context. Oklahoma City GHCN and KOKC remain pilot station evidence, not statewide coverage. See ADRs 0001, 0003 and 0004 plus the Workshop 1 evidence register for decisions and limitations.

## Common technical contract

The course project specification requires the final system to provide:

- At least two historical sources with different formats or access methods and several years of data where available.
- At least two continuously or periodically updated sources.
- A raw landing zone that preserves responses as received for provenance and reprocessing.
- Canonical normalization, validation, documented missing-value handling, deduplication, event identification, cross-source integration, and rejected-record quarantine.
- Watermark-based incremental ingestion, new/changed record detection, idempotency, pagination or partitioning where needed, rate-limit handling, retries, and safe recovery.
- Temporal and geographic analysis, historical-versus-current comparison, a parameterized Compound Hazard Index, and a monitoring dashboard.
- Configuration outside code, structured logging, automated tests, and reproducible setup.

Required command-line contract:

```text
python ingest.py --mode historical [--start YYYY-MM-DD --end YYYY-MM-DD]
python ingest.py --mode incremental
python ingest.py --mode status
```

The final infrastructure runs locally with Docker Compose and includes a relational database, ingestion application, scheduler/orchestrator, and Plotly Dash dashboard. PostgreSQL with PostGIS is recommended. SQLite/GeoPackage requires justification. Apache Airflow is an example orchestrator, not the only allowed scheduler.

Team design selection (2026-11-16, ADR 0005): Apache Airflow with
PostgreSQL/PostGIS; Bronze preserves native raw captures, Silver contains
validated canonical records and traceable Parquet exports, and Gold will hold
later analytical outputs. This is a selected architecture, not a claim that
these services or outputs were implemented in Workshop 1.

## Canonical conceptual model

The common conceptual model includes:

- `source`: source catalog, URL, format, and license.
- `ingestion_run`: auditable execution status and row metrics.
- `ingestion_state`: per-source watermark and last successful run.
- `event`: canonical source record with source, event type, UTC timestamp, WGS84 coordinates, severity with units, original reference, and content hash.
- `event_group`: links records believed to describe the same real-world event.
- `rejected_record`: quarantined payload and rejection reason.
- Domain tables: hazard-specific attributes that reference canonical events.

The exact Team 9 domain tables, regional entity model, station-to-region mapping, alert geometry handling, and event-grouping rules remain open decisions.

## Workshop sequence

### Historical specification conflict recorded 2026-11-10

The professor repository published `Workshop_2.pdf`, `Workshop_3.pdf`, and
`Workshop_4.pdf` in commit `5a6ec8d`. These files are labeled Semester 2026-I and
describe a Public Opinion and Sentiment Analysis project based on API + scraping,
NLP, Bronze/Silver/Gold Parquet, PySpark, and two dashboards. This conflicts with
the natural-hazard `CourseProject.pdf`, Team 9 assignment, and
Workshop 1 specification.

The following paragraph records the 2026-11-10 planning position. The active
2026-11-27 W4 direction above supersedes its conditional app/Gold scope; the
final-project compatibility issue remains unresolved.

Until the professor clarifies the conflict, the natural-hazard technical contract
below remains authoritative for Team 9. Compatible engineering guidance from the
new PDFs may be adopted, but NLP, sentiment, scraping, PySpark Gold outputs, and
two separate dashboards are conditional rather than assumed requirements. See
`docs/reports/workshops-2-4-specification-review.md`.

### Workshop 1 - source validation and data contract

Define the hazard and scope; validate four sources with real evidence; profile at least 200 records per source (or the full source if smaller); identify at least five concrete data-quality problems; examine at least five candidate cross-source event pairs; draft canonical mappings, domain tables, ingestion contracts, user stories, risks, indicator proposal, and architecture. Required artifacts include a PDF report, `notebooks/01_source_profiling.ipynb`, small raw samples, a mapping table, a first ER diagram, and repository setup.

### Workshop 2 - architecture and historical ingestion

Build the Docker stack, database schema, and historical ingestion with normalization, validation, missing-value handling, idempotency, and quarantine.

### Workshop 3 - incremental ingestion and integration

Implement watermarks, scheduled polling, retries, new/changed detection, deduplication, and event identification/integration across sources.

### Workshop 4 - analytics and dashboard

Implement temporal and geographic analysis, historical-versus-current comparison, the Compound Hazard Index, and the Plotly Dash monitoring dashboard.

### Final delivery

Integrate all workshops, prove reproducibility and idempotency, complete automated tests and data-health reporting, submit the English report and presentation, demonstrate the product live, and tag the final commit `v1.0-final`.

## Final evaluation priorities

The final rubric assigns the greatest weight to historical ingestion (15), incremental ingestion (15), and temporal/geographic analysis plus historical/current comparison (15). Data modeling, data quality, event integration, dashboard communication, and engineering quality each carry 10 points; the indicator carries 5 points. Individual understanding can adjust each team member's grade.

## Current constraints

- Do not implement Workshop 1 on the project-foundation branch.
- Do not query weather APIs during foundation work.
- Do not invent source behavior, data samples, quality findings, volumes, overlap, results, or validations.
- Do not treat an academic example as a mandatory design unless a project specification requires it.
- Keep technical documentation, code, identifiers, commits, and pull-request descriptions in English.
- Preserve existing files and avoid committing secrets or bulk/raw data.
- Work on feature branches and review changes before integration into `main`.

## Documentation and delivery model

- `WORK_BOARD.md` is the operational source of truth for current status, task order, and Kevin/Pablo ownership.
- `deliveries/` is the historical record of each graded milestone. Each active delivery contains an implementation plan and a chronological change log. Runnable milestones also receive a demo guide.
- `docs/` contains current, durable knowledge: semester plans, academic reviews, references, and accepted design decisions.
- `PROJECT_CONTEXT.md` contains requirements and constraints that must survive across deliveries.
- Plans describe intended work; change logs describe work actually performed. A checked plan item must point to evidence in the corresponding change log.
- Delivery documents must distinguish verified software behavior, live-source evidence, manual observations, and remaining external validation.

## Open decisions

The following accepted decisions and remaining implementation decisions are tracked during Workshop 1:

1. Accepted: Oklahoma study area and county aggregation unit (ADR 0001).
2. Accepted: 2010-2025 complete-year baseline, rolling 24-hour current window, and separate seven-day operational context (ADR 0003).
3. Accepted for Workshop 1: ADR 0002's flood, wind, heat, cold, and winter components; final field mappings require implementation evidence.
4. Accepted as preliminary: ADR 0002's normalization, equal starting weights, interaction term, missingness policy, output scale, and validation plan; final parameters require Workshop 4 validation.
5. Stable source identifiers, update semantics, deletion/revision behavior, watermark, overlap window, and polling frequency per incremental source.
6. Crosswalks among stations, alert polygons/zones/counties, Storm Events locations, and the chosen region model.
7. Domain tables, duplicate keys, cross-source event-matching criteria, and treatment of records that cannot be geocoded precisely.
8. Final scheduler choice. Airflow is strongly supported by course material but is not mandatory if an equivalent scheduler is justified.

## Authoritative references

### Project documents

- [CourseProject.pdf](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/project/CourseProject.pdf)
- [TeamsDistribution.pdf](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/project/TeamsDistribution.pdf)
- [Workshop_1.pdf](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/project/Workshop_1.pdf)
- [Workshop_2.pdf](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/project/Workshop_2.pdf)
- [Workshop_3.pdf](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/project/Workshop_3.pdf)
- [Workshop_4.pdf](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/project/Workshop_4.pdf)

### Most relevant course material

- [Course repository and syllabus](https://github.com/EngAndres/ud-public/tree/main/courses/data-analysis-programming)
- [Open Data and ETLs slides](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/slides/OpenData-ETLs-Enhanced.pdf)
- [Python data manipulation slides](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/slides/DataManipulationPython.pdf)
- [Exploratory data analysis slides](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/slides/ExploratoryDataAnalysis.pdf)
- [Data visualization slides](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/slides/DataVisualization.pdf)
- [Airflow/PostgreSQL ETL guide](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/guides/Airflow-PostgreSQL-ETL.pdf)
- [Airflow ETL practice](https://github.com/EngAndres/ud-public/tree/main/courses/data-analysis-programming/practices/airflow_etl)
- [EDA and data curation notebook](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/notebooks/eda_data_curation.ipynb)
- [Visualization notebook](https://github.com/EngAndres/ud-public/blob/main/courses/data-analysis-programming/notebooks/eda_visualizations.ipynb)

See `docs/reports/academic-material-review.md` for relevance and limitations.
