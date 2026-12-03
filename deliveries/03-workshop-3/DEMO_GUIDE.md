# Workshop 3 — Reproduce the weather outputs

1. Install the Workshop 3 environment and restore the checked numerical inputs
   with `python scripts/workshop_3/restore_silver.py`.
2. Run the `weather_gold_processing` DAG or use
   `python scripts/workshop_3/run_gold.py --batch-id <batch-id> --logical-time <ISO-time>`
   for local PySpark. Select a new batch ID for a new run.
3. Verify the resulting manifest with `scripts/workshop_3/verify_gold.py`.
4. Review the [submission artifacts](../../workshop_3/README.md) and linked
   output samples. The submitted samples are from the 2 December local Spark run.
   The earlier Airflow execution remains included as dated evidence.

The archived NWS replay follows the independent incremental runbook and uses
saved captures by default. See [incremental contract](../../workshop_3/INCREMENTAL_CONTRACT.md).
