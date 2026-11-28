"""Prepare report inputs and portable visual documentation from saved evidence.

Run with a Python environment containing Pillow. Compile report/main.tex separately,
then run again with --package to register the direct PDF/HTML submission files.
No network requests, data ingestion, commits or publication are performed.
"""
from __future__ import annotations

import base64
import argparse
import hashlib
import html
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W4 = ROOT / "workshop_4"
EVIDENCE = W4 / "evidence/final_delivery_20261128"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", action="store_true")
    args = parser.parse_args()
    from PIL import Image

    integration = json.loads((W4 / "evidence/integration_20261128/integration_20261128T152829.json").read_text())
    tests = json.loads((EVIDENCE / "tests_and_artifacts.json").read_text())
    assert integration["state"] == "success" and tests["failures"] == tests["errors"] == tests["skipped"] == 0
    values = {
        "SnapshotRows": integration["counts"]["snapshot_rows"],
        "UniqueRecords": integration["counts"]["unique_business_records"],
        "RepeatedRows": integration["counts"]["repeated_snapshot_rows"],
        "GovernanceRows": integration["dashboard_rows"]["governance"],
        "StoryRows": integration["dashboard_rows"]["storytelling"],
        "RunAudits": integration["dashboard_rows"]["ingestion_runs"],
        "TestsPassed": tests["tests_run"],
    }
    (W4 / "report/results.tex").write_text(
        "% Generated from saved integration and test receipts; do not edit counts.\n"
        + "".join("\\newcommand{\\%s}{%s}\n" % (key, format(value, ",")) for key, value in values.items())
        + "\\newcommand{\\GoldRun}{\\texttt{" + integration["gold"]["dag_run_id"].replace("_", "\\_") + "}}\n",
        encoding="utf-8",
    )
    screenshots = W4 / "screenshots/final_delivery_20261128"
    regions = json.loads((EVIDENCE / "screenshot_regions.json").read_text())
    crop_specs = [
        ("governance_full.jpg", "null-chart", "governance_quality.png"),
        ("storytelling_full.jpg", "station-chart", "station_context.png"),
    ]
    crops = []
    for source, region, target in crop_specs:
        rect = regions[region]
        box = (math.floor(rect["x"]), math.floor(rect["y"]), math.ceil(rect["x"] + rect["width"]), math.ceil(rect["y"] + rect["height"]))
        with Image.open(screenshots / source) as image:
            image.crop(box).save(W4 / "report/assets" / target)
        crops.append({"source": source, "region": region, "box": box, "target": target})
    with Image.open(screenshots / "airflow_gold_run.jpg") as image:
        box = (190, 235, 1870, 375)
        image.crop(box).save(W4 / "report/assets/airflow_run.png")
    crops.append({"source": "airflow_gold_run.jpg", "box": box, "target": "airflow_run.png"})
    (EVIDENCE / "report_crops.json").write_text(json.dumps(crops, indent=2) + "\n")

    titles = {
        "governance_full.jpg": "Governance dashboard â€” complete view",
        "storytelling_full.jpg": "Storytelling dashboard â€” complete view",
        "governance_1080p.jpg": "Governance â€” desktop overview",
        "storytelling_1080p.jpg": "Storytelling â€” desktop overview",
        "profile_station.jpg": "Unchanged classroom-style station profiling HTML",
        "airflow_dags.jpg": "Airflow DAG inventory",
        "airflow_gold.jpg": "Gold DAG tasks",
        "airflow_gold_run.jpg": "Successful current Gold execution",
        "airflow_bronze_runs.jpg": "Bronze run history",
        "airflow_silver_runs.jpg": "Silver run history",
    }
    def visual_document() -> str:
        branch_url = "https://github.com/KevMasMas/multi-hazard-weather-monitoring/blob/feat/workshop-4-analytics-dashboard/"
        profiles = (branch_url + "workshop_3/profiling/ghcn_station_quality.html", branch_url + "workshop_3/profiling/silver_source_quality.html")
        figures = ""
        for name, title in titles.items():
            data_url = "data:image/jpeg;base64," + base64.b64encode((screenshots / name).read_bytes()).decode("ascii")
            figures += f'<section><h2>{html.escape(title)}</h2><img loading="lazy" src="{data_url}" alt="{html.escape(title)}"><p>Original browser capture embedded in this file. Original resolution is preserved.</p></section>'
        return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Team 9 â€” Workshop 4 visual documentation</title>
<style>body{{margin:0;background:#f1f5f9;color:#172b42;font:16px/1.6 system-ui,sans-serif}}main{{max-width:1150px;margin:auto;padding:32px 20px}}header,section{{background:white;border:1px solid #d7e0eb;border-radius:10px;padding:24px;margin-bottom:22px}}h1,h2{{line-height:1.25;color:#1f4e79}}h1{{font-size:32px}}h2{{font-size:23px}}a{{color:#175b94}}img{{width:100%;height:auto;border:1px solid #d7e0eb}}code{{overflow-wrap:anywhere}}.note{{border-left:4px solid #d18b27;padding-left:16px}}@media print{{section{{break-inside:avoid}}}}</style></head><body><main>
<header><p>Universidad Distrital Â· Data Analysis Programming 2026-II Â· Team 9</p><h1>Workshop 4: visual documentation</h1><p>Kevin David Rincon Valencia â€” 20232020356<br>Pablo GarzÃ³n GÃ³mez â€” 20232020341</p><p>Evidence captured on 28 November 2026. Gold run: <code>{html.escape(integration['gold']['dag_run_id'])}</code>.</p>
<p>Two independent Dash apps: governance on port 8050 and storytelling on port 8051. Both browser interfaces refreshed to this same validated publication.</p>
<p>{values['GovernanceRows']} governance rows Â· {values['StoryRows']} storytelling rows Â· {values['RunAudits']} selected ingestion audit rows Â· {values['TestsPassed']} passing application tests, zero skips.</p>
<p class="note">Historical data and saved-capture replay. These dashboards do not forecast hazards. This publication contains NOAA/GHCN historical aggregates and recorded replay context. It does not calculate live-condition anomalies, county risk or a Compound Hazard Index. Narrative comparisons refer only to the recorded NOAA texts.</p></header>
<section><h2>HTML reports used in class</h2><p><a href="{profiles[0]}">Open station YData Profiling report</a> Â· <a href="{profiles[1]}">Open source-quality YData Profiling report</a></p><p>These unchanged Workshop 3 HTML reports describe their recorded Silver snapshots. They support exploratory quality review; they are not a new Gold run or replacements for the interactive Dash applications. The governance application provides the same reports through verified local links. The links above point to separate repository files and require network access and the reviewed changes to be pushed; the screenshots below are embedded and available offline.</p></section>
<section><h2>Integration evidence and interpretation</h2><p>Two Bronze executions, two Silver executions and one Gold execution succeeded (16 task instances). Gold includes <code>summarize_silver</code> followed by <code>publish_dashboard_context</code>. The integration script sequences the stages; an autonomous cross-DAG Silver-to-Gold trigger is not claimed. The replay accepted no new records; repeated database snapshot rows are deduplicated in Gold. No weather API calls were made.</p><p>Two technical invariant thresholds are configured (duplicate key fraction and structural compliance). Other operational thresholds remain explicitly unconfigured. Technical invariants do not imply meteorological acceptance thresholds.</p><p>Interactive filters and manual Refresh were exercised in the browser. Both desktop views had no page-level horizontal overflow and chart roots measured 320 pixels high. Original full-page captures are preserved below, including historical Airflow failures belonging to older runs.</p></section>
{figures}<footer><p>Review artifact prepared locally. No commit, push, tag or submission is performed by the packaging script.</p></footer></main></body></html>'''

    (W4 / "Workshop_4_Visual_Documentation.html").write_text(visual_document(), encoding="utf-8")
    if not args.package:
        return
    pdf = W4 / "Workshop_4_Dashboard_Implementation_Report.pdf"
    assert pdf.is_file(), "Compile and inspect the PDF before packaging."
    profile_registry = json.loads((ROOT / "config/workshop4_profiles.json").read_text())
    for record in profile_registry["reports"].values():
        assert sha(ROOT / record["path"]) == record["sha256"], "Registered HTML profile changed"
    visual_pdf = W4 / "Workshop_4_Visual_Documentation.pdf"
    assert visual_pdf.is_file(), "Generate and inspect the visual documentation PDF."
    artifacts = [pdf, visual_pdf, W4 / "Workshop_4_Visual_Documentation.html"]
    receipt = {"branch": "feat/workshop-4-analytics-dashboard", "base_commit": "a47e745f10533f03b8894726e481bc504fbc472d", "status": "Final Workshop 4 submission files; historical analytical scope documented", "uncommitted_changes": True, "personal_approval_recorded": False, "commit_push_tag_performed": False, "delivery_tag": "v1.0-workshop4", "gold_run_id": integration["gold"]["dag_run_id"], "compressed_files_allowed": False, "editable_sources": "workshop_4/report/", "artifacts": [{"path": str(path.relative_to(ROOT)).replace("\\", "/"), "bytes": path.stat().st_size, "sha256": sha(path)} for path in artifacts]}
    (ROOT / "deliveries/04-workshop-4/SUBMISSION_MANIFEST.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    for artifact in artifacts:
        print(artifact.relative_to(ROOT), artifact.stat().st_size, sha(artifact))


if __name__ == "__main__":
    main()
