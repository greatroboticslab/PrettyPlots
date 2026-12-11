"""S2 first round (12-10 10:47): version 6 and three changes on 40 tomato plots, start jitter 0, same code, Hamilton.
Data: runs/s1_v5_tom40_1210, s1_v6_tom40_1210, s2_marg_tom40_1210, s2_min45_tom40_1210, s2_both_tom40_1210 read with
runs/s2_compare_1210.py (jobs 89541, 89540, 89629, 89628, 89630). Grayscale lab style."""
import csv
import os
import sys
sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402,F401
import matplotlib.pyplot as plt  # noqa: E402

names = ["v5", "v6", "v6 +\nhalf\nmargins", "v6 +\nstand\n0.45 m", "v6 +\nboth"]
# the numbers once typed here now live in s2_first_round.csv, copied verbatim (lines starting with # are notes)
rows = list(csv.DictReader(line for line in open("s2_first_round.csv", encoding="utf-8") if not line.startswith("#")))
assert [r["setting"] for r in rows] == [n.replace("\n", " ") for n in names]
picked = [int(r["tomatoes_picked"]) for r in rows]; total = 14400
spt = [float(r["seconds_a_tomato"]) for r in rows]
fills = ["white", "#8a8a8a", "#cfcfcf", "#cfcfcf", "#4a4a4a"]
ink = ["black", "black", "black", "black", "white"]
fig = plt.figure(figsize=(7.2, 3.2))
ax1 = fig.add_axes([0.07, 0.25, 0.40, 0.60]); ax2 = fig.add_axes([0.58, 0.25, 0.40, 0.60])
for ax in (ax1, ax2):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xticks(range(5)); ax.set_xticklabels(names, fontsize=7.2)
    ax.tick_params(axis="y", labelsize=7.4)
for i, p_ in enumerate(picked):
    v = 100.0 * p_ / total
    ax1.bar(i, v, width=0.62, color=fills[i], edgecolor="black", linewidth=0.9)
    ax1.text(i, v - 11, "%.1f%%%s" % (v, "*" if i == 3 else ""), ha="center", fontsize=8, color=ink[i], fontweight="bold")
ax1.axhline(88, color="black", lw=0.8, ls=(0, (3, 2)))
ax1.set_ylim(0, 100); ax1.set_title("Tomatoes picked (of 14,400); dashed: goal 88%", fontsize=8.2, fontweight="bold", loc="left")
for i, s in enumerate(spt):
    ax2.bar(i, s, width=0.62, color=fills[i], edgecolor="black", linewidth=0.9)
    ax2.text(i, s - 0.25, "%.2f" % s, ha="center", fontsize=8, color=ink[i], fontweight="bold")
ax2.axhline(3.3, color="black", lw=0.8, ls=(0, (3, 2)))
ax2.set_ylim(0, 4.6); ax2.set_title("Seconds a tomato; dashed: goal 3.3 s", fontsize=8.2, fontweight="bold", loc="left")
fig.text(0.01, 0.075, "40 test plots, start jitter 0, no falls except * (one dog fell on plot 7). Half margins: reach 1 cm, side 1.5 cm (were 2 and 3).", fontsize=6.6, color="#4a4a4a")
fig.text(0.01, 0.025, "Stand 0.45 m: the reach rule may place the G1 0.45 m from the stems (was 0.50). Both: half margins and stand 0.45 m together.", fontsize=6.6, color="#4a4a4a")
fig.savefig("s2_first_round.png", dpi=300); fig.savefig("s2_first_round.pdf")
print("ok")
