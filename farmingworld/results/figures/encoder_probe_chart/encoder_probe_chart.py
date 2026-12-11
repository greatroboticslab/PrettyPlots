"""Chart (12-04 ~5 AM): what the encoder state gives a plain network (memory test v2, same split as the trainings).

Numbers from team_wm/ahead_probe.py on Hamilton: raw state job 88539, raw + encoder state 88691, encoder state alone
88692 (encoder of run v2_short_87825). Left: held-out 'in view' labels. Right: 'never seen' labels on the jobs the
network trained on (no input can explain these, so a score above the plain guess there is memorizing).
The bar values are in encoder_probe_chart.csv; the plain guess line (55.2) is still typed below, also in a panel title.

    python encoder_probe_chart.py      (writes encoder_probe_chart.png at 300 dpi and encoder_probe_chart.pdf)
"""
import csv
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, GRID = "#1f2328", "#57606a", "#e6e6e6"
NETS = ["linear", "64 units", "256 x 2"]
SERIES = [("raw state (what the probes had)", "#f47230"),
          ("encoder summary only", "#8c959f"),
          ("raw state + encoder summary (what the team model had)", "#257de0")]
# the numbers once typed here now live in encoder_probe_chart.csv, copied verbatim (lines starting with # are notes)
ROWS = {(r["input"], r["net"]): r for r in csv.DictReader(
    line for line in open("encoder_probe_chart.csv", encoding="utf-8") if not line.startswith("#"))}
INPUTS = [(lab, c, [float(ROWS[lab, n]["held_out_in_view"]) for n in NETS],
           [float(ROWS[lab, n]["trained_never_seen"]) for n in NETS]) for lab, c in SERIES]
PANELS = [(2, "held out, plant in view\n(higher = reads the view)"),
          (3, "jobs it trained on, plant never seen\n(dashed: plain guess 55.2; above it = memorizing)")]


def main():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    w = 0.26
    for ax, (col, title) in zip(axes, PANELS):
        for n, (lab, c, held, trained) in enumerate(INPUTS):
            vals = held if col == 2 else trained
            xs = [i + (n - 1) * w for i in range(len(NETS))]
            ax.bar(xs, [v - 40 for v in vals], bottom=40, width=w - 0.03, color=c, label=lab)
            for x, v in zip(xs, vals):
                ax.text(x, v + 0.6, "%.0f" % v, ha="center", color=INK, fontsize=8)
        ax.set_xticks(range(len(NETS)))
        ax.set_xticklabels(NETS, color=INK, fontsize=9)
        ax.set_ylim(40, 90)
        ax.set_title(title, color=INK, fontsize=10, loc="left")
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color("#bbbbbb")
        ax.tick_params(colors=INK2, labelsize=8)
    axes[0].set_ylabel("labels right (%)", color=INK2, fontsize=9)
    axes[1].axhline(55.2, color=INK2, lw=1, ls="--")
    hd, lb = axes[0].get_legend_handles_labels()
    fig.legend(hd, lb, loc="lower center", ncol=3, frameon=False, fontsize=8.5)
    fig.suptitle("Why the encoder summary hurt: it holds little of the view, but helps tell training stops apart",
                 color=INK, fontsize=11.5, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.07, 1, 0.94))
    out = sys.argv[1] if len(sys.argv) > 1 else "encoder_probe_chart.png"
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
