"""Create a high-resolution PDF copy of the exact rendered editable deck.

Artifact Tool's PDF exporter requires a browser Worker unavailable in this local
Node runtime. PPTX retains native charts/text; this PDF is a 192-dpi visual copy.
"""
import argparse
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("render_folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("width_px", type=float)
    parser.add_argument("height_px", type=float)
    args = parser.parse_args()
    images = sorted(args.render_folder.glob("slide-*.png"))
    assert images
    width, height = args.width_px * .75, args.height_px * .75
    pdf = canvas.Canvas(str(args.output), pagesize=(width, height))
    pdf.setTitle(args.output.stem.replace("_", " "))
    pdf.setAuthor("Kevin David Rincon Valencia; Pablo Garzon Gomez")
    for image in images:
        pdf.drawImage(ImageReader(str(image)), 0, 0, width=width, height=height)
        pdf.showPage()
    pdf.save()
    print(str(args.output) + ": exact rendered visual copy; native editability is in PPTX")


if __name__ == "__main__":
    main()
