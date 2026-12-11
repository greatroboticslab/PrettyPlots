"""Chart (12-04 ~5:45 AM): does the notebook the model reads hold the face it is asked about? (memory test v2, pilot)

Numbers from team_wm/notebook_coverage.py on Hamilton, 40 pilot jobs, 32-line notebook read at the first step of the
4.8 s window: first notebook (16 most recent + 16 nearest the G1) job 88756; 16 face slots, nearest faces in a straight
line, job 88757; 24 face slots along the G1's aisle (teamdata FACE_AISLE), job 88759. 'written' = a 'saw a face' line
for that exact face existed before the window, so it could have been read.
The values are in notebook_coverage_chart.csv.

    python notebook_coverage_chart.py      (writes notebook_coverage_chart.png at 300 dpi and notebook_coverage_chart.pdf)
"""
import csv
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, GRID = "#1f2328", "#57606a", "#e6e6e6"
GROUPS = ["plant seen minutes ago", "plant seen a day ago"]   # also the csv columns
SERIES = [("line written before the window (the most it can read)", "#8c959f"),
          ("read, first notebook (16 most recent + 16 nearest the robot)", "#f47230"),
          ("read, 16 face slots: nearest faces in a straight line", "#b0306a"),
          ("read, 24 face slots: faces along the robot's aisle (new)", "#257de0")]
# the numbers once typed here now live in notebook_coverage_chart.csv, copied verbatim (lines starting with # are notes)
ROWS = {r["series"]: [float(r[g]) for g in GROUPS] for r in csv.DictReader(
    line for line in open("notebook_coverage_chart.csv", encoding="utf-8") if not line.startswith("#"))}
BARS = [(lab, c, ROWS[lab]) for lab, c in SERIES]


def main():
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    w = 0.2
    for n, (lab, c, vals) in enumerate(BARS):
        xs = [i + (n - 1.5) * w for i in range(len(GROUPS))]
        ax.bar(xs, vals, width=w - 0.025, color=c, label=lab)
        for x, v in zip(xs, vals):
            ax.text(x, v + 1.2, "%.1f" % v, ha="center", color=INK, fontsize=8.5)
    ax.set_xticks(range(len(GROUPS)))
    ax.set_xticklabels(GROUPS, color=INK, fontsize=10)
    ax.set_ylim(0, 105)
    ax.set_ylabel("labels where the asked face's line is ... (%)", color=INK2, fontsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#bbbbbb")
    ax.tick_params(colors=INK2, labelsize=8.5)
    ax.legend(loc="upper left", frameon=False, fontsize=8.5)
    fig.suptitle("The memory models could not read the memory: the asked face's line was almost never in the 32 lines read",
                 color=INK, fontsize=11, x=0.01, ha="left")
    fig.text(0.01, 0.905, "40 pilot jobs. Never-seen plants: no line written, none read, in every version.",
             color=INK2, fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    out = sys.argv[1] if len(sys.argv) > 1 else "notebook_coverage_chart.png"
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
