"""Chart (12-04 ~6:55 AM): the team model starts using the notebook once its lines are standardized.

Tuning-job scores (16 tuning jobs carved out of the 204 training jobs) every 1,000 decision steps, from the training
logs on Hamilton, read into team_memory_curves.txt as 'job step:minutes_ago:a_day_ago ...'. All on the 240 jobs with the
final recipe. Jobs: 88649 no memory; 88760 notebook + 24 face slots; 88765 + places from the G1; 88770 + numbers
standardized as read; 88771 + one query per plant ahead; 88773 the 88771 model without face slots.

The title line still types the simple rule's held-out scores (79% and 85%).

    python team_memory_curves.py      (reads team_memory_curves.txt, writes team_memory_curves.png at 300 dpi and .pdf)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, GRID = "#1f2328", "#57606a", "#e6e6e6"
RUNS = [("88649", "no memory", "#8c959f", "--"),
        ("88760", "notebook + face slots", "#b0306a", "-"),
        ("88765", "+ places from the robot", "#f47230", "-"),
        ("88770", "+ numbers standardized", "#2da44e", "-"),
        ("88771", "+ one query per plant ahead", "#257de0", "-"),
        ("88773", "full fix without face slots", "#8250df", ":")]


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "team_memory_curves.txt"
    out = sys.argv[2] if len(sys.argv) > 2 else "team_memory_curves.png"
    curves = {}
    for line in open(src):
        parts = line.split()
        if parts:
            curves[parts[0]] = [tuple(float(v) for v in p.split(":")) for p in parts[1:]]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), sharey=True)
    for ax, col, title in ((axes[0], 1, "plants seen minutes ago"), (axes[1], 2, "plants seen a day ago")):
        for job, lab, c, ls in RUNS:
            pts = curves.get(job, [])
            if not pts:
                continue
            ax.plot([p[0] / 1000 for p in pts], [p[col] for p in pts], color=c, ls=ls, lw=2, marker="o", ms=4,
                    label=lab)
        ax.set_title(title, color=INK, fontsize=10, loc="left")
        ax.set_xlabel("decision steps (thousands)", color=INK2, fontsize=9)
        ax.set_ylim(45, 85)
        ax.grid(color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color("#bbbbbb")
        ax.tick_params(colors=INK2, labelsize=8.5)
    axes[0].set_ylabel("tuning labels guessed right (%)", color=INK2, fontsize=9)
    hd, lb = axes[0].get_legend_handles_labels()
    fig.legend(hd, lb, loc="lower center", ncol=5, frameon=False, fontsize=8.5)
    fig.suptitle("The full team model starts remembering once the notebook lines are standardized",
                 color=INK, fontsize=11.5, x=0.01, ha="left")
    fig.text(0.01, 0.905, "240 jobs, scored on the 16 tuning jobs every 1,000 steps (each line ends where early stopping ended it, or at 7:45 AM). "
             "Simple memory rule on the held-out jobs: 79% and 85%.", color=INK2, fontsize=9)
    fig.tight_layout(rect=(0, 0.08, 1, 0.9))
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
