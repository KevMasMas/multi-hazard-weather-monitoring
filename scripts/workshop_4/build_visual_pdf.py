"""Create direct visual-documentation PDF from original W4 browser evidence."""
from pathlib import Path
import json

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[2]
W4 = ROOT / "workshop_4"
IMAGES = W4 / "screenshots/weather_20261202"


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
        pdf.drawString(margin, 25, "Team 9 | Data Analysis Programming 2026-III | 2 December 2026")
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
        "Both Dash apps display the weather summaries from that recorded Gold batch.",
    ], height - 96)
    screenshot("governance_1080p.jpg", height - 159, 260, "Governance overview: coverage, unique records and quality checks.")
    screenshot("storytelling_1080p.jpg", height - 457, 260, "Storytelling overview: NOAA reports and Will Rogers station measurements.")
    pdf.showPage()
    heading("Governance dashboard", "Full browser capture | technical audience | historical data and recorded processing context")
    screenshot("governance_full.jpg", height - 94, height - 154, "Source: governance_full.jpg. Detailed metric meanings are documented in the implementation report.")
    pdf.showPage()
    heading("Storytelling dashboard", "Full browser capture | functional audience | source coverage and analytical limitations")
    screenshot("storytelling_full.jpg", height - 94, height - 154, "Source: storytelling_full.jpg. Station measurements do not represent all Oklahoma counties.")
    pdf.showPage()
    pdf.save()
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
