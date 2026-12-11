"""S2 confirmation of the version 7 candidate (v6 + both), read 12-10 12:50 PM from the cluster folder runs/s2_both_j{1..5}_tom40_1210,
s2_both_fresh_1210, s2_v6_fresh_1210 (compare script s2_compare_1210.py / s2_compare_fresh_1210.py). Start jitter 0 is the first round.
Jitter 4 is 39 of 40 plots (plot 3 died at start, rerun is job 90068). Style as s2_journal_style.py: one color per setup, labels on the data."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
C_V5, C_V6, C_BOTH = "#8a8a8a", "#257de0", "#6a4ce2"
# both: picked %, seconds a tomato for start jitter 0..5, then fresh plots 41 to 80
both_pct = [91.88, 91.31, 91.28, 91.43, 91.41, 91.24, 90.84]
both_spt = [4.154, 4.173, 4.181, 4.113, 4.153, 4.112, 3.989]
v6 = {0: (84.98, 3.974), 6: (85.01, 3.934)}
v5_band = (79.0, 79.5, 3.772, 3.830)     # five jitters of version 5, from the 12-08 record
v5_fresh = (78.8, 3.826)
falls = {1: "a dog fell, plot 18", 4: "a dog fell, plot 21"}
X = [0, 1, 2, 3, 4, 5, 6.9]
hard = ["5", "7", "5", "5", "?", "9", "both 4, v6 9"]
xt = ["start 0\n" + hard[0] + " hard", "start 1\n" + hard[1] + " hard", "start 2\n" + hard[2] + " hard", "start 3\n" + hard[3] + " hard",
      "start 4\n" + hard[4] + " hard", "start 5\n" + hard[5] + " hard", "fresh plots 41 to 80\n" + hard[6] + " hard"]

fig = plt.figure(figsize=(7.2, 5.5))
axA = fig.add_axes([0.085, 0.515, 0.895, 0.375])
axB = fig.add_axes([0.085, 0.175, 0.895, 0.255])


def card(ax, ylim):
    ax.set_facecolor(CARD)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="white", lw=1.1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7, colors=SUB)
    ax.set_xlim(-0.7, 7.55); ax.set_ylim(*ylim)


card(axA, (76.5, 95)); card(axB, (3.15, 4.5))
for ax, ch in ((axA, "A"), (axB, "B")):
    ax.text(-0.052, 1.06, ch, transform=ax.transAxes, fontsize=11, fontweight="bold", color=INK, va="bottom")
axA.set_xticks([]); axB.set_xticks(X); axB.set_xticklabels(xt, fontsize=6.6, color=INK)
axA.set_ylabel("Tomatoes picked (% of 360 per plot set)", fontsize=7, color=SUB)
axB.set_ylabel("Seconds a tomato", fontsize=7, color=SUB)
axA.set_yticks([80, 85, 90, 95]); axB.set_yticks([3.4, 3.8, 4.2])

# version 5 reference (gray)
axA.axhspan(v5_band[0], v5_band[1], xmin=0.0, xmax=0.78, color=C_V5, alpha=0.35, lw=0)
axA.text(2.5, 77.6, "v5, five start jitters: 79.0 to 79.5", fontsize=6.6, color="#555555", ha="center", va="bottom")
axB.axhspan(v5_band[2], v5_band[3], xmin=0.0, xmax=0.78, color=C_V5, alpha=0.35, lw=0)
axB.text(2.5, 3.855, "v5, five start jitters: 3.77 to 3.83", fontsize=6.6, color="#555555", ha="center", va="bottom")
axA.scatter([X[6] - 0.42], [v5_fresh[0]], s=26, color=C_V5, edgecolor="white", linewidth=0.6, zorder=3)
axB.scatter([X[6] - 0.42], [v5_fresh[1]], s=26, color=C_V5, edgecolor="white", linewidth=0.6, zorder=3)
axA.text(X[6] - 0.42, v5_fresh[0] - 0.9, "v5 78.8", fontsize=6.4, color="#555555", ha="center", va="top")
axB.text(X[6] - 0.42, v5_fresh[1] - 0.05, "3.83", fontsize=6.4, color="#555555", ha="center", va="top")

# goals and the speed limit of the freeze rule
axA.axhline(88, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=2)
axA.text(7.5, 88.25, "goal 88%", fontsize=6.8, color=INK, ha="right", va="bottom")
axB.axhline(3.3, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=2)
axB.text(7.5, 3.33, "goal 3.3 s", fontsize=6.8, color=INK, ha="right", va="bottom")
axB.axhline(4.174, color=INK, lw=0.9, ls=(0, (1, 2)), zorder=2)
axB.text(7.5, 4.205, "v6 + 0.2 s (rule limit)", fontsize=6.8, color=INK, ha="right", va="bottom")

for i, x in enumerate(X):
    dx = 0.2 if i in (0, 6) else 0.0
    if i == 6:
        dx = 0.42
    part = (i == 4)
    for ax, y, fmt, off in ((axA, both_pct[i], "%.1f", 0.55), (axB, both_spt[i], "%.2f", -0.07)):
        ax.scatter([x + dx], [y], s=38, color=("white" if part else C_BOTH), edgecolor=C_BOTH, linewidth=1.4 if part else 0.6, zorder=4)
        if i in falls:
            ax.scatter([x + dx], [y], s=95, facecolor="none", edgecolor=INK, linewidth=1.1, zorder=5)
        ax.text(x + dx, y + off, fmt % y, fontsize=6.6, color=INK, ha="center", va=("bottom" if off > 0 else "top"), zorder=6)
    if i in v6:
        py, ps = v6[i]
        v6dx = -0.2 if i == 0 else 0.0
        axA.scatter([x + v6dx], [py], s=38, color=C_V6, edgecolor="white", linewidth=0.6, zorder=4)
        axB.scatter([x + v6dx], [ps], s=38, color=C_V6, edgecolor="white", linewidth=0.6, zorder=4)
        axA.text(x + v6dx, py - 0.6, "%.1f" % py, fontsize=6.6, color=INK, ha="center", va="top")
        axB.text(x + v6dx, ps - 0.05, "%.2f" % ps, fontsize=6.6, color=INK, ha="center", va="top")
for i, note in falls.items():
    axA.annotate(note, xy=(X[i], both_pct[i] - 0.15), xytext=(X[i], 86.4), fontsize=6.7, color=INK, ha="center", va="top",
                 arrowprops=dict(arrowstyle="-", lw=0.8, color=INK, shrinkA=1, shrinkB=4))
axA.text(-0.58, 94.4, "v6 + both", color=C_BOTH, fontsize=7.6, fontweight="bold", va="top")
axA.text(-0.58, 83.4, "v6", color=C_V6, fontsize=7.6, fontweight="bold", va="top")
axA.text(4.0, 93.9, "hollow dot: 39 of 40 plots, plot 3 is being rerun", fontsize=6.4, color=SUB, ha="center", va="top")

fig.text(0.085, 0.955, "Version 7 candidate on 40 tomato plots: six start jitters and 40 fresh plots", fontsize=8.6, fontweight="bold", color=INK, va="bottom")
fig.text(0.085, 0.93, "Dot = one full run of 40 plots. Ringed dots had a dog fall (no robot fell).", fontsize=7, color=SUB, va="bottom")
fig.text(0.085, 0.085, "Freeze rule written before the results:", fontsize=7, color=INK, fontweight="bold", va="top")
fig.text(0.085, 0.062, "picks mean 91.3% (needs 88%): yes   |   falls 2 in 200 plot-runs (limit 1): NO   |   hard plots 4 to 9 (limit 12): yes", fontsize=6.9, color=INK, va="top")
fig.text(0.085, 0.040, "mean +0.17 s a tomato vs v6 (limit +0.2): yes   |   fresh plots +21.0 per plot, 2 standard errors 2.45, no fall: yes", fontsize=6.9, color=INK, va="top")
fig.savefig("s2_confirm_1210.png", dpi=300)
fig.savefig("s2_confirm_1210.pdf")
print("mean picks j1..j5", round(np.mean(both_pct[1:6]), 2), "mean spt j1..j5", round(np.mean(both_spt[1:6]), 3), "vs v6", round(np.mean(both_spt[1:6]) - 3.974, 3))
