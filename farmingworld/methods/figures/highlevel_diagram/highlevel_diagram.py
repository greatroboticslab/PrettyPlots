"""Figure (12-04, 9:37 AM): high-level, all in one: JEPA + decision transformer + memory.

Facts: the 12-04 memory paper draft (Models, Training recipe: z set to zero, in view 78.9% without vs 71.2% with on the
pilot's held-out jobs; final table, one training seed) and the team world model design (JEPA encoder over one step's
entity tokens, predictor 1 s ahead in embedding space with a spread term against collapse). The result numbers are typed
in the drawing text below; highlevel_diagram.csv lists them but is not read.

    python highlevel_diagram.py      (writes highlevel_diagram.png at 300 dpi and highlevel_diagram.pdf)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

INK, INK2, LINE = "#1f2328", "#57606a", "#8c959f"
MEM, MEMBG = "#e8590c", "#fff4ec"
NOW, NOWBG = "#1f6feb", "#eef4fd"
JEP, JEPBG = "#8250df", "#f5f0ff"
OUT, OUTBG = "#1a7f37", "#eefaf1"


def box(ax, x, y, w, h, fc="white", ec=LINE, lw=1.4, r=0.8, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%g" % r, fc=fc, ec=ec, lw=lw,
                                linestyle=ls))


def arrow(ax, a, b, col=INK2, rad=0.0, lw=1.5, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13, lw=lw, color=col, linestyle=ls,
                                 connectionstyle="arc3,rad=%g" % rad, shrinkA=0, shrinkB=0))


def strip(ax, x, y, w, h, n, col):
    cw = w / n
    for i in range(n):
        ax.add_patch(Rectangle((x + i * cw + cw * 0.12, y), cw * 0.76, h, fc=col, ec="none"))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "highlevel_diagram.png"
    fig = plt.figure(figsize=(13.0, 6.9))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 130)
    ax.set_ylim(0, 69)
    ax.axis("off")

    def t(x, y, s, **k):
        return ax.text(x, y, s, color=k.pop("color", INK), fontsize=k.pop("fs", 9), **k)

    t(1.5, 67.5, "The team model at a glance: JEPA + decision transformer + memory", fs=14, weight="bold", va="top")
    t(1.5, 64.0, "Purple = JEPA (learned before the decisions). Blue = what the team sees now. "
      "Orange = memory. Green = what the model answers.", fs=9.5, color=INK2, va="top")

    # farm sim -> step
    box(ax, 1.5, 38, 22, 21)
    t(3, 57.3, "Farm simulation", fs=11, weight="bold", va="top")
    t(3, 54.0, "G1 humanoid + Go2 dogs\n+ crate, 3 plots,\n2 farm days per job\n(10 steps a second)",
      fs=8.8, va="top", linespacing=1.3)
    t(3, 44.6, "Each step = tokens:\nrobots, crate, and the\n6 plant faces in view", fs=8.8, va="top",
      linespacing=1.3, color=NOW, weight="bold")

    # JEPA
    box(ax, 30, 44, 34, 15, fc=JEPBG, ec=JEP)
    t(31.5, 57.3, "1. JEPA encoder (pretrained first)", fs=10.5, weight="bold", va="top")
    t(31.5, 54.0, "Reads one step's tokens and makes a summary\nstate z. A predictor guesses z one second later,\n"
      "learned in this summary space (not raw\nnumbers), with a spread term so z does not\ncollapse. "
      "30,000 training steps.", fs=8.6, va="top", linespacing=1.32)
    arrow(ax, (23.5, 52), (30, 52), col=JEP)

    # decision transformer
    box(ax, 72, 24, 26, 35)
    t(73.5, 57.3, "2. Causal decision\ntransformer", fs=10.5, weight="bold", va="top", linespacing=1.2)
    t(73.5, 51.2, "Reads two kinds of\ntokens together:", fs=8.6, va="top", linespacing=1.3)
    t(73.5, 45.4, "48 step tokens\n(the last 4.8 s)", fs=8.6, va="top", linespacing=1.3, color=NOW, weight="bold")
    strip(ax, 73.5, 38.6, 23, 2.4, 48, NOW)
    t(73.5, 35.6, "32 notebook tokens\n(lines from earlier)", fs=8.6, va="top", linespacing=1.3, color=MEM,
      weight="bold")
    strip(ax, 73.5, 28.6, 23, 2.4, 32, MEM)
    t(73.5, 26.6, "short + long-term memory", fs=7.8, va="top", color=INK2)

    # step input to DT
    arrow(ax, (23.5, 40.5), (72, 40.5), col=NOW)
    t(38, 39.6, "raw state of each step", fs=8.4, color=NOW, va="top")
    # z dashed
    arrow(ax, (64, 48), (72, 44.2), col=JEP, ls="--")
    t(66.6, 49.6, "z", fs=10, color=JEP, weight="bold", va="top")

    # memory: notebook
    box(ax, 30, 4.5, 34, 27, fc=MEMBG, ec=MEM)
    t(31.5, 29.8, "3. Memory: the job notebook", fs=10.5, weight="bold", va="top")
    t(31.5, 26.5, "Written as the job runs, kept across all 6 runs\nand both farm days. Every time a plant face leaves\n"
      "the G1's view, a line records where it is, when,\nand the ripe and green fruit seen on it.",
      fs=8.6, va="top", linespacing=1.32)
    t(31.5, 17.6, "Each decision reads 32 lines: the latest line for\neach face along the G1's aisle (24 slots) plus\n"
      "8 recent or nearby lines, placed from where the\nG1 stands and standardized.", fs=8.6, va="top",
      linespacing=1.32)
    arrow(ax, (12.5, 38), (30, 18), col=MEM, rad=0.15)
    t(10, 30.5, "plant faces\nleaving view", fs=8.2, color=MEM, va="top", linespacing=1.2)
    arrow(ax, (64, 20), (72, 30), col=MEM)

    # outputs
    box(ax, 104, 47, 24.5, 12, fc=OUTBG, ec=OUT)
    t(105.5, 57.3, "Team decisions", fs=10.5, weight="bold", va="top")
    t(105.5, 54.0, "where the G1 and the dogs\ngo next, every step", fs=8.6, va="top", linespacing=1.3)
    arrow(ax, (98, 52), (104, 53), col=OUT)
    box(ax, 104, 17, 24.5, 24, fc=OUTBG, ec=OUT)
    t(105.5, 39.3, "Plants ahead", fs=10.5, weight="bold", va="top")
    t(105.5, 36.0, "When the G1 leaves a stand,\none query per plant ahead\nreads the notebook:\n", fs=8.6,
      va="top", linespacing=1.3)
    t(105.5, 29.0, "\"Will the G1 stand at this\nplant later in the run?\"", fs=8.8, va="top", weight="bold",
      color=OUT, linespacing=1.3)
    t(105.5, 23.4, "Held out: 79.4% on plants seen\nminutes ago, 80.2% a day ago\n(about 56% without memory)",
      fs=8.0, va="top", color=INK2, linespacing=1.3)
    arrow(ax, (98, 32), (104, 30), col=OUT)

    # honest note about z
    box(ax, 72, 3.0, 56.5, 11.5, fc="white", ec=JEP, ls="--", lw=1.2)
    t(73.5, 12.8, "Dashed z: in the final memory model the JEPA state is turned off, so the transformer\n"
      "reads the raw state only. On the pilot's held-out jobs it read the plants in view better\n"
      "without z (78.9%) than with it (71.2%). The memory result comes from the transformer\nand the notebook.",
      fs=8.0, va="top", linespacing=1.3)

    fig.savefig(out, dpi=300)
    fig.savefig(os.path.splitext(out)[0] + ".pdf")


if __name__ == "__main__":
    main()
