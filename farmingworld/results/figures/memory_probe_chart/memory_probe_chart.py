"""Chart (12-04 ~6:25 AM): a small network that reads the notebook remembers; the same network without it does not.

Numbers from team_wm/memory_probe.py on Hamilton, job 88763: 240 jobs, the 36 held-out jobs of the trainings, ahead
labels only. The network: 8 query tokens (the departure step's input + one learned token per plant ahead) and the 32
notebook lines read at the window's first step (24 of them 'saw a face' slots), 2 attention layers of 64, early stopping
on the 16 tuning jobs. References from job 88655 on the same labels.
The values are in memory_probe_chart.csv; the title still types "80%" and "79%".

    python memory_probe_chart.py      (writes memory_probe_chart.png at 300 dpi and memory_probe_chart.pdf)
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
SERIES = [("same network, no notebook", "#8c959f"), ("+ notebook lines (places in the plot)", "#f47230"),
          ("+ notebook lines with places from the robot", "#257de0")]
# the numbers once typed here now live in memory_probe_chart.csv, copied verbatim (lines starting with # are notes)
ROWS = {r["series"]: [float(r[c]) for c in COLS] for r in csv.DictReader(
    line for line in open("memory_probe_chart.csv", encoding="utf-8") if not line.startswith("#"))}
L = ROWS["no-memory guess (L)"]
RULE = ROWS["simple memory rule"]
BARS = [(lab, c, ROWS[lab]) for lab, c in SERIES]


def main():
    fig, ax = plt.subplots(figsize=(10.5, 4.8))
    w = 0.25
    for n, (lab, c, vals) in enumerate(BARS):
        xs = [i + (n - 1) * w for i in range(len(GROUPS))]
        ax.bar(xs, [v - 40 for v in vals], bottom=40, width=w - 0.03, color=c, label=lab)
        for i, (x, v) in enumerate(zip(xs, vals)):
            y = L[i] + 0.8 if v - 0.5 <= L[i] <= v + 3.5 else v + 0.8      # keep the number off the L line
            ax.text(x, y, "%.0f" % v, ha="center", color=INK, fontsize=8.5)
    for i in range(len(GROUPS)):
        ax.plot([i - 1.5 * w, i + 1.5 * w], [L[i]] * 2, color=INK2, lw=1.4, ls="--",
                label="no-memory guess (L)" if i == 0 else None)
        ax.plot([i - 1.5 * w, i + 1.5 * w], [RULE[i]] * 2, color="#1a7f37", lw=1.6,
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
    fig.legend(hd, lb, loc="lower center", ncol=3, frameon=False, fontsize=8.5)
    fig.suptitle("With the notebook, a small network remembers: 80% on plants seen minutes ago, matching the simple rule (79%)",
                 color=INK, fontsize=11.5, x=0.01, ha="left")
    fig.text(0.01, 0.905, "240 jobs, the same 36 held-out jobs as the trainings. Will the robot stand at this plant "
             "later in the run?", color=INK2, fontsize=9)
    fig.tight_layout(rect=(0, 0.1, 1, 0.9))
    out = sys.argv[1] if len(sys.argv) > 1 else "memory_probe_chart.png"
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
