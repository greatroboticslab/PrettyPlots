"""Figure (12-04): how the job notebook enters the team model (memory test v2).

Facts from the memory code (branch memory-step1): teamdata.py NOTE_TYPES, notebook(), pick_notes(), read_notes();
teammodel.py TeamDecision (mem_in, mem_empty, mem_kind, mem_mask). Window 48 steps = 4.8 s (small config),
notebook 32 lines (16 most recent + 16 nearest), JEPA 30,000 steps, decision 60,000 steps.
This is the first notebook design of 12-04 (early morning). The final recipe of the same day reads 24 face slots + 8
other lines and turns the JEPA state off; see method_bw and highlevel_bw.

    python notebook_diagram.py      (writes notebook_diagram.png at 300 dpi and notebook_diagram.pdf)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

INK, INK2, LINE = "#1f2328", "#57606a", "#8c959f"
NOTE, FACE, STEP, ENC = "#f47230", "#b0306a", "#257de0", "#e8f0fb"


def box(ax, x, y, w, h, fc="white", ec=LINE, lw=1.2, r=0.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%g" % r, fc=fc, ec=ec, lw=lw))


def arrow(ax, a, b, col=INK2, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=11, lw=1.3, color=col,
                                 connectionstyle="arc3,rad=%g" % rad, shrinkA=0, shrinkB=0))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "notebook_diagram.png"
    fig = plt.figure(figsize=(10.8, 6.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 106)
    ax.set_ylim(0, 62)
    ax.axis("off")
    t = lambda x, y, s, **k: ax.text(x, y, s, color=k.pop("color", INK), fontsize=k.pop("fs", 9), **k)

    t(1.5, 59.5, "The job notebook: how written lines reach the team model's decisions", fs=12.5, weight="bold", va="top")

    # 1. the notebook
    box(ax, 1.5, 26.3, 33, 30.2)
    t(3, 54.6, "Job notebook", fs=10.5, weight="bold", va="top")
    t(3, 52.2, "one per job, kept across all six runs", fs=8.5, color=INK2, va="top")
    kinds = [("a hand let go of a tomato (left / right)", NOTE), ("the G1 left a stand", NOTE),
             ("a dog set off for the crate", NOTE), ("a dog finished unloading", NOTE),
             ("a dog arrived at a hip", NOTE), ("unripe fruit near a stand: come back", NOTE),
             ("a plant face left the G1's view", FACE)]
    for i, (s, c) in enumerate(kinds):
        y = 48.6 - 2.3 * i
        ax.add_patch(Rectangle((3.2, y - 0.75), 1.5, 1.5, fc=c, ec="none"))
        t(5.6, y, s, fs=8.6, va="center")
    t(5.6, 48.6 - 2.3 * 6 - 1.8, "(only in the 'notebook + saw a face' model)", fs=7.8, color=FACE, va="center")
    t(3, 29.0, "Each line: what happened, where (plot frame),\nhow long ago, which dog, a count; a face line\nalso holds "
      "the ripe and green fruit seen, and the side.", fs=8, color=INK2, va="center", linespacing=1.35)

    # 2. the read
    box(ax, 39, 40, 31, 16.5, fc="#fff4ec", ec=NOTE)
    t(40.5, 54.6, "Read at the window's first step", fs=10.5, weight="bold", va="top")
    t(40.5, 51.6, "32 lines, all written before that step:\n"
      "  16 most recent\n  16 nearest to where the G1 stands\n     (lines from this plot only)\n"
      "An empty slot is a learned 'empty' token.", fs=8.6, va="top", linespacing=1.4)
    arrow(ax, (34.5, 48), (39, 48))

    # 3. the token row
    x0, y0, w = 39, 22.5, 0.86
    for i in range(32):
        ax.add_patch(Rectangle((x0 + i * w, y0), w * 0.82, 3.2, fc=NOTE, ec="none", alpha=0.9))
    xs = x0 + 32 * w + 1.4
    for i in range(48):
        ax.add_patch(Rectangle((xs + i * w * 0.82, y0), w * 0.82 * 0.82, 3.2, fc=STEP, ec="none", alpha=0.9))
    xe = xs + 48 * w * 0.82
    t(x0, y0 + 4.3, "32 notebook tokens", fs=8.6, color=INK, va="bottom")
    t(xs, y0 + 4.3, "48 step tokens = the last 4.8 s (10 Hz)", fs=8.6, color=INK, va="bottom")
    arrow(ax, (54.5, 40), (54.5, 27.3), col=NOTE)
    for xa in (x0 + 16 * w, (xs + xe) / 2):
        arrow(ax, (xa, 22.3), (xa, 21.1), col=INK2)

    # 4. decision transformer
    box(ax, 37.5, 9.5, xe - 37.5 + 1.5, 11.5, fc="white", ec=INK2)
    t(39, 19.2, "Causal decision transformer (trained 60,000 steps)", fs=10, weight="bold", va="top")
    t(39, 16.4, "Every step reads all 32 lines and the steps before it; the lines read only each other.\n"
      "Heads: the team's decisions, and for each of the next 8 plants on the face being worked,\n"
      "'will the G1 stand at this face later in the run?' (trained at the steps it leaves a stand).",
      fs=8.4, color=INK2, va="top", linespacing=1.4)

    # 5. the encoder feeding the steps
    box(ax, 74, 31, xe - 74, 25.5, fc=ENC, ec=STEP)
    t(75.5, 54.6, "Each step's token", fs=10.5, weight="bold", va="top")
    t(75.5, 51.6, "JEPA encoder state (pretrained\n30,000 steps) + the raw state\n\n"
      "What one step shows: the G1, the\ndogs, the crate, and the 6 nearest\nplant faces in the G1's view (within\n"
      "2.0 m on its side of the stems: where\neach is, and its ripe and green fruit\n"
      "in arm's reach). The far face of a\nplant is hidden by its stems.", fs=8.5, va="top", linespacing=1.4)
    arrow(ax, (xe - 5, 31), (xe - 5, 27.3), col=STEP)

    # 6. attention mask inset
    mx, my, ms = 3, 3.5, 20
    M, K = 32, 48
    n = M + K
    cell = ms / n
    ax.add_patch(Rectangle((mx, my), ms, ms, fc="white", ec=LINE, lw=0.8))
    ax.add_patch(Rectangle((mx, my), M * cell, ms, fc=NOTE, ec="none", alpha=0.55))        # everyone reads the notes
    for r in range(K):                                                                       # causal window
        ax.add_patch(Rectangle((mx + (M) * cell, my + ms - (M + r + 1) * cell), (r + 1) * cell, cell, fc=STEP,
                               ec="none", alpha=0.55))
    ax.plot([mx + M * cell] * 2, [my, my + ms], color=LINE, lw=0.6)
    ax.plot([mx, mx + ms], [my + ms - M * cell] * 2, color=LINE, lw=0.6)
    t(mx + ms + 1.2, my + ms - 1, "Who reads whom", fs=9, weight="bold", va="top")
    t(mx + ms + 1.2, my + ms - 3.6, "each row reads the shaded\ncolumns", fs=8, color=INK2, va="top",
      linespacing=1.35)
    t(mx + ms * 0.2, my + ms + 0.5, "notes", fs=7.5, color=INK2, ha="center", va="bottom")
    t(mx + M * cell + K * cell / 2, my + ms + 0.5, "steps", fs=7.5, color=INK2, ha="center", va="bottom")

    t(1.5, 0.8, "Models compared: no memory (4 steps, 0.4 s, no notebook); short memory (48 steps, no notebook); "
      "notebook (48 steps + 32 lines); notebook + 'saw a face' lines.", fs=8.2, color=INK2)
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
