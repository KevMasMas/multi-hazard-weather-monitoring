"""Build publication facts/figures from immutable workshop evidence, offline."""
from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "final_project"


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    source_paths = [
        "workshop_3/evidence/eda_20261124/distribution_review.csv",
        "workshop_3/evidence/eda_20261124/seasonal_review.csv",
        "workshop_3/evidence/eda_20261124/pearson.csv",
        "workshop_3/evidence/eda_20261124/spearman.csv",
        "workshop_3/evidence/eda_20261124/clipping_experiment.csv",
        "workshop_3/evidence/eda_20261124/quality_checks.csv",
        "workshop_3/evidence/incremental_replay.json",
        "workshop_3/evidence/incremental_restart.json",
        "workshop_4/evidence/integration_20261128/integration_20261128T152829.json",
        "workshop_4/evidence/clean_stack_20261128T172001/verification.json",
        "workshop_4/evidence/final_delivery_20261128/tests_and_artifacts.json",
        "workshop_1/samples/candidate_pairs/historical_wind_candidate_pairs.csv",
    ]
    integration = read_json(source_paths[8])
    clean = read_json(source_paths[9])
    tests = read_json(source_paths[10])
    assert integration["state"] == clean["state"] == "success"
    assert tests["tests_run"] == 58 and tests["failures"] == tests["errors"] == tests["skipped"] == 0
    distribution = rows(source_paths[0])
    seasonal = rows(source_paths[1])
    clipping = rows(source_paths[4])[0]
    pearson = rows(source_paths[2])
    spearman = rows(source_paths[3])
    for prefix in ["assets", "evidence", "paper", "report", "sources"]:
        (OUT / prefix).mkdir(parents=True, exist_ok=True)
    temperatures = {}
    for code in ["TMAX", "TMIN"]:
        selected = sorted([r for r in seasonal if r["element"] == code], key=lambda r: int(r["month"]))
        assert len(selected) == 12
        temperatures[code] = [round(float(r["mean"]), 6) for r in selected]
    rain_all = next(r for r in distribution if r["element"] == "PRCP" and r["population"] == "all_days")
    rain_positive = next(r for r in distribution if r["element"] == "PRCP" and r["population"] != "all_days")
    original, trial = float(clipping["original_total_mm"]), float(clipping["trial_total_mm"])
    loss = 100 * (original - trial) / original
    facts = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "study": {"state": "Oklahoma", "station": "USW00013967", "historical_years": "2021–2025", "station_days": 1826, "narrative_year": 2021},
        "records": integration["counts"],
        "gold_rows": integration["dashboard_rows"],
        "main_run": integration["gold"]["dag_run_id"],
        "tests": {"w4_cases": 58, "failures": 0, "errors": 0, "skipped": 0, "scope": "Recorded W4 application suite, not a sum across workshop suites"},
        "clean_run": clean["gold_run_id"],
        "clean_first_insertions": clean["fresh_database_ingestion_metrics"],
        "incremental": read_json(source_paths[6]),
        "monthly_temperature_means_degC": temperatures,
        "distribution": distribution,
        "rain": {"all_days": int(rain_all["n"]), "positive_days": int(rain_positive["n"]), "zero_fraction": float(rain_all["zero_fraction"]), "skewness": float(rain_all["skewness"]), "excess_kurtosis": float(rain_all["excess_kurtosis"]), "positive_iqr_flags": int(float(rain_positive["iqr_flags"])), "positive_zscore_flags": int(float(rain_positive["zscore_flags"])), "all_day_iqr": float(rain_all["iqr"]), "positive_iqr_upper_mm": float(rain_positive["iqr_upper"])},
        "correlation": {"TMAX_TMIN_pearson": float(next(r for r in pearson if r["event_type"] == "TMAX")["TMIN"]), "TMAX_TMIN_spearman": float(next(r for r in spearman if r["event_type"] == "TMAX")["TMIN"])},
        "clipping_experiment": {"original_total_mm": original, "trial_total_mm": trial, "reduction_percent": loss, "changed_measurements": int(clipping["changed_measurements"]), "applied": False},
        "quality_checks": rows(source_paths[5]),
        "candidate_pairs": {"historical_wind_rows": len(rows(source_paths[11])), "status": "Candidates only; no adjudicated ground-truth labels or precision/recall"},
        "sources_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest().upper() for name in source_paths},
        "weather_api_requests": 0,
    }
    import numpy as np
    import pandas as pd
    register = read_json("workshop_3/evidence/silver_review.json")
    frames = []
    for name, expected in register["input_sha256"].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest().lower() == expected.lower(), name
        frames.append(pd.read_parquet(ROOT/name).assign(_export=name))
    combined = pd.concat(frames, ignore_index=True)
    selected = combined.sort_values(["source", "source_key", "run_id", "_export"]).drop_duplicates(["source", "source_key"], keep="last")
    assert len(selected) == 19039
    station = selected[selected.source == "ghcn_daily"]
    rain = station.loc[station.event_type == "PRCP", "severity_value"].astype(float)
    assert len(rain) == 1826 and (rain == 0).sum() == 1436 and (rain > 0).sum() == 390
    assert abs(rain.sum()-original) < 1e-6
    edges = [0,1,5,10,20,40,80,180]
    hist, _ = np.histogram(rain[rain > 0], bins=edges)
    facts["rain_histogram"] = {"population":"Positive daily precipitation; USW00013967, 2021–2025", "bin_edges_mm":edges, "labels":["(0,1)","[1,5)","[5,10)","[10,20)","[20,40)","[40,80)","[80,180]"], "counts":[int(x) for x in hist], "positive_n":390, "zero_days":1436}
    assert int(sum(hist)) == 390
    facts["frozen_silver_register"] = {"path":"workshop_3/evidence/silver_review.json", "sha256":hashlib.sha256((ROOT/"workshop_3/evidence/silver_review.json").read_bytes()).hexdigest().upper(), "files_checked":len(frames), "snapshot_rows":len(combined), "unique_source_keys":len(selected)}
    (OUT / "evidence/publication_facts.json").write_text(json.dumps(facts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 14, "axes.spines.top": False, "axes.spines.right": False, "axes.labelcolor": "#18364C", "text.color": "#18364C", "axes.titleweight": "bold", "figure.facecolor": "white"})
    def save(fig, name):
        fig.savefig(OUT / "assets" / (name + ".pdf"), bbox_inches="tight")
        fig.savefig(OUT / "assets" / (name + ".png"), dpi=220, bbox_inches="tight")
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 3.2), layout="constrained")
    months = list(range(1, 13))
    for code, color in [("TMAX", "#0072B2"), ("TMIN", "#D17A00")]:
        group = sorted([r for r in seasonal if r["element"] == code], key=lambda r:int(r["month"]))
        ax.fill_between(months, [float(r["q1"]) for r in group], [float(r["q3"]) for r in group], color=color, alpha=.14, linewidth=0)
        ax.plot(months, temperatures[code], "o-", color=color, label=code+" mean", linewidth=2, markersize=4)
    ax.set(xticks=months, xticklabels=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], ylabel="Temperature (°C)", xlabel="Calendar month (2021–2025 pooled)")
    ax.legend(frameon=False, ncols=2)
    ax.grid(axis="y", alpha=.15)
    save(fig, "seasonal_temperature")

    fig, ax = plt.subplots(figsize=(6.5, 3.2), layout="constrained")
    bars = ax.bar(["Recorded total", "P5–P95 clipping trial"], [original, trial], color=["#0072B2", "#D17A00"], width=.55)
    ax.bar_label(bars, fmt="%.1f", padding=5)
    ax.set(ylabel="Sum of daily precipitation (mm)", ylim=(0, original * 1.2))
    ax.text(.98, .92, f"{loss:.1f}% reduction\nTrial not applied", ha="right", va="top", transform=ax.transAxes, color="#9E4D18")
    save(fig, "clipping_consequence")

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3), layout="constrained")
    axes[0].bar(["Zero", "Positive"], [1826-int(rain_positive["n"]), int(rain_positive["n"])], color=["#8696A6", "#0072B2"])
    axes[0].set(ylabel="Daily station observations", title="All recorded days")
    axes[1].bar(["IQR", "|Z| > 3"], [int(float(rain_positive["iqr_flags"])), int(float(rain_positive["zscore_flags"]))], color=["#0072B2", "#D17A00"])
    axes[1].set(ylabel="Flagged measurements", title="Positive rain only (n = 390)")
    save(fig, "precipitation_review")
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3), layout="constrained", gridspec_kw={"width_ratios":[1.7,1]})
    labels = facts["rain_histogram"]["labels"]
    bars = axes[0].bar(range(len(hist)), hist, color="#0072B2", width=.8)
    axes[0].bar_label(bars, padding=3, fontsize=14)
    axes[0].set(xticks=range(len(hist)), xticklabels=labels, ylabel="Recorded days", xlabel="Daily precipitation bins (mm)", title="Positive-rain days (n = 390)")
    axes[0].set_ylim(0, max(hist)*1.30)
    axes[0].set_title("Positive-rain days (n = 390)", fontsize=13, pad=10)
    axes[0].tick_params(axis="x", rotation=45, labelsize=13)
    boxes = axes[1].boxplot([rain, rain[rain > 0]], tick_labels=["All days", "Positive"], widths=.5, patch_artist=True,
        flierprops={"marker":".", "markersize":3, "alpha":.55, "markeredgecolor":"#0072B2"}, medianprops={"color":"#D17A00", "linewidth":1.8})
    for box in boxes["boxes"]:box.set(facecolor="#DDEBF3", edgecolor="#0072B2")
    axes[1].set(ylabel="Rain (mm)")
    axes[1].set_title("1.5-IQR boxplots", fontsize=13, pad=10)
    axes[1].grid(axis="y", alpha=.12)
    save(fig, "rainfall_distribution")
    print(json.dumps({"station_days": 1826, "rain_zero_percent": round(100*float(rain_all["zero_fraction"]), 2), "clipping_reduction_percent": round(loss, 2), "historical_candidates": facts["candidate_pairs"]["historical_wind_rows"]}))


if __name__ == "__main__":
    main()
