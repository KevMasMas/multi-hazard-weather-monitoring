# Final project submission

Team 9 — Data Analysis Programming 2026-III, Universidad Distrital Francisco José
de Caldas. Authors: Kevin David Rincon Valencia (20232020356) and Pablo Garzón
Gómez (20232020341). Prepared on 30 November 2026, in English.

## Files to submit

| Requested item | Direct file |
| --- | --- |
| IEEE paper, created in LaTeX | [Final_IEEE_Paper.pdf](Final_IEEE_Paper.pdf), four pages in IEEEtran conference format |
| Poster | [Final_Poster_A1.pdf](Final_Poster_A1.pdf), one A1 portrait page; [editable LaTeX](poster/main.tex) |
| Integrated final report | [Final_Project_Report.pdf](Final_Project_Report.pdf), nine pages including the cover |
| Presentation slides | [Final_Presentation.pptx](Final_Presentation.pptx), eight editable 16:9 slides; [PDF viewing copy](Final_Presentation.pdf) |
| Complete repository | `https://github.com/KevMasMas/multi-hazard-weather-monitoring` — final local work is on `feat/final-project-delivery` |

No compressed files are needed. The final branch has not been committed, pushed
or tagged by this workflow. The course release identifier is `v1.0-final`, to be
attached by the team to its selected delivery commit. Existing `v1.0-workshop4`
is preserved. The original user submission list adds the paper and poster to the
CourseProject document; no additional IEEE venue/page limit or poster template
was supplied. Conference mode and A1 are the selected formats, not claimed
instructor-specific dimensions.

## Narrative and speaking time

The defense starts with the analyst’s view and compares NOAA report counts and
Will Rogers precipitation for April–June 2025. It then shows how the pipeline
prepared the data, why the clipping trial led to retention of recorded extremes,
and how the station heatmap guides review. Governance closes the demonstration.
The English script has 738 words. The planning pace is 108 words per minute for
Kevin and 96 for Pablo. With time assigned to pointing at the saved screenshots
and changing speakers, the estimate is **9:30** (Kevin 4:55, Pablo 4:35).
The ten-minute limit leaves room for variation during a timed rehearsal. The four analysis
labels do not claim four trained models. Historical patterns are not forecasts.
The English/Spanish personal rehearsal script is kept outside GitHub; only timing
metadata and source citations are public. No private speaking script is embedded
in the PPTX notes.

## Source and evidence

- [Shared fact register](evidence/publication_facts.json): measured values, derivations and original file hashes.
- [Browser evidence for the business demo](evidence/business_dashboard_20261201/browser_review.json) and [reproduction steps](../dashboard/README.md#reproduce-the-presentation-example).
- [Saved defense captures](evidence/business_static_demo/browser_review.json). Slides 3 and 7 use the business dashboard captures, and slide 8 shows governance quality cards. The station comparison and clipping charts on slides 4 and 6 are editable.
- [Timing allocation](evidence/presentation_timing.json): eight slides, 570 estimated seconds including the demo.
- [Validation receipt](evidence/final_review.json) and [submission manifest](../deliveries/05-final-project/SUBMISSION_MANIFEST.json).
- [Requirement/evidence matrix](REQUIREMENT_EVIDENCE_MATRIX.md): material scope and actual engineering capabilities.
- Paper: [LaTeX source](paper/main.tex); report: [LaTeX source](report/main.tex); [shared references](sources/references.tex).
- Preserved W1–W4 samples, reports, SQL, code, notebooks and execution receipts remain in their original folders.

## Interpretation boundaries

The historical numerical product covers 2021–2025 and one GHCN station. NOAA
narrative tone covers the registered 2021 corpus. Source counts are not independent
storms, daily comparisons are not independent events, and candidate matches are
not adjudicated ground truth. The displayed dashboards do not calculate current
anomalies, county risk or a validated CHI and do not directly query PostgreSQL.
The report explicitly distinguishes these capabilities from the broader final
CourseProject contract; final artifact generation does not establish full rubric
compliance. The bibliography and source records support the reported results.

## Editing and rebuilding the publications

Edit slides in PowerPoint; text, pipeline objects and two charts are editable, with measured chart values embedded in workbooks. The slide PDF is a 192-dpi visual copy. Edit the poster in `poster/main.tex`; it is a searchable A1 portrait LaTeX PDF with vector scientific plots. Paper/report are also searchable LaTeX PDFs. No native
PowerPoint application execution is claimed by package/import validation.

From the repository root:

```powershell
.venv-w4/Scripts/python.exe -m pip install -r requirements-final-publications.txt
.venv-w4/Scripts/python.exe scripts/final_project/prepare_evidence.py
.venv-w4/Scripts/python.exe scripts/final_project/prepare_poster_figures.py
tectonic --keep-logs --outdir final_project/assets final_project/assets/architecture.tex
tectonic --keep-logs --outdir final_project/poster final_project/poster/main.tex
tectonic --keep-logs --outdir final_project/paper final_project/paper/main.tex
tectonic --keep-logs --outdir final_project/report final_project/report/main.tex
```

The LaTeX build also works with a TeX distribution containing IEEEtran, TikZ,
xurl and the other declared packages. Main-file build PDFs remain in paper/report;
submission copies are the top-level PDFs. The report uses the preserved university
logo under `workshop_4/report/assets/`. Keep the repository structure intact.

The optional PowerPoint builder uses the Codex bundled `@oai/artifact-tool`,
its presentation validators and Windows Arial fonts. Set
`CODEX_RUNTIME_NODE_MODULES`, `CODEX_PRESENTATION_SKILL` and `CODEX_RUNTIME_PYTHON`
to the paths returned by the local workspace-dependencies tool, then execute
`scripts/final_project/build_presentations.mjs` with that runtime's Node. PDF
viewing copies use ReportLab through `render_pdf_copy.py`; the runtime exporter's
browser Worker requirement is not available in this Node environment. This build
dependency is separate from the Airflow/application runtime. Runtime validation
and intermediate renders are private build files, not extra submission artifacts.

## Scientific redesign — 30 November 2026

The current portrait poster adapts the user-supplied academic reference with a
dark header, teal accents and aligned panels. Its business-result figures read
the verified Gold batch used for the December demonstration. The editable slides adapt the supplied Green and White Modern Corporate Data
Analysis Presentation reference. The deck uses near-white backgrounds, pale
green panels, dark headings and paired footer rules. The original layouts are
recreated for the Oklahoma story with the project shield and verified charts.
Arial keeps text consistent with the local PowerPoint export.

Thirteen frozen Silver file hashes are checked before reproducing the rainfall
histogram and 1.5-IQR boxplots. Histogram bins have unequal widths and are categorical
frequency counts, not densities. Seasonal shaded bands are Q1–Q3 observed spread,
not uncertainty intervals. The IEEE paper includes processing architecture, seasonal
patterns, rainfall populations, the clipping experiment and a three-panel
figure captured from both dashboards. Panels (a) and (b) reuse the verified
business ranking and Cividis heatmap in `evidence/`. Panel (c) crops the quality
cards from `workshop_4/screenshots/final_delivery_20261128/governance_1080p.jpg`
at pixel bounds `(36, 553, 1854, 693)` (left, top, right, bottom). All three
panels use Gold batch `w4_integration_gold_20261128T152829`. The paper focuses
on numerical weather data and quality checks.

If ignored Silver exports are absent, use the existing offline
`scripts/workshop_3/restore_silver.py` reproduction procedure before preparing figures.
For Overleaf, preserve the `final_project/` and `workshop_4/report/assets/` relative
paths and select `final_project/poster/main.tex`, or copy its shared assets and adjust
the declared graphics paths. The superseded PowerPoint poster is preserved in
ignored local revision storage; the current submission uses the LaTeX poster PDF.
