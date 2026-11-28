# Change Log - Workshop 4

Append entries; do not silently rewrite historical observations.

## Entries

### [2026-11-10 America/Bogota] - Planning - Initial Workshop 4 plan

- **Objective:** create a Team 9 analytics/CHI/dashboard plan and separate reusable visualization guidance from incompatible sentiment-dashboard requirements.
- **Status:** [x] Plan created; [!] implementation and professor clarification remain pending.
- **Branch or commit:** planning performed on `workflow-1` at base `3304d4b`; Workshop 4 branch will start from the accepted Workshop 3 commit.
- **Requirements addressed:** baseline/current analysis, CHI, data health, dashboard, tests, reproducibility, report, ownership and merge planning.
- **Files created:** `deliveries/04-workshop-4/IMPLEMENTATION_PLAN.md` and this change log.
- **Files modified:** none by this entry outside cross-delivery planning documents.
- **Implementation or documentation completed:** assigned CHI/analytical views to Kevin and geography/dashboard/reporting to Pablo; defined one database-backed compatibility core and conditional two-app/Gold variants.
- **Decisions and rationale:** the 2026-II CHI monitoring objective remains primary. Visual quality and clean-clone standards are adopted; sentiment/keyword charts are rejected as Team 9 requirements.
- **Verification and exact result:** reviewed all seven pages of `Workshop_4.pdf`, rendered title/deliverable/submission pages, and compared them with the 2026-II project contract. No calculation, dashboard, screenshot or end-to-end result is claimed.
- **Evidence location:** `docs/reports/workshops-2-4-specification-review.md` and the implementation plan.
- **Errors found and correction:** the published PDF requires two Gold-Parquet sentiment dashboards, conflicting with the database-backed hazard dashboard. The plan records this as a clarification gate rather than choosing silently.
- **Risks or limitations:** analytical fields depend on Workshops 2-3; professor response may change application count/data-source architecture; dates and a Workshop 4 rubric are not stated.
- **Input received from:** Kevin requested implementation plans for every newly published workshop.
- **Handoff to:** both students for review after Workshop 3 contracts and CHI inputs are supported by implemented evidence.
- **Recovery or rollback:** revise the proposed plan after clarification while preserving this planning history.


### [2026-11-23 America/Bogota] - Input handoff only

- **Objective/status:** record verified W3 runtime inputs for future W4 planning; no W4 code or dashboard/CHI implementation.
- **Branch/commit:** local documentation on `feat/workshop-3-quality-gold`, base `6fa48a9`; no commit/push, approval or W4 branch creation.
- **Files/decision:** added the verified-input paragraph to this delivery plan and this log. Select the actual successful 650/607 Gold batch through `workshop_3/evidence/runtime_20261123/gold_samples.json`; preserve source/time/unit and narrative-coverage boundaries.
- **Verification/evidence:** revised Bronze/Silver/Gold succeeded; 54 Linux tests passed without skips; 20 delivered W3 artifact hashes and accepted historical record/revision hashes are unchanged. Actual receipts, logs and hashes are in the W3 runtime supplement. No new test/implementation execution is attributed to W4 itself.
- **Input/limits/handoff:** Kevin requested closing runtime gaps to continue with W4 and preserving the delivered document. Team review of W4 guide/input/CHI/county scope remains open; no personal approval or professor clarification inferred. Follow the current work board; selecting a new analytical scope must not overwrite submitted W3 artifacts.


### [2026-11-24 America/Bogota] - Revised input contract only

- **Objective/status:** update the future W4 input pointer after Kevin selected the professor's EDA method for the reopened W3 delivery. Planning/handoff only, no W4 implementation.
- **Branch/files:** local `feat/workshop-3-quality-gold`; W4 plan and this log. No new branch, commit/push, dashboard or CHI.
- **Decision/evidence:** current v2 Gold uses `skewness` / `excess_kurtosis`; exact actual 650/607 outputs and a successful Airflow run, 55 Linux tests, 16/6-cell notebooks and automatic profiles are recorded under `workshop_3/evidence/eda_20261124/`.
- **Input/limits/handoff:** Kevin asked to follow class examples and remove unrelated additions. The class-course review distinguishes W3 quality methods from later dashboard work. Team review/approval, broader coverage/county mapping and W4 implementation remain pending. Do not mix current v2 keys with archived v1 outputs.


### [2026-11-27 America/Bogota] - W4-00 - Branch and guide-aligned kickoff

- **Objective/status:** complete the local W4 planning kickoff requested by Kevin;
  application/CHI implementation remains pending. Technical kickoff verification
  is distinct from Pablo's review or a professor clarification.
- **Branch/base:** created `feat/workshop-4-analytics-dashboard` from `8f2fb38`
  (`align EDA with course examples and verify Gold in Airflow`). Working tree
  was clean before branch creation. No commit, tag, push, merge or upload.
- **Files changed:** AGENTS.md, PROJECT_CONTEXT.md, README.md, WORK_BOARD.md,
  dashboard/README.md, docs/plans/semester-roadmap.md, this delivery's
  IMPLEMENTATION_PLAN.md and CHANGE_LOG.md.
- **Files added:** docs/reports/2026-11-27-workshop4-kickoff.md, this delivery's
  EVIDENCE_REGISTER.md, workshop_4/README.md and
  workshop_4/evidence/planning_20261127.json.
- **Decision:** use the guide's independent governance/storytelling apps at
  8050/8051 with verified same-batch Gold Parquet and manual/automatic refresh.
  Design layouts before code. Keep final-project database-read compatibility,
  CHI validation and actual coverage as explicit gates. W4 ownership is only in
  the current WORK_BOARD table; superseded queue entries are historical.
- **Scope:** W4-01..12 define Gold/chart contracts, layouts, necessary upstream
  corrections, both apps, regional/current/history analysis, CHI, relevant tests,
  reproducible integration, screenshots, English PDF and final compatibility.
  The four analytical perspectives do not authorize hazard prediction or four
  trained models. YData HTML is supporting evidence, not an app replacement.
- **Verification/evidence:** W3 final-review artifact map was rehashed: all 10
  artifact hashes match. Available cached official PDF hashes and local link
  checks are in workshop_4/evidence/planning_20261127.json. Git diff whitespace
  checks pass. No W4 runtime/pytest, notebook, DAG, app or CHI result is claimed;
  the 55 tests and 650/607 rows in the plan are inherited W3 evidence.
- **Errors/corrections:** a draft link check ran before its planning receipt was
  written and reported that one future link missing. Receipt creation was moved
  before final link validation. Superseded single-app/conditional-Gold planning
  was corrected without erasing the prior dated change-log entries.
- **Limitations:** no live meteorological calls, dependency install or new data;
  historical Gold is 2021-2025 rather than the full 2010-2025 target. Text tone
  is bounded to actual 2021 NOAA narratives, not public opinion/severity. No
  deadline, valid county allocation, final CHI or personal approval is inferred.
- **Input/handoff:** Kevin asked to create the branch and update documented plans,
  explicitly prohibiting commit/push. Next Kevin drafts W4-01's Gold-to-chart
  matrix; Pablo drafts W4-02's layouts and both cross-review before app coding.
- **Recovery:** all edits remain local on the new branch. Review/save them before
  switching branches; a branch switch alone does not isolate uncommitted files.
  Compare the planning diff to base 8f2fb38 for selective rollback; never use a
  destructive reset or alter W1-W3 evidence. No running service was changed.


### [2026-11-27 America/Bogota] - W4-01 / W4-02 - Gold mapping and first layouts

- **Objective/status:** prepare the evidence-backed Gold-to-chart contract and two
  initial layouts; explicitly explain the predictive perspective as agreed.
  Draft outputs technically checked; personal cross-review and actual Dash/CHI
  implementation remain pending. W4-01/02 acceptance boxes remain unchecked.
- **Branch/base:** local feat/workshop-4-analytics-dashboard at 8f2fb38; existing
  kickoff edits preserved. No commit, tag, push, merge or submission.
- **Files added:** workshop_4/GOLD_DASHBOARD_MAPPING.md,
  workshop_4/design/DASHBOARD_DESIGN.md, governance_wireframe.png and
  storytelling_wireframe.png in that design folder; scripts/workshop_4/review_gold.py
  and create_wireframes.py; five generated inventory/receipt files in
  workshop_4/evidence/gold_mapping_20261127/ (gold_fields.csv, gold_metrics.csv,
  gold_inventory.json, gold_review.json, design_review.json).
- **Files updated:** README.md, PROJECT_CONTEXT.md, WORK_BOARD.md,
  dashboard/README.md, workshop_4/README.md, W4 IMPLEMENTATION_PLAN.md,
  EVIDENCE_REGISTER.md and this CHANGE_LOG.md; dated kickoff report with follow-up.
- **Decisions:** map governance G01-G09 and storytelling S01-S12 to actual fields,
  scope, filters and availability. Use weighted ratios/means where appropriate;
  keep full-batch cards distinct from date-filtered charts. Two apps select one
  verified matching Gold batch. Show predictive explanatory text and future-work
  requirements, never a fabricated forecast. County/current/CHI remain explicit
  gaps. Text comes only from actual 2021 NOAA narratives; group top-five keywords
  cannot reconstruct an exact global corpus ranking.
- **Verification/results:** audited original manifest hash and two sample hashes,
  same batch, row counts/columns, key uniqueness, per-source record reconciliation,
  tone counts and keyword JSON shape (eight named checks). Real Gold remains
  650x13 governance / 607x22 storytelling, 25 governance metric names. Source
  totals are 13,561 NOAA + 5,478 GHCN; text-bearing groups are 85 with 1,324
  narratives (445 positive, 456 neutral, 423 negative). All 10 W3 artifact hashes
  match. Ten touched Markdown documents have zero broken relative links; two
  Python scripts parse; two 1920x1080 PNGs were generated and visually inspected.
  Git diff whitespace check passes. These are planning/audit checks, not W4
  application tests or reruns of the 55 historical W3 tests.
- **Evidence:** gold_review.json records audit script/input/output hashes and the
  actual pandas version; design_review.json records document/script/PNG hashes
  and technical checks. Reproduction commands are in the mapping/design docs.
- **Errors/corrections:** the bundled Python had no Parquet engine. Installed
  pyarrow 18.1.0 with --no-deps in ignored data/curated/workshop4_review_dependencies;
  no Airflow/production environment changed. Sandbox access to that installation
  required escalated execution. Text-count non-null selection initially included
  zero-count groups; changed to text_record_count > 0 and reran the audit,
  recovering the actual 2021 NOAA coverage. The first wireframe text-height check
  caught overflow; adjusted spacing and visually verified both final layouts.
- **Limitations:** no live weather call, model/forecast, pipeline/app run, callback
  test, runtime screenshot, new Gold schema or CHI calculation. Ingestion-month
  volume, policy thresholds, current-source health, county mapping, full baseline,
  exact global keywords and record-level Gold lineage need further work. The
  template's second text-source comparison remains a documented mismatch.
- **Input/handoff:** Kevin requested predictive wording, real Gold mapping and
  two dashboard designs following the instructor, without commit/push. Next
  cross-review W4-01/02, prioritize W4-03 gaps and implement W4-04's validated
  shared loader before app callbacks. No Kevin/Pablo review approval is inferred.
- **Recovery:** regenerate inventories from unchanged W3 files using review_gold.py
  and wireframes using create_wireframes.py in a compatible review environment.
  Keep earlier planning evidence/history; selectively review local changes against
  base before rollback. Do not remove source samples, modify W3 artifacts or
  reset shared history. No service or DAG was changed.


### [2026-11-27 America/Bogota] - W4-03 / W4-04 - Recorded context and shared Gold loader

- **Objective/status:** implement supported missing fields from saved evidence and
  the reusable data-access path for both apps. Data layer verified locally;
  broader Gold gaps, actual apps, orchestration and personal cross-review remain
  pending. No broad W4 acceptance checkbox is marked complete.
- **Branch/base:** feat/workshop-4-analytics-dashboard / 8f2fb38; earlier local
  planning/design edits preserved. No commit, push, tag, merge or platform upload.
- **Implementation files:** new dashboard_gold.py and dashboard_publication.py in
  src/multi_hazard_weather_monitoring/, dashboard/data.py, config/workshop4_gold.json,
  config/workshop4_dashboard.json, requirements-workshop4-data.txt,
  scripts/workshop_4/publish_dashboard_gold.py and verify_dashboard_gold.py,
  tests/test_workshop4_gold.py. Updated .gitignore/.gitattributes for only the small
  W4 publication and isolated environment; existing pipeline code is untouched.
- **Data/evidence files:** workshop_4/samples/dashboard_context_610823b55660/
  contains one manifest and five Gold Parquets; loader_20261127/tests.json and
  verification.json record actual runs/checksums. The original governance and
  storytelling bytes match W3; context tables have 12 historical-run rows, two
  recorded NWS replay-health rows and 25 unconfigured policy rows.
- **Documentation:** added workshop_4/DATA_LAYER.md and ADR 0011; updated root/W4
  README, work board/context, dashboard/tests README, Gold mapping, delivery plan,
  evidence register and this log. Earlier audit/design receipts remain dated
  checkpoints, not falsely current checksums of revised documents.
- **Decision:** publish recorded metadata separately alongside unchanged Spark
  Gold, with a new weather-dashboard-gold-v1 manifest. This bounded Pandas/Arrow
  materialization is not a replacement Spark aggregation or an Airflow success.
  The apps will read Gold only. No live API/DB/Silver fallback exists in the loader.
- **Validation contract:** checksum-pinned portable/published inputs or explicit
  latest-published mode; canonical identity checksum, root-contained paths,
  physical types/columns, row count, batch/grain uniqueness, source-count and tone
  reconciliation, keyword JSON and context semantics. Refresh atomically keeps
  the last-good snapshot and exposes failure; callers receive frame copies.
  Identity checksum is not authenticated signing. Context publication time and
  underlying Spark data-generation time are separate fields.
- **Exact verification:** 36 unittest cases passed, zero failures/errors/skips,
  under pandas 2.3.3 and pyarrow 18.1.0. Tests cover corrupt/missing files, paths,
  manifest/index/schema/grain/batch errors, counts/text, last-good failure/recovery,
  latest-batch selection without silent fallback, publication retry/cleanup,
  replay-only health and rejection of unreviewed numerical thresholds. The actual
  shared dashboard entry point loaded all five tables; identical publication
  retries reused the same path and manifest bytes. All 10 W3 artifact hashes match.
- **Observed values:** original Gold remains 650/607 rows. Saved ingestion receipts
  span 2026-11-17 to 2026-11-24 UTC and total 21,458 processed rows; this is a subset
  of run history including repeated work, not unique records or current ingestion
  frequency. NWS health is replay-only, KOKC incomplete coverage has no successful
  watermark, and zero numerical acceptance thresholds are configured.
- **Errors/corrections:** pandas 2.3.3 required pytz absent from the bundled host;
  installed it in the ignored review dependency folder only. An index-validation
  test found that missing index fields could be masked by a later missing-file
  error; moved required-field checks before loading the original manifest and
  reran successfully. Published files created during elevated verification require
  the same approved access in this sandbox. No production dependency set changed.
- **Limits:** no new weather request, Spark/PostgreSQL/Airflow run, Dash app/UI
  callback or screenshot, fresh-clone claim, CHI score or validated county/current
  panel. The old 55-test Linux suite was not rerun or added to the W4 test count.
  Full/live ingestion audit, operational health, numerical policy, regional/CHI,
  exact global keywords, record-level lineage and final DB-interface compatibility
  remain explicit gaps. Do not label replay state live or missing policy as passed.
- **Input/handoff:** Kevin authorized missing supported fields and a shared loader
  following the guide, without commit/push. Next build the actual governance and
  storytelling apps on dashboard/data.py; wire this publication after successful
  Gold in orchestration and verify refresh before claiming end-to-end integration.
- **Recovery:** the default config pins the saved manifest; use DATA_LAYER.md for
  data-only test/publication/verification commands. Identical publication reuses
  verified bytes; changed inputs/config/code get a new path. Do not overwrite old
  manifests, remove W3 samples or reset history. Review local changes selectively.


### [2026-11-27 America/Bogota] - W4-05 / W4-06 / W4-09 - Two local Dash applications

- **Objective/status:** implement independent governance/storytelling apps using
  the shared loader and W4-02 layouts; document and verify actual UI behavior.
  Both apps work with saved Gold; personal cross-review, full integration, CHI
  and remaining guide/domain gaps stay open. No final delivery approval inferred.
- **Branch/base:** feat/workshop-4-analytics-dashboard at 8f2fb38; previous local
  planning/data-layer edits retained. No commit, tag, push, merge or upload.
- **Files added:** dashboard/application.py, analytics.py, components.py, views.py,
  governance_app.py, storytelling_app.py and assets/dashboard.css;
  requirements.txt, requirements-workshop4.in and requirements-workshop4.txt;
  tests/test_workshop4_dashboards.py, scripts/workshop_4/verify_dashboards.py;
  workshop_4/DASHBOARDS.md, screenshots/README.md and four actual JPEG captures;
  evidence/dashboards_20261127/browser_review.json, tests_and_artifacts.json and
  local_servers.json; dated implementation review and delivery DEMO_GUIDE.md.
- **Files updated:** root/W4/dashboard/tests README, work board/context, active
  plan, design/mapping follow-up references, DATA_LAYER.md, evidence register,
  this log, data-requirements comment and .gitignore for isolated Linux setup.
- **Implementation:** real Gold-based cards/graphs/tables, method/population/unit
  controls, monthly and source filters, single-group keywords, manual verified
  refresh with last-good/error state, deterministic narrative and explicit
  predictive/future-work limitations. Local CSS and Dash/Plotly assets avoid CDN
  dependence. Ports are independent 8050/8051, loopback only, debug/reloader off.
- **Statistical semantics:** weighted n/N fractions and population-weighted tone;
  NOAA reported records are not independent storms; station data is not statewide.
  Narrative coverage requires positive counts; no-text years are unavailable,
  zero IQR is unavailable and unconfigured thresholds are not invented pass/fail.
- **Exact checks:** created .venv-w4 and installed 30 pinned distributions;
  pip check passed. W4 regression suite: 55 passed (36 data + 19 app), zero
  failures/errors/skips. HTTP tests exercise real Dash callback POSTs, resource
  routes, filter changes, no-data/error states and failed-refresh retention.
  All 10 W3 final-review artifact hashes are unchanged. Historical W3 55-test
  Linux suite was not rerun and is not counted in these W4 results.
- **Browser evidence:** both running apps inspected at 1920x1080; client/content
  widths both 1905 and all 11 chart roots across apps are 320 px. Refresh in both
  apps, PRCP zero-IQR message and 2022 no-text selection were observed; console
  errors empty. Narrow storytelling 390px viewport had client/content widths 375
  after responsive resize. Final full-page and viewport captures are real saved
  Gold views; screenshots are not the design wireframes.
- **Errors/corrections:** initial navigation preceded server startup and failed;
  after startup fresh app tabs loaded normally. Browser review found responsive
  chart collapse inside CSS grids that HTTP tests missed; explicit height and
  min-height corrected it and both apps were reloaded/reviewed. A transient
  narrow-width reading before Plotly finished resize was repeated after settling;
  final recorded narrow content width matches client width. No disabled security
  controls or weather requests were needed.
- **Environment/runtime:** dependencies were first reviewed in an ignored local
  target, then installed in a clean project .venv-w4 from the pinned file.
  Temporary test processes were stopped only after verifying their command lines;
  final apps run from .venv-w4 with the documented entry points. No Airflow image,
  database or DAG was changed. Startup observations are not a server-management
  instruction to reuse old PIDs without verification.
- **Limits:** full pipeline-to-new-batch refresh, fresh clone, implementation PDF,
  actual reviewed thresholds, live source health, county/current/CHI, full baseline,
  exact global keyword/record lineage and final DB-interface compatibility remain
  pending. The guide's second text-source sentiment comparison is unsupported and
  is not claimed complete by the volume comparison.
- **Input/handoff:** Kevin requested both apps following the professor/designs,
  with documentation/tests and no commit/push. Next cross-review the real UI and
  reconcile remaining requirements; then integrate context publication after Gold
  and rehearse pipeline refresh before preparing the final W4 PDF.
- **Recovery:** use DASHBOARDS.md/DEMO_GUIDE.md for independent startup and tests;
  stop your own terminal process with Ctrl+C. Default config pins unchanged saved
  Gold. A failed refresh retains the last good batch with a visible error. Review
  local edits selectively; preserve W3 files and avoid destructive resets.
