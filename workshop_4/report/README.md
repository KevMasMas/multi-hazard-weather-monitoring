# Editable Workshop 4 report

Compile `main.tex` with pdfLaTeX/XeLaTeX or Tectonic. All inputs and assets are
relative. Sources remain as individual files under this directory for GitHub
and Overleaf; no compressed submission is required or allowed. The cover follows
the team's prior workshop style. Report figures crop original browser screenshots.

`results.tex` and screenshot crops are generated from saved receipts by
`scripts/workshop_4/build_delivery.py` (Pillow required). Compile and visually
inspect all report pages; copy `report/main.pdf` to the delivery PDF path.
`scripts/workshop_4/build_visual_pdf.py` creates the separate visual-documentation
PDF using ReportLab. Inspect its pages, then run `build_delivery.py --package`
to register the three direct PDF/HTML files and their hashes. This command no
longer creates archives. The HTML embeds its screenshots and opens directly;
links to separate GitHub profiling files require network access. These scripts
do not run Airflow or call weather APIs.
