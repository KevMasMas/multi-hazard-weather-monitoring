# Dashboard applications

Two independent Plotly Dash entry points use the shared verified Gold loader:
`governance_app.py` on 8050 and `storytelling_app.py` on 8051.
Start them from the repository root with the isolated `.venv-w4` Python.

See `../workshop_4/DASHBOARDS.md` for setup, data semantics, refresh and verification.
The delivered dataset contains historical NOAA/GHCN aggregates and saved processing
context. It does not provide live anomalies, county risk or CHI calculations.
Callbacks read only validated Gold; profiling links serve separately registered
unchanged HTML evidence. No dashboard calls weather APIs.
