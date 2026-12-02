# Final project — implementation and delivery plan

Date: 30 November 2026. Branch: `feat/final-project-delivery`, based on the
verified Workshop 4 release `d71f2c7` / `v1.0-workshop4`. No commit/push/tag authorized.

## Requirements and interpretation

User requests (1) IEEE-format paper created in LaTeX and exported as PDF,
(2) final poster, (3) final report, (4) slides for at most ten minutes and
(5) the complete GitHub repository. CourseProject.pdf at the reviewed course
revision defines the engineering system, final report sections and final tag
`v1.0-final`. Additional publication/poster templates have been requested from
the user; until provided, use IEEE conference two-column style, an A1 poster,
an integrated technical report and a ten-slide 16:9 deck targeting 9:30.

All technical material is English. Use editable LaTeX for the poster and PowerPoint for
slides, plus submission PDFs. Use actual recorded samples, metrics and screenshots;
no weather API requests, invented forecasts, empirical indicator validation or
personal/professor approvals. Personal rehearsal script stays outside Git.
Preserve all W1–W4 artifacts and the published Workshop 4 tag.

## Minimum reviewable result

Four coherent final artifacts supported by the same verified facts: IEEE PDF and
LaTeX sources, editable/poster PDF, integrated report PDF and editable/slides PDF.
Documents clearly distinguish implemented behavior, recorded execution evidence,
parameter proposals and scientific limitations. The repository contains sources,
small supporting evidence, complete setup instructions and an artifact index.

## P0 sequence

1. Audit CourseProject, final submission statement, sources, existing runtime and
   EDA metrics. Build a requirement/evidence matrix and fact register.
2. Freeze an editorial narrative: problem → source/architecture → observed data →
   descriptive/diagnostic/predictive/prescriptive interpretation → verification.
3. Produce real-data figures and tables with shared numeric provenance.
4. Write the IEEE paper and integrated report in LaTeX; cite datasets/methods.
5. Author the editable LaTeX A1 poster and ten-slide presentation; record a 9:30 timing
   plan privately outside Git, not in public speaker-script files.
6. Render/inspect every PDF page, slide and poster. Verify text fit, editability,
   source links, calculations, artifact hashes and preservation of prior releases.
7. Update README, work board, change log and submission manifest. Git operations
   remain controlled by the user; never tag an unreviewed working tree.

## Acceptance and exclusions

Each claim must link to a repository file or official source. Deck timing totals
at most 600 seconds. IEEE source must use the real IEEEtran class. Poster text,
charts and diagram must remain editable. Final PDFs have no clipping, blank
placeholder panels or compressed-file dependency. No trained forecasting model
is claimed: the course explicitly prohibits hazard prediction claims.
The full CourseProject monitoring/CHI/database-read requirements must be audited;
writing final artifacts does not by itself prove those capabilities exist.
Engineering changes require corresponding meaningful tests and recorded results.

The [2 December paper review](CHANGE_LOG.md#2026-12-02--ieee-paper-with-dashboard-evidence)
records the verified four-page IEEE PDF. The paper includes both dashboard views
and limits its analysis to numerical weather data and quality evidence.

The [2 December defense review](CHANGE_LOG.md#2026-12-02--business-dashboard-defense-and-final-report)
records the eight-slide business-led defense, the nine-page integrated report
and the 570-second rehearsal estimate. Static captures support the case study.

## Collaboration and handoff

Current ownership/reviewer assignments live only in WORK_BOARD.md. Both students
must understand source normalization, incremental state, EDA and dashboard scope.
The final report documents the complete workshop lifecycle. Changes and exact
validation belong in CHANGE_LOG.md; record material scope decisions separately.

## Final material checkpoint — 2026-11-30

Historical initial checkpoint (superseded by the redesign below): six direct public files were generated: three-page IEEE paper, eight-page integrated
report, one-page A1 poster in editable PPTX/PDF and ten-slide deck in editable
PPTX/PDF. The narrative covers the four analytical perspectives and the course
engineering lifecycle. The ten-slide allocation totals 570 seconds; the private
871-word bilingual study aid follows the same sequence and divides the time
between Kevin (4:25) and Pablo (5:05). No actual oral rehearsal duration is claimed.

`final_project/evidence/final_review.json` verifies source arithmetic and hashes,
all six native charts against recorded values, embedded workbooks, PDF counts and
bounds, strict monthly ordering, exclusion of private script and unchanged W4
files. Each final slide and the poster were rendered and reviewed; paper/report
PDF pages were rendered, with geometry and typography checks. The application/
pipeline numbers remain explicitly dated historical evidence, not new W4 runs.
The final requirement/evidence matrix preserves substantive engineering boundaries.

The online artifact session could not execute in this desktop environment, so
local Artifact Tool authoring/export was used. Package/import/font/layout checks
passed. The runtime PDF exporter required a browser Worker; PDF counterparts
therefore use exact high-resolution renders, while PPTX retains native editable
objects. A1 format was selected because no separate template was supplied.
No local PowerPoint application-open test or professor/personal approval is claimed.
No commit, push, final tag or upload is performed.

## Scientific redesign checkpoint — 30 November 2026

The user rejected the initial poster/deck design. The poster now uses LaTeX, A1
landscape, three research columns and vector graphics. Five direct public files
replace the initial set: paper PDF, poster PDF, report PDF, slides PPTX/PDF.
The superseded poster PPTX is preserved only in ignored local revision storage.

Four native slide charts show historical source counts, monthly temperature means,
positive-rain frequency bins and the clipping experiment. Paper/poster add actual
rainfall boxplots and observed Q1–Q3 seasonal bands. Thirteen frozen Silver hashes
and recorded summary values constrain reconstruction. Public materials retain the
570-second allocation and scientific boundaries. The private bilingual study aid
follows the revised deck with 892 English speaking words, each intervention followed
by its Spanish translation. Acceptance requires one poster page, three IEEE pages,
eight report pages, ten slides, verified chart values and unchanged W4 files.


## Business dashboard revision — 1 December 2026

The final demonstration will use Storytelling to answer questions a functional
weather analyst would ask. This revision follows the annotated visualization
slides and worked business and quality examples in the
[1 December course update](https://github.com/EngAndres/ud-public/commit/cf1b8f3afbe062a0d72b528046b4b822d430dfd1).
Dash and the shared verified Gold Parquet publication provide the existing
implementation and data contract. The examples inform layout, filter scope,
comparison periods and the definition of the metrics.

1. Improve the business view around NOAA events, observed station behavior and
   limitations. Place period, readings and coverage where the audience can see
   them together. Keep validation and processing details available for review.
2. Reconcile event-type counts, measured days, station aggregation, reference
   comparisons and heatmap cells with the stored publication. Exercise period,
   type and variable controls, unavailable comparisons and page layout in a
   browser. Record the results in the change log.
3. Use the verified demonstration to update the presentation and publications
   in the next phase. Allow at most ten minutes and keep the bilingual rehearsal
   material separate. Cover data cleaning and architecture through the route
   from source to result, then give the business questions most of the time.

The [reproducible business demo](../../dashboard/README.md#reproduce-the-presentation-example)
uses April–June 2025 and the corresponding months in 2024. Gold reads support
the current historical demo. Live and county-level monitoring, a validated CHI
and the broader direct database-access obligation retain their stated scope in
the requirement and evidence matrix.

## Business defense and publication checkpoint — 1 December 2026

The eight-slide defense uses the April–June 2025 Storytelling demonstration,
with a 9:30 editorial allocation and 30 seconds of margin. The case links
source scope, normalization and validation, report activity, station coverage
and the curation decision. The private guide assigns Kevin 4:40 and Pablo
4:50. English interventions and Spanish translations stay outside Git.

The IEEE paper, A1 poster and technical report use the same verified case.
Consult the [delivery log](CHANGE_LOG.md) and
[final review](../../final_project/evidence/final_review.json) for validation.

The current A1 portrait poster follows the supplied academic reference. It
uses the verified Storytelling comparison in the central results panels and
keeps the engineering and curation evidence visible. See the
[reference-based poster change](CHANGE_LOG.md#2026-12-01--reference-based-portrait-poster).

### Current rehearsal estimate

The reviewed business deck uses short English speaking blocks, with separate
time for browser actions and transitions. The revised estimate is 9:30 at the
planning paces of 108 and 96 words per minute for Kevin and Pablo, respectively.
It assigns 7:15 to speaking and 2:15 to pointing and transitions. The defense uses saved captures. The [timing evidence](../../final_project/evidence/presentation_timing.json)
gives the calculation for each slide. The timing still requires a rehearsal.
