"""F13: cherry tomato, 40 plots, 2,400 s: the larger stands with and without the posture search (12-11, jobs 91271 and 91272 vs the 12-10 runs).
Table image with a rationale column. Reads f13_cherry_search_table_1211.csv.
CUDA_VISIBLE_DEVICES=-1 python -I f13_cherry_search_table_1211.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams["font.family"] = "Arial"
INK, SUB, CARD, HEAD, GOOD = "#1a1a1a", "#555555", "#f1f1f1", "#e4e0f7", "#e3f4ee"
rows = list(csv.DictReader(open("f13_cherry_search_table_1211.csv", encoding="utf-8")))
cols = [("Setting", 0.0, 0.205), ("Picked of 14,409", 0.205, 0.155), ("Per plot vs v6", 0.36, 0.17), ("Stuck over 600 s", 0.53, 0.14), ("Rationale", 0.67, 0.33)]
fig = plt.figure(figsize=(7.4, 3.3))
ax = fig.add_axes([0.02, 0.03, 0.96, 0.68]); ax.set_xlim(0, 1); ax.set_ylim(0, 6); ax.axis("off")
ax.add_patch(Rectangle((0, 5), 1, 1, color=HEAD))
for name, x, w in cols:
    ax.text(x + 0.008, 5.5, name, fontsize=7.6, fontweight="bold", color=INK, va="center")
for i, r in enumerate(rows):
    y = 4 - i
    good = "search" in r["setting"]
    ax.add_patch(Rectangle((0, y), 1, 1, color=GOOD if good else (CARD if i % 2 == 0 else "white")))
    d = r["paired_per_plot_vs_v6"]
    pp = "reference" if d == "" else ("{:+.1f}".format(float(d)) + (" (2 se {})".format(r["two_se"]) if r["two_se"] else ""))
    vals = [r["setting"], "{:,}".format(int(r["picked_of_14409"])), pp, "{} of 40".format(r["runs_wait_over_600s"]), r["rationale"]]
    for (name, x, w), v in zip(cols, vals):
        ax.text(x + 0.008, y + 0.5, v, fontsize=7.4, color=INK, va="center", fontweight="bold" if (good and name == "Setting") else "normal")
fig.text(0.02, 0.92, "With the posture search, both larger stands beat v6 on cherry tomato", fontsize=10, fontweight="bold", color=INK, va="center")
fig.text(0.02, 0.83, "40 plots, 2,400 s each. No humanoid or dog fell in any of the five settings. The search settings are new and passed the rule written before the read.", fontsize=6.6, color=SUB, va="center")
fig.savefig("f13_cherry_search_table_1211.png", dpi=300)
import PIL.Image as I
im = I.open("f13_cherry_search_table_1211.png"); im.thumbnail((1000, 1000)); im.save("f13_cherry_search_table_1211_small.png")
print("ok")
