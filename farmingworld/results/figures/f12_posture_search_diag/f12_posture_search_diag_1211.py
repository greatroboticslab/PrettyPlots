"""F12: posture search diagnostic, 4 stalled cherry tomato plots at the 0.45 m setting, 600 s each (12-11, jobs 91269 and 91270).
A diagnostic, not a pass test: the 40 plot test has its own rules. Reads f12_posture_search_diag_1211.csv.
CUDA_VISIBLE_DEVICES=-1 python -I f12_posture_search_diag_1211.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD, BASE, NEW = "#1a1a1a", "#555555", "#f1f1f1", "#9a9a9a", "#6a4ce2"
rows = list(csv.DictReader(open("f12_posture_search_diag_1211.csv", encoding="utf-8")))
fig, ax = plt.subplots(figsize=(6.4, 3.6))
fig.subplots_adjust(left=0.1, right=0.985, top=0.74, bottom=0.2)
ax.set_facecolor(CARD)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.grid(axis="y", color="white", lw=1.1)
ax.set_axisbelow(True)
ax.tick_params(length=0, labelsize=7.6, colors=SUB)
for i, r in enumerate(rows):
    a, b = int(r["picked_no_search"]), int(r["picked_search"])
    ax.bar(i - 0.19, a, width=0.34, color=BASE, zorder=3)
    ax.bar(i + 0.19, b, width=0.34, color=NEW, zorder=3)
    ax.text(i - 0.19, a + 2, str(a), ha="center", va="bottom", fontsize=7.6, color=INK)
    ax.text(i + 0.19, b + 2, str(b), ha="center", va="bottom", fontsize=7.6, color=INK)
    ax.text(i - 0.19, -5, "{:.0f} s".format(float(r["posture_wait_no_search_s"]) + 1e-9), ha="center", va="top", fontsize=6.6, color=SUB)
    ax.text(i + 0.19, -5, "{:.0f} s".format(float(r["posture_wait_search_s"]) + 1e-9), ha="center", va="top", fontsize=6.6, color=SUB)
ax.set_xticks(range(len(rows)))
ax.set_xticklabels(["plot " + r["plot"] for r in rows], fontsize=7.8, color=INK)
ax.tick_params(axis="x", pad=17)
ax.set_xlim(-0.6, 3.6)
ax.set_ylim(0, 150)
ax.set_ylabel("Cherry tomatoes picked in 600 s", fontsize=7.6, color=SUB)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=BASE, label="0.45 m stands, body held still"), Patch(color=NEW, label="0.45 m stands + posture search")],
          loc="upper right", fontsize=7, frameon=False)
fig.text(0.1, 0.955, "Posture search on four cherry tomato plots", fontsize=9.6, fontweight="bold", color=INK, va="bottom")
fig.text(0.1, 0.905, "On the three plots that stall (5, 7, 14) the picks rise and the long waits shrink. Plot 9 never stalled and is identical.", fontsize=6.6, color=SUB, va="bottom")
fig.text(0.1, 0.862, "Seconds under each bar: time spent waiting for a posture. No humanoid or dog fell in any of the eight runs.", fontsize=6.6, color=SUB, va="bottom")
fig.text(0.1, 0.819, "Diagnostic on 4 plots at 600 s, not a pass test: the 40 plot test runs under rules written before its results.", fontsize=6.6, color=SUB, va="bottom")
fig.savefig("f12_posture_search_diag_1211.png", dpi=300)
fig.savefig("f12_posture_search_diag_1211.pdf")
import PIL.Image as I
im = I.open("f12_posture_search_diag_1211.png"); im.thumbnail((940, 940)); im.save("f12_posture_search_diag_1211_small.png")
print("ok")
