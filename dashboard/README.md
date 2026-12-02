# Dashboard applications

The independent Plotly Dash apps both read the shared verified Gold publication.
Governance serves data quality and processing review on port 8050. Storytelling
serves the functional weather analyst on port 8051.

Run from the repository root in Windows PowerShell with the existing Workshop 4
environment.

```powershell
.\.venv-w4\Scripts\python.exe dashboard/storytelling_app.py
# Optional technical view, from a second terminal.
.\.venv-w4\Scripts\python.exe dashboard/governance_app.py
```

Open [Storytelling](http://127.0.0.1:8051) or
[Governance](http://127.0.0.1:8050). For environment setup and the November
workshop checkpoint, see the [Workshop 4 guide](../workshop_4/DASHBOARDS.md).
Both apps read the latest complete verified publication selected by
`config/workshop4_dashboard.json`. Use **Refresh verified Gold** to revalidate
that publication. The weather views are historical and the displayed batch
identifies their input.

## Business dashboard for the final demonstration

The December 1 class examples inform the question-led layout, explicit metric
definitions, like-for-like period comparisons and restrained use of color. The
data source remains the verified monthly NOAA and GHCN Gold tables.
[Instructor's business example](https://github.com/EngAndres/ud-public/blob/cf1b8f3afbe062a0d72b528046b4b822d430dfd1/courses/data-analysis-programming/streamlit_dashboards/dashboard_business.py) and
[annotated lecture](https://github.com/EngAndres/ud-public/blob/cf1b8f3afbe062a0d72b528046b4b822d430dfd1/courses/data-analysis-programming/slides/DataVisualization.pdf).

| Question | What the dashboard shows |
| --- | --- |
| What did NOAA report? | The count and timeline of Oklahoma event records for the selected months and event type. The ranking selects up to eight leading types from all event records in those months, independently of the type filter. Counts describe records, and multiple records can belong to the same episode. |
| What did the station measure? | USW00013967 only. PRCP totals monthly amounts in mm. TMAX and TMIN average monthly means weighted by each month's measured-day count. Coverage shows measured days and expected calendar days for the selected variable. |
| How does that compare? | Up to 12 selected months can be compared with the corresponding months one year earlier when the required station data are complete. Changes use mm or °C. Rainfall percentages require a positive reference total. |
| What pattern repeats across years? | The year-by-month heatmap displays the selected station variable across the full verified history using Cividis. Empty cells mark months without complete station data. The station line and summary cards follow the selected period. |

The default window spans the latest 12 calendar months available within the
archive. A station summary needs a valid monthly value and complete daily
coverage in each month. The NOAA type filter affects its count, timeline and
narrative detail.
Station figures follow the station-variable filter. The compact interpretation
and expandable narrative and provenance sections keep the main questions in view.
The narrative detail applies to the registered 2021 NOAA texts. Its lexical tone
scores describe wording, while meteorological severity uses separate fields.
Historical observations give context for review. County risk, forecasting and a
validated Compound Hazard Index are outside this dashboard's demonstrated scope.

## Reproduce the presentation example

Use the saved batch `w4_integration_gold_20261128T152829`. Select **April–June
2025**, **all reported event types** and **PRCP**. The monthly Gold values sum to
**1,320 NOAA records** and **650.5 mm** of station precipitation, measured across
**91 days**. The corresponding three months in 2024 have **271.7 mm** across
**91 days**, a difference of **378.8 mm (+139.4%)**. Keep the station and period
visible when explaining the comparison.

Select **Hail** next. The NOAA count becomes **675**, and the ranking still
shows where Hail stands among all reported types during the period. The station
selection keeps the same dates and variable. Use the full-history heatmap for
seasonal context and the month filter for the period comparison.

The demo uses the same saved input as the
[November integration receipt](../workshop_4/evidence/integration_20261128/integration_20261128T152829.json).
Record implementation checks in the
[final delivery log](../deliveries/05-final-project/CHANGE_LOG.md).
