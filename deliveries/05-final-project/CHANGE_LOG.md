# Final project change log

## 2026-12-02 — Course semester label

- **Input and status.** Kevin confirmed the team semester is 2026-III. The
  final branch now uses it in project and delivery documentation, the IEEE
  paper, poster, integrated report, slide deck, source-profiling notebook
  and Workshop 1–4 working copies.
- **Published material.** The original instructor handouts, released tag and
  dated archives are preserved. Citations identify the original handouts by
  title. Updated workshop manifests describe the corrected working copies.
  The correction does not infer new approval of the working copies.
- **Build and verification.** Recompiled seven LaTeX PDFs, regenerated the
  Workshop 4 visual PDF and regenerated the eight-slide PowerPoint and PDF.
  Reviewed the page-one labels and checked the exact term and page counts.
  Tectonic required additional public LaTeX packages for Workshops 1 and 2.
  Changes are limited to the label, related references and rebuilt artifacts.

## 2026-12-02 — Business dashboard defense and final report

- **Input and status.** The user requested a business-first defense with plain
  English for Kevin and Pablo, suitable visuals, and the slides and final
  report ready for delivery. Updated on `feat/final-project-delivery` with
  no commit, push, tag or upload.
- **Slides.** Reused the eight-slide green and white template. The case opens
  with statewide reports and station scope, then verifies the hail count and
  compares the April–June rainfall totals. Data preparation and the clipping
  decision follow in two slides. The last two slides use the heatmap for an
  analyst's review workflow and show governance briefly. Dashboard captures
  use the verified historical Gold snapshot. Slides 4 and 6 retain native
  editable charts with embedded workbooks.
- **Report.** Moved the business case ahead of the technical chapters. Added
  the saved business ranking, station heatmap and governance cards. Used the
  rainfall distribution and boxplots to explain the zero-IQR decision. The
  technical chapters retain data contracts, architecture, NWS replay,
  quality decisions, indicator design, and recorded validation. The report
  has nine pages including its cover, with references and conclusion together.
- **Private rehearsal.** Revised eight bilingual segments outside the
  repository (738 English words, Kevin B2 4:55 and Pablo B1 4:35). The plan
  totals 9:30 including chart cues and speaker handoffs. No timed rehearsal
  was measured. The older PDF could not be replaced in the isolated shell, so
  `Guion_Final_Sustentacion.pdf` is the final private copy.
- **Verification and handoff.** Rebuilt with the existing presentation script
  and cached Tectonic packages. PPTX package, import, font and geometry checks
  passed. Rendered the eight slides, nine report pages and four script pages.
  The publication validator checked five public files, verified the slide titles
  against timing, the chart values and evidence hashes, the exclusion of the
  private script, and unchanged Workshop 4 artifacts. The paper and poster
  are the previously verified copies. The current README links the deliverables.
- **Scope.** No new weather data or forecast were generated. The deck shows
  historical evidence and the report documents the unresolved geographic and
  operational boundaries. No dashboard or pipeline code changed in this pass.

## 2026-12-02 — IEEE paper with dashboard evidence

- **Input and status.** The user supplied a previous IEEE paper as a reference
  for layout and asked for the Oklahoma paper with charts and dashboard images,
  excluding NLP. The revised English PDF is compiled and reviewed on
  `feat/final-project-delivery`. No commit, push, tag or upload was performed.
- **Changes.** Updated `final_project/paper/main.tex`, its submission PDF,
  the artifact index, this plan and log, the validation script and the two
  delivery receipts. Added `final_project/assets/ieee_governance_cards.png`.
  Fig. 2 combines the existing event ranking and Cividis heatmap browser crops
  with the four governance cards from the same saved Gold batch.
- **Evidence.** The governance source JPEG has SHA-256
  `7A9CD7265BAD05814C63D7CAF4D52EDCEF60A9251DDB959828E21025D8D19E48`.
  The crop bounds are `(36, 553, 1854, 693)` and the derived PNG has SHA-256
  `14E6A35516FD1E4D98867096298D5FE16B4E09C5DC4A266D3E732A896850566D`.
  The business screenshot hashes remain in the two browser receipts.
- **Verification and recovery.** Tectonic compiled from cached resources after
  the isolated shell could not access its cache. Four pages were rendered and
  reviewed. Displayed figures and references resolved without overfull boxes.
  The submission validator passed for all five artifacts and confirmed three
  embedded dashboard images, the stated case-study values, no NLP analysis in
  the paper, matching source hashes and byte-identical Workshop 4 deliverables.
  Build commands are in `final_project/README.md`.
- **Scope.** The research figures, recorded replay and system limitations remain
  part of the paper. Existing workshop evidence, dashboard code, and the other
  submission PDFs were preserved. No weather API calls or new pipeline runs.

## 2026-11-30 — Final submission kickoff

- Objective/input: create IEEE LaTeX paper, poster, integrated report and slides
  for a presentation of at most ten minutes; retain complete project sources.
- Status: inspected clean repository and Workshop 4 release; created independent
  final branch and this plan. Artifact creation/verification is active work.
- Branch/base: `feat/final-project-delivery` / `d71f2c7`; no commit, push or tag.
- Decisions: editable PowerPoint poster/slides with PDF counterparts; technical
  documents in English; ten-slide narrative targeting 9:30; rehearsal material
  remains outside Git. Default IEEE conference/A1 formats are assumptions until
  an additional professor template is supplied.
- Evidence: prior W1–W4 receipts remain unchanged. New final claims require exact
  source references. No new weather API calls or numerical results claimed.
- Limits/handoff: final-system requirements and publication templates are being
  audited; do not mistake final document labels for professor acceptance.

## 2026-11-30 — Publication set and bilingual private rehearsal aid

- **Objective/input:** prepare all five final submission categories; user confirmed
  all public material in English and requested a private English/Spanish speaking
  aid split between Kevin/Pablo for Thursday 3 December.
- **Status:** six public direct files generated and validated: IEEE PDF (3 pages),
  integrated report PDF (8), editable A1 poster/PDF (1), editable deck/PDF (10).
  Publication material is ready for content review; scientific/system boundaries
  are stated rather than presented as fulfilled engineering capabilities.
- **Branch/base:** `feat/final-project-delivery` / `d71f2c7`; W4 release remains
  untouched. No commit, push, tag, upload or personal/professor approval.
- **Files:** `final_project/` contains paper/report LaTeX, shared references,
  scientific assets, public facts/timing/validation, matrix and final artifacts.
  Added `scripts/final_project/prepare_evidence.py`, `build_presentations.mjs`,
  `render_pdf_copy.py`, `validate_delivery.py`, isolated publication requirements,
  final plan/log/manifest and README/context/work-board updates.
- **Course/source review:** latest official CourseProject PDF matches SHA-256
  `EE4361C937AACE4776890EAF4D0FBE838BB8687C0700E8E4875A385106DD2E01`.
  The user's final submission statement adds the IEEE paper/poster. Real IEEEtran
  conference mode is used. A1 is a stated layout decision, not an asserted course
  size requirement. Sources/methods are cited and raw workshop evidence preserved.
- **Analytical decisions:** descriptive seasonality; diagnostic population/shape
  and IQR versus Z-score review; predictive boundaries without a trained forecast;
  prescriptive retention of extremes. All numbers derive from stored W3/W4 files.
  Rainfall zero fraction is 78.64%; hypothetical clipping loss 35.53%, not applied.
  Pearson/Spearman interpretation and candidate-only event matching remain prudent.
- **Verification:** six artifacts, four PDF outputs with 3/8/1/10 pages, six native
  editable charts, embedded workbook snapshots and exact values verified. Ten
  ordered unique monthly categories in each temperature series prevent duplicate
  month-label errors. Deck contains ten slides, 570 planned seconds; no measured
  rehearsal claimed. Source file hashes and arithmetic match; previous W4 PDFs/
  HTML remain byte-identical. No production code edits or weather API calls.
- **Rendering:** every slide and poster reviewed, final paper/report rendered and
  checked for bounds/overflow; private guide checked for readable bilingual flow.
  Finalized PPTX package/font/geometry/import checks passed in the bundled tool.
  Native PowerPoint application execution is not asserted.
- **Errors/corrections:** online session calls failed twice with an unavailable
  environment, triggering the permitted local PPTX fallback. Corrected validator
  runtime environment, receipt placement and unique revision paths. Embedded
  screenshot bytes replaced path-only references. Registered Arial for attempted
  PDF export; browser Worker was unavailable, so exact 192-dpi render copies are
  used for PDFs. Poster month initials initially produced incorrect category
  placement; changed to ordered unique Jan–Dec and re-rendered/revalidated.
  Shortened titles and IEEE prose to remove clipping/near-empty final pages.
  Generated chart-workbook staging folders were moved into ignored build storage;
  future staging is directed there. No user data was discarded.
- **Private material:** English immediately followed by Spanish, 871 spoken English
  words, role/time allocation, technical answers and preparation schedule saved
  outside the Git repository. Public PPTX notes contain source citations only;
  no personal speaking script. Public timing metadata carries no private text.
- **Limits:** the historical prototype has no validated regional CHI, complete
  current/county comparison or direct database-backed monitoring dashboard.
  These broader CourseProject gaps are explicit in the matrix and publications.
  New document generation is not a claim of full system acceptance.
- **Cleanup note:** deletion of the empty online draft was rejected by automatic
  review as an unapproved unnecessary cloud deletion. It was left intact; no
  workaround/retry was used. Local deliverables do not depend on that draft.
- **Handoff/recovery:** use final_project/README.md for files and rebuild commands;
  edit native PPTX if needed. Rehearsal aid is private. Review the scope and actual
  sources before selecting the final commit/tag. Restore from preserved workshop
  inputs rather than changing raw evidence or rewriting the W4 release.

## 2026-11-30 — Scientific poster and defense redesign

- **Input/objective:** user rejected the initial poster and requested a LaTeX
  replacement, better slide template/distribution and an IEEE figure/content audit.
- **Branch/status:** `feat/final-project-delivery`, based on `d71f2c7`; local
  publications regenerated. No commit, push, tag, upload or approval inferred.
- **Files/decisions:** added `final_project/poster/main.tex`, vector pipeline
  architecture and actual rainfall histogram/boxplots. Enlarged scientific axes,
  added observed Q1–Q3 seasonal bands and rebuilt the three-page IEEE narrative.
  Ten editable slides now follow source semantics, pipeline, scope, the four
  analytical perspectives, actual dashboards and bounded engineering evidence.
  LaTeX poster replaces the current PPTX poster; previous versions remain in
  ignored local revision storage. README/matrix/plan/timing/manifest are updated.
- **Sources:** Gemini/Metropolis are researched design references, not copied theme
  implementations. Instructor Pandas/SciPy/IQR/Z-score/curation conventions remain
  the analytical method. Scientific figure provenance is in `design_review.json`.
- **Verification:** 13 frozen Silver hashes checked; source/key selection reproduces
  19,039 historical records; rain n=1,826, zero=1,436, positive=390 and total
  4,373.7 mm reconcile with recorded EDA. All four native chart series and embedded
  workbooks match the fact register. Public PDFs have 3/1/8/10 pages, with one exact
  A1 landscape poster and no overflowing text. PPTX package/geometry/font/import
  checks pass. Planned speaking time remains 570 seconds, not a measured rehearsal.
- **Visual review/corrections:** rendered paper/poster/report and all ten slides;
  corrected the poster footer spilling to a second page, a diagram-label overlap,
  slide 8 text overlap, month tick placement and an unresolved bibliography key.
  The initial long Airflow ID was replaced by a readable dated reference; exact IDs
  remain in source evidence. Tectonic emits harmless initial font-encoding fallback
  notices and one report underfull line, with no undefined citations or overfull
  boxes. Native slide PDF export still uses the documented render fallback.
- **Privacy/collaboration:** updated the private English/Spanish guide titles and
  rainfall explanation; each slide's two languages stay together in the PDF.
  Kevin/Pablo roles remain unchanged. No private script is in Git or PPTX notes.
- **Limits/handoff:** recorded 58-case W4 suite is cited, not newly rerun for layout
  changes. W1–W4 artifacts are hash-preserved, and production code is untouched.
  No new API call or numerical prediction. Inspect current files indexed by
  `final_project/README.md`; build from saved evidence and the documented commands.

## 2026-12-01 — Business dashboard for the final defense

- **Objective and scope.** Kevin approved improving the Storytelling dashboard
  first, with slides and publication documents scheduled for the next phase.
  Work is local on `feat/final-project-delivery`, based on `d71f2c7`.
- **Changes.** Updated the Storytelling layout, controls, analytics and styling
  in `dashboard/`. Questions lead the presentation of NOAA activity, station
  measurements and interpretation. The interface shows ranked reports,
  measured-day coverage, prior-year comparison and a Cividis month-by-year grid.
  Existing narrative and source details remain accessible in expandable sections.
  The instructor's [December 1 examples](https://github.com/EngAndres/ud-public/commit/cf1b8f3afbe062a0d72b528046b4b822d430dfd1)
  informed the layout and comparison design.
- **Metric decisions.** The initial window covers up to 12 recent calendar
  months. The ranking compares all types within the selected period. The type
  filter applies to the NOAA count, timeline and narratives. The calendar grid
  shows full station history for the chosen variable. Prior-year changes require
  compatible complete station windows of up to 12 months. Rain uses totals in
  mm, with percent change when the reference is positive. Temperature uses
  day-weighted means and changes in degrees Celsius.
- **Validation.** Passed 58 Workshop 4 application and loader tests and seven
  focused business calculation tests. Chromium exercised initial load, date and
  event filters, the station variable, optional details and manual refresh.
  At 1920 and 390 pixels wide the four principal charts rendered at 320 pixels
  high without page overflow, browser errors or external requests. Visual review
  identified day-level tick labels on short date ranges. Monthly tick labels
  were added and the browser checks rerun. The publication validator passed in
  check-only mode and workshop artifacts retain their hashes.
- **Evidence.** [Browser check and screenshot hashes](../../final_project/evidence/business_dashboard_20261201/browser_review.json).
  The saved batch gives 1,320 NOAA records for April–June 2025 and 675 after
  filtering to Hail. Station rain totals are 650.5 mm and 271.7 mm for the same
  months of 2025 and 2024, with 91 measured days in each period.
- **Handoff and recovery.** Use the [demo guide](../../dashboard/README.md) to
  launch Storytelling and reproduce the filters. If manual revalidation fails,
  the app displays the last verified snapshot with the refresh error. Use the
  screenshots and verified counts when updating the presentation. Gold remains
  the historical source for Dash. This stage adds neither operational readings
  nor a regional index. No commit, push or weather API call was made.

## 2026-12-01 — Defense and publication alignment

- **Objective and input.** Following the approved business dashboard revision,
  reorganize the final defense and update all three written deliverables using
  the verified historical demo. Work remains local on
  `feat/final-project-delivery` above `d71f2c7`.
- **Output.** Eight editable slides and their PDF follow the analyst's question,
  the four sources, Bronze/Silver/Gold preparation, the Storytelling example,
  the clipping experiment, the four perspectives and the historical scope.
  The IEEE paper, A1 LaTeX poster and integrated report now include the same
  April–June 2025 case. Design follows the question-led structure in the
  December 1 class material. Governance supports technical questions.
- **Evidence and validation.** The browser receipt links the dashboard screen
  captures to the verified batch and records the filter and station results.
  The publication validator checks those image hashes, both editable chart
  datasets, the timing sequence and the five exported files. Package, layout,
  font and workbook validation passed. All slides and PDFs were rendered for
  visual review. The IEEE paper has three pages, the report eight, the poster
  one, and the deck and PDF eight. Prior workshop hashes still match.
- **Correction.** The editable chart exporter rejected floating-point precision
  in the recorded clipping totals. Chart data now uses the values rounded to
  the reported precision of 0.1 mm. Both resulting workbook values are checked.
- **Rehearsal and scope.** Plan 570 seconds including the demonstration and
  transitions. The private bilingual PDF is outside Git with Kevin at 4:40 and
  Pablo at 4:50. Actual speaking time requires a timed rehearsal. Historical
  data and replay scope remain visible and the regional CHI is documented as
  a design. No new API traffic, commit or push was made.
- **Handoff and recovery.** Start at `final_project/README.md` for the current
  artifacts and the dashboard guide for the example. Existing November
  publication files are recoverable under ignored local revision storage
  `data/curated/final_publication_before_business_demo/`.

## 2026-12-01 — Reference-based portrait poster

- **Input and objective.** The user supplied an academic poster image as a
  visual reference. The LaTeX poster now uses A1 portrait (594 × 841 mm),
  a dark title band, teal section styling, a source table, numbered methods,
  and a full-width results strip. The paper and slides retain their current layouts.
- **Analysis.** Two new vector figures use the same verified Gold batch and
  demo as Storytelling. The Cividis calendar marks April–June 2025 within
  five years of station rain. The bar chart compares that period with 2024.
  The distribution and clipping figures show how preparation decisions affect
  the results. The poster also reports the source coverage, pipeline, replay,
  technical verification and regional indicator scope.
- **Verification.** Reproduced the 5 × 12 grid and 91-day comparison from saved
  Gold. Reconciled the plotted totals with the browser receipt. Adjusted the
  panel heights and clipping chart placement after rendering. The final PDF is
  one exact A1 portrait page. Its layout was inspected and the publication
  validator passed with updated hashes. The earlier workshop artifacts and
  the private rehearsal boundary also passed verification.
- **Handoff.** Build from `final_project/poster/main.tex` and the documented
  figure preparation command. Previous LaTeX and PDF are in ignored local
  storage at `data/curated/poster_before_reference_layout/`. No commit or push.

## 2026-12-01 — Green and white defense layout

- **Input and objective.** Adapt the supplied Green and White Modern Corporate
  Data Analysis Presentation as a visual reference for the Oklahoma defense.
  The work is local on `feat/final-project-delivery` above `d71f2c7`.
- **Changes and decisions.** The editable build now uses the reference palette,
  paired footer rules, rounded green panels and a cover with the university
  shield. Arial is used for consistent export. The reference's generic images
  and example copy give way to the verified Storytelling capture, two editable
  precipitation charts and the Cividis calendar. The topic sequence and 570-second
  allocation remain aligned with the private rehearsal guide.
- **Verification.** Inspected all 13 reference slides and rendered all eight
  rebuilt slides. Enlarged the chart labels for projection and verified the
  result on the final three evidence slides. PowerPoint package, layout, fonts
  and embedded workbooks passed validation. The publication validator checked
  both series against their evidence and updated the artifact hashes. The
  fallback PDF reflects the rendered slides. Actual speaking time still
  requires a timed rehearsal.
- **Recovery.** Earlier PPTX and PDF copies are kept in ignored local storage
  under `data/curated/presentation_before_green_reference/`. Rebuild with
  the commands in `final_project/README.md`. No commit or push.

## 2026-12-01 — Rehearsal timing and curation examples

The current defense retains eight slides and the same verified Storytelling
demo. Slide 3 gives two source-backed preparation examples. The first is UTC
conversion of supported NOAA event times while keeping GHCN calendar dates.
The second is the use of existing NOAA episode text when event text is
missing. Numeric station gaps remain missing. Source evidence is the W1
canonical mapping and W3 narrative reconciliation.

The narrative describes reported activity, checks comparable periods and
coverage, uses station history as a reference for a future observation, and
explains which records to review before changing values. Slide 7 applies
these ideas to the next unusually wet month. The numerical results, chart
values and Storytelling route are the same as in the previous version.

The private bilingual guide has 354 English words, down from 625. The 343-second
estimate combines 225 seconds of speech at 105 words per minute rounded up
per slide with 118 seconds for demonstration and transitions. Kevin has
3:00 and Pablo 2:43. The two browser segments have one minute and one minute
five seconds respectively. These are planning estimates awaiting rehearsal.
Both language versions for each intervention appear together on three pages
outside Git.

The rebuilt PPTX and PDF passed package, layout and artifact checks. The title
sequence, values of both editable charts, screenshot hashes and timing
arithmetic passed automated validation. The two revised slides and the private
guide were rendered for visual review. The earlier presentation remains in
ignored local recovery storage at
`data/curated/presentation_before_rehearsal_revision/`. No commit or push.

## Final defense timing revision

The user clarified that the eight-slide defense should use about 9:30. The
private bilingual guide now has 673 spoken English words. Its time map
allocates 6:50 to speech and 2:40 to showing evidence, operating Storytelling
and handing over. Kevin has 4:50 and Pablo 4:40. The live demo walkthrough
receives 3:25 in total. The original ten-minute limit retains 30 seconds
of margin. This remains an estimate at 105 words per minute.

The expanded guide covers source roles and replay, the 692 verified NOAA
episode-text fallbacks, the reason to keep missing measurements distinct
from zero, comparable precipitation coverage and the IQR versus Z-score
review. It follows the current deck and uses the same verified figures. The
public validator checked timing and slide correspondence, all artifact
hashes and the private guide boundary. The bilingual PDF was rendered and
its eight paired interventions fit on four pages. The shorter guide is
preserved in the private folder. No commit or push.

## 2026-12-01 — Dashboard walkthrough from saved captures

The user selected a screenshot-based defense. Slide 4 now compares two
captured KPI cards from April–June 2025 with the saved ranking. The cards show
1,320 NOAA records across all types and 675 with Hail selected. Slide 5 uses
the verified station heatmap and the matched-period precipitation chart.
The deck can be presented directly from PowerPoint or the PDF.

The screenshots came from a local browser run of Storytelling against the
same verified Gold batch. The run confirmed filter changes, the expected
figures and zero external requests. Screenshot paths and hashes are in
`final_project/evidence/business_static_demo/browser_review.json`.
The updated PPTX and PDF passed package, layout, chart and publication
validation. The revised slide was checked visually after rendering.

The private bilingual guide now contains 753 English words and allocates
7:35 to speech and 1:55 to pointing at evidence and changing speakers.
Kevin has 4:50 and Pablo 4:40. The 9:30 estimate awaits a timed rehearsal.
Previous slide exports are kept under ignored local revision storage
`data/curated/presentation_before_static_demo/`. No commit or push.

## Natural speaking script

The user requested a natural English script at roughly B2 for Kevin and
B1 for Pablo. All eight speaking segments were rewritten. Each segment
pairs English with a Spanish translation, recall cues and a visual cue.
The guide rounds selected rainfall values for speech and identifies the
exact values displayed on the slides. The private script remains outside
the repository. The earlier script is available in the private folder.

The estimate uses 108 words per minute for Kevin and 96 for Pablo. The
736-word script allocates 7:30 to speaking and 2:00 to pointing at
captured evidence and transitions. Kevin has 4:50 and Pablo 4:40. The
target is 9:30 and requires a timed rehearsal. Validation confirmed the
timing arithmetic, eight title matches and publication hashes. The
four-page private PDF kept all English and Spanish pairs together and
was rendered for review. No commit or push.

## Academic delivery wording

The private English and Spanish script now uses direct academic wording
with concise sentences. Kevin retains B2 and Pablo B1. The 720-word
version covers the same preparation and findings and uses the same
eight slides. At the selected speaking rates, the estimate allocates
7:15 to speech and 2:15 to evidence and transitions for a 9:30 target.
The four-page guide keeps each English section with its translation.
The publication validator passed. No commit or push.
