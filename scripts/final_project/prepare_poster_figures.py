"""Render vector poster figures from the verified historical Gold publication."""
from calendar import month_abbr
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from dashboard.analytics import station_month_grid, station_period_comparison
from dashboard.data import create_store


def main():
    out = ROOT / "final_project"
    evidence = out / "evidence/business_dashboard_20261201/browser_review.json"
    review = json.loads(evidence.read_text(encoding="utf-8"))
    store = create_store()
    if not store.refresh() or store.snapshot.batch_id != review["batch_id"]:
        raise ValueError("Load the saved Gold batch referenced in the browser review.")
    story = store.snapshot.frame("storytelling")
    demo = review["prepared_demo"]
    start, end = demo["period"]
    comparison = station_period_comparison(story, start, end, "PRCP")
    amounts = [comparison["reference"], comparison["current"]]
    assert comparison["status"] == "ok"
    assert [round(value, 1) for value in amounts] == [
        demo["previous_year_same_months_mm"], demo["total_mm"],
    ]
    assert comparison["current_observed_days"] == comparison["reference_observed_days"] == 91

    plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans",
                         "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42})
    station = story[story.source == "ghcn_daily"]
    grid = station_month_grid(story, station.period.min(), station.period.max(), "PRCP")
    assert grid.shape == (5, 12)
    assert [round(grid.loc[2025, month], 1) for month in (4, 5, 6)] == demo["precipitation_mm_by_month"]
    fig, ax = plt.subplots(figsize=(7.2, 3.05), layout="constrained")
    cmap = matplotlib.colormaps["cividis"].with_extremes(bad="#E6EBEE")
    heat = ax.pcolormesh([x - .5 for x in range(13)],
                         [y - .5 for y in range(len(grid.index) + 1)],
                         grid.to_numpy(), cmap=cmap, vmin=0,
                         edgecolors="#F8FAFB", linewidth=.3)
    ax.invert_yaxis()
    ax.set(xticks=range(12), xticklabels=list(month_abbr)[1:],
           yticks=range(len(grid.index)), yticklabels=grid.index)
    ax.tick_params(axis="x", labelsize=10)
    ax.add_patch(Rectangle((2.5, list(grid.index).index(2025)-.5), 3, 1,
                           fill=False, edgecolor="white", linewidth=2.5, clip_on=False))
    fig.colorbar(heat, ax=ax, label="Monthly precipitation (mm)")
    fig.savefig(out / "assets/poster_station_calendar.pdf")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 3.05), layout="constrained")
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#E0E9ED")
    bars = ax.barh(["Apr–Jun 2024", "Apr–Jun 2025"], amounts,
                   color=["#65788A", "#007A7A"], height=.58)
    ax.bar_label(bars, fmt="%.1f", padding=6, fontsize=14)
    ax.invert_yaxis()
    ax.set(xlim=(0, 750), xlabel="Measured precipitation (mm)")
    fig.savefig(out / "assets/poster_rain_comparison.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
