# Workshop 3 — Pipeline improvements and Gold layer

Team 9 · Data Analysis Programming 2026-III. Revised 2 December 2026.

## Submission files

- [Pipeline Improvements and Gold Layer Report](Workshop_3_Report.pdf) — submit as one PDF.
- [Governance Parquet](samples/weather_20261202/governance.parquet) and [Storytelling Parquet](samples/weather_20261202/storytelling.parquet) — attach the GitHub directory link and include these files if the platform accepts numerical samples.
- [Gold manifest](samples/weather_20261202/manifest.json) and [independent reconciliation](evidence/weather_20261202/gold_reconciliation.json).
- [Silver quality notebook](../notebooks/03_silver_quality_review.ipynb), [Gold review notebook](../notebooks/04_gold_review.ipynb), [station profile](profiling/ghcn_station_quality.html) and [source profile](profiling/silver_source_quality.html).

The resubmission contains 625 governance metrics and 607 monthly storytelling
rows. These describe 19,039 unique historical weather source records from 2021–2025.
The samples are direct copies from the successful 2 December PySpark run in
WSL. The [recorded runtime receipt](evidence/eda_20261124/runtime/) provides
the original Airflow evidence. The revised manifest identifies the local run.

The numerical EDA retains descriptive statistics, seasonal comparisons,
IQR/Z-score checks, the clipping experiment, correlations and YData Profiling.
Saved NWS replay, checkpoint handling and candidate integration are separate
from the historical NOAA/GHCN summaries. One station provides daily measurements.

Use the [Gold contract](GOLD_CONTRACT.md) and [reproduction guide](../deliveries/03-workshop-3/DEMO_GUIDE.md)
for setup. The Silver reproduction archive remains an optional offline input,
independent of the required PDF and repository link. Use either Workshop 3 branch URL to reach this package. Older submissions
remain available in repository history.
