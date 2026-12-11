"""Chart (12-04): who can read what is in view? Held-out 'in view' ahead labels (1,819, six held-out jobs).

Numbers as read on Hamilton 12-04: references from team_wm/ahead_bounds.py (job 88524), team models from the
training logs (87824, 87825, 88498, 88540, 88591), plain networks from team_wm/ahead_probe.py (job 88539).
The values are in view_reading_chart.csv (kind: reference, team or plain sets the bar color).

    python view_reading_chart.py      (writes view_reading_chart.png at 300 dpi and view_reading_chart.pdf)
"""
import csv
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, GRID = "#1f2328", "#57606a", "#e6e6e6"
REF, TEAM, PLAIN = "#8c959f", "#257de0", "#f47230"
KIND = {"reference": REF, "team": TEAM, "plain": PLAIN}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "view_reading_chart.png"
    # the numbers once typed here now live in view_reading_chart.csv, copied verbatim (lines starting with # are notes)
    rows = [(r["label"], float(r["value"]), KIND[r["kind"]]) for r in csv.DictReader(
        line for line in open("view_reading_chart.csv", encoding="utf-8") if not line.startswith("#"))]
    rows = rows[::-1]
    fig, ax = plt.subplots(figsize=(9.6, 0.42 * len(rows) + 1.6))
    for i, (lab, v, col) in enumerate(rows):
        ax.barh(i, v - 40, left=40, height=0.56, color=col, edgecolor="white", linewidth=2)
        ax.text(v + 0.6, i, "%.1f%%" % v, va="center", color=INK, fontsize=8.8)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], color=INK, fontsize=9)
    ax.set_xlim(40, 100)
    ax.set_xlabel("held-out 'in view' labels guessed right (%)", color=INK2, fontsize=9)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#bbbbbb")
    ax.tick_params(colors=INK2, labelsize=8)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=TEAM, label="team model (decision transformer)"),
                       Patch(color=PLAIN, label="plain networks on the same input"),
                       Patch(color=REF, label="reference rules")],
              loc="upper right", frameon=False, fontsize=8)
    fig.suptitle("Will the G1 stand at a plant face it can see? Without the encoder summary the team model reads it",
                 color=INK, fontsize=11, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
