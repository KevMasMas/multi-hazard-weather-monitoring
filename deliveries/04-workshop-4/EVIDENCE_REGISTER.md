# Workshop 4 evidence register

## Latest application checkpoint - 2026-11-27

Both Dash apps now have actual HTTP/browser evidence; earlier pending statements
below describe their dated planning/data-layer checkpoints. No new Airflow or
full pipeline integration is claimed.

- [App guide](../../workshop_4/DASHBOARDS.md) and [demonstration](DEMO_GUIDE.md).
- [55 W4 tests/artifact hashes](../../workshop_4/evidence/dashboards_20261127/tests_and_artifacts.json): 36 loader plus 19 app checks, zero skips.
- [Browser observations](../../workshop_4/evidence/dashboards_20261127/browser_review.json): actual desktop layout, manual refresh, missing-scale and no-text selections.
- [Real screenshots](../../workshop_4/screenshots/README.md), [local startup receipt](../../workshop_4/evidence/dashboards_20261127/local_servers.json) and [implementation review](../../docs/reports/2026-11-27-workshop4-dashboard-review.md).

## Planning checkpoint - 2026-11-27

- Branch/base: `feat/workshop-4-analytics-dashboard` / `8f2fb38`.
- [Planning receipt](../../workshop_4/evidence/planning_20261127.json): available academic-file hashes, W3 artifact hash comparisons and branch/base facts.
- [Requirement review](../../docs/reports/2026-11-27-workshop4-kickoff.md): official links and distinctions between workshop and final-project contracts.
- [Inherited W3 verification](../../workshop_3/evidence/eda_20261124/final_review.json): historical receipt, not a new W4 test run.

## Pending implementation evidence

No W4 app startup, chart reconciliation, CHI result, visual QA, refreshed Gold run,
clean-clone test or personal team approval has been recorded. Add actual dated
receipts and file hashes as each task is verified. Do not mark a task complete
because a placeholder or plan exists. No secrets or bulk captures belong here.


## W4-01 / W4-02 draft checkpoint - 2026-11-27

- [Gold mapping](../../workshop_4/GOLD_DASHBOARD_MAPPING.md): component IDs, actual fields, weighted calculations, availability and guide gaps.
- [Gold audit receipt](../../workshop_4/evidence/gold_mapping_20261127/gold_review.json): eight saved-file checks, script/input/output hashes and pandas version.
- [Inventory](../../workshop_4/evidence/gold_mapping_20261127/gold_inventory.json), [field inventory](../../workshop_4/evidence/gold_mapping_20261127/gold_fields.csv) and [metric inventory](../../workshop_4/evidence/gold_mapping_20261127/gold_metrics.csv): generated from the exact original W3 Parquet outputs.
- [Design specification](../../workshop_4/design/DASHBOARD_DESIGN.md) with two labeled 1920x1080 wireframes: visual design review only, not app screenshots.
- [Design verification receipt](../../workshop_4/evidence/gold_mapping_20261127/design_review.json): document/script/PNG hashes, link and syntax checks, W3 preservation check.

W4-01/W4-02 draft outputs are prepared; personal cross-review remains pending.
No app startup, real callback/refresh, new pipeline run, new CHI value or broader
source coverage is claimed. Existing W3 test results were not rerun here.


## W4-03 / W4-04 data-layer checkpoint - 2026-11-27

- [Data-layer contract](../../workshop_4/DATA_LAYER.md): added fields, provenance, modes and commands.
- [36-test receipt](../../workshop_4/evidence/loader_20261127/tests.json): zero failures, errors or skips; source/config hashes and actual package versions.
- [Shared-entry-point verification](../../workshop_4/evidence/loader_20261127/verification.json): publication retry, default load, table counts, split timestamps and preservation of all 10 W3 artifact hashes.
- [Published manifest](../../workshop_4/samples/dashboard_context_610823b55660/manifest.json): five Gold outputs with schemas/row counts/hashes. Governance/storytelling bytes match the original W3 files.
- [Working ADR](../../docs/decisions/0011-dashboard-gold-context-and-loader.md): scoped publication/loader decision; personal cross-review pending.

Earlier design/audit receipts describe their own checkpoints, including then-current
document hashes. The loader supplement supersedes their "not implemented" status;
it does not overwrite or retrospectively revalidate prior document hashes.
No actual Dash app, Airflow run or live source status is claimed in this checkpoint.
