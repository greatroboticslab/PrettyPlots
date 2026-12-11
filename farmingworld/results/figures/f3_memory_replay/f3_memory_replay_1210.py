"""F3: what the memory is worth, replayed on recorded team runs (job 90396, mean of three seeds, whiskers = seed range).
Reads f3_memory_replay_1210.csv (= s4c_seeds_table.csv from the cluster, columns selected and rounded to 2 places).
x = seconds saved per job by skipping faces the predictor says are not worth a stop; y = share of the harvested fruit at skipped faces that is missed.
A: decide at the last asking departure (main table). B: decide at the first asking departure, up to 8 plants ahead (check table).
Seconds saved is a lower bound that counts the empty stop at 3.0 s (an assumption from one plot) and the teacher's working time at skipped faces that still had fruit, so read it with fruit missed."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD = "#1a1a1a", "#555555", "#f1f1f1"
COL = {"no memory": "#8a8a8a", "learned memory": "#257de0", "simple rule": "#00b894", "knows the fruit": INK}
rows = list(csv.DictReader(open(os.path.join(HERE, "f3_memory_replay_1210.csv"), encoding="utf-8")))
fl = lambda r, k: float(r[k])

fig = plt.figure(figsize=(7.2, 3.9))
axs = {"last": fig.add_axes([0.075, 0.24, 0.40, 0.56]), "first": fig.add_axes([0.575, 0.24, 0.40, 0.56])}
lim = {"last": ((-15, 560), (-3.4, 16.5)), "first": ((-25, 690), (-8, 42))}
titles = {"last": "A  Decide at the last asking departure (main)", "first": "B  Decide at the first asking departure (check)"}
# label offsets (dx, dy, ha) in data units, set per table so nothing collides
off = {"last": {"no memory": (-14, 1.0, "right"), "learned memory": (-34, 0.0, "right"), "simple rule": (14, -1.2, "left"), "knows the fruit": (-14, 1.3, "right")},
       "first": {"no memory": (-42, 0.0, "right"), "learned memory": (-34, -2.3, "right"), "simple rule": (18, -1.0, "left"), "knows the fruit": (-16, 3.4, "right")}}
for t, ax in axs.items():
    ax.set_facecolor(CARD)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.grid(color="white", lw=1.1); ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=7, colors=SUB)
    ax.set_xlim(*lim[t][0]); ax.set_ylim(*lim[t][1])
    ax.set_yticks([0, 5, 10, 15] if t == "last" else [0, 10, 20, 30, 40]); ax.set_xticks([0, 100, 200, 300, 400, 500] if t == "last" else [0, 100, 200, 300, 400, 500, 600])
    ax.set_xlabel("Seconds saved per job", fontsize=7, color=SUB)
    ax.set_ylabel("Fruit missed (% of fruit at skipped faces)", fontsize=6.8, color=SUB)
    fig.text(ax.get_position().x0, 0.855, titles[t], fontsize=7.8, fontweight="bold", color=INK, va="bottom")
    for r in [r for r in rows if r["table"] == t]:
        p = r["predictor"]
        x, y = fl(r, "s_saved_per_job_mean"), fl(r, "fruit_missed_pct_mean")
        if p in COL:
            c = COL[p]
            ax.errorbar([x], [y], xerr=[[x - fl(r, "s_saved_per_job_min")], [fl(r, "s_saved_per_job_max") - x]],
                        yerr=[[y - fl(r, "fruit_missed_pct_min")], [fl(r, "fruit_missed_pct_max") - y]],
                        fmt="none", ecolor=c, elinewidth=0.9, capsize=2, zorder=3)
            ax.scatter([x], [y], s=46, marker=("D" if p == "knows the fruit" else "o"), color=c, edgecolor="white", linewidth=0.7, zorder=4)
            dx, dy, ha = off[t][p]
            ax.text(x + dx, y + dy, p, fontsize=7.2, color=(c if p != "no memory" else "#555555"), fontweight="bold", ha=ha, va="center")
        elif p == "ref: teacher's labels":
            ax.scatter([x], [y], s=95, marker="*", color=INK, zorder=5)
            ax.text(x + 10, y - (0.7 if t == "last" else 2.0), "best possible: skip\nexactly the empty faces", fontsize=6.5, color=INK, ha="left", va="top")
        elif p == "ref: visit every face":
            ax.scatter([x], [y], s=38, marker="s", facecolor="white", edgecolor=INK, linewidth=0.9, zorder=4)
            ax.text(x + 9, y - (0.7 if t == "last" else 2.0), "visit every face", fontsize=6.5, color=INK, ha="left", va="top")
        elif p == "ref: L common answer":
            ax.scatter([x], [y], s=38, marker="s", facecolor="white", edgecolor=INK, linewidth=0.9, zorder=4)
            ax.text(x + 9, y + (0.5 if t == "last" else 1.0), "one answer for the group", fontsize=6.5, color=INK, ha="left", va="bottom")

fig.text(0.04, 0.965, "What the memory is worth: replay on recorded team runs, three seeds", fontsize=8.8, fontweight="bold", color=INK, va="top")
fig.text(0.04, 0.10, "Dot = mean of three seeds, bars = seed range. Up and to the left is worse; down and to the right is better. Seconds saved is a lower bound (walking is not counted;", fontsize=6.5, color=INK, va="top")
fig.text(0.04, 0.067, "an empty stop is assumed 3.0 s) and includes working time at skipped faces that still had fruit, so read it with fruit missed. It stands in for the closed loop, not a run of it.", fontsize=6.5, color=INK, va="top")
fig.savefig(os.path.join(HERE, "f3_memory_replay_1210.png"), dpi=300)
fig.savefig(os.path.join(HERE, "f3_memory_replay_1210.pdf"))
fig.savefig(os.path.join(HERE, "f3_memory_replay_1210_small.png"), dpi=130)
print("ok")
