# Workshop 4 dashboards - implementation and local review

Status: two independent applications implemented on 2026-11-27 using the shared
validated Gold loader. The English implementation PDF, full Airflow-to-dashboard
rehearsal, current/county/CHI work and personal cross-review remain pending.

## Run locally

Use a separate Python 3.12 environment. Root requirements.txt delegates to the
30-pin requirements-workshop4.txt; Airflow retains its existing runtime files.
The direct dependencies are documented in requirements-workshop4.in.
No CDN, external font or remote chart dataset is needed by either application.

From the repository root in Windows PowerShell:

```powershell
python -m venv .venv-w4
.\.venv-w4\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-w4\Scripts\python.exe -m pip check
```

Open two terminals in the repository root:

```powershell
.\.venv-w4\Scripts\python.exe dashboard/governance_app.py
```

```powershell
.\.venv-w4\Scripts\python.exe dashboard/storytelling_app.py
```

Governance: http://127.0.0.1:8050. Storytelling: http://127.0.0.1:8051.
Each process starts independently, binds loopback and disables debug/reloader.
Use --config for a different root-relative loader configuration or --port for a
port conflict; do not terminate an unrelated application. Stop your own terminal
process with Ctrl+C. This local demonstration is not an internet deployment.

For WSL/Linux use a separate `.venv-w4-linux` environment, not the Windows venv:

```bash
python3 -m venv .venv-w4-linux
.venv-w4-linux/bin/python -m pip install -r requirements.txt
.venv-w4-linux/bin/python dashboard/governance_app.py
# In a second terminal:
.venv-w4-linux/bin/python dashboard/storytelling_app.py
```

The current app verification is on Windows/Python 3.12. These Linux commands are
provided setup instructions, not a new Linux app test result. Do not install
Dash into the Airflow image just to run these independent local interfaces.

## Data and refresh

Both apps use dashboard/data.py -> the shared snapshot loader in src/. The default
config/workshop4_dashboard.json pins a saved five-table Gold publication. It
contains unchanged 650/607 W3 aggregates plus recorded ingestion, replay-health
and unconfigured policy tables. Pandas loads only validated Gold Parquet. The UI
never opens raw/Silver/API/DB evidence to supplement a missing chart.

Manual **Refresh verified Gold** revalidates configured inputs. Date/source/type
controls and keyword groups refresh to available options, preserving valid
selections. Changing the batch selection in configuration does not require a code
edit. The optional latest mode is documented in [DATA_LAYER.md](DATA_LAYER.md).
Default refresh re-reads the pinned snapshot; it does not download new weather or
trigger Airflow. Full automatic pipeline-to-app refresh still needs integration.

On initial validation failure, show an explicit error with no fabricated chart.
On refresh failure, retain the last verified batch but show the failure and last-good
identity. Batch publication time and underlying Spark data-generation time are
separate. Both apps are prominently labeled historical, not live weather.

## Governance - technical audience

Components G01-G09 follow [the mapping](GOLD_DASHBOARD_MAPPING.md) and design:

- Unique records, selected-field weighted missingness, duplicate business keys
  and structural compliance cards. Cards retain full-batch scope when dates change.
- Ordered source/field missingness bars, observation/event-month record volume,
  method/population/period-specific IQR or Z-score review, and replay export volume.
- Actual recorded ingestion-date volume and a replay-only NWS state table.
  Ingestion dates are an independent selected receipt subset, not the weather
  chart's observation date range or a complete daily operational history.
- Paginated, sortable/filterable quality ledger with units, methods, n/N, statuses
  and unconfigured policy information. No unreviewed numerical threshold or
  blanket domain-quality approval is displayed.

Changing the variable updates compatible populations; calendar_month enables a
month-of-year distribution selection. A zero/missing IQR scale is unavailable,
not 0% invalid records. Clearing all sources is an empty selection, not zero risk.

## Storytelling - functional weather analyst

Components S01-S12 provide event-record and station-scope cards, event activity,
station monthly temperature/rain, source-volume comparison, three-category
narrative-tone donut, population-weighted monthly tone trend, selected-group
keywords, a deterministic factual summary, and explicit predictive limitations.

Weather months and NOAA type filter applicable panels. The source-volume
comparison is explicitly across both populations and does not claim equivalent
hazard intensity. A station curve is USW00013967 only, not Oklahoma-wide measured
weather. Temperature uses monthly means; PRCP uses reported monthly totals.

Text panels contain actual registered 2021 NOAA narratives. Years without text
show an explicit unavailable message, not neutral tone. The keyword selector
chooses a single month/type/unit group; frequencies sort descending and colors
use the actual associated lexical scores. Group top-five lists are not pooled
into a falsely exact global ranking. The guide's API/scraper sentiment comparison
is unsupported and not falsely counted as fulfilled by volume comparisons.

Predictive explanation is visible in the page: historical patterns provide
context, not a hazard forecast. Future modeling would need a target, suitable
data and temporal validation. Current county maps, CHI and live comparison remain
explicit pending states, never zero scores or invented maps.

## Interaction, layout and evidence

Layouts use local CSS, Dash Bootstrap Components cards/buttons, and Plotly charts
with labels, units, source annotations, hover/zoom and consistent source/tone
colors. Both desktop layouts were reviewed at a 1920x1080 viewport with no page
horizontal overflow. Narrow storytelling width was checked after Plotly completed
its responsive resize. This is not an accessibility certification.

The first browser review caught collapsed responsive graph heights inside grid
columns, which HTTP tests did not detect. Explicit graph heights/minimum heights
resolved it; all final graphs measure 320 CSS pixels and fit inside their panels.
Real full-page and viewport captures are in screenshots/; they are not wireframes.

- [Browser checks and interactions](evidence/dashboards_20261127/browser_review.json).
- [Final W4 regression/artifact receipt](evidence/dashboards_20261127/tests_and_artifacts.json).
- [Governance full-page screenshot](screenshots/governance_full.jpg).
- [Storytelling full-page screenshot](screenshots/storytelling_full.jpg).

## Verification commands

```powershell
.\.venv-w4\Scripts\python.exe scripts/workshop_4/verify_dashboards.py
```

The script runs 36 loader/publication tests and 19 app/calculation/HTTP-callback
checks, registers source/screenshot hashes and verifies all 10 original W3
artifact hashes. It does not call weather services or run new Airflow jobs.
Browser checks are recorded separately through actual browser interaction, not
simulated or regenerated by the unit-test runner. The script does not require
new screenshots to exercise the application tests, but registers them when present.

## Course alignment and remaining gaps

This follows Workshop_4.pdf pp. 2-6 (two independent Gold-backed apps, chart
requirements, refresh, professional labels and reproducibility) and
DataVisualization.pdf logical slides 25-33 (audience/narrative, purposeful color,
Dash layout and callbacks). EDA examples guide existing quality/statistical
semantics rather than introducing new ML models. Official technical references:
[Dash minimal application](https://dash.plotly.com/minimal-app),
[Dash callbacks](https://dash.plotly.com/basic-callbacks), and
[Bootstrap Components local CSS guidance](https://www.dash-bootstrap-components.com/docs/themes/).

Remaining: integrate context publication after real successful Gold, demonstrate
both apps reflect a new pipeline batch, clean-clone rehearsal, the English PDF,
actual reviewed acceptance thresholds, full/live source health, county/current
coverage, validated CHI, source-record lineage, and final-project database-read
compatibility. No personal review approval, commit, push or upload is inferred.
