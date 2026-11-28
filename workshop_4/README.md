# Workshop 4 - Interactive dashboards and monitoring

**Status:** Gold mapping and initial designs prepared on 2026-11-27; personal
cross-review pending. Recorded-context Gold and the shared loader are implemented
and locally verified. Both Dash applications now run independently with saved
Gold and browser evidence; current/county/CHI and full integration remain pending.
Branch: `feat/workshop-4-analytics-dashboard`, based on W3 commit `8f2fb38`.

## Start here

- [Implementation plan](../deliveries/04-workshop-4/IMPLEMENTATION_PLAN.md): ordered tasks and acceptance gates.
- [Team work board](../WORK_BOARD.md): current Kevin/Pablo ownership and cross-review.
- [Change log](../deliveries/04-workshop-4/CHANGE_LOG.md): work actually done.
- [Requirement review](../docs/reports/2026-11-27-workshop4-kickoff.md): guide, course examples and unresolved final-project differences.
- [Evidence register](../deliveries/04-workshop-4/EVIDENCE_REGISTER.md): dated planning, loader, application and browser checks; no new Airflow run claimed.

## Mapping and first designs

- [Gold-to-chart contract](GOLD_DASHBOARD_MAPPING.md): real fields, formulas, filters, coverage and upstream gaps.
- [Dashboard design](design/DASHBOARD_DESIGN.md): two audience-specific layouts, interactions and predictive perspective.
- [Gold audit](evidence/gold_mapping_20261127/gold_review.json): saved Parquet/hash/grain/count checks, not a new pipeline run.

The design PNGs are wireframes, not runtime screenshots. Predictive context is
explicitly explained; no model or hazard forecast is claimed.

## Dashboards now available

[Dashboard guide](DASHBOARDS.md) covers exact independent startup commands,
filters, data semantics, browser evidence and remaining gaps. Local applications
were checked at 8050/8051; screenshots are actual app views with saved Gold.

## Shared data layer now available

[Data-layer contract and commands](DATA_LAYER.md) document the shared loader,
new recorded Gold context tables and explicit missing/unconfigured states.
[36 passing tests](evidence/loader_20261127/tests.json) and the
[actual saved-package verification](evidence/loader_20261127/verification.json)
are recorded. This is not a new Airflow run or a claim of current weather.

## Planned delivery

| Artifact | Intended location/status |
| --- | --- |
| Governance Dash app, port 8050 | `dashboard/governance_app.py` - implemented and locally verified |
| Storytelling Dash app, port 8051 | `dashboard/storytelling_app.py` - implemented and locally verified |
| Shared validated Gold loading and UI modules | `dashboard/data.py`, analytics, views/components and local CSS implemented/tested |
| English implementation PDF and editable LaTeX | `workshop_4/` and `workshop_4/report/` - pending |
| Real dashboard/Airflow screenshots | `workshop_4/screenshots/` - actual saved-Gold app captures; Airflow integration captures pending |
| Runtime/checksum evidence | `workshop_4/evidence/` - planning, Gold audit, loader, HTTP and browser receipts; new DAG evidence pending |
| Exact launch/reproduction instructions | Root README, DASHBOARDS.md and data-only/demo guide; clean-clone gate pending |

Both W4 apps read compatible outputs from a verified Gold batch with
`pd.read_parquet()`. The default recorded-context manifest is pinned in
`config/workshop4_dashboard.json`; upstream W3 samples are indexed by
[the W3 v2 manifest](../workshop_3/evidence/eda_20261124/gold_samples.json).
Automatic YData HTML profiles are supporting quality evidence, not the apps.

Independent launch commands and verification evidence are in DASHBOARDS.md.
No weather API calls, commits, pushes, tags, uploads or personal approvals were
performed by this implementation.
