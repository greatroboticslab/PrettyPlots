"""F7: S4b, encoder back in, seed 0 held-out scores against the written bars. Reads f7_s4b_1210.csv.
CUDA_VISIBLE_DEVICES=-1 python -I f7_s4b_1210.py"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
rows = list(csv.DictReader(open("f7_s4b_1210.csv", encoding="utf-8")))
groups = ["never seen", "minutes ago", "a day ago", "in view"]
def val(g, s):
    return [float(r["value"]) for r in rows if r["group"] == g and r["setting"] == s][0]
col = {"final recipe": "#257de0", "try 1": "#f47230", "try 2": "#6a4ce2"}
series = [("final recipe", "final recipe", None, -0.27), ("try 1", "try 1 items added", "try 1 items off", 0.0), ("try 2", "try 2 items by attention", "try 2 items off", 0.27)]
fig = plt.figure(figsize=(7.2, 3.9))
ax = fig.add_axes([0.085, 0.16, 0.895, 0.69])
ax.set_facecolor(CARD)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.grid(axis="y", color="white", lw=1.1)
ax.set_axisbelow(True)
ax.tick_params(length=0, labelsize=7.2, colors=SUB)
for gi, g in enumerate(groups):
    b = val(g, "bar")
    ax.plot([gi - 0.42, gi + 0.42], [b, b], color=INK, lw=1.2, ls=(0, (3, 2)), zorder=2)
    for name, on, off, dx in series:
        x = gi + dx
        v = val(g, on)
        if off:
            o = val(g, off)
            ax.plot([x, x], [o, v], color=col[name], lw=1.0, alpha=0.6, zorder=3)
            ax.scatter([x], [o], s=22, facecolor="white", edgecolor=col[name], linewidth=1.1, zorder=4)
        ax.scatter([x], [v], s=30, color=col[name], edgecolor="white", linewidth=0.6, zorder=5)
        ax.text(x, v + 1.3, "%.1f" % v, ha="center", va="bottom", fontsize=6.4, color=INK)
ax.set_xticks(range(4))
ax.set_xticklabels(groups, fontsize=7.8, color=INK)
ax.set_xlim(-0.55, 3.75)
ax.set_ylim(46, 95)
ax.set_yticks([50, 60, 70, 80, 90])
ax.set_ylabel("Correct answers on held-out jobs (%)", fontsize=7.8, color=SUB)
for name, label, x0 in [("final recipe", "Final recipe (no items)", 0.085), ("try 1", "Try 1, items added", 0.33), ("try 2", "Try 2, items by attention", 0.55)]:
    fig.text(x0, 0.875, "\u25cf " + label, fontsize=7.4, color=col[name], fontweight="bold", va="bottom")
fig.text(0.085, 0.955, "S4b, seed 0: neither try with the encoder items reaches the written bars", fontsize=9.2, fontweight="bold", color=INK, va="bottom")
fig.text(0.085, 0.917, "Filled dot = full model, hollow dot = items switched off. Dashed line = the bar written before the read (79.0, 79.0, 88.0; never seen at most 57.5).", fontsize=7.0, color=INK, va="bottom")
fig.text(0.085, 0.045, "Try 2 is 0.4 short on minutes ago. Both tries also fail the trained-on control (100% against 71.7%). One training seed.", fontsize=7.0, color=SUB, va="bottom")
fig.savefig("f7_s4b_1210.png", dpi=300)
fig.savefig("f7_s4b_1210.pdf")
fig2 = fig
import PIL.Image as I
im = I.open("f7_s4b_1210.png"); im.thumbnail((940, 940)); im.save("f7_s4b_1210_small.png")
print("ok")
