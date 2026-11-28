# Semester Roadmap

Status (2026-11-27): W1-W3 implementations/evidence exist; committed W3 revision
`8f2fb38` is the base for the active W4 planning branch. This does not infer
personal W3 approval or platform submission. W4 dashboards now run with saved Gold; CHI/current/county and full pipeline
integration remain pending. Current ownership is only in WORK_BOARD.

W4 follows the guide's two independent Gold-backed Dash applications; final
CourseProject database-read/CHI monitoring obligations remain explicit. See
`docs/reports/2026-11-27-workshop4-kickoff.md` for the scoped working direction
and the earlier specification review for historical conflict context.

Each phase below is executed through a numbered folder in `deliveries/`. The roadmap provides semester direction; delivery plans contain the actionable checklist and evidence gate.

## Phase 0 - repository foundation

Goal: establish shared context and working conventions without querying sources or implementing Workshop 1.

- Review authoritative course material.
- Record requirements, constraints, and open decisions.
- Establish branch, review, planning, reporting, and decision-record workflows.
- Reserve the required repository areas and protect raw data and secrets through `.gitignore`.
- Agree on the two-person ownership proposal.

Exit evidence: reviewed foundation diff, agreed ownership, and an integration path for the initially empty repository.

Delivery record: `deliveries/00-project-foundation/`.

## Workshop 1 - definition, validation, and data contract

1. Agree on candidate US regions and explicit selection criteria.
2. Read official documentation and create a source-validation checklist for each assigned source.
3. Perform authorized, rate-conscious calls/downloads; preserve unmodified evidence.
4. Profile at least 200 records per source (or the complete source if smaller) in the required notebook.
5. Document nulls, ranges, duplicate identifiers, timestamps/time zones, coordinates, units, licensing, update behavior, revisions/deletions, and volume estimates.
6. Identify at least five concrete quality problems and investigate at least five candidate cross-source event pairs without forcing false matches.
7. Select and justify region, time window, definition of current conditions, regional unit, canonical mapping, domain tables, duplicate keys, watermarks, polling schedules, and failure recovery.
8. Draft the functional user, at least six prioritized user stories, index proposal, at least five risks, and architecture diagram.
9. Produce and review the report, executed notebook, samples, mapping, ER diagram, configuration draft, and repository setup.

Gate: every factual claim about a source is backed by official documentation or preserved empirical evidence.

Delivery record: `deliveries/01-workshop-1/`.

## Workshop 2 - architecture and historical ingestion

1. Convert approved Workshop 1 contracts into schemas and source adapters.
2. Create Docker Compose services and reproducible local setup.
3. Implement raw landing, historical partitioning/pagination, normalization, validation, missing-value policy, quarantine, audit runs, and idempotent storage.
4. Add unit and integration tests using recorded fixtures, not live services.
5. Demonstrate a clean historical run and a safe rerun.

Gate: two historical sources load reproducibly with traceable counts and no duplicates on rerun.

Proposed plan: `deliveries/02-workshop-2/IMPLEMENTATION_PLAN.md`.

## Workshop 3 - incremental ingestion and integration

1. Implement NWS alerts and station-observation incremental adapters.
2. Implement per-source state, overlap windows, content hashes, retries/backoff, timeouts, and commit-safe watermarks.
3. Schedule incremental jobs and expose `status` information.
4. Implement within-source deduplication and evidence-based event grouping across spatial and temporal representations.
5. Test new, unchanged, revised, late, invalid, empty, and failed responses.

Gate: repeated incremental runs are idempotent and recovery does not skip or duplicate records.

Proposed plan: `deliveries/03-workshop-3/IMPLEMENTATION_PLAN.md`.

## Workshop 4 - analytics and dashboards

1. Map real Gold metrics to guide components/user stories and design both layouts.
2. Add required, traceable Gold aggregates and a verified same-batch data loader.
3. Build independent governance (8050) and storytelling (8051) Dash applications.
4. Validate regional/history/current coverage and implement the parameterized CHI
   without forecasts or implicit missing-as-zero scores.
5. Rehearse pipeline/refresh, reconcile charts, run relevant tests and visual QA.
6. Deliver English PDF, real screenshots and README-only reproducibility.

Gate: every displayed value is traceable to a successful Gold batch and source
provenance; final-project database-interface compatibility stays separately open.
Active plan: `deliveries/04-workshop-4/IMPLEMENTATION_PLAN.md`.

## Final integration

- Reproduce from a fresh clone using only the README.
- Run historical followed by several incremental executions and verify dashboard state.
- Prove idempotency and failure recovery with recorded evidence.
- Complete structured logging, tests, data dictionary, limitations, report, presentation, and live-demo script.
- Cross-train both team members on every subsystem.
- Tag the accepted final commit `v1.0-final`.
