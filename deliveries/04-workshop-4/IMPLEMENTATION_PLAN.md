# Workshop 4 — Delivery implementation record

**2 December resubmission.** The current [deliverables](../../workshop_4/README.md)
cover numerical weather analysis and quality checks. The original dated plan
entries below remain evidence of earlier versions.

- Date: 28 November 2026, America/Bogota.
- Branch: `feat/workshop-4-analytics-dashboard`; working changes above `a47e745`.
- Deliverables: implementation PDF, visual documentation PDF and GitHub link.
- Supplement: standalone visual HTML with embedded screenshots; editable LaTeX
  remains as individual repository files. Compressed submissions are excluded.
- Requirements: instructor `Workshop_4.pdf`, course commit
  `d938aa2acb2d33067588aece5bb9e10f6951a692`; original interpretation and task
  history are preserved in `archive/IMPLEMENTATION_PLAN_20261128_before_final_closure.md`.
- Ownership: `../../WORK_BOARD.md` is the only current assignment board.

## Product definition

Two independent Dash applications read a single checksum-verified Gold publication
using Pandas: governance at 8050 and functional storytelling at 8051. Registered
saved NOAA/GHCN captures feed Bronze, exact-manifest FileSensor Silver, PostgreSQL,
PySpark Gold and an atomic dashboard context task. No weather service is called
by the dashboards or the reproduction commands. Original W1–W3 evidence is preserved.

## Delivered technical components

| Component | Evidence |
| --- | --- |
| Source/field/chart contract and layout before coding | `workshop_4/GOLD_DASHBOARD_MAPPING.md`, `workshop_4/design/` |
| Core/context Gold and validated same-batch loader | Publication manifest, loader/publication tests, ADR 0011 |
| Independent apps, labels, source annotations, 1080p layout | `dashboard/`, final browser receipt and screenshots |
| Governance cards, missingness, volume, outlier review and quality ledger | Real Gold values, denominators, method and policy status |
| Functional trends, station context, tone, keywords and narrative | Registered NOAA text and NOAA/GHCN historical aggregates |
| Refresh, invalid/empty selections and failure recovery | 58 application tests; actual browser checks |
| Bronze → Silver → Gold integration | Successful main-stack integration receipt and separate isolated rehearsal evidence |
| Report, visual PDF/HTML and reproducible demonstration instructions | Current submission manifest, final review and DEMO_GUIDE.md |

## Interpretation and decisions

The weather assignment uses event and station data rather than the template's
opinion API/scraper corpus. Source comparisons therefore show separate record
volumes; lexical tone charts describe only the registered NOAA narratives.
Monthly aggregation follows the existing W3 Gold grain. This adaptation is stated
in the report, not attributed to an unrecorded professor approval.

Two existing technical invariants have numerical limits: duplicate keys <= 0 and
structural compliance >= 1. Other metrics are descriptive review indicators
without asserted operational acceptance limits. Extreme weather values are
retained; undefined IQR/Z-score scales and empty populations have explicit states.

Descriptive charts summarize historical records. Diagnostic views support
exploratory comparisons, not causal inference. The predictive perspective explains
that historical patterns are not forecasts; no trained prediction model is included.
Prescriptive interpretation concerns data-review priorities, not emergency advice.

## Boundaries of this delivered publication

Numerical coverage is 2021–2025, with one GHCN station and NOAA 2021 narratives.
The displayed Gold does not calculate current-condition anomalies, county risk,
a validated CHI or direct database-backed record drill-down. Those semester-project
capabilities are not implemented in this historical dashboard product. Historical
replay timestamps do not establish operational source freshness. Personal approval,
professor acceptance, a delivery tag and an upload are not technical test results.

## Reproducibility and acceptance evidence

Start with root README setup, `workshop_4/DASHBOARDS.md` and `DEMO_GUIDE.md`.
`verify_dashboards.py` registers regression and browser/artifact hashes.
`reproduce_saved_delivery.py` checks the current source clone without ignored data.
`rehearse_clean_stack.py` uses a separate Compose project, fresh database/log
volumes and loopback ports 18880/55433, restores registered inputs offline,
runs Bronze/Silver/Gold and the application suite, then removes only its own
containers/volumes. It reuses the built image and prepared Python dependencies;
it does not claim a new image build or dependency installation.

Exact outcomes and cleanup status are recorded in the dated evidence. The
current submission manifest records direct artifact hashes. Prior plans/logs
remain historical; no unchecked working checklist is used as the delivery summary.
No commit, push, tag or upload is performed by this closure.
