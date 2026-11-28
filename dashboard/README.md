# Dash applications

Two independent local applications share dashboard/data.py and the validated
Gold snapshot loader. Full [startup, chart and evidence documentation](../workshop_4/DASHBOARDS.md)
explains filters, refresh behavior and remaining monitoring gaps.

With .venv-w4 prepared using requirements.txt, start each in its own terminal:

```powershell
.\.venv-w4\Scripts\python.exe dashboard/governance_app.py
.\.venv-w4\Scripts\python.exe dashboard/storytelling_app.py
```

Governance runs at 127.0.0.1:8050; storytelling at 127.0.0.1:8051.
Use Ctrl+C in the corresponding terminal to stop your own process.
Both read Gold Parquet only, serve local assets, use debug=False and make no
weather API calls. Current data is a historical snapshot with recorded replay
context; county/current/CHI outputs are not implemented.
