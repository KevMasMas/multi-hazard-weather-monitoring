# Workshop 4 — Dashboard implementation

Team 9 · Data Analysis Programming 2026-III. Revised 2 December 2026.

## Submission files

| Requested item | File |
| --- | --- |
| Dashboard Implementation Report | [PDF](Workshop_4_Report.pdf) |
| Visual Documentation | [PDF](Workshop_4_Visual_Documentation.pdf) |
| GitHub repository | [workshop-4](https://github.com/KevMasMas/multi-hazard-weather-monitoring/tree/workshop-4) |
| Supplemental visual copy | [Standalone HTML](Workshop_4_Visual_Documentation.html) |

Submit the two PDFs and the GitHub link. No compressed file is needed. Editable
report sources remain in [report/](report/).

## Run the dashboards

From the repository root, run each app in its own terminal using the Workshop 4
environment:

```powershell
.venv-w4/Scripts/python.exe dashboard/governance_app.py
.venv-w4/Scripts/python.exe dashboard/storytelling_app.py
```

Governance (8050) shows coverage, record counts, missing fields, repeated
snapshots, quality checks and saved ingestion evidence. Storytelling (8051)
shows statewide NOAA event counts and daily-station aggregates, including the
matched-period rain comparison and Cividis monthly calendar. The original
analysis remains historical and station-specific.

Both apps read the verified [weather Gold publication](samples/weather_20261202/manifest.json).
[Updated screenshots](screenshots/weather_20261202/) and [browser evidence](evidence/weather_20261202/browser_review.json)
come from the revised apps. [The original Airflow run](evidence/integration_20261128/integration_20261128T152829.json)
remains dated integration evidence and the published tag is preserved.
