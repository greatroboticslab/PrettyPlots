"""Table (12-10): memory replay of which plants the robot can skip, 3 seeds.
Same layout as table_s4a_1210.py (table with a Rationale column).
Numbers: f3_memory_replay_1210.csv (mean of 3 seeds, seed range in brackets).

    CUDA_VISIBLE_DEVICES=-1 python -I table_s4c_1210.py table_s4c_1210.png
"""
import csv
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

INK, INK2, LINE, HEAD, GOOD = "#1f2328", "#57606a", "#d0d7de", "#f3f5f7", "#1a7f37"
COLS = ["Test", "No memory", "With memory", "Hand-written\nrule", "Rationale"]
WIDTHS = [0.18, 0.11, 0.11, 0.11, 0.49]
# (test name, [(value %, range text)] for no memory / with memory / rule, rationale)
# the rows once typed here now live in table_s4c_1210.csv, copied verbatim (lines starting with # are notes)
ROWS = [(r["test"], [(float(r[k + "_pct"]), r[k + "_seed_range"]) for k in ("no_memory", "with_memory", "rule")], r["rationale"])
        for r in csv.DictReader(line for line in open("table_s4c_1210.csv", encoding="utf-8", newline="") if not line.startswith("#"))]
FOOT = ("Fruit missed (lower is better): share of all fruit that was on plants the robot chose to skip. "
        "This is a replay of recorded runs, not a new robot run. Average of 3 seeds, range of the 3 seeds in grey. "
        "Walking time is not counted, so time saved is a lower bound and fruit missed is an upper bound. "
        "An empty stop is counted as 3 seconds.")


def main():
    fig = plt.figure(figsize=(11.0, 4.0))
    ax = fig.add_axes((0.02, 0.02, 0.96, 0.96))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0, 0.975, "Skipping plants with memory: replay on 3 seeds (fruit missed)", color=INK, fontsize=13,
            weight="bold", va="top")
    xs = [sum(WIDTHS[:i]) for i in range(len(WIDTHS))]
    top, head_h, row_h = 0.87, 0.115, 0.285
    ax.add_patch(Rectangle((0, top - head_h), 1, head_h, color=HEAD, lw=0))
    for x, c in zip(xs, COLS):
        ax.text(x + 0.008, top - head_h / 2, c, color=INK, fontsize=9.5, weight="bold", va="center")
    y = top - head_h
    for name, vals, why in ROWS:
        ax.plot([0, 1], [y, y], color=LINE, lw=1)
        mid = y - row_h / 2
        ax.text(xs[0] + 0.008, mid, name, color=INK, fontsize=9.5, va="center")
        best = min(v for v, _ in vals)
        for i, (v, rng) in enumerate(vals):
            is_best = v == best
            ax.text(xs[1 + i] + 0.008, mid + 0.025, "%.1f%%" % v, color=GOOD if is_best else INK2, fontsize=12,
                    va="center", weight="bold" if is_best else "normal")
            ax.text(xs[1 + i] + 0.008, mid - 0.045, "(%s)" % rng, color="#8c959f", fontsize=7.8, va="center")
        ax.text(xs[4] + 0.008, mid, "\n".join(textwrap.wrap(why, 78)), color=INK, fontsize=8.8, va="center",
                linespacing=1.35)
        y -= row_h
    ax.plot([0, 1], [y, y], color=LINE, lw=1)
    ax.text(0, y - 0.03, "\n".join(textwrap.wrap(FOOT, 165)), color=INK2, fontsize=8.5, va="top", linespacing=1.4)
    fig.savefig(sys.argv[1], dpi=120, facecolor="white")
    print("wrote", sys.argv[1])


if __name__ == "__main__":
    main()
