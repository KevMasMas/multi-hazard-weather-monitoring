# Isolated clean-state verification

These receipts refer to a fresh temporary local source clone, not the main
presentation database or publication. Relative input/output paths inside the
copied integration receipts refer to that isolated clone. Exact resulting Gold
files and their manifest are preserved under `publication/`; source restoration
uses the registered repository captures and reviewed Silver baseline.

`verification.json` records healthy services, first-insertion metrics, successful
manual Gold run, application tests and removal of only the generated test project.
The existing built image and Python dependency environment were reused. Raw Docker
service metadata is retained as observed. No secrets or weather API calls were
used. Main demo counts and run IDs remain in their separate integration receipt.

Raw command logs are included byte-for-byte as `.txt` files so they survive the
repository log ignore rules. References to `.log` in the original receipt refer
to the same preserved output, especially `application_tests.txt`.
