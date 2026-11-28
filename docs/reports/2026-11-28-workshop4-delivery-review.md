# Workshop 4 — Final technical delivery review

Date: 28 November 2026. Branch: `feat/workshop-4-analytics-dashboard`, working
changes above `a47e745`. No commit, push, tag or submission was performed.

## Delivered product

Two independent Dash applications read the same checksum-verified historical Gold
publication. Governance presents source-aware quality/distribution metrics and
processing evidence. Storytelling presents source activity, single-station context,
NOAA lexical tone, keywords and descriptive/diagnostic interpretation. Predictive
interpretation explicitly distinguishes historical patterns from forecasts;
prescriptive wording concerns review priorities, not emergency recommendations.

Direct submission files are the implementation PDF, visual documentation PDF and
GitHub link. Supplementary visual HTML embeds original screenshots. Editable LaTeX
and original profiling HTML remain individual repository files. No compressed
submission is required. `workshop_4/README.md` is the artifact index.

## Verification

- Main replay: `w4_integration_gold_20261128T152829`; two source paths and the
  two-task Gold succeeded. Both Dash apps refreshed to this exact batch.
- Main Gold: 650 governance and 607 storytelling rows, 19,039 unique source
  records from 27,391 exported rows, 8,352 repeated exports, 14 selected run audits.
- Final UI wording/captures and 58 regression cases verified without failures,
  errors or skips. Browser charts have 320-pixel roots, no page-level horizontal
  overflow at 1920x1080 and no browser console errors.
- Fresh current-source clone also passes 58 application tests, using the prepared
  dependency environment and without copied ignored datasets/secrets.
- Separate clean Compose project `w4clean20261128t172001`: new PostgreSQL/Airflow
  volumes; NOAA accepted 1,324 and GHCN accepted 1,095 source records with zero
  rejected/unchanged. Bronze/Silver and manual Gold
  `w4_integration_gold_20261128T172301` succeeded; 58 application tests passed.
  Clean Gold reconciled 24,972 snapshots to 19,039 unique records, with 5,933 repeats
  and the same 650/607 summary rows. These are separate test counts.
- The isolated test reused the built image and prepared Python dependencies.
  Its cleanup returned zero and left no test volumes; the original stack/database
  were not reset. A new image build or dependency installation is not claimed.
- Ten registered W3 artifact hashes are unchanged. No W1–W3 source/artifact edits.
  No weather API calls. Source, PDF geometry, embedded-image and bounded secret
  checks are in the final-review receipt.

## Final editorial decisions

Replaced work-in-progress phrasing with a consistent historical product definition,
without inventing completion, personal approval or professor acceptance. The
submission describes actual calculations and scientific boundaries. Current
anomalies, county risk, a validated CHI and direct database queries are not
implemented by the displayed aggregate Gold views. Source comparisons use
NOAA/GHCN volumes; tone is NOAA-only, and the report documents this adaptation
of the template's API/scraper opinion examples. Two technical-invariant limits
are configured; other metrics are descriptive indicators without operational
acceptance limits. Historical evidence and the earlier working plan remain
preserved rather than retrospectively edited into successful results.

## Reproducible references

Current receipts: `workshop_4/evidence/final_delivery_20261128/`.
Main pipeline: `workshop_4/evidence/integration_20261128/`.
Isolated pipeline: `workshop_4/evidence/clean_stack_20261128T172001/`.
Run the demonstration using `deliveries/04-workshop-4/DEMO_GUIDE.md`.
The guide's delivery tag is `v1.0-workshop4`; Git operations are left to the user.
