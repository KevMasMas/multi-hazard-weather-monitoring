"""Create direct visual-documentation PDF from original W4 browser evidence."""
from pathlib import Path
import json

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[2]
W4 = ROOT / "workshop_4"
IMAGES = W4 / "screenshots/final_delivery_20261128"


def main():
    receipt = json.loads((W4 / "evidence/integration_20261128/integration_20261128T152829.json").read_text())
    assert receipt["state"] == "success"
    output = W4 / "Workshop_4_Visual_Documentation.pdf"
    pdf = canvas.Canvas(str(output), pagesize=A4)
    pdf.setTitle("Workshop 4 - Visual Documentation - Team 9")
    pdf.setAuthor("Kevin David Rincon Valencia; Pablo Garzon Gomez")
    width, height = A4
    margin = 44
    page = 0

    def heading(title, subtitle):
        nonlocal page
        page += 1
        pdf.setFillColor(colors.HexColor("#1F4E79"))
        pdf.setFont("Helvetica-Bold", 17)
        pdf.drawString(margin, height - 48, title)
        pdf.setFillColor(colors.HexColor("#34465B"))
        pdf.setFont("Helvetica", 9)
        pdf.drawString(margin, height - 65, subtitle)
        pdf.setStrokeColor(colors.HexColor("#CAD6E3"))
        pdf.line(margin, height - 76, width - margin, height - 76)
        pdf.setFont("Helvetica", 8)
        pdf.drawString(margin, 25, "Team 9 | Data Analysis Programming 2026-III | 28 November 2026")
        pdf.drawRightString(width - margin, 25, str(page))

    def lines(text, y, size=9):
        pdf.setFont("Helvetica", size)
        pdf.setFillColor(colors.HexColor("#172B42"))
        for line in text:
            pdf.drawString(margin, y, line)
            y -= 13
        return y

    def screenshot(name, top, box_height, caption):
        image = ImageReader(str(IMAGES / name))
        iw, ih = image.getSize()
        scale = min((width - 2 * margin) / iw, box_height / ih)
        dw, dh = iw * scale, ih * scale
        pdf.drawImage(image, (width - dw) / 2, top - dh, width=dw, height=dh)
        pdf.setFont("Helvetica", 8)
        pdf.drawString(margin, top - dh - 14, caption)

    heading("Workshop 4: Visual Documentation", "Multi-Hazard Weather Impact Monitoring - Oklahoma")
    lines([
        "Kevin David Rincon Valencia - 20232020356 | Pablo Garzon Gomez - 20232020341",
        "Actual browser evidence. Historical saved captures; no weather forecasts or live API calls.",
        "Gold run: " + receipt["gold"]["dag_run_id"],
        "Both independent Dash apps refreshed to that same verified Gold publication.",
    ], height - 96)
    screenshot("governance_1080p.jpg", height - 159, 260, "Governance overview - port 8050. Original resolution is retained for zoom.")
    screenshot("storytelling_1080p.jpg", height - 457, 260, "Storytelling overview - port 8051. Full views follow on the next pages.")
    pdf.showPage()
    heading("Governance dashboard", "Full browser capture | technical audience | historical data and recorded processing context")
    screenshot("governance_full.jpg", height - 94, height - 154, "Source: governance_full.jpg. Detailed metric meanings are documented in the implementation report.")
    pdf.showPage()
    heading("Storytelling dashboard", "Full browser capture | functional audience | source coverage and analytical limitations")
    screenshot("storytelling_full.jpg", height - 94, height - 154, "Source: storytelling_full.jpg. Station measurements do not represent all Oklahoma counties.")
    pdf.showPage()
    heading("Pipeline execution evidence", "Two Bronze runs, two Silver runs and one two-task Gold run succeeded; 16 successful task instances.")
    screenshot("airflow_gold_run.jpg", height - 97, 185, "Current Gold run is successful. Earlier failures in the history are separate historical runs.")
    screenshot("airflow_bronze_runs.jpg", height - 315, 185, "Bronze replay of registered NOAA/GHCN captures; no new weather requests.")
    screenshot("airflow_silver_runs.jpg", height - 533, 185, "Silver executions succeeded. Repeated rows were unchanged; they are not new physical events.")
    pdf.showPage()
    heading("HTML profiling and Gold tasks", "Supporting classroom-style EDA reports remain separate, unchanged files in the repository.")
    screenshot("profile_station.jpg", height - 98, 245, "Actual station profiling HTML opened through governance: /profiles/station.")
    screenshot("airflow_gold.jpg", height - 377, 245, "Gold dependency: summarize_silver followed by publish_dashboard_context.")
    lines([
        "Verification: 58 app tests passed; a separate fresh-volume pipeline rehearsal also succeeded.",
        "Original full-resolution captures and the second profiling HTML remain in the repository.",
        "Historical scope: source aggregates and one station; no live anomalies, county risk or CHI.",
        "Traceability: recorded run identifiers, file hashes and screenshots. No compressed file is required.",
    ], 143, 8.5)
    pdf.save()
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
