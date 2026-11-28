# Workshop 4 kickoff and course alignment - 2026-11-27

## Evidence and authority

The GitHub course-path history reviewed on 2026-11-27 identified
`d938aa2acb2d33067588aece5bb9e10f6951a692` (2026-11-24, "update classes") as
its latest update. Links below are pinned to that course snapshot; no newer
class, deadline or professor clarification is inferred.

| Official material | Observed requirement/use |
| --- | --- |
| [Workshop_4.pdf](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/project/Workshop_4.pdf), pp. 1-6 | Two independent Dash applications, Gold-only Pandas reads, 8050/8051, layout before code, charts, refresh, clean integration, English PDF/screenshots/code and workshop tag. |
| [CourseProject.pdf](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/project/CourseProject.pdf), pp. 2-7 | Hazard analysis/CHI, database-backed monitoring, historical/incremental/status CLI, reproducibility and final report/demo. |
| [DataVisualization.pdf](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/slides/DataVisualization.pdf), logical slides 25-33 | Narrative, audience, accessible color, labeled charts, separate governance/storytelling, Dash callbacks and Gold presentation layer. |
| [eda_ydata_profiling.ipynb](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/notebooks/eda_ydata_profiling.ipynb), cells 11/15 (zero-based) | ProfileReport and to_file export automatic quality HTML; not a replacement for Dash. |
| [eda_data_curation.ipynb](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/notebooks/eda_data_curation.ipynb) and [eda_visualizations.ipynb](https://github.com/EngAndres/ud-public/blob/d938aa2acb2d33067588aece5bb9e10f6951a692/courses/data-analysis-programming/notebooks/eda_visualizations.ipynb) | Reuse actual statistics/quality reasoning and purposeful charts, not toy thresholds or substitute dates. |

Workshop 4 PDF SHA-256:
`BD03749B03A49846A66E99279B7E742311B577B177DF585DDD376702F010F0A5`.
CourseProject PDF SHA-256:
`EE4361C937AACE4776890EAF4D0FBE838BB8687C0700E8E4875A385106DD2E01`.
No professor document is duplicated in tracked files. Ignored local review copies
are under `data/curated/course_review_20261127/`; their available checksums and
current input checks are recorded in `workshop_4/evidence/planning_20261127.json`.

## Working interpretation and unresolved differences

Kevin authorized starting W4 on its own branch following the reviewed guide.
Implement two independent Gold-backed applications for this workshop. Earlier
planning that treated these as merely optional is superseded for W4. This is a
team working direction, not a recorded resolution from the professor.

The Course Project's final database-read requirement remains explicit. A
Gold export with database provenance supports traceability but does not itself
satisfy a direct database-read requirement. Resolve that interface separately
before claiming final-project acceptance; preserve source/data access separation.
AGENTS now states this scoped distinction so contributors do not silently choose
one contract and erase the other.

The workshop template mentions public opinion/API plus scraping, whereas Team 9
uses weather records. Existing text charts must be bounded to the registered
2021 NOAA narratives and labeled lexical tone. Unsupported text-source comparison
or keyword/tone cross-tabs need an explicit gap or legitimate upstream aggregate;
never fabricate a second corpus, geography or severity inference.

The four analytical perspectives organize the story. No document reviewed
requires four trained models. Descriptive and diagnostic views are supported;
predicting hazards is expressly excluded by CourseProject. Prescriptive content
is limited to explaining monitoring priorities/data-review needs, not automated
emergency instructions.

## Actual starting state

Branch starts from W3 commit `8f2fb38`; working tree was clean before branch
creation. Current input contract is `weather-gold-v2-course-eda`, indexed by
`workshop_3/evidence/eda_20261124/gold_samples.json`. The W3 receipt records
650/607 Gold rows, 55 Linux tests with zero skips and 16/6 notebook code cells
without errors. These are inherited W3 results, not W4 runtime checks.

Historical Gold is a 2021-2025 snapshot, not the full 2010-2025 semester target
or a live regional feed. County allocation, station representativeness, current
source freshness and CHI validation are not made complete by drawing charts.
Audit them before choosing a score/map. Keep old W1-W3 artifacts unchanged.

## Delivery boundary and next action

Required W4 output: implementation PDF, two apps/shared utilities, dependencies,
startup configuration, real screenshots, full reproduction instructions and
`v1.0-workshop4` on a later authorized delivery commit. The integrated final PDF,
live defense and `v1.0-final` remain final-project work.

Start W4-01 by mapping actual Gold metrics to every chart/user story, then W4-02
layout sketches. WORK_BOARD is the only ownership board. This kickoff creates
planning/evidence indexes, not application stubs, dependency installs, CHI values,
new DAG executions or weather captures. No personal review approval is inferred.


## Follow-up - Gold mapping and design

Kevin next authorized mapping the actual Gold and designing both apps, with an
explicit predictive-perspective explanation and no commit/push. The mapping and
wireframes are now drafted at `workshop_4/GOLD_DASHBOARD_MAPPING.md` and
`workshop_4/design/DASHBOARD_DESIGN.md`; saved-file audit receipts are under
`workshop_4/evidence/gold_mapping_20261127/`. No running app, CHI, new DAG result,
personal cross-review or full final-project acceptance follows from those drafts.
