"""F11: team ablation hedge on v6 (tomato, plots 1 to 40, 2,400 s). Base s1_v6_tom40_1210: 12,237 picked, 3.974 s a tomato, 6 hard plots.
Paired per plot, arm minus base, mean and 2 standard errors. Reads f11_ablation_v6_hedge_1210.csv.
CUDA_VISIBLE_DEVICES=-1 python -I f11_ablation_v6_hedge_1210.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
COLS = ["#d9822b", "#6a6a6a", "#2b7fd9"]
rows = list(csv.DictReader(open("f11_ablation_v6_hedge_1210.csv", encoding="utf-8")))
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.9))
fig.subplots_adjust(left=0.085, right=0.985, top=0.74, bottom=0.2, wspace=0.28)
specs = [("picks_paired", "picks_2se", "Tomatoes picked per plot, part off minus v6", (-14, 14)),
         ("seconds_paired", "seconds_2se", "Seconds per plot, part off minus v6", (-130, 560))]
for ax, (m, e, title, yl) in zip(axes, specs):
    ax.set_facecolor(CARD)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.grid(axis="y", color="white", lw=1.1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7.2, colors=SUB)
    ax.axhline(0, color=INK, lw=1.0, zorder=2)
    for xi, r in enumerate(rows):
        v, s = float(r[m]), float(r[e])
        ax.errorbar([xi], [v], yerr=[s], color=COLS[xi], lw=2.0, capsize=4, fmt="none", zorder=4)
        ax.scatter([xi], [v], s=58, color=COLS[xi], edgecolor="white", linewidth=0.8, zorder=5)
        ax.text(xi + 0.16, v, "%+.1f" % v, fontsize=7.6, color=INK, va="center", ha="left", zorder=6)
    ax.set_xticks(range(3))
    ax.set_xticklabels(["Spare dog\noff", "Dog zones\noff", "Flank direct +\nposition off"], fontsize=7.2, color=INK)
    ax.set_xlim(-0.6, 2.9)
    ax.set_ylim(*yl)
    ax.set_title(title, fontsize=7.8, color=INK, fontweight="bold", loc="left", pad=4)
fig.text(0.085, 0.955, "Turning one team part off on version 6: tomato, 40 plots (a hedge, not a frozen setting)", fontsize=9.0, fontweight="bold", color=INK, va="bottom")
fig.text(0.085, 0.905, "Dot = mean over 40 plots, bar = 2 standard errors. Picks stay within noise; seconds rise a lot when the spare dog or flank direct and position are off.", fontsize=6.4, color=INK, va="bottom")
fig.text(0.085, 0.855, "Seconds a tomato: v6 3.974, spare off 5.533, zones off 3.948, direct and position off 5.121. No humanoid or dog fall in any run.", fontsize=6.4, color=SUB, va="bottom")
fig.text(0.085, 0.805, "Re-run on whichever setting is frozen later. Rule of 2:45 PM, written before any result.", fontsize=6.4, color=SUB, va="bottom")
fig.savefig("f11_ablation_v6_hedge_1210.png", dpi=300)
fig.savefig("f11_ablation_v6_hedge_1210.pdf")
import PIL.Image as I
im = I.open("f11_ablation_v6_hedge_1210.png"); im.thumbnail((940, 940)); im.save("f11_ablation_v6_hedge_1210_small.png")
print("ok")
