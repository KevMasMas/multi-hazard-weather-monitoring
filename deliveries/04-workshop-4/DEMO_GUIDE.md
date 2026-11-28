# Workshop 4 demonstration — verified delivery

## Reproduce the applications

1. Follow `workshop_4/DASHBOARDS.md` to install root requirements in a separate Python 3.12 environment; run `pip check`.
2. Run `dashboard/governance_app.py` and `dashboard/storytelling_app.py` in separate terminals; open loopback ports 8050 and 8051.
3. Check the common batch `w4_integration_gold_20261128T152829`: 19,039 unique source records, 650 governance/607 storytelling summaries. These are historical records and summaries, not independent matched events.
4. Governance: show source-specific quality and the ingestion-date chart. Explain two technical invariant policies and 23 unconfigured limits. PRCP/all_days/IQR may have an unavailable zero/missing scale; restore TMAX afterwards.
5. Open the registered station/source HTML profile links. Explain the saved W3 Silver snapshot scope.
6. Storytelling: show source counts, station-only measurements, NOAA 2021 lexical tone and one actual keyword group. Select 2022 only to demonstrate missing narrative coverage, then restore the full range.
7. Explain the four analytical perspectives, especially that historical patterns are not forecasts. Explain the historical scope: no current anomalies, county risk or CHI calculations.
8. Click Refresh in both apps: each validates a complete Gold publication; neither calls weather services or triggers Airflow.

## Saved-capture pipeline rehearsal

With the existing documented Docker Compose stack running and credentials in the
local environment, execute from the repository root:

```powershell
.venv-w4/Scripts/python.exe scripts/workshop_4/run_integration.py
```

This requests only local Airflow endpoints. It replays NOAA OK_2021 and GHCN
USW00013967_2021_full, waits for both Silver runs, then runs Gold including
`publish_dashboard_context`. It records actual results, registers the new receipt
and leaves the demonstrated DAGs paused. It does not reset PostgreSQL or call
weather APIs. Repeated runs create new audit/export evidence; do not run it just
to view the already supplied evidence. The default apps select the latest complete
verified publication in `workshop_4/samples`; click Refresh to display it.

## Regression and source reproduction

```powershell
.venv-w4/Scripts/python.exe scripts/workshop_4/verify_dashboards.py --evidence-dir workshop_4/evidence/final_delivery_20261128 --screenshots workshop_4/screenshots/final_delivery_20261128
.venv-w4/Scripts/python.exe scripts/workshop_4/reproduce_saved_delivery.py
```

The final recorded runs pass 58 tests without skips. Source reproduction uses a local
clone plus the current uncommitted overlay and the prepared dependency environment. The separate `rehearse_clean_stack.py`
execution verifies first insertion and Bronze/Silver/Gold on new isolated Docker
volumes, reusing the existing image and prepared dependencies. Its receipt is
`workshop_4/evidence/clean_stack_20261128T172001/verification.json`. Windows virtual environments must not
be reused inside WSL. Earlier Workshop 3 Linux/Spark/PostgreSQL evidence remains
unchanged and is not relabeled as this check.

## Hand in after personal review

Submit the implementation PDF, visual documentation PDF and repository branch
link listed in `workshop_4/README.md`. Compressed files are not allowed. An
additional standalone HTML embeds the screenshots for direct offline viewing;
its links to separate profile files in GitHub require network access and the
reviewed changes to be pushed. The original profiling HTML files and editable
LaTeX remain individual repository files. No extraction step is required.
Review the report/design/contracts together, then choose a commit and the guide's
`v1.0-workshop4` tag. No commit, push, tag or submission is automatic.
