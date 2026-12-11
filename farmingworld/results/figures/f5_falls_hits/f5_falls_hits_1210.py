"""F5: dog falls with exact 95% ranges, and hard-hit plots per start jitter. Reads f5_falls_hits_1210.csv (append the 0.47 m rows when read).
No humanoid fall in any batch. A fall = any of the 3 dogs (any_dog_fell) or the humanoid (g1_fell). Hard-hit plot = a plot-run with a filtered hard contact or a fall.
Lab style: light gray cards, one color per setting, labels on the data."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
COL = {"v5": "#8a8a8a", "v6": "#257de0", "candidate": "#6a4ce2", "m47": "#00b894"}
LAB = {"v5": "v5", "v6": "v6", "candidate": "0.45 m stands", "m47": "0.47 m stands"}
rows = list(csv.DictReader(open(os.path.join(HERE, "f5_falls_hits_1210.csv"), encoding="utf-8")))

fig = plt.figure(figsize=(7.2, 3.9))
axA = fig.add_axes([0.13, 0.27, 0.34, 0.54])
axB = fig.add_axes([0.60, 0.27, 0.37, 0.54])


def card(ax):
    ax.set_facecolor(CARD)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7, colors=SUB)


# A: dog falls
card(axA); axA.grid(axis="x", color="white", lw=1.1)
fr = [r for r in rows if r["panel"] == "falls"]
order = ["v5", "v6", "candidate", "m47"]
ys = {s: len(order) - 1 - i for i, s in enumerate(order)}
for r in fr:
    s = r["setting"]; k = int(r["value"]); lo = float(r["low"]); hi = float(r["high"])
    axA.plot([lo, hi], [ys[s], ys[s]], color=COL[s], lw=2.2, solid_capstyle="round", zorder=3)
    axA.scatter([100 * k / 200], [ys[s]], s=46, color=COL[s], edgecolor="white", linewidth=0.7, zorder=4)
    axA.text(hi + 0.12, ys[s], "%d in 200" % k, fontsize=7, color=INK, va="center", ha="left")
pending = [s for s in order if s not in [r["setting"] for r in fr]]
for s in pending:
    axA.text(0.08, ys[s], "running, not read yet", fontsize=6.8, color=SUB, va="center", ha="left", style="italic")
axA.axvline(0.5, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=2)
axA.text(0.52, 4.15, "written limit: 1 in 200", fontsize=6.7, color=INK, ha="left", va="top")
axA.set_xlim(-0.25, 5.2); axA.set_ylim(-0.6, 4.2)
axA.set_yticks([ys[s] for s in order]); axA.set_yticklabels([LAB[s] for s in order], fontsize=7.2, color=INK)
axA.set_xticks([0, 1, 2, 3, 4]); axA.set_xticklabels(["0%", "1%", "2%", "3%", "4%"])
axA.set_xlabel("Plot-runs with a dog fall (dot) and exact 95% range", fontsize=6.9, color=SUB)

# B: hard-hit plots per start jitter
card(axB); axB.grid(axis="y", color="white", lw=1.1)
for s in ("v6", "candidate", "m47"):
    pts = [(int(r["item"].split()[-1]), int(r["value"])) for r in rows if r["panel"] == "hits" and r["setting"] == s]
    if not pts:
        continue
    dx = {"v6": -0.17, "candidate": 0.0, "m47": 0.17}[s]
    axB.plot([p[0] + dx for p in pts], [p[1] for p in pts], color=COL[s], lw=1.0, zorder=3)
    axB.scatter([p[0] + dx for p in pts], [p[1] for p in pts], s=30, color=COL[s], edgecolor="white", linewidth=0.6, zorder=4)
    for x, y in pts:
        if s == "candidate":
            axB.text(x + dx, y + 0.5, str(y), fontsize=6.4, color=INK, ha="center", va="bottom")
        else:
            axB.text(x + dx + (-0.1 if s == "v6" else 0.1), y, str(y), fontsize=6.4, color=INK, ha=("right" if s == "v6" else "left"), va="center")
v5 = [r for r in rows if r["panel"] == "hits" and r["setting"] == "v5"][0]
axB.axhspan(float(v5["value"]), float(v5["high"]), color=COL["v5"], alpha=0.22, lw=0, zorder=1)
axB.text(3.4, 11.0, "v5 range: 6 to 12", fontsize=6.7, color="#555555", ha="center", va="center")
axB.axhline(8, color=INK, lw=0.9, ls=(0, (1, 2)), zorder=2)
axB.text(2.6, 7.7, "limit 8 (compare script)", fontsize=6.5, color=INK, ha="left", va="top")
axB.set_xlim(0.5, 5.5); axB.set_ylim(0, 14)
axB.set_xticks([1, 2, 3, 4, 5]); axB.set_xticklabels(["1", "2", "3", "4", "5"])
axB.set_yticks([0, 4, 8, 12])
axB.set_xlabel("Start jitter", fontsize=6.9, color=SUB); axB.set_ylabel("Plots with a hard hit (of 40)", fontsize=6.9, color=SUB)
axB.text(5.45, 13.7, "confirmation-read limit: 12", fontsize=6.5, color=INK, ha="right", va="top")
axB.axhline(12, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=2)
axB.text(1.0, 3.3, "v6", color=COL["v6"], fontsize=7.6, fontweight="bold", ha="center")
axB.text(1.5, 10.2, "0.45 m stands", color=COL["candidate"], fontsize=7.6, fontweight="bold", ha="center")
axB.text(1.6, 1.5, "0.47 m stands", color=COL["m47"], fontsize=7.6, fontweight="bold", ha="center")
for ax, ch in ((axA, "A"), (axB, "B")):
    ax.text(-0.02 if ch == "A" else -0.13, 1.13, ch, transform=ax.transAxes, fontsize=11, fontweight="bold", color=INK, va="bottom")

fig.text(0.04, 0.965, "Falls and hard hits, tomato plots, five start jitters of 40 plots", fontsize=8.8, fontweight="bold", color=INK, va="top")
fig.text(0.04, 0.12, "No humanoid fall in any run. A dog fall counts if any of the three dogs fell, not only the first. The setups cannot be told apart on falls:", fontsize=6.7, color=INK, va="top")
fig.text(0.04, 0.083, "the ranges overlap, and the 0.45 m stands missed the written limit by one fall. The limit was not relaxed. The 0.47 m stands had none in 200.", fontsize=6.7, color=INK, va="top")
fig.savefig(os.path.join(HERE, "f5_falls_hits_1210.png"), dpi=300)
fig.savefig(os.path.join(HERE, "f5_falls_hits_1210.pdf"))
fig.savefig(os.path.join(HERE, "f5_falls_hits_1210_small.png"), dpi=130)
print("ok")
