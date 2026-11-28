# Test Area

Automated tests begin with the implemented ingestion components in Workshop 2.
Tests must use small recorded fixtures, not live weather-service requests.

- `fixtures/`: sanitized and reviewable recorded inputs.
- Current unit tests: source parsing, registered capture hashes, native gzip,
  atomic landing, canonical validation, tamper detection and transaction boundaries.
- Current integration tests: migrations, quarantine, immutable revisions/export,
  idempotency, retry batch identity and rollback/checkpoint recovery.
- Watermarks for current NWS ingestion remain Workshop 3.

Latest real WSL result: **29 tests passed, zero failures/errors/skips**, recorded
in `workshop_2/evidence/wsl_test_results.json`. Eight tests use real PostGIS;
the remaining 21 tests are offline. Test fixtures are synthetic where labelled.

Workshop 2 portable command (Windows Python or Ubuntu WSL):

```text
python scripts/workshop_2/run_tests.py
```

It sets the project import paths explicitly. Plain `unittest discover` without
`PYTHONPATH=src` may fail to import the package. Real PostGIS tests are optional:
set `WORKSHOP2_TEST_DATABASE_URL` to a development database with schema/PostGIS
permissions. Tests use a fresh UUID schema and clean it up; without that URL,
database tests are skipped, not counted as successful integration checks.
See `docs/WSL_SETUP.md`. Synthetic invalid inputs are test fixtures, not observed
weather measurements.


## Workshop 4 shared Gold data layer

With requirements-workshop4-data.txt installed and PYTHONPATH pointing to src,
run `python -m unittest discover -s tests -p test_workshop4_gold.py`.
These tests use isolated copies of real saved W3 Parquets and deliberately
corrupt only temporary fixtures. They check manifest/hash/schema/grain/batch,
record/tone reconciliation, path containment, last-good refresh recovery,
recorded-context semantics, idempotency and failed-publication cleanup.
Current 36-test receipt is workshop_4/evidence/loader_20261127/tests.json.
They make no weather requests and are not a new Spark/PostgreSQL/Airflow suite.


## Workshop 4 dashboard regressions

Run `python scripts/workshop_4/verify_dashboards.py` in the isolated dashboard
environment from requirements.txt. It discovers test_workshop4*.py: 36 loader and
19 dashboard tests, separate from the previous 55-test Linux W3 verification.
App tests reconcile saved-Gold calculations, initial/error/empty states, actual
Flask Dash callback POSTs, filters, refresh failure and local resource routes.
Browser layout/filter checks and real screenshots are registered separately.
