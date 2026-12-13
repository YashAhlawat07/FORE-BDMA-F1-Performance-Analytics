"""
Phase 4 (BP5) Chart Generator
-----------------------------
Generates all 6 recommended BP5 charts directly from verified JSON outputs
in project/documentation/phase-4/outputs/.
"""

import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = r"c:\Users\yasha\DBMS-Individual-Assignment-1\project\documentation\phase-4"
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


def load_res(fn):
    with open(os.path.join(OUT_DIR, fn), "r", encoding="utf-8") as f:
        return json.load(f)["results"]


def main():
    q1 = load_res("BP5_Q1_circuit_characteristics.json")
    q2 = load_res("BP5_Q2_circuit_type_race_outcomes.json")
    q3 = load_res("BP5_Q3_circuit_type_position_changes.json")
    q4a = load_res("BP5_Q4A_track_length_bands.json")
    q4b = load_res("BP5_Q4B_turn_count_bands.json")

    types = [r["circuitType"] for r in q1]
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

    # 1. Number of races by circuit type
    fig, ax = plt.subplots(figsize=(8, 4.5))
    races_cnt = [r["racesCount"] for r in q1]
    bars = ax.bar(types, races_cnt, color=colors)
    ax.set_title("BP5 (Query BP5_Q1): Number of Grands Prix by Circuit Type (2015–2026)", fontweight="bold")
    ax.set_xlabel("Circuit Type")
    ax.set_ylabel("Number of Races (total = 256)")
    ax.set_ylim(0, max(races_cnt) * 1.18)
    for b, r in zip(bars, q1):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 4, f"{r['racesCount']} races\n({r['uniqueCircuits']} circuits)", ha="center", va="bottom", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp5_1_races_by_circuit_type.png"))
    plt.close(fig)

    # 2. Average finishing position by circuit type
    fig, ax = plt.subplots(figsize=(8, 4.5))
    t2 = [r["circuitType"] for r in q2]
    avg_fin = [r["avgFinishPos"] for r in q2]
    bars = ax.bar(t2, avg_fin, color=colors)
    ax.set_title("BP5 (Query BP5_Q2): Average Classified Finish Position by Circuit Type (2015–2026)", fontweight="bold")
    ax.set_xlabel("Circuit Type")
    ax.set_ylabel("Average Classified Finish Position")
    ax.set_ylim(0, 11.5)
    for b, r in zip(bars, q2):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.2, f"{r['avgFinishPos']:.2f}\n(n={r['classifiedFinishes']})", ha="center", va="bottom", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp5_2_avg_finish_by_circuit_type.png"))
    plt.close(fig)

    # 3. Podium rate & Non-classified rate by circuit type
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    x = range(len(t2))
    pod = [r["podiumRateOfStartsPct"] for r in q2]
    nc = [r["nonClassifiedRateOfEntriesPct"] for r in q2]
    b1 = ax.bar([i - 0.18 for i in x], pod, width=0.35, color="#2ca02c", label="Podium Rate (% of starts)")
    b2 = ax.bar([i + 0.18 for i in x], nc, width=0.35, color="#d62728", label="Non-Classified Rate (% of entries)")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{r['circuitType']}\n(n={r['totalEntries']})" for r in q2])
    ax.set_title("BP5 (Query BP5_Q2): Podium Rate & Non-Classified Rate by Circuit Type (2015–2026)", fontweight="bold")
    ax.set_ylabel("Percentage (%)")
    ax.set_ylim(0, 22)
    for b in b1:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.3, f"{b.get_height():.2f}%", ha="center", fontsize=8.5)
    for b in b2:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.3, f"{b.get_height():.2f}%", ha="center", fontsize=8.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp5_3_podium_and_nc_rate_by_circuit_type.png"))
    plt.close(fig)

    # 4. Average and median positions gained by circuit type
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    t3 = [r["circuitType"] for r in q3]
    x = range(len(t3))
    avg_g = [r["avgPositionsGained"] for r in q3]
    med_g = [r["medianPositionsGained"] for r in q3]
    b1 = ax.bar([i - 0.18 for i in x], avg_g, width=0.35, color="#1f77b4", label="Mean Positions Gained")
    b2 = ax.bar([i + 0.18 for i in x], med_g, width=0.35, color="#17becf", label="Median Positions Gained")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{r['circuitType']}\n(n={r['sampleSize']})" for r in q3])
    ax.set_title("BP5 (Query BP5_Q3): Net Positions Gained by Circuit Type (2015–2026)", fontweight="bold")
    ax.set_ylabel("Positions Gained (Grid - Finish)")
    ax.set_ylim(0, 1.5)
    for b in b1:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.03, f"{b.get_height():.3f}", ha="center", fontsize=8.5)
    for b in b2:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.03, f"{b.get_height():.1f}", ha="center", fontsize=8.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp5_4_positions_gained_by_circuit_type.png"))
    plt.close(fig)

    # 5. Track length bands vs avg positions gained
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    lb = [f"{r['lengthBand']}\n({r['racesCount']} races, n={r['validMoveCount']})" for r in q4a]
    lg = [r["avgPositionsGained"] for r in q4a]
    bars = ax.bar(lb, lg, color=["#1f77b4", "#ff7f0e", "#2ca02c"])
    ax.set_title("BP5 (Query BP5_Q4A): Track Length Bands vs. Avg Positions Gained (2015–2026)", fontweight="bold")
    ax.set_ylabel("Average Positions Gained (Grid - Finish)")
    ax.set_ylim(0, 1.35)
    for b, v in zip(bars, lg):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.025, f"{v:.3f}", ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp5_5_track_length_vs_positions_gained.png"))
    plt.close(fig)

    # 6. Turn count bands vs avg positions gained
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    tb = [f"{r['turnsBand']}\n({r['racesCount']} races, n={r['validMoveCount']})" for r in q4b]
    tg = [r["avgPositionsGained"] for r in q4b]
    bars = ax.bar(tb, tg, color=["#1f77b4", "#ff7f0e", "#2ca02c"])
    ax.set_title("BP5 (Query BP5_Q4B): Turn Count Bands vs. Avg Positions Gained (2015–2026)", fontweight="bold")
    ax.set_ylabel("Average Positions Gained (Grid - Finish)")
    ax.set_ylim(0, 1.35)
    for b, v in zip(bars, tg):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.025, f"{v:.3f}", ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "bp5_6_turns_vs_positions_gained.png"))
    plt.close(fig)

    print("Generated 6 BP5 charts in", CHART_DIR)


if __name__ == "__main__":
    main()
