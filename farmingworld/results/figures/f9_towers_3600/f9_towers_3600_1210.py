"""F9: towers at the 3,600 s cap, picked fruit per plot minus v6 (10 plots), the check written 6:55 PM 12-10 (rule 2b).
Reads f9_towers_3600_1210.csv.  CUDA_VISIBLE_DEVICES=-1 python -I f9_towers_3600_1210.py"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
COL = {"0.45 m": "#6a4ce2", "0.47 m": "#00b894"}
rows = list(csv.DictReader(open("f9_towers_3600_1210.csv", encoding="utf-8")))
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.9), sharey=True)
fig.subplots_adjust(left=0.095, right=0.985, top=0.74, bottom=0.14, wspace=0.08)
rng = np.random.RandomState(3)
for ax, tower in zip(axes, ["Standard tower", "Turned tower"]):
    ax.set_facecolor(CARD)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.grid(axis="y", color="white", lw=1.1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7.4, colors=SUB)
    ax.axhline(0, color=INK, lw=1.0, zorder=2)
    for xi, s in enumerate(["0.45 m", "0.47 m"]):
        v = np.array([float(r["picked_minus_v6"]) for r in rows if r["tower"] == tower and r["setting"] == s])
        m, e = v.mean(), 2 * v.std(ddof=1) / np.sqrt(len(v))
        ax.scatter(xi + rng.uniform(-0.12, 0.12, len(v)), v, s=14, color=COL[s], alpha=0.45, zorder=3, linewidths=0)
        ax.errorbar([xi], [m], yerr=[e], color=COL[s], lw=2.0, capsize=4, zorder=4, fmt="none")
        ax.scatter([xi], [m], s=58, color=COL[s], edgecolor="white", linewidth=0.8, zorder=5)
        ax.text(xi + 0.2, m, "%+.1f" % m, fontsize=7.6, color=INK, va="center", ha="left", zorder=6)
        ax.text(xi, -62, "bar = 2 se %.1f" % e, fontsize=6.4, color=SUB, ha="center", va="bottom")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0.45 m stands", "0.47 m stands"], fontsize=7.6, color=INK)
    ax.set_xlim(-0.6, 1.6)
    ax.set_title(tower, fontsize=8.6, color=INK, fontweight="bold", loc="left", pad=4)
axes[0].set_ylim(-66, 62)
axes[0].set_ylabel("Picked fruit per plot, minus v6", fontsize=7.6, color=SUB)
axes[1].text(0.5, -22, "both settings gave identical\nnumbers on every plot\n-50 fruit of 5,030 (-1.0%)\nwhole bar below zero:\nfails the written rule", fontsize=6.6, color=INK, ha="center", va="top")
fig.text(0.095, 0.955, "Towers at the 3,600 s cap: picked fruit against v6, 10 plots", fontsize=9.4, fontweight="bold", color=INK, va="bottom")
fig.text(0.095, 0.905, "Small dots = single plots, big dot = mean, bar = 2 standard errors. The rule fails a setting when the whole bar sits below zero.", fontsize=6.4, color=INK, va="bottom")
fig.text(0.095, 0.855, "Standard tower: 0.45 m +29.3, 0.47 m +26.0 (both pass).  v6 totals match the 12-05 runs exactly (4,585 and 5,030 of 5,069).", fontsize=6.6, color=SUB, va="bottom")
fig.text(0.095, 0.795, "No humanoid or dog fall in any run. Hard plots: standard 3 / 3 / 3, turned 4 (v6) / 3 / 3.", fontsize=6.6, color=SUB, va="bottom")
fig.savefig("f9_towers_3600_1210.png", dpi=300)
fig.savefig("f9_towers_3600_1210.pdf")
import PIL.Image as I
im = I.open("f9_towers_3600_1210.png"); im.thumbnail((940, 940)); im.save("f9_towers_3600_1210_small.png")
print("ok")
