"""F8: all-crops check, picked fruit against v6, percent of v6's picks per plot, 10 plots per arm, bars = 2 standard errors.
Reads f8_all_crops_1210.csv.  CUDA_VISIBLE_DEVICES=-1 python -I f8_all_crops_1210.py"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
COL = {"0.45 m": "#6a4ce2", "0.47 m": "#00b894"}
rows = list(csv.DictReader(open("f8_all_crops_1210.csv", encoding="utf-8")))
arms = []
for r in rows:
    if r["arm"] not in arms:
        arms.append(r["arm"])
fig = plt.figure(figsize=(7.2, 3.9))
ax = fig.add_axes([0.085, 0.14, 0.895, 0.70])
ax.set_facecolor(CARD)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.grid(axis="y", color="white", lw=1.1)
ax.set_axisbelow(True)
ax.tick_params(length=0, labelsize=7.2, colors=SUB)
ax.axhline(0, color=INK, lw=1.0, zorder=2)
for gi, arm in enumerate(arms):
    for r in [r for r in rows if r["arm"] == arm]:
        v6pp = float(r["v6_picked"]) / 10.0
        if v6pp == 0:
            continue
        dx = -0.13 if r["setting"] == "0.45 m" else 0.13
        pct = 100.0 * float(r["diff_per_plot"]) / v6pp
        err = 100.0 * float(r["two_se_per_plot"]) / v6pp
        c = COL[r["setting"]]
        ax.errorbar([gi + dx], [pct], yerr=[err], color=c, lw=1.3, capsize=2.5, zorder=3, fmt="none")
        ax.scatter([gi + dx], [pct], s=34, color=c, edgecolor="white", linewidth=0.6, zorder=4)
        ax.text(gi + dx + (-0.045 if dx < 0 else 0.045), pct, "%+.1f" % pct, fontsize=6.6, color=INK,
                ha="right" if dx < 0 else "left", va="center", zorder=5)
        if r["note"].startswith("fails"):
            ax.annotate("0.45 m fails the written rule:\nbar sits fully below zero", xy=(gi + dx, pct - err - 0.5), xytext=(gi + 0.55, -30), fontsize=6.4, color=INK, ha="center",
                        arrowprops=dict(arrowstyle="-", lw=0.7, color=INK))
    if arm == "Strawberry":
        ax.text(gi, 3, "no fruit picked\nin any setting\n(v6 too)", fontsize=6.6, color=SUB, ha="center", va="bottom")
ax.set_xticks(range(len(arms)))
ax.set_xticklabels(arms, fontsize=7.4, color=INK)
ax.set_ylim(-52, 24)
ax.set_xlim(-0.6, len(arms) - 0.4)
ax.set_ylabel("Picked fruit against v6 (% of v6's picks)", fontsize=7.6, color=SUB)
fig.text(0.085, 0.955, "All-crops check: picked fruit against v6, 10 plots per arm", fontsize=9.4, fontweight="bold", color=INK, va="bottom")
fig.text(0.085, 0.905, "Dot = difference from v6, bar = 2 standard errors. The rule fails a setting only when the whole bar sits below zero.", fontsize=7.0, color=INK, va="bottom")
fig.text(0.085, 0.865, "● 0.45 m stands", fontsize=7.4, color=COL["0.45 m"], fontweight="bold", va="bottom")
fig.text(0.26, 0.865, "● 0.47 m stands", fontsize=7.4, color=COL["0.47 m"], fontweight="bold", va="bottom")
fig.text(0.085, 0.035, "Towers ran 2,400 s (time-bound). No humanoid fall in any run. Turned tower: both settings gave identical numbers. Cherry tomato bars are wide (10 plots).", fontsize=6.8, color=SUB, va="bottom")
fig.savefig("f8_all_crops_1210.png", dpi=300)
fig.savefig("f8_all_crops_1210.pdf")
import PIL.Image as I
im = I.open("f8_all_crops_1210.png"); im.thumbnail((940, 940)); im.save("f8_all_crops_1210_small.png")
print("ok")
