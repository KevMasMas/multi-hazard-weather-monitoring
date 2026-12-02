"""Validate publication files against source facts and native chart data, offline."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

import pdfplumber
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "final_project"
NS = {"c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main(check_only=False):
    facts = json.loads((OUT / "evidence/publication_facts.json").read_text(encoding="utf-8"))
    for name, expected in facts["sources_sha256"].items():
        assert sha(ROOT / name) == expected, name
    raw = facts["frozen_silver_register"]
    assert sha(ROOT/raw["path"]) == raw["sha256"]
    register = json.loads((ROOT/raw["path"]).read_text(encoding="utf-8"))
    for name, expected in register["input_sha256"].items():
        assert sha(ROOT/name).lower() == expected.lower(), name
    assert raw["files_checked"] == 13 and raw["unique_source_keys"] == 19039
    assert sum(facts["rain_histogram"]["counts"]) == 390
    assert facts["rain_histogram"]["zero_days"] + facts["rain_histogram"]["positive_n"] == 1826
    assert facts["records"]["unique_business_records"] == sum(facts["records"]["source_counts"].values())
    clip = facts["clipping_experiment"]
    assert math.isclose(clip["reduction_percent"], 100*(clip["original_total_mm"]-clip["trial_total_mm"])/clip["original_total_mm"])
    timing = json.loads((OUT / "evidence/presentation_timing.json").read_text(encoding="utf-8"))
    planned_seconds = timing["planned_seconds"]
    for row in timing["slides"]:
        assert row["words_per_minute"] == timing["words_per_minute_by_speaker"][row["speaker"]]
        assert row["speech_seconds"] == math.ceil(
            row["english_script_words"] * 60 / row["words_per_minute"] / 5) * 5
        assert row["planned_seconds"] == row["speech_seconds"] + row["demo_and_transition_seconds"]
    assert sum(row["planned_seconds"] for row in timing["slides"]) == planned_seconds
    assert sum(timing["speaker_seconds"].values()) == planned_seconds
    assert timing["planned_seconds"] <= timing["limit_seconds"] == 600
    slide_count = len(timing["slides"])
    assert slide_count == 8
    business = json.loads((OUT / "evidence/business_dashboard_20261201/browser_review.json").read_text(encoding="utf-8"))
    assert business["batch_id"] == facts["main_run"]
    for item in business["screenshots"]:
        assert sha(ROOT / item["path"]) == item["sha256"]
    demo = business["prepared_demo"]
    static = json.loads((OUT / "evidence/business_static_demo/browser_review.json").read_text(encoding="utf-8"))
    assert static["batch_id"] == business["batch_id"]
    assert static["prepared_demo"] == demo
    assert timing["demo_mode"] == "static_captures"
    for item in static["screenshots"]:
        assert sha(ROOT / item["path"]) == item["sha256"]
    assert math.isclose(sum(demo["precipitation_mm_by_month"]), demo["total_mm"])
    assert math.isclose(demo["total_mm"] - demo["previous_year_same_months_mm"], demo["change_mm"])
    clip = facts["clipping_experiment"]
    expected_charts = {"Final_Presentation.pptx": [
        [[demo["previous_year_same_months_mm"], demo["total_mm"]]],
        [[round(clip["original_total_mm"], 1), round(clip["trial_total_mm"], 1)]],
    ]}
    expected_labels = [["Apr–Jun 2024", "Apr–Jun 2025"], ["Recorded values", "Clipping trial"]]
    pptx_checks = {}
    for filename, expected in expected_charts.items():
        with zipfile.ZipFile(OUT / filename) as archive:
            assert archive.testzip() is None
            names = archive.namelist()
            slides = sorted(name for name in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", name))
            charts = sorted(name for name in names if re.search(r"/charts/chart\d+\.xml$", name))
            books = [name for name in names if name.endswith(".xlsx")]
            assert len(slides) == slide_count
            for i, row in enumerate(timing["slides"], 1):
                slide = ET.fromstring(archive.read(f"ppt/slides/slide{i}.xml"))
                slide_text = [tag.text for tag in slide.findall(".//a:t", NS)]
                assert row["title"] in slide_text
                if i == 1:
                    assert any("2026-III" in (label or "") for label in slide_text)
            assert len(charts) == len(books) == len(expected)
            for index, chart_path in enumerate(charts):
                tree = ET.fromstring(archive.read(chart_path))
                actual = []
                for series in tree.findall(".//c:ser", NS):
                    values = [float(v.text) for v in series.findall("./c:val//c:pt/c:v", NS)]
                    categories = [v.text for v in series.findall("./c:cat//c:pt/c:v", NS)]
                    assert len(values) == len(categories)
                    assert categories == expected_labels[index]
                    actual.append(values)
                assert len(actual) == len(expected[index])
                for values, target in zip(actual, expected[index]):
                    assert len(values) == len(target)
                    assert all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-8) for a, b in zip(values, target))
            notes = "\n".join(archive.read(name).decode("utf-8", errors="replace")
                              for name in names if "/notesSlides/" in name and name.endswith(".xml"))
            assert "### Español" not in notes and "Good morning. We are" not in notes
            pptx_checks[filename] = dict(slides=len(slides), native_charts=len(charts),
                embedded_workbooks=len(books), chart_values_match_source=True,
                temporal_categories_unique_and_ordered=True, private_script_in_notes=False)
    pdf_checks = {}
    expected_pages = {"Final_IEEE_Paper.pdf": 4, "Final_Project_Report.pdf": 9,
                      "Final_Poster_A1.pdf": 1, "Final_Presentation.pdf": slide_count}
    for filename, count in expected_pages.items():
        reader = PdfReader(OUT / filename)
        assert len(reader.pages) == count, filename
        if filename != "Final_Presentation.pdf":
            assert "2026-III" in (reader.pages[0].extract_text() or ""), filename
        if filename == "Final_Poster_A1.pdf":
            page = reader.pages[0]
            assert math.isclose(float(page.mediabox.width),594/25.4*72,abs_tol=.02)
            assert math.isclose(float(page.mediabox.height),841/25.4*72,abs_tol=.02)
            assert len(page.extract_text()) > 3000
        if filename == "Final_IEEE_Paper.pdf":
            paper_text = "\n".join(page.extract_text() for page in reader.pages)
            assert "[?]" not in paper_text
            assert not re.search(r"\b(?:NLP|VADER|sentiment|natural language processing)\b", paper_text, re.I)
            assert sum(len(page.images) for page in reader.pages) == 3
            assert all(value in paper_text for value in ("19,039", "1,320", "675", "650.5", "271.7"))
        if filename == "Final_Project_Report.pdf":
            report_text = "\n".join(page.extract_text() for page in reader.pages)
            assert "[?]" not in report_text
            assert all(value in report_text for value in ("1,320", "675", "650.5", "271.7", "35.53%"))
            assert sum(len(page.images) for page in reader.pages) == 4
        image_copy = filename == "Final_Presentation.pdf"
        bounds = []
        with pdfplumber.open(OUT / filename) as pdf:
            for page in pdf.pages:
                words = page.extract_words()
                if not image_copy:
                    assert words
                    assert all(w["x0"] >= 0 and w["x1"] <= page.width+1 and w["top"] >= 0 and w["bottom"] <= page.height+1 for w in words)
                else:
                    assert page.images
                bounds.append(dict(width_pt=round(page.width, 2), height_pt=round(page.height, 2),
                                   text_words=len(words), raster_viewing_copy=image_copy))
        pdf_checks[filename] = dict(pages=count, pages_checked=bounds)
    assert (OUT / "paper/main.tex").read_text(encoding="utf-8").startswith("\\documentclass[conference]{IEEEtran}")
    for folder in ["paper", "report", "poster"]:
        assert not re.search(r"(?:Citation|Reference).*undefined|undefined references|Undefined control sequence", (OUT / folder / "main.log").read_text(encoding="utf-8", errors="replace"), re.I)
        assert "Overfull" not in (OUT / folder / "main.log").read_text(encoding="utf-8", errors="replace")
    # Verify the published release and the corrected working copies independently.
    w4_manifest = "deliveries/04-workshop-4/SUBMISSION_MANIFEST.json"
    previous = json.loads(subprocess.check_output(["git", "show", f"v1.0-workshop4:{w4_manifest}"], cwd=ROOT))
    for item in previous["artifacts"]:
        body = subprocess.check_output(["git", "show", f"v1.0-workshop4:{item['path']}"], cwd=ROOT)
        assert hashlib.sha256(body).hexdigest().upper() == item["sha256"]
    current_w4 = json.loads((ROOT / w4_manifest).read_text(encoding="utf-8"))
    for item in current_w4["artifacts"]:
        assert sha(ROOT / item["path"]) == item["sha256"]
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT).decode().split("\0")
    assert not any("Final_Defense_EN_ES" in name or name.endswith("PRESENTATION_GUIDE.md") for name in tracked)
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", "v1.0-workshop4"], cwd=ROOT).decode().splitlines()
    corrected_workshop_files = {
        "workshop_1/report/content.tex", "workshop_1/report/cover.tex", "workshop_1/report/Workshop_1_Report.pdf",
        "workshop_2/report/cover.tex", "workshop_2/report/main.tex", "workshop_2/report/Workshop_2_Report.pdf",
        "workshop_3/report/cover.tex", "workshop_3/report/main.tex",
        "workshop_3/Workshop_3_Pipeline_Improvements_and_Gold_Layer_Report.pdf",
        "workshop_4/report/cover.tex", *(item["path"] for item in current_w4["artifacts"]),
    }
    assert all(name in corrected_workshop_files for name in changed
               if name.startswith(("workshop_1/", "workshop_2/", "workshop_3/", "workshop_4/")))
    production_code_changed = any(name.startswith(("src/", "dashboard/", "sql/", "airflow/"))
                                  and Path(name).suffix in {".py", ".sql", ".css"} for name in changed)
    secrets = [r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", r"AKIA[0-9A-Z]{16}",
               r"gh[pousr]_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{50,}"]
    for name in tracked:
        if not name:
            continue
        assert Path(name).name != ".env"
        item = ROOT / name
        if item.is_file() and item.suffix in {".md", ".py", ".mjs", ".json", ".tex", ".yaml", ".yml", ".txt"}:
            body = item.read_text(encoding="utf-8", errors="replace")
            assert not any(re.search(pattern, body) for pattern in secrets), "Secret pattern in " + name
    subprocess.run(["git", "diff", "--check"], cwd=ROOT, check=True, capture_output=True)
    files = ["Final_IEEE_Paper.pdf", "Final_Poster_A1.pdf",
             "Final_Project_Report.pdf", "Final_Presentation.pptx", "Final_Presentation.pdf"]
    artifacts = [dict(path="final_project/"+name, bytes=(OUT/name).stat().st_size, sha256=sha(OUT/name)) for name in files]
    proof = dict(verified_at_utc=datetime.now(timezone.utc).isoformat(), artifacts=artifacts,
                 source_hashes_match=True, source_arithmetic_verified=True, pptx=pptx_checks,
                 business_dashboard_case=demo, business_screenshot_hashes_match=True,
                 pdf=pdf_checks, planned_presentation_seconds=planned_seconds, measured_rehearsal=False,
                 paper_format="IEEEtran conference, two columns", poster_format="A1 portrait, 594 × 841 mm; native LaTeX/vector PDF",
                 final_poster_render="Two-column research poster with a full-width business results strip; Cividis station calendar, matched-period rainfall comparison, boxplots and clipping trial",
                 w4_tagged_deliverables_verified=True, w4_working_copy_hashes_verified=True,
                 production_code_changed=production_code_changed,
                 weather_api_requests=0, private_study_material_outside_git=True,
                 native_powerpoint_execution_tested=False, pdf_viewing_copies="Slides: 192-dpi reviewed renders, editable PPTX. Poster/paper/report: searchable LaTeX PDFs with vector figures",
                 tests_claim_boundary="58 Workshop 4 tests and seven business calculation tests passed in the December 1 dashboard review; publication checks are separate",
                 secret_scan="Bounded private-key/AWS/GitHub patterns in unignored text; no .env; not exhaustive",
                 public_language="English", dependency_installation="Publication-only Matplotlib added; pip check passed",
                 all_final_pages_and_slides_rendered=True,
                 visual_review="Reviewed individual slides and poster; paper/report/private guide renders inspected separately")
    manifest = dict(branch="feat/final-project-delivery", baseline_commit="d71f2c71deb742f5453dd0beb563590d4ad676c3",
                    baseline_tag="v1.0-workshop4", delivery_tag="v1.0-final", uncommitted_changes=True,
                    release_operations_performed=False, compressed_files_required=False,
                    artifacts=artifacts, private_speaking_material_included=False,
                    scope="Publication package for the recorded historical prototype; see requirement/evidence matrix for unimplemented engineering capabilities")
    if not check_only:
        (OUT / "evidence/final_review.json").write_text(json.dumps(proof, indent=2)+"\n", encoding="utf-8")
        (ROOT / "deliveries/05-final-project/SUBMISSION_MANIFEST.json").write_text(
            json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(dict(artifacts=len(artifacts), paper_pages=expected_pages["Final_IEEE_Paper.pdf"],
                         report_pages=expected_pages["Final_Project_Report.pdf"],
                         slides=slide_count, poster_pages=1, native_charts=2, planned_seconds=planned_seconds,
                         previous_delivery_tag_verified=True, private_script_excluded=True)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="Keep the existing publication receipts.")
    main(check_only=parser.parse_args().check_only)
