"""F4: where the tomatoes that were not picked went. First run of 40 plots (start jitter 0), 14,400 tomatoes each.
Reads f4_where_fruit_went_1210.csv (left_groups summed over run_N.jsonl on the cluster; each row sums to 14,400 with the picked column).
Groups: planner skipped (judged out of reach or in the leaves), no stand available, dropped when the plan changed, arm gave up (reach timed out),
other (no bin room, stand not reached, in hand at the end). Grayscale on purpose: color elsewhere means a setting, here the segments name reasons."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
rows = list(csv.DictReader(open(os.path.join(HERE, "f4_where_fruit_went_1210.csv"), encoding="utf-8")))
keys = ["planner_skipped", "no_stand", "dropped_on_replan", "arm_gave_up", "other"]
names = ["Planner skipped it\n(out of reach, in the leaves)", "No stand\navailable", "Dropped when\nthe plan changed", "Arm gave up\n(reach timed out)", "Other"]
shade = ["#3a3a3a", "#6e6e6e", "#9c9c9c", "#c2c2c2", "#e3e3e3"]
txt = ["white", "white", INK, INK, INK]

fig = plt.figure(figsize=(7.2, 3.7))
ax = fig.add_axes([0.2, 0.2, 0.77, 0.52])
ax.set_facecolor(CARD)
for s in ax.spines.values():
    s.set_visible(False)
ax.grid(axis="x", color="white", lw=1.1); ax.set_axisbelow(True)
ax.tick_params(length=0, labelsize=7, colors=SUB)
n = len(rows)
for i, r in enumerate(rows):
    y = n - 1 - i
    left = 0
    for k, sh, tc in zip(keys, shade, txt):
        v = int(r[k])
        ax.barh(y, v, left=left, height=0.62, color=sh, edgecolor="white", linewidth=1.2)
        if v >= 110:
            ax.text(left + v / 2, y, format(v, ","), ha="center", va="center", fontsize=7, color=tc, fontweight="bold")
        left += v
    ax.text(left + 40, y, "%s not picked" % format(left, ","), ha="left", va="center", fontsize=6.8, color=SUB)
    pk = int(r["picked"])
    ax.text(-60, y, "%s\n%.1f%% picked" % (r["setting"], 100.0 * pk / 14400), ha="right", va="center", fontsize=7.4, color=INK, fontweight="bold")
ax.set_xlim(0, 3400); ax.set_ylim(-0.6, n - 0.4)
ax.set_yticks([])
ax.set_xticks([0, 1000, 2000, 3000]); ax.set_xticklabels(["0", "1,000", "2,000", "3,000"])
ax.set_xlabel("Tomatoes not picked, of 14,400 (40 plots)", fontsize=7, color=SUB)
# legend row above the bars, in the same order and shades
x0 = 0.2
widths = [0.19, 0.13, 0.15, 0.15, 0.08]
xs = [0.2, 0.395, 0.53, 0.685, 0.84]
for x, nm, sh in zip(xs, names, shade):
    fig.patches.append(plt.Rectangle((x, 0.84), 0.016, 0.045, transform=fig.transFigure, facecolor=sh, edgecolor="white", lw=0.8))
    fig.text(x + 0.022, 0.862, nm, fontsize=6.4, color=INK, va="center", ha="left", linespacing=1.15)
fig.text(0.04, 0.965, "Where the tomatoes that were not picked went", fontsize=8.8, fontweight="bold", color=INK, va="top")
fig.text(0.04, 0.095, "First run of 40 plots per setting (start jitter 0): counts of one run, not averages of the five jitters. Each bar plus its picked count makes 14,400.", fontsize=6.5, color=INK, va="top")
fig.text(0.04, 0.062, "Planner-skipped fruit falls from 1,961 (v5) to 711 (v6) to 346 (0.45 m stands). With the 0.45 m stands, no stand available (493) is the largest group left.", fontsize=6.5, color=INK, va="top")
fig.savefig(os.path.join(HERE, "f4_where_fruit_went_1210.png"), dpi=300)
fig.savefig(os.path.join(HERE, "f4_where_fruit_went_1210.pdf"))
fig.savefig(os.path.join(HERE, "f4_where_fruit_went_1210_small.png"), dpi=130)
print("ok")
