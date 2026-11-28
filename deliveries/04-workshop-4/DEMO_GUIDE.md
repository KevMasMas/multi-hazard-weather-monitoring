# Workshop 4 demonstration - verified local dashboard scope

This guide demonstrates the saved-Gold data layer and two running Dash apps.
It is not the final full-pipeline/CHI demonstration. Setup/commands and limits:
[dashboard guide](../../workshop_4/DASHBOARDS.md).

1. Install requirements.txt in the isolated .venv-w4 environment and run pip check.
2. Start dashboard/governance_app.py and dashboard/storytelling_app.py in separate
   terminals using that environment; open loopback 8050 and 8051 respectively.
3. Governance: verify batch ID, historical badge, 19,039 unique source records,
   source-specific quality and separate ingestion-date chart. Show the quality
   ledger policy status as unconfigured, not automatic pass/fail.
4. Select PRCP/all_days/IQR: explain the zero/missing-scale unavailable state.
   Restore TMAX for the standard view. Change source filters and explain the
   full-batch versus date-filtered chart scope.
5. Storytelling: show reported NOAA records, USW00013967-only measurements,
   source-volume comparison, actual 2021 narrative donut/trend and one keyword group.
6. Select 2022-01 through 2022-12: narrative panels must show no coverage, not
   neutral sentiment. Restore 2021-01 through 2025-12 and explain the predictive
   limitation and pending current/county/CHI card.
7. Click Refresh verified Gold in both apps. Default configuration revalidates
   the pinned saved batch; it does not make a live query or trigger Airflow.
8. Run scripts/workshop_4/verify_dashboards.py: 55 W4 regression cases (36 loader
   plus 19 app/calculation/HTTP checks), separate from historical W3 Linux suites.

Actual screenshots/browser observations and test/artifact receipt:
workshop_4/evidence/dashboards_20261127/ and workshop_4/screenshots/.
A full end-to-end rehearsal must later publish a new Gold/context batch and prove
both interfaces refresh to it, with successful Airflow evidence and clean-clone
instructions. Do not present this saved-data demonstration as that pending gate.
