# Implementation Plan - Workshop 4

## Submission format correction — 2026-11-28

User confirmed compressed files are not allowed. Current deliverables are the
implementation PDF, separate visual documentation PDF and GitHub link. The
supplementary visual HTML embeds original screenshots and opens directly; LaTeX
and original profiling HTML remain individual repository files. No ZIP is listed
in the current submission manifest. Prior dated compressed-format notes are
superseded by this correction; analytical/test/pipeline results are unchanged.
See the format-correction entry in the change log and
`workshop_4/evidence/delivery_20261128/final_review.json` for current hashes.


- **Updated:** 2026-11-28, America/Bogota
- **Branch:** `feat/workshop-4-analytics-dashboard`
- **Base:** `8f2fb38` - committed W3 course EDA revision; no new commit or push authorized.
- **Status:** two apps and the saved-capture Bronze/Silver/Gold rehearsal verified;
  58 application tests and the current-source clone check pass. PDF and visual
  documentation prepared for review. Personal review, tag selection and the
  documented current/county/CHI/final database requirements remain pending.
  See the 2026-11-28 change-log entry and delivery review.
- **W4-01 draft:** `workshop_4/GOLD_DASHBOARD_MAPPING.md`; real inventory/receipt
  under `workshop_4/evidence/gold_mapping_20261127/`.
- **W4-02 draft:** `workshop_4/design/DASHBOARD_DESIGN.md` and two labeled wireframes.
  See the 2026-11-27 W4-01/W4-02 change-log entry; no personal approval inferred.
- **Deadline:** not confirmed in the reviewed guide; do not infer a date.
- **Requirements:** [Workshop_4.pdf](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/project/Workshop_4.pdf), pages 1-6; [CourseProject.pdf](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/project/CourseProject.pdf), pages 2-7.
- **Course examples:** [DataVisualization.pdf](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/slides/DataVisualization.pdf), logical slides 25-33; EDA notebooks listed in the dated review.
- **Current ownership and cross-review:** `../../WORK_BOARD.md`, W4 task table. This plan does not maintain a second assignment board.
- **Review:** `../../docs/reports/2026-11-27-workshop4-kickoff.md`.

## 1. Scope and requirement interpretation

Follow the Workshop 4 guide for two independent Plotly Dash applications:
`dashboard/governance_app.py` at port 8050 and
`dashboard/storytelling_app.py` at port 8051. Both load their verified Gold
Parquet dataset with `pd.read_parquet()`. The current user instruction authorizes
this working delivery plan; it is not evidence of professor clarification or
Pablo's personal approval.

The Course Project still requires a database/analytical-view monitoring interface,
temporal/geographic comparison and a Compound Hazard Index. Preserve that
obligation as a separate integration gate. Plan Gold materialization with
traceable database provenance; do not claim that two Gold-backed applications
alone meet the final database-read contract. Do not silently replace either
requirement. A separately selected database-backed interface or documented
professor resolution is required before final-project acceptance.

The handout's public-opinion/API-versus-scraper examples do not describe Team 9.
Use real NOAA/GHCN/NWS semantics. Existing 2021 NOAA narrative tone/keywords can
support the guide's text charts, labeled as lexical analysis of official event
narratives. They do not measure public opinion, hazard intensity, or NWS tone.
Show unsupported comparisons as unavailable with a reason; record guide gaps.

## 2. Minimum demonstrable result

1. Reproducible Bronze -> Silver -> Gold execution in Docker/Airflow with
   successful run/task evidence and manifest-linked outputs.
2. Two independently runnable Dash applications, consuming the corresponding
   verified Gold batch and offering manual refresh or justified auto-refresh.
3. Governance cards/charts/table and functional storytelling charts that reconcile
   to Gold values, with correct units, periods, sources and availability states.
4. A defensible weather-monitoring path: measured temporal/geographic coverage,
   historical/current comparability, and an implemented/versioned CHI where
   inputs support it. Missing regional evidence must never become zero risk.
5. An English implementation PDF, real screenshots, dependency/setup instructions,
   and a reproducibility rehearsal. Release/tag is a later explicit user action.

## 3. Verified prerequisite, not a W4 result

Start from `workshop_3/evidence/eda_20261124/gold_samples.json` and
`workshop_3/GOLD_CONTRACT.md`, schema `weather-gold-v2-course-eda`.
The W3 receipt records 650 governance / 607 storytelling rows, a successful
Gold Airflow run, 55 passing Linux tests with zero skips and executed 16/6-cell
notebooks. These are dated W3 evidence, not new W4 tests or current weather.
The historical Gold covers 2021-2025; the semester target remains 2010-2025.
Narrative coverage is bounded to the registered 2021 NOAA records. Review station
and county coverage before selecting any regional score or map.

## 4. Non-negotiable principles

- No weather API calls during planning. Later calls require notice and authorization.
- W4 dashboards read Gold only; no raw/Silver/API/implicit database fallback.
- Preserve canonical database provenance and the unresolved final-read contract.
- Select compatible governance/storytelling outputs from the same successful
  batch; verify schema, hashes and manifest before display. Do not combine
  independently selected latest filenames from different batches.
- Distinguish batch execution time, source observation time, and freshness.
  Historical data must never be labeled live/current merely because Gold ran today.
- Convert 0-1 fractions to percentages only for display; retain denominators and
  distinguish repeated exports from duplicate business keys.
- Missing, stale, empty, insufficient and undefined metrics have explicit states;
  never substitute zero or fabricate values to fill a card.
- Keep class SciPy shape conventions and IQR/Z-score interpretation. Extreme
  weather is not automatically invalid data and is not silently clipped.
- Version CHI inputs, thresholds, weights and regional allocation. Explain missing
  components, sensitivity and limits; no hazard forecasts or emergency advice.
- Preserve W1-W3 artifacts, personal approval history and reproducibility evidence.

## 5. P0 sequence and evidence gates

All tasks below are pending unless explicitly marked complete with evidence.

- [x] **W4-00 - Kickoff:** branch, dated requirement review, current work board and
  revised plan. Evidence: this delivery's 2026-11-27 change-log entry and
  `workshop_4/evidence/planning_20261127.json`. No implementation approval implied.
- [ ] **W4-01 - Gold-to-chart contract (draft/audit prepared; cross-review pending):** inventory actual fields/metrics, populations,
  units, periods and missingness. Map each guide component and W1 user story to
  an available Gold field or an explicit upstream gap. Define batch selection,
  stale/empty/error states and a same-batch loading interface.
- [ ] **W4-02 - Layout before code (draft wireframes prepared; cross-review pending):** sketch separate technical/functional layouts,
  ordered overview -> trends/comparisons -> details/limitations. Define controls,
  accessible palette, meaningful interactions and 1080p acceptance checks.
- [ ] **W4-03 - Gold gaps and integration (recorded context added; broader gaps open):** add only required missing aggregates
  (including freshness/ingestion metadata if needed) to a versioned Gold contract;
  preserve provenance, reconcile source records and test changed calculations.
  Review the existing FileSensor/dependency behavior against the guide; do not
  relabel manual sequencing as an implemented automatic dependency.
- [ ] **W4-04 - Shared loading and dependencies (data/app startup verified; cross-review pending):** implement validated same-batch
  Gold loading and shared labels/colors/layout modules; document compatible
  `dash`, `plotly`, `dash-bootstrap-components`, `pandas` and Parquet dependencies.
  Give each app its own documented one-command startup. The shared data entry
  point is now `dashboard/data.py`, with 36 passing tests/no skips and an actual
  saved-package load. App dependencies/startup are now verified in the dashboard checkpoint; full integration remains open;
  this broad task is not marked accepted merely because its loader is complete.
- [ ] **W4-05 - Governance app (implemented/tested with saved Gold; cross-review pending):** implement every required component below with
  traceable values, denominators, thresholds and refresh behavior.
- [ ] **W4-06 - Storytelling app (implemented/tested; template comparison gap remains):** implement weather narrative/temporal comparisons
  and supported guide text charts, explicit coverage limits and functional-user
  labels. Do not invent a second text source to satisfy a comparison.
- [ ] **W4-07 - Regional/history/current contract:** audit available historical years,
  source update windows, county/station mapping and compatible variable/time
  definitions. Define what can be compared and what requires authorized new data.
- [ ] **W4-08 - CHI and monitoring summaries:** implement the preliminary ADR 0002
  only after input/coverage review. Persist or materialize component values,
  weights/version, window, completeness, freshness, reason and provenance in Gold
  for W4 display. Test boundaries/missingness and discuss parameter sensitivity.
- [ ] **W4-09 - Relevant verification:** test loader/batch/schema failures, metric
  calculations, filter/refresh behavior, CHI boundaries and actual app startup.
  Reconcile displayed cards/charts to real Gold and record exact results.
- [ ] **W4-10 - Clean integration and visual QA:** run all historical stages in order,
  verify DAG tasks/dependencies, then confirm both applications refresh to the
  new batch. Capture successful Airflow history and full populated app screens.
  Use a clean, isolated project state; never delete existing evidence/DB volumes.
- [ ] **W4-11 - Delivery:** prepare the English PDF and source, screenshots,
  updated requirements/Docker/startup docs, requirement/evidence register,
  checksums and README. Rehearse from a fresh clone. Commit/tag/push/upload only
  when separately authorized; required workshop tag is `v1.0-workshop4`.
- [ ] **W4-12 - Final-project compatibility:** document/resolve the direct database
  dashboard obligation and remaining final integration gaps. Keep `v1.0-final`,
  integrated final report and individual defense separate from W4 acceptance.

## 6. Required component acceptance

| Guide component | Acceptance and weather-specific caution |
| --- | --- |
| Governance summary cards | Unique records, nulls, duplicates and schema compliance; specify population and scope. |
| Null-rate horizontal bars | Field/source context, ordered rates; expected date/instant exclusivity is not corruption. |
| Volume over time/by source | Label whether event, observation or ingestion time; do not infer ingestion cadence from event month. |
| Outlier rates | Numeric variable, unit, method and availability; zero-IQR PRCP stays undefined if appropriate. |
| Quality summary table | Values, thresholds, denominator/method and status; never invent a threshold as taught/official. |
| Tone donut and temporal trend | Only registered text coverage; lexical tone, not meteorological severity/public opinion. |
| Top keywords | Real frequency/aggregation semantics; color by tone only if a supported Gold cross-tab exists. |
| Source comparison | Weather counts can be compared with scope labels; unsupported API/scraper sentiment comparison is an explicit guide gap. |
| Activity chart and narrative card | Actual time bins, source coverage and a statement derived from displayed data. |
| Weather monitoring extension | Temporal/geographic context, historic/current comparison and CHI with freshness/completeness and coverage limits. |

Every chart needs a descriptive title, axes/units where applicable, legend when
needed, and source annotation. Both headers show project, team, topic and batch
update context. Use consistent accessible colors; tone uses the guide's semantic
colors with text labels. Support meaningful hover/filter/zoom and a readable
1920x1080 layout without horizontal scrolling.

## 7. Four analytical perspectives

These organize interpretation; neither guide requires four trained models.

- **Descriptive:** observed counts, distributions, trends and spatial coverage.
- **Diagnostic:** seasonal/source comparisons and associations; no causal claim.
- **Predictive:** explain this perspective explicitly, rather than omitting it.
  Use the wording below in the functional dashboard/report. Historical seasonal
  patterns contextualize observations; they do not establish a future forecast.
  No predictive model/result is claimed.
- **Prescriptive:** explain monitoring review priorities, CHI components and data
  gaps. Do not generate automated emergency recommendations or assert an
  optimization/prescriptive model was taught or implemented.

Proposed dashboard/report wording:

> This system does not forecast future weather hazards. Historical seasonal
> patterns provide context for interpreting current conditions, but they are not
> predictions. Predictive modeling remains future work and would require a
> defined prediction target, suitable data, and temporal validation.

Until a validated current comparison exists, state that this version displays
historical observations only. A historical average or trend is not labeled a
prediction. This explanatory perspective is required in the design; model
training and hazard forecasting remain outside the demonstrated scope.

YData Profiling HTML is supplementary quality evidence. It does not replace
independent Dash applications or the required implementation PDF.

## 8. P1 and exclusions

After P0: filtered download, documented caching/freshness invalidation, usability
review and optional narrated walkthrough. Avoid extra visualizations with no
user question or requirement.

Excluded: unrelated ML/estimator comparisons, invented public-opinion data,
automatic geographic extrapolation from KOKC, silent imputation, unsupported
forecasts, live API access from dashboards, final-project release/defense and
any claim of unrecorded team/professor approval.

## 9. Merge and delivery gate

- [ ] Requirement-to-evidence matrix covers every guide chart and documents gaps.
- [x] Both apps run independently on 8050/8051 and read verified Gold only.
- [x] Pipeline, refresh, calculations, relevant tests and visual QA have actual receipts (2026-11-28 integration and delivery evidence).
- [ ] Supported current/history/CHI outputs expose coverage, units and limitations.
- [ ] Full README-only environment/DB rebuild remains unexecuted; fresh local source clone plus current overlay passes 58 tests using the prepared dependency environment.
- [x] English report and screenshots reflect the verified runtime/batch (current report and visual package).
- [ ] Cross-review of contracts, calculations and design is personally recorded.
- [ ] W1-W3 artifacts remain intact; diff/secret checks pass within stated scope.
- [ ] Commit/tag selected by the team; no automatic commit, push or submission.

## 10. History and handoff

This revision supersedes the 2026-11-10 provisional single-app plan and the
2026-11-23/24 input-only handoffs. Their observations remain in `CHANGE_LOG.md`
and Git base `8f2fb38`. It does not retrospectively change prior workshop results.
Before each contribution read WORK_BOARD, this plan and the log. Add objective,
status, branch/base, files, decisions, exact checks/evidence, corrections,
limitations, input/handoff and recovery instructions to the log. Add a demo guide
only after an actual reproducible demonstration exists.
