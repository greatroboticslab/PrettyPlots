"""Table (12-10): memory vs no memory repeated on 3 seeds, one table with a Rationale column.
Numbers: the
per-seed data block of s4a_seeds_1210.py (each seed holds out a different 36 of the 240 jobs).

    CUDA_VISIBLE_DEVICES=-1 python -I table_s4a_1210.py table_s4a_1210.png
"""
import csv
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

INK, INK2, LINE, HEAD, GOOD = "#1f2328", "#57606a", "#d0d7de", "#f3f5f7", "#1a7f37"
COLS = ["Memory type", "Accuracy\nwithout memory", "Accuracy\nwith memory", "Rationale"]
WIDTHS = [0.20, 0.135, 0.12, 0.545]
# the rows once typed here now live in table_s4a_1210.csv, copied verbatim (lines starting with # are notes)
ROWS = [(r["memory_type"], r["accuracy_without_memory"], r["accuracy_with_memory"], r["rationale"])
        for r in csv.DictReader(line for line in open("table_s4a_1210.csv", encoding="utf-8", newline="") if not line.startswith("#"))]
FOOT = ("Accuracy: how often the model correctly guesses whether the robot will stop at a plant it cannot see "
        "right now. Average of 3 seeds, each holding out a different 36 of the 240 farm jobs. Same model and "
        "training in both columns; the only difference is the job notebook (memory) and the parts that read it.")


def main():
    fig = plt.figure(figsize=(11.0, 4.6))
    ax = fig.add_axes((0.02, 0.02, 0.96, 0.96))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0, 0.975, "Memory vs no memory: repeated on 3 seeds", color=INK, fontsize=13, weight="bold", va="top")
    xs = [sum(WIDTHS[:i]) for i in range(len(WIDTHS))]
    top, head_h, row_h = 0.89, 0.10, 0.195
    ax.add_patch(Rectangle((0, top - head_h), 1, head_h, color=HEAD, lw=0))
    for x, w, c in zip(xs, WIDTHS, COLS):
        ax.text(x + 0.008, top - head_h / 2, c, color=INK, fontsize=9.5, weight="bold", va="center")
    y = top - head_h
    for name, wo, wi, why in ROWS:
        ax.plot([0, 1], [y, y], color=LINE, lw=1)
        mid = y - row_h / 2
        ax.text(xs[0] + 0.008, mid, name, color=INK, fontsize=9.5, va="center")
        ax.text(xs[1] + 0.008, mid, wo, color=INK2, fontsize=12, va="center")
        better = float(wi[:-1]) - float(wo[:-1]) > 5
        ax.text(xs[2] + 0.008, mid, wi, color=GOOD if better else INK2, fontsize=12, va="center",
                weight="bold" if better else "normal")
        ax.text(xs[3] + 0.008, mid, "\n".join(textwrap.wrap(why, 84)), color=INK, fontsize=8.8, va="center",
                linespacing=1.35)
        y -= row_h
    ax.plot([0, 1], [y, y], color=LINE, lw=1)
    ax.text(0, y - 0.03, "\n".join(textwrap.wrap(FOOT, 160)), color=INK2, fontsize=8.5, va="top", linespacing=1.4)
    fig.savefig(sys.argv[1], dpi=120, facecolor="white")
    print("wrote", sys.argv[1])


if __name__ == "__main__":
    main()
