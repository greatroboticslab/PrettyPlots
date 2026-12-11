"""S2 first round redrawn in the older Science Robotics style (12-10). Test of Zhang's reference.
Data: figures_paper1/s2_per_plot_1210.csv, read from the cluster runs folder ({s1_v5,s1_v6,s2_marg,s2_min45,s2_both}_tom40_1210)
(run_N.jsonl, picked and seconds per plot); the per-setup sums were checked against 11,441 / 12,237 / 12,472 / 12,965 / 13,231.
Patterns taken from our private notes on older journal figures (not in this repo): one color = one method in every panel, labels on the data,
every plot shown as a dot, light gray panel cards, panel letters, outliers named. Palette validated 12-10 (blue, orange, aqua, violet)."""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
keys = ["v5", "v6", "mg", "m45", "both"]
names = {"v5": "v5", "v6": "v6", "mg": "v6 + half\nmargins", "m45": "v6 + stand\n0.45 m", "both": "v6 + both"}
col = {"v5": "#8a8a8a", "v6": "#257de0", "mg": "#00b894", "m45": "#f47230", "both": "#6a4ce2"}
total_all = 14400.0

rows = list(csv.DictReader(open("s2_per_plot_1210.csv")))
P = {k: np.array([int(r[k + "_picked"]) for r in rows], float) for k in keys}
T = {k: np.array([int(r[k + "_spt_x100"]) for r in rows], float) / 100.0 for k in keys}
agg_spt = {"v5": 3.771, "v6": 3.974, "mg": 3.959, "m45": 4.163, "both": 4.154}   # all-in seconds a tomato, from s2_compare_1210.py
for k in keys:
    assert len(P[k]) == 40
want = {"v5": 11441, "v6": 12237, "mg": 12472, "m45": 12965, "both": 13231}
for k in keys:
    assert int(P[k].sum()) == want[k], k

fig = plt.figure(figsize=(7.2, 5.9))
axA = fig.add_axes([0.075, 0.545, 0.905, 0.395])
axB = fig.add_axes([0.075, 0.105, 0.335, 0.33])
axC = fig.add_axes([0.51, 0.105, 0.47, 0.33])
rng = np.random.default_rng(3)


def card(ax, xlim, ylim):
    ax.set_facecolor(CARD)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="white", lw=1.1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7, colors=SUB)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)


def letter(ax, ch, dx=-0.055, dy=1.07):
    ax.text(dx, dy, ch, transform=ax.transAxes, fontsize=11, fontweight="bold", color=INK, va="bottom")


def strip(ax, data, order, xs, size=13, mean_fmt=None, mean_vals=None, mean_dy=0, mean_lw=2.2):
    for x, k in zip(xs, order):
        j = rng.uniform(-0.22, 0.22, 40)
        ax.scatter(x + j, data[k], s=size, color=col[k], edgecolor="white", linewidth=0.5, alpha=0.9, zorder=3)
        m = mean_vals[k] if mean_vals else data[k].mean()
        ax.plot([x - 0.32, x + 0.32], [m, m], color=INK, lw=mean_lw, zorder=4, solid_capstyle="butt")
        if mean_fmt:
            ax.text(x + 0.36, m, mean_fmt(k, m), fontsize=7, color=INK, va="center", ha="left", zorder=5)


# ---------------- A: tomatoes picked per plot
card(axA, (-0.6, 5.2), (195, 365))
axA.set_yticks([200, 240, 280, 320, 360])
xs = list(range(5))
strip(axA, P, keys, xs, size=15,
      mean_fmt=lambda k, m: "%.1f%%" % (100 * P[k].sum() / total_all),
      mean_vals={k: P[k].mean() for k in keys})
axA.axhline(0.88 * 360, color=INK, lw=0.9, ls=(0, (4, 2)), zorder=2)
axA.text(-0.55, 0.88 * 360 + 3, "goal 88%", fontsize=7, color=INK, va="bottom")
axA.set_xticks(xs); axA.set_xticklabels([names[k] for k in keys], fontsize=7.4, color=INK)
axA.set_ylabel("Tomatoes picked per plot (of 360)", fontsize=7.6, color=SUB)
# name the one fall
i7 = 6
axA.annotate("plot 7: a dog fell", xy=(3 + 0.0, P["m45"][i7]), xytext=(3.55, 214), fontsize=7, color=INK,
             arrowprops=dict(arrowstyle="-", lw=0.7, color="#444444", shrinkA=0, shrinkB=2), va="center")
axA.text(5.17, 365, "each dot is one of the 40 plots; black bar is the mean", fontsize=6.6, color=SUB, ha="right", va="top")
letter(axA, "A")

# ---------------- B: gain over v6, per plot
card(axB, (-0.6, 3.1), (-95, 74))
axB.set_yticks([-80, -40, 0, 40])
order = ["mg", "m45", "both"]
G = {k: P[k] - P["v6"] for k in order}
strip(axB, G, order, [0, 1, 2], size=12,
      mean_fmt=lambda k, m: "%+.1f" % m)
axB.axhline(0, color=INK, lw=1.0, zorder=2)
axB.set_xticks([0, 1, 2]); axB.set_xticklabels([names[k] for k in order], fontsize=7.4, color=INK)
axB.set_ylabel("Tomatoes picked, minus v6 (per plot)", fontsize=7.6, color=SUB)
for x, k in zip([0, 1, 2], order):
    more = int((G[k] > 0).sum())
    axB.text(x, 62, "more on\n%d of 40 plots" % more, fontsize=6.6, color=INK, ha="center", va="center", linespacing=1.1)
axB.annotate("plot 7", xy=(1.0, G["m45"][6]), xytext=(1.3, G["m45"][6]), fontsize=6.8, color=INK, va="center",
             arrowprops=dict(arrowstyle="-", lw=0.7, color="#444444", shrinkA=0, shrinkB=2))
letter(axB, "B", dx=-0.115)

# ---------------- C: seconds a tomato per plot
card(axC, (-0.6, 5.3), (3.0, 6.6))
axC.set_yticks([3, 4, 5, 6])
strip(axC, {k: np.where(T[k] > 6.5, np.nan, T[k]) for k in keys}, keys, xs, size=12,
      mean_fmt=lambda k, m: "%.2f" % agg_spt[k],
      mean_vals=agg_spt)
axC.axhline(3.3, color=INK, lw=0.9, ls=(0, (4, 2)), zorder=2)
axC.text(5.25, 3.3 + 0.03, "goal 3.3 s", fontsize=7, color=INK, va="bottom", ha="right")
# off-scale point (plot 7 with 0.45 m)
big = [(k, i) for k in keys for i in range(40) if T[k][i] > 6.5]
for k, i in big:
    axC.scatter([xs[keys.index(k)]], [6.5], marker="^", s=22, color=col[k], edgecolor="white", linewidth=0.5, zorder=6)
    axC.annotate("%.2f s, off scale (plot 7)" % T[k][i], xy=(xs[keys.index(k)], 6.5), xytext=(xs[keys.index(k)] - 0.2, 6.4), fontsize=6.6,
                 color=INK, va="center", ha="right")
axC.set_xticks(xs); axC.set_xticklabels([names[k] for k in keys], fontsize=7.0, color=INK)
axC.set_ylabel("Seconds a tomato, per plot", fontsize=7.6, color=SUB)
letter(axC, "C", dx=-0.095)

fig.savefig("s2_journal_style.png", dpi=300)
fig.savefig("s2_journal_style.pdf")
print("ok; off-scale:", [(k, i + 1, T[k][i]) for k, i in big])
print("more-on counts:", {k: int((G[k] > 0).sum()) for k in order}, "fewer:", {k: int((G[k] < 0).sum()) for k in order})
print("mean gain:", {k: round(float(G[k].mean()), 1) for k in order})
