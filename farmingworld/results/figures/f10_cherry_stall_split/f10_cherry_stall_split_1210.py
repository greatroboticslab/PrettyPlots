"""F10: cherry tomato, 40 plots, 3,600 s cap (diagnostic 2d, 12-10): picked fruit split by whether the run hit the cap.
Post hoc and descriptive: the groups are chosen by the outcome. Reads f10_cherry_stall_split_1210.csv.
CUDA_VISIBLE_DEVICES=-1 python -I f10_cherry_stall_split_1210.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD, V6 = "#1a1a1a", "#555555", "#f1f1f1", "#9a9a9a"
COL = {"0.45 m": "#6a4ce2", "0.47 m": "#00b894"}
rows = list(csv.DictReader(open("f10_cherry_stall_split_1210.csv", encoding="utf-8")))
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.9), sharey=True)
fig.subplots_adjust(left=0.085, right=0.985, top=0.74, bottom=0.15, wspace=0.08)
for ax, s in zip(axes, ["0.45 m", "0.47 m"]):
    ax.set_facecolor(CARD)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.grid(axis="y", color="white", lw=1.1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7.4, colors=SUB)
    sub = [r for r in rows if r["setting"] == s]
    for gi, r in enumerate(sub):
        a, v = int(r["picked_setting"]), int(r["picked_v6"])
        ax.bar(gi - 0.18, v, width=0.34, color=V6, zorder=3)
        ax.bar(gi + 0.18, a, width=0.34, color=COL[s], zorder=3)
        ax.text(gi - 0.18, v + 90, "{:,}".format(v), ha="center", va="bottom", fontsize=7.4, color=INK)
        ax.text(gi + 0.18, a + 90, "{:,}".format(a), ha="center", va="bottom", fontsize=7.4, color=INK)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["13 plots that hit the cap\n(a long carry phase)", "27 plots that did not"], fontsize=7.4, color=INK)
    ax.set_xlim(-0.6, 1.6)
    ax.set_title(s + " stands against v6", fontsize=8.6, color=INK, fontweight="bold", loc="left", pad=4)
    ax.bar([9], [0], color=V6, label="v6")
    ax.bar([9], [0], color=COL[s], label=s)
    ax.legend(loc="upper left", fontsize=7, frameon=False)
axes[0].set_ylim(0, 7800)
axes[0].set_ylabel("Fruit picked (sum over the plots)", fontsize=7.6, color=SUB)
fig.text(0.085, 0.955, "Cherry tomato at the 3,600 s cap: where the loss sits", fontsize=9.4, fontweight="bold", color=INK, va="bottom")
fig.text(0.085, 0.905, "Picks equal the 2,400 s run on all 40 plots, so the cap is not the cause. The loss is in the 13 runs that stall.", fontsize=6.6, color=INK, va="bottom")
fig.text(0.085, 0.855, "On the 27 other plots the larger stands pick 25.4 (0.45 m) and 21.8 (0.47 m) more per plot than v6 (2 se 3.6 and 3.2).", fontsize=6.6, color=SUB, va="bottom")
fig.text(0.085, 0.795, "Post hoc split: the two groups were chosen by the outcome, so it describes the loss and does not claim a gain.", fontsize=6.6, color=SUB, va="bottom")
fig.savefig("f10_cherry_stall_split_1210.png", dpi=300)
fig.savefig("f10_cherry_stall_split_1210.pdf")
import PIL.Image as I
im = I.open("f10_cherry_stall_split_1210.png"); im.thumbnail((940, 940)); im.save("f10_cherry_stall_split_1210_small.png")
print("ok")
