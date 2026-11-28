# Workshop 4 — Dashboard implementation

Final delivery files — 28 November 2026.
Branch: `feat/workshop-4-analytics-dashboard`.

## Submission files

| Requested item | File |
| --- | --- |
| Dashboard Implementation Report (PDF) | [Workshop_4_Dashboard_Implementation_Report.pdf](Workshop_4_Dashboard_Implementation_Report.pdf) |
| Visual Documentation | [Workshop_4_Visual_Documentation.pdf](Workshop_4_Visual_Documentation.pdf) — upload directly |
| Additional visual HTML | [Open HTML](Workshop_4_Visual_Documentation.html) — screenshots are embedded; no extraction or adjacent image files needed |
| GitHub link | `https://github.com/KevMasMas/multi-hazard-weather-monitoring/tree/feat/workshop-4-analytics-dashboard` — delivery branch; the local changes are not pushed by this workflow |
| Editable report / Overleaf | [LaTeX source folder](report/), compile `main.tex`; sources remain in GitHub |

[Submission manifest](../deliveries/04-workshop-4/SUBMISSION_MANIFEST.json) records
artifact hashes and the local working-tree status. The guide's delivery tag is
`v1.0-workshop4`; Git operations remain under the team's control.

**Submission restriction:** compressed files are not allowed. Submit the two PDF files and the GitHub link. The standalone HTML is supplementary if the platform accepts HTML; no ZIP is needed. Original profiling HTML files remain under `workshop_3/profiling/`.

## Run and review

Follow [dashboard setup](DASHBOARDS.md) and the [demonstration guide](../deliveries/04-workshop-4/DEMO_GUIDE.md).
Two independent Dash apps use the shared verified Gold loader: governance 8050,
storytelling 8051. Default loading selects the latest complete publication in
`samples/`. The current batch is `w4_integration_gold_20261128T152829`.
The governance HTML links serve the original W3 profiles with SHA-256 validation.
Profiling HTML supports quality review; the final interactive interfaces are Dash.

## Verified evidence

- [Airflow integration](evidence/integration_20261128/integration_20261128T152829.json): two Bronze, two Silver and one two-task Gold run; 16 successful task instances; saved captures only.
- [Isolated clean-stack rehearsal](evidence/clean_stack_20261128T172001/verification.json): fresh database volumes, first source insertion, successful Bronze/Silver/Gold and 58 application tests; the existing image/dependencies were reused, and only test volumes were removed.
- [58 passing tests](evidence/final_delivery_20261128/tests_and_artifacts.json), no failures/errors/skips; ten registered W3 artifact hashes unchanged.
- [Source clone check](evidence/delivery_20261128/source_reproduction.json): clean local clone plus working-tree overlay, prepared dependencies reused; not a new Docker/DB rebuild.
- [Browser review](evidence/final_delivery_20261128/browser_review.json): matching refreshed batch, desktop layout, no browser console errors, actual profiling HTML opened.
- [Original screenshots](screenshots/final_delivery_20261128/) and [delivery review](../docs/reports/2026-11-28-workshop4-delivery-review.md).

## Delivered analytical scope

Historical Gold contains 650 governance and 607 storytelling rows, with 14 selected
ingestion audits, two saved-replay state rows and 25 metric-policy definitions.
Two technical invariants have numerical limits. Other metrics are descriptive
review indicators without operational acceptance limits. Source volumes count
records, not independent matched events. Lexical tone describes NOAA 2021
narratives; the source-volume comparison uses NOAA/GHCN observations.

The two dashboards analyze 2021–2025 historical records and one GHCN station.
They do not calculate live anomalies, county risk or a validated Compound Hazard
Index. They read aggregate Gold Parquet, not direct database queries. Historical
patterns are not forecasts. These boundaries are part of the product definition,
not a representation that every semester-project capability has been implemented.

## Demonstrate the delivery

Use [the demonstration commands](../deliveries/04-workshop-4/DEMO_GUIDE.md) to start
the stack and two apps. The direct visual HTML embeds all ten screenshots;
profile HTML reports remain separate files linked from governance.

## Project documentation

[Implementation plan](../deliveries/04-workshop-4/IMPLEMENTATION_PLAN.md) ·
[Work board](../WORK_BOARD.md) · [Change log](../deliveries/04-workshop-4/CHANGE_LOG.md) ·
[Evidence register](../deliveries/04-workshop-4/EVIDENCE_REGISTER.md) ·
[Gold mapping](GOLD_DASHBOARD_MAPPING.md) · [Data layer](DATA_LAYER.md) ·
[Design](design/DASHBOARD_DESIGN.md)
