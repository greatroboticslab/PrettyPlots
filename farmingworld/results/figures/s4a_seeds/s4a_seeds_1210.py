"""S4a: memory model on three seeds (12-10). Data: the cluster folder team_wm/runs/s4a_{nomem,final}_s{0,1,2}_*.json (ahead_held_out, model)
and memv3_ahead_bounds.json, s4a_bounds_s1.json, s4a_bounds_s2.json (held_out_scores, rule). Each seed holds out a different 36 jobs.
Style: older Science Robotics patterns (our private notes on older journal figures, not in this repo): every seed a dot, one color per model, labels on the data."""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
groups = ["never seen", "seen minutes ago", "seen a day ago", "in view"]
D = {}  # percent of correct "will the G1 stand here again" answers, seeds 0, 1, 2
# the numbers once typed here now live in s4a_seeds_1210.csv, copied verbatim (lines starting with # are notes)
for r in csv.DictReader(line for line in open("s4a_seeds_1210.csv", encoding="utf-8") if not line.startswith("#")):
    assert r["group"] == groups[len(D.get(r["model"], []))]
    D.setdefault(r["model"], []).append([float(r["seed_0"]), float(r["seed_1"]), float(r["seed_2"])])
col = {"No memory": "#8a8a8a", "Learned memory": "#257de0", "Simple rule": "#00b894"}
order = list(D)
fig = plt.figure(figsize=(7.2, 3.9))
ax = fig.add_axes([0.085, 0.16, 0.895, 0.74])
ax.set_facecolor(CARD)
for s in ("top", "right", "left", "bottom"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", color="white", lw=1.1)
ax.set_axisbelow(True)
ax.tick_params(length=0, labelsize=7.2, colors=SUB)
rng = np.random.default_rng(5)
w = 0.26
for gi in range(4):
    for mi, name in enumerate(order):
        x = gi + (mi - 1) * 0.30
        v = np.array(D[name][gi])
        ax.scatter(x + rng.uniform(-0.06, 0.06, 3), v, s=16, color=col[name], edgecolor="white", linewidth=0.5, zorder=3)
        ax.plot([x - w / 2, x + w / 2], [v.mean(), v.mean()], color=INK, lw=2.0, zorder=4, solid_capstyle="butt")
        ax.text(x, v.max() + 1.2, "%.1f" % v.mean(), ha="center", va="bottom", fontsize=6.6, color=INK)
ax.set_xlim(-0.55, 3.55); ax.set_ylim(40, 103)
ax.set_xticks(range(4)); ax.set_xticklabels(groups, fontsize=7.8, color=INK)
ax.set_yticks([40, 60, 80, 100])
ax.set_ylabel("Correct answers on held-out jobs (%)", fontsize=7.8, color=SUB)
# direct labels for the three models, on the first group, above the dots
for mi, name in enumerate(order):
    ax.text(0 + (mi - 1) * 0.30, 41.0, name.replace(" ", "\n"), ha="center", va="bottom", fontsize=6.4, color=col[name] if name != "No memory" else "#555555", fontweight="bold")
# gaps
for gi in (1, 2):
    gap = np.mean(D["Learned memory"][gi]) - np.mean(D["No memory"][gi])
    lo = min(D["Learned memory"][gi]) - 1
    ax.annotate("", xy=(gi + 0.0, np.mean(D["Learned memory"][gi]) - 1.5), xytext=(gi - 0.22, np.mean(D["No memory"][gi]) + 7.0),
                arrowprops=dict(arrowstyle="-|>", lw=0.8, color=INK, shrinkA=0, shrinkB=0))
    ax.text(gi - 0.17, 66.5 if gi == 1 else 66.5, "+%.1f" % gap, fontsize=8, fontweight="bold", color=INK, ha="right", va="center")
fig.text(0.085, 0.935, "Three seeds, each holding out a different 36 of the 240 jobs. Dot = one seed, black bar = mean of the three.", fontsize=7.2, color=INK, va="bottom")
fig.savefig("s4a_seeds_1210.png", dpi=300)
fig.savefig("s4a_seeds_1210.pdf")
for gi, g in enumerate(groups):
    print(g, {n: round(float(np.mean(D[n][gi])), 1) for n in order})
