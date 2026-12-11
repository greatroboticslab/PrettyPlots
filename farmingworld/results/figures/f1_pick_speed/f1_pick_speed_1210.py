"""F1: picked tomatoes (%) against seconds a tomato, one dot per full run of 40 plots.
Reads f1_pick_speed_1210.csv (append a row when a batch is read). Lab style: light gray card, one color per setting, labels on the data.
Settings: v5 (gray), v6 (blue), candidate = v6 + reach-rule stands at 0.45 m with halved margins (violet), m47 = same with 0.47 m (aqua)."""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
COL = {"v5": "#8a8a8a", "v6": "#257de0", "candidate": "#6a4ce2", "m47": "#00b894"}
NAME = {"v5": "v5", "v6": "v6", "candidate": "0.45 m stands", "m47": "0.47 m stands"}

rows = list(csv.DictReader(open(os.path.join(HERE, "f1_pick_speed_1210.csv"), encoding="utf-8")))
for r in rows:
    r["x"] = float(r["sec_per_tomato"]); r["y"] = float(r["picked_pct"])
    r["falls"] = int(r["dog_falls"]) if r["dog_falls"] else 0
    r["fresh"] = r["batch"].startswith("fresh")

fig = plt.figure(figsize=(7.2, 4.6))
ax = fig.add_axes([0.075, 0.2, 0.9, 0.63])
ax.set_facecolor(CARD)
for s in ax.spines.values():
    s.set_visible(False)
ax.grid(color="white", lw=1.1); ax.set_axisbelow(True)
ax.tick_params(length=0, labelsize=7, colors=SUB)
ax.set_xlim(3.2, 4.4); ax.set_ylim(76, 95)
ax.set_xticks([3.3, 3.6, 3.9, 4.2]); ax.set_yticks([80, 85, 90, 95])
ax.set_xlabel("Seconds a tomato (lower is faster)", fontsize=7.2, color=SUB)
ax.set_ylabel("Tomatoes picked (% of 360 a plot)", fontsize=7.2, color=SUB)

# v5 band (five start jitters) as a gray box
v5 = [r for r in rows if r["setting"] == "v5" and "band" in r["batch"]]
x0, x1 = min(r["x"] for r in v5), max(r["x"] for r in v5)
y0, y1 = min(r["y"] for r in v5), max(r["y"] for r in v5)
ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=COL["v5"], alpha=0.45, edgecolor=COL["v5"], lw=0.9, zorder=2))

# goal
ax.scatter([3.3], [88], marker="*", s=95, color=INK, zorder=6)
ax.axhline(88, color=INK, lw=0.8, ls=(0, (4, 3)), zorder=1)
ax.axvline(3.3, color=INK, lw=0.8, ls=(0, (4, 3)), zorder=1)
ax.text(3.315, 88.45, "goal: 88% at 3.3 s a tomato", fontsize=6.8, color=INK, ha="left", va="bottom")

# dots
for r in rows:
    if r["setting"] == "v5" and "band" in r["batch"]:
        continue
    c = COL[r["setting"]]
    mk = "s" if r["fresh"] else "o"
    ax.scatter([r["x"]], [r["y"]], s=34, marker=mk, color=c, edgecolor="white", linewidth=0.6, zorder=4)
    if r["falls"]:
        ax.scatter([r["x"]], [r["y"]], s=110, marker="o", facecolor="none", edgecolor=INK, linewidth=1.1, zorder=5)

# five-jitter means (start 1 to 5), a thin line between v6 and candidate
def mean5(s):
    sel = [r for r in rows if r["setting"] == s and r["batch"] in ("start 1", "start 2", "start 3", "start 4", "start 5")]
    return np.mean([r["x"] for r in sel]), np.mean([r["y"] for r in sel]), len(sel)
mv = mean5("v6")
# extra seconds per extra tomato: (time at the setting's picks minus time at v6's picks) / extra tomatoes, 14,400 tomatoes a batch
def per_extra(m):
    tv, tm = mv[0] * mv[1] / 100 * 14400, m[0] * m[1] / 100 * 14400
    return (tm - tv) / ((m[1] - mv[1]) / 100 * 14400)
mc = mean5("candidate")
has47 = mean5("m47")[2] > 0
m47m = mean5("m47") if has47 else None
lines = ["against v6 over five start jitters:",
         "0.45 m stands: +%.1f points, +%.2f s a tomato, about %.1f s per extra tomato" % (mc[1] - mv[1], mc[0] - mv[0], per_extra(mc))]
if has47:
    lines.append("0.47 m stands: +%.1f points, +%.2f s a tomato, about %.1f s per extra tomato" % (m47m[1] - mv[1], m47m[0] - mv[0], per_extra(m47m)))
per_extra_c = per_extra(mc)
ax.text(3.45, 87.1, "\n".join(lines), fontsize=6.7, color=INK, ha="left", va="top", linespacing=1.35)

# group labels on the data
ax.text(x0 - 0.012, (y0 + y1) / 2, "v5: box is five start jitters,\nsquare is the fresh plots", fontsize=6.8, color="#555555", ha="right", va="center")
ax.text(3.80, 83.2, "v6", fontsize=7.8, color=COL["v6"], fontweight="bold", ha="left", va="top")
ax.text(4.18, 92.9, "0.45 m stands", fontsize=7.8, color=COL["candidate"], fontweight="bold", ha="right", va="bottom")
if has47:
    ax.text(m47m[0] - 0.045, m47m[1] - 0.75, "0.47 m stands", fontsize=7.8, color=COL["m47"], fontweight="bold", ha="right", va="top")

fig.text(0.075, 0.955, "Picked tomatoes against speed, one dot per run of 40 plots", fontsize=8.8, fontweight="bold", color=INK, va="bottom")
fig.text(0.075, 0.918, "Circles are start jitters, squares are the 40 fresh plots. A ring means a dog fell in that run. No robot fell in any run.", fontsize=6.9, color=SUB, va="bottom")
jit = lambda st: [r for r in rows if r["setting"] == st and r["batch"] in ("start 1", "start 2", "start 3", "start 4", "start 5")]
nj = len(jit("m47"))
m47txt = ("The 0.47 m stands have one run so far (0 falls)." if nj == 0 else
          "0.47 m stands: %d in %d plot-runs (%d jitters read)." % (sum(r["falls"] for r in jit("m47")), 40 * nj, nj))
fig.text(0.075, 0.095, "Dog falls in the five start jitters (200 plot-runs): v5 1, v6 %d, 0.45 m stands %d (written limit 1, missed). %s" % (
    sum(r["falls"] for r in jit("v6")), sum(r["falls"] for r in jit("candidate")), m47txt), fontsize=6.7, color=INK, va="top")
fig.text(0.075, 0.062, "The 3.3 s goal is not reached by any setting. 0.45 m stands: reach-rule stand at 0.45 m with halved margins. Gray box: v5 range over five jitters.", fontsize=6.7, color=SUB, va="top")
fig.savefig(os.path.join(HERE, "f1_pick_speed_1210.png"), dpi=300)
fig.savefig(os.path.join(HERE, "f1_pick_speed_1210.pdf"))
fig.savefig(os.path.join(HERE, "f1_pick_speed_1210_small.png"), dpi=130)
print("mean5 v6", mv, "candidate", mc, "m47", m47m, "per extra tomato 0.45:", round(per_extra_c, 2), "0.47:", round(per_extra(m47m), 2) if has47 else None)
