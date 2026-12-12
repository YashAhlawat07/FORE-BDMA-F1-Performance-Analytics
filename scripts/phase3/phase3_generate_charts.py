"""
Phase 3 Chart Generator
-----------------------
Reads verified JSON outputs from project/documentation/phase-3/outputs/
and generates clean charts in project/documentation/phase-3/charts/.
"""

import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = r"c:\Users\yasha\DBMS-Individual-Assignment-1\project\documentation\phase-3"
OUT_DIR = os.path.join(ROOT, "outputs")
CHART_DIR = os.path.join(ROOT, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def load_res(name):
    with open(os.path.join(OUT_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)["results"]


def main():
    # 1. BP1: Driver Points Leaderboard (Top 12)
    bp1_q1 = load_res("BP1_Q1_driver_leaderboard.json")[:12]
    bp1_q1_rev = list(reversed(bp1_q1))
    names = [r["driverName"] for r in bp1_q1_rev]
    pts = [r["totalGPPoints"] for r in bp1_q1_rev]
    pps = [r["pointsPerStart"] for r in bp1_q1_rev]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5), sharey=True)
    ax1.barh(names, pts, color="#1f77b4")
    ax1.set_title("Total Grand Prix Points (2015–2026)")
    ax1.set_xlabel("Points")
    for i, v in enumerate(pts):
        ax1.text(v + 40, i, f"{v:,.1f}", va="center", fontsize=8)
    ax1.set_xlim(0, max(pts) * 1.18)

    ax2.barh(names, pps, color="#ff7f0e")
    ax2.set_title("Points per Race Start (2015–2026)")
    ax2.set_xlabel("Points / Start")
    for i, v in enumerate(pps):
        ax2.text(v + 0.2, i, f"{v:.2f}", va="center", fontsize=8)
    ax2.set_xlim(0, max(pps) * 1.18)

    fig.suptitle("BP1 (Query BP1_Q1): Top 12 Drivers — Total GP Points & Points per Start (2015–2026)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp1_driver_points_and_efficiency.png"))
    plt.close(fig)

    # 2. BP1: Season-by-Season Points per Start (Top 6 Drivers)
    bp1_q3 = load_res("BP1_Q3_driver_season_trends_top6.json")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    drivers_list = sorted(set(r["driverName"] for r in bp1_q3))
    for drv in drivers_list:
        rows = sorted([r for r in bp1_q3 if r["driverName"] == drv], key=lambda x: x["year"])
        ax.plot([r["year"] for r in rows], [r["pointsPerStart"] for r in rows], marker="o", linewidth=2, label=drv)
    ax.set_title("BP1 (Query BP1_Q3): Season-Wise Points per Start — Selected Top Drivers (2015–2026)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Season (Year)")
    ax.set_ylabel("GP Points per Start")
    ax.set_xticks(range(2015, 2027))
    ax.legend(loc="upper left", ncol=2, fontsize=8.5)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp1_driver_season_trends.png"))
    plt.close(fig)

    # 3. BP2: Constructor Leaderboard + Top 4 Season Trends
    bp2_q1 = load_res("BP2_Q1_constructor_leaderboard.json")[:10]
    bp2_q1_rev = list(reversed(bp2_q1))
    bp2_q2 = load_res("BP2_Q2_constructor_season_trends.json")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5))
    c_names = [r["constructorName"] for r in bp2_q1_rev]
    c_pts = [r["totalGPPoints"] for r in bp2_q1_rev]
    ax1.barh(c_names, c_pts, color="#2ca02c")
    ax1.set_title("Top 10 Constructors: Total GP Points (2015–2026)")
    ax1.set_xlabel("Total GP Points")
    for i, v in enumerate(c_pts):
        ax1.text(v + 80, i, f"{v:,.0f}", va="center", fontsize=8)
    ax1.set_xlim(0, max(c_pts) * 1.18)

    for cid, cname, col in [
        ("mercedes", "Mercedes", "#00D2BE"),
        ("red-bull", "Red Bull", "#1E41FF"),
        ("ferrari", "Ferrari", "#DC0000"),
        ("mclaren", "McLaren", "#FF8700"),
    ]:
        rows = sorted([r for r in bp2_q2 if r["constructorId"] == cid], key=lambda x: x["year"])
        ax2.plot([r["year"] for r in rows], [r["pointsPerRace"] for r in rows], marker="o", linewidth=2, color=col, label=cname)
    ax2.set_title("Top 4 Constructors: Points per Race by Season")
    ax2.set_xlabel("Season (Year)")
    ax2.set_ylabel("GP Points per Race")
    ax2.set_xticks(range(2015, 2027, 2))
    ax2.legend(fontsize=8.5)

    fig.suptitle("BP2 (Queries BP2_Q1 & BP2_Q2): Constructor Competitiveness (2015–2026)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp2_constructor_points_and_trends.png"))
    plt.close(fig)

    # 4. BP3: Grid Position vs Avg Finish & Podium Rate + Driver Conversion
    bp3_q3 = load_res("BP3_Q3_grid_vs_finish_by_slot.json")
    bp3_q1 = load_res("BP3_Q1_driver_conversion_min50.json")
    top_gain = bp3_q1[:6]
    bot_gain = bp3_q1[-6:]
    conv_show = list(reversed(bot_gain)) + list(reversed(top_gain))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5))
    slots = [r["gridPosition"] for r in bp3_q3]
    avg_fin = [r["avgFinishPos"] for r in bp3_q3]
    pod_rate = [r["podiumRatePct"] for r in bp3_q3]

    ax1.plot(slots, avg_fin, marker="o", color="#1f77b4", label="Avg Classified Finish")
    ax1.plot(slots, slots, linestyle="--", color="gray", alpha=0.7, label="Break-even (Finish = Grid)")
    ax1.set_title("Grid Position vs. Average Finish (2015–2026)")
    ax1.set_xlabel("Starting Grid Position")
    ax1.set_ylabel("Average Classified Finish Position")
    ax1.set_xticks(range(1, 21, 2))
    ax1.legend(fontsize=8.5)

    d_names = [r["driverName"] for r in conv_show]
    d_gains = [r["avgPositionsGained"] for r in conv_show]
    colors = ["#d62728" if g < 0 else "#2ca02c" for g in d_gains]
    ax2.barh(d_names, d_gains, color=colors)
    ax2.axvline(0, color="black", linewidth=0.8)
    ax2.set_title("Top & Bottom Drivers: Avg Positions Gained (min 50 starts)")
    ax2.set_xlabel("Avg Positions Gained (Grid - Finish)")

    fig.suptitle("BP3 (Queries BP3_Q1 & BP3_Q3): Qualifying-to-Race Conversion (2015–2026)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp3_grid_vs_finish_and_conversion.png"))
    plt.close(fig)

    # 5. BP4: Constructor Pit-Lane Median (<= 60s) & Sensitivity (All-Stops Mean vs Median)
    bp4_q1 = load_res("BP4_Q1_constructor_pit_primary_le60s.json")
    bp4_q1_major = [r for r in bp4_q1 if r["stopCount"] >= 100][:12]
    bp4_q1_rev = list(reversed(bp4_q1_major))
    bp4_q2_map = {r["constructorId"]: r for r in load_res("BP4_Q2_constructor_pit_sensitivity_all.json")}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5), sharey=True)
    p_names = [r["constructorName"] for r in bp4_q1_rev]
    p_med = [r["medianSec"] for r in bp4_q1_rev]
    p_all_mean = [bp4_q2_map[r["constructorId"]]["allMeanSec"] for r in bp4_q1_rev]
    p_all_med = [bp4_q2_map[r["constructorId"]]["allMedianSec"] for r in bp4_q1_rev]

    ax1.barh(p_names, p_med, color="#17becf")
    ax1.set_title("Primary (<= 60s): Median Pit-Lane Time")
    ax1.set_xlabel("Seconds (pit-lane elapsed)")
    ax1.set_xlim(20, max(p_med) + 2)
    for i, v in enumerate(p_med):
        ax1.text(v + 0.1, i, f"{v:.2f}s", va="center", fontsize=8)

    y_idx = range(len(p_names))
    ax2.barh([y - 0.18 for y in y_idx], p_all_med, height=0.35, color="#17becf", label="All-Stops Median")
    ax2.barh([y + 0.18 for y in y_idx], p_all_mean, height=0.35, color="#d62728", alpha=0.8, label="All-Stops Mean (Skewed)")
    ax2.set_title("Sensitivity (All Stops): Median vs. Mean")
    ax2.set_xlabel("Seconds (pit-lane elapsed)")
    ax2.legend(fontsize=8.5)

    fig.suptitle("BP4 (Queries BP4_Q1 & BP4_Q2): Constructor Pit-Lane Efficiency (2015–2026, >=100 stops)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp4_constructor_pit_median_vs_mean.png"))
    plt.close(fig)

    # 6. BP4: Season-Wise Pit-Stop Trends
    bp4_q3 = load_res("BP4_Q3_pit_season_trends.json")
    years = [r["year"] for r in bp4_q3]
    med_s = [r["primaryMedianSec"] for r in bp4_q3]
    gt60_pct = [r["gt60sPct"] for r in bp4_q3]

    fig, ax1 = plt.subplots(figsize=(11, 5))
    ax1.plot(years, med_s, marker="o", color="#1f77b4", linewidth=2, label="Primary Median Pit-Lane Time (<=60s)")
    ax1.set_xlabel("Season (Year)")
    ax1.set_ylabel("Median Pit-Lane Time (seconds)", color="#1f77b4")
    ax1.set_xticks(years)
    ax1.set_ylim(21, 26)

    ax2 = ax1.twinx()
    ax2.bar(years, gt60_pct, alpha=0.3, color="#ff7f0e", label="% of Stops > 60s")
    ax2.set_ylabel("% of Recorded Stops > 60s", color="#ff7f0e")

    fig.suptitle("BP4 (Query BP4_Q3): Season-Wise Pit-Lane Median Time & Long-Stop (>60s) Share (2015–2026)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp4_pit_season_trends.png"))
    plt.close(fig)

    print("Generated 6 charts in", CHART_DIR)


if __name__ == "__main__":
    main()
