"""Figure (12-04, 9:30 AM): the whole current method and where memory enters (memory test v2, final recipe).

Facts from the 12-04 memory paper draft (Task, Partial view, Models, Training recipe, What the notebook reads, The team
model with the fixes) and the team_fix56 run settings (--no-z, face slots, --note-norm, --ahead-readout). Results = the
final results table of that draft, job 88771 (one training seed). The held-out numbers in the lower left are typed in the
drawing text below; method_overview_diagram.csv lists them but is not read.

    python method_overview_diagram.py      (writes method_overview_diagram.png at 300 dpi and method_overview_diagram.pdf)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

INK, INK2, LINE = "#1f2328", "#57606a", "#8c959f"
MEM, MEMBG = "#e8590c", "#fff4ec"       # memory (orange)
NOW, NOWBG = "#1f6feb", "#eef4fd"       # what it sees now (blue)
OUT, OUTBG = "#1a7f37", "#eefaf1"       # outputs (green)


def box(ax, x, y, w, h, fc="white", ec=LINE, lw=1.3, r=0.7):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%g" % r, fc=fc, ec=ec, lw=lw))


def arrow(ax, a, b, col=INK2, rad=0.0, lw=1.4):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12, lw=lw, color=col,
                                 connectionstyle="arc3,rad=%g" % rad, shrinkA=0, shrinkB=0))


def strip(ax, x, y, w, h, n, col):
    cw = w / n
    for i in range(n):
        ax.add_patch(Rectangle((x + i * cw + cw * 0.12, y), cw * 0.76, h, fc=col, ec="none"))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "method_overview_diagram.png"
    fig = plt.figure(figsize=(13.0, 7.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 130)
    ax.set_ylim(0, 74)
    ax.axis("off")

    def t(x, y, s, **k):
        return ax.text(x, y, s, color=k.pop("color", INK), fontsize=k.pop("fs", 9), **k)

    t(1.5, 72.3, "Current method: how memory enters the team model", fs=14, weight="bold", va="top")
    t(1.5, 68.9, "Memory test v2, final recipe. Blue = what the team sees now. Orange = memory.",
      fs=9.5, color=INK2, va="top")

    # 1. the farm sim
    box(ax, 1.5, 27, 20, 37)
    t(3, 62.3, "Farm simulation", fs=11, weight="bold", va="top")
    t(3, 59.2, "G1 humanoid picks,\nGo2 dogs carry the\ntray loads to the crate.\n\n"
      "Each job: 3 plots\n(tomato, cucumber,\ncherry tomato) worked\non 2 farm days\n(6 runs).\n\n"
      "Day 1: each plant is\nall ripe or all green.\nNext farm day: the\ngreen ones are ripe.",
      fs=8.8, va="top", linespacing=1.3)

    # 2a. what it sees now
    box(ax, 27, 47, 33, 17, fc=NOWBG, ec=NOW)
    t(28.5, 62.3, "Every step (10 Hz): the raw state", fs=10.5, weight="bold", va="top")
    t(28.5, 59.2, "Robots' positions and tilt, tray loads, the crate.\n"
      "The 6 nearest plant faces in view: within 2 m,\non the G1's side of the stems (the stems hide\n"
      "the far side). For each: where it is from the G1,\nits side, and its ripe and green fruit.",
      fs=8.6, va="top", linespacing=1.32)
    arrow(ax, (21.5, 55.5), (27, 55.5), col=NOW)

    # 2b. the notebook
    box(ax, 27, 6.5, 33, 35, fc=MEMBG, ec=MEM)
    t(28.5, 39.7, "Job notebook (long-term memory)", fs=10.5, weight="bold", va="top", color=INK)
    t(28.5, 36.6, "One per job, kept across all 6 runs, so day 1\nis still there on the next farm day.",
      fs=8.6, va="top", linespacing=1.32)
    t(28.5, 31.2, "Every time a plant face leaves the G1's view,\nit writes a 'saw a face' line:",
      fs=8.6, va="top", linespacing=1.32, weight="bold")
    t(30, 25.8, "which face and where it is\nhow long ago it was seen\nthe ripe and green fruit seen on it",
      fs=8.6, va="top", linespacing=1.32)
    t(28.5, 18.2, "Other lines record events: a stand left,\na fruit let go, a dog leaving or arriving.",
      fs=8.4, va="top", linespacing=1.32, color=INK2)
    arrow(ax, (21.5, 33), (27, 25), col=MEM)

    # 3. the reader
    box(ax, 65, 6.5, 29, 35, fc=MEMBG, ec=MEM)
    t(66.5, 39.7, "Reading the notebook", fs=10.5, weight="bold", va="top")
    t(66.5, 36.6, "At each decision, 32 lines written\nbefore the window starts:", fs=8.6, va="top",
      linespacing=1.32)
    t(66.5, 31.0, "24 face slots: the latest line for\neach face along the G1's aisle,\nnearest along the row first",
      fs=8.6, va="top", linespacing=1.32, weight="bold")
    t(66.5, 23.2, "8 more lines: the most recent\nand the nearest to the G1", fs=8.6, va="top", linespacing=1.32)
    t(66.5, 17.0, "Each line's place is given from\nwhere the G1 stands, and its\nnumbers are standardized.",
      fs=8.6, va="top", linespacing=1.32)
    arrow(ax, (60, 23), (65, 23), col=MEM)

    # token strips
    t(65, 64.2, "48 step tokens = the last 4.8 s\n(short-term memory)", fs=8.6, va="top", color=NOW, weight="bold", linespacing=1.2)
    strip(ax, 65, 56.0, 29, 3.4, 48, NOW)
    arrow(ax, (60, 57.7), (64.6, 57.7), col=NOW)
    t(65, 53.8, "32 notebook tokens\n(long-term memory)", fs=8.6, va="top", color=MEM, weight="bold", linespacing=1.2)
    strip(ax, 65, 45.6, 29, 3.4, 32, MEM)
    arrow(ax, (79.5, 41.5), (79.5, 45.2), col=MEM)

    # 4. decision transformer
    box(ax, 99, 46, 29.5, 18)
    t(100.5, 62.3, "Causal decision transformer", fs=10.5, weight="bold", va="top")
    t(100.5, 59.2, "Reads the step tokens and the\nnotebook tokens together.\n\n"
      "Head: the team's decisions\n(where the G1 and the dogs go).", fs=8.6, va="top", linespacing=1.32)
    arrow(ax, (94.4, 57.7), (99, 56.5), col=NOW)
    arrow(ax, (94.4, 47.3), (99, 50.5), col=MEM)

    # 5. ahead readout
    box(ax, 99, 6.5, 29.5, 32.5, fc=OUTBG, ec=OUT)
    t(100.5, 37.2, "Plants ahead: one query each", fs=10.5, weight="bold", va="top")
    t(100.5, 34.0, "When the G1 leaves a stand, 8 queries,\none for each of the next 8 plants\n"
      "along the face it is working. Each\nlooks through the notebook tokens\nand answers with its own small head:",
      fs=8.6, va="top", linespacing=1.32)
    t(100.5, 21.0, "\"Will the G1 stand at this\nplant later in the run?\"", fs=9.2, va="top", weight="bold",
      linespacing=1.3, color=OUT)
    t(100.5, 14.0, "This answer needs memory: the plant\nis out of view, and only an earlier\n"
      "look (minutes or a day ago) tells\nwhether it still has ripe fruit.", fs=8.2, va="top",
      linespacing=1.3, color=INK2)
    arrow(ax, (113.75, 46), (113.75, 39), col=OUT)

    # results + recipe footer
    t(1.5, 21.5, "Held-out results\n(36 jobs never\ntrained on)", fs=9.5, weight="bold", va="top", linespacing=1.25)
    t(1.5, 14.6, "Seen minutes ago:\n  79.4% (no memory 56.3%)\nSeen a day ago:\n  80.2% (no memory 55.7%)\n"
      "Never seen (control):\n  52.5% (plain guess 54.5%)", fs=8.4, va="top", linespacing=1.3)
    t(27, 0.8, "240 recorded jobs, 36 whole jobs held out. Early stopping on tuning jobs; half of each batch ends where the "
      "G1 leaves a stand.\nThe JEPA encoder was pretrained, but its state is turned off in this recipe: the decision "
      "layer reads the raw state.", fs=7.8, color=INK2, va="bottom", linespacing=1.3)

    fig.savefig(out, dpi=300)
    fig.savefig(os.path.splitext(out)[0] + ".pdf")


if __name__ == "__main__":
    main()
