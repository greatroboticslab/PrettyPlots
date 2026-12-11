"""Chart (12-04 ~7:40 AM): final memory test v2 results for the team model, held out, next to the simple rule.

Numbers from the training logs on Hamilton (240 jobs, the 36 held-out jobs): 88649 no memory, 88651 notebook, 88760
notebook + 'saw a face' lines in 24 slots, 88770 + places from the G1 and numbers standardized, 88771 + one query per
plant ahead. References from 88655 on the same labels. One training seed.
The values are in final_team_chart.csv; the title still types "79%".

    python final_team_chart.py      (writes final_team_chart.png at 300 dpi and final_team_chart.pdf)
"""
import csv
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, GRID = "#1f2328", "#57606a", "#e6e6e6"
GROUPS = ["never seen\n(nothing to remember)", "seen minutes ago\n(short-term memory)",
          "seen a day ago\n(long-term memory)", "in view now"]
COLS = ["never seen", "seen minutes ago", "seen a day ago", "in view now"]   # csv columns, in the order of GROUPS
SERIES = [("no memory", "#8c959f"), ("notebook", "#f47230"), ("+ face lines in 24 slots", "#b0306a"),
          ("+ places from robot, standardized", "#2da44e"), ("+ one query per plant ahead", "#257de0")]
# the numbers once typed here now live in final_team_chart.csv, copied verbatim (lines starting with # are notes)
ROWS = {r["series"]: [float(r[c]) for c in COLS] for r in csv.DictReader(
    line for line in open("final_team_chart.csv", encoding="utf-8") if not line.startswith("#"))}
L = ROWS["no-memory guess (L)"]
RULE = ROWS["simple memory rule"]
BARS = [(lab, c, ROWS[lab]) for lab, c in SERIES]


def main():
    fig, ax = plt.subplots(figsize=(11.5, 5.0))
    w = 0.16
    k = len(BARS)
    for n, (lab, c, vals) in enumerate(BARS):
        xs = [i + (n - (k - 1) / 2) * w for i in range(len(GROUPS))]
        ax.bar(xs, [v - 40 for v in vals], bottom=40, width=w - 0.025, color=c, label=lab)
        for i, (x, v) in enumerate(zip(xs, vals)):
            y = L[i] + 0.8 if v - 0.5 <= L[i] <= v + 3.5 else v + 0.8
            ax.text(x, y, "%.0f" % v, ha="center", color=INK, fontsize=7.5)
    half = k / 2 * w
    for i in range(len(GROUPS)):
        ax.plot([i - half, i + half], [L[i]] * 2, color=INK2, lw=1.4, ls="--",
                label="no-memory guess (L)" if i == 0 else None)
        ax.plot([i - half, i + half], [RULE[i]] * 2, color="#1a7f37", lw=1.6,
                label="simple memory rule" if i == 0 else None)
    ax.set_xticks(range(len(GROUPS)))
    ax.set_xticklabels(GROUPS, color=INK, fontsize=9)
    ax.set_ylim(40, 100)
    ax.set_ylabel("held-out labels guessed right (%)", color=INK2, fontsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#bbbbbb")
    ax.tick_params(colors=INK2, labelsize=8.5)
    hd, lb = ax.get_legend_handles_labels()
    fig.legend(hd, lb, loc="lower center", ncol=4, frameon=False, fontsize=8.5)
    fig.suptitle("The team model now remembers: 79% on plants seen minutes ago, the same as the simple rule",
                 color=INK, fontsize=11.5, x=0.01, ha="left")
    fig.text(0.01, 0.905, "240 jobs, 36 held out. Each notebook bar adds one change to the bar before it. "
             "Will the robot stand at this plant later in the run?", color=INK2, fontsize=9)
    fig.tight_layout(rect=(0, 0.12, 1, 0.9))
    out = sys.argv[1] if len(sys.argv) > 1 else "final_team_chart.png"
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
