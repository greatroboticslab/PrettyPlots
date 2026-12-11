"""F14: the posture search settings (P45 = 0.45 m, P47 = 0.47 m) against v6 on every check of the 2:42 AM rules (12-11, jobs 91363 to 91378).
Table image with a rationale column. Reads f14_stageA_table_1211.csv. Picks are paired per plot, setting minus v6.
CUDA_VISIBLE_DEVICES=-1 python -I f14_stageA_table_1211.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams["font.family"] = "Arial"
INK, SUB, HEAD = "#1a1a1a", "#555555", "#e4e0f7"
PASS, FAIL, EQ = "#e3f4ee", "#fbe3e0", "#efefef"
rows = list(csv.DictReader(open("f14_stageA_table_1211.csv", encoding="utf-8")))
cols = [("Check", 0.0), ("0.45 m + search", 0.215), ("0.47 m + search", 0.425), ("Why", 0.635)]
fig = plt.figure(figsize=(7.4, 3.8))
ax = fig.add_axes([0.02, 0.03, 0.96, 0.74]); ax.set_xlim(0, 1); ax.set_ylim(0, 9); ax.axis("off")
ax.add_patch(Rectangle((0, 8), 1, 1, color=HEAD))
for name, x in cols:
    ax.text(x + 0.008, 8.5, name, fontsize=7.6, fontweight="bold", color=INK, va="center")
shade = {"pass": PASS, "fail": FAIL, "equal": EQ}
for i, r in enumerate(rows):
    y = 7 - i
    ax.add_patch(Rectangle((0, y), 1, 1, color="white"))
    ax.add_patch(Rectangle((0.215, y), 0.21, 1, color=shade[r["p45_result"]]))
    ax.add_patch(Rectangle((0.425, y), 0.21, 1, color=shade[r["p47_result"]]))
    ax.plot([0, 1], [y, y], color="#d8d8d8", lw=0.5)
    ax.text(0.008, y + 0.5, r["check"], fontsize=7.4, color=INK, va="center")
    for key, x in (("p45", 0.215), ("p47", 0.425)):
        res = r[key + "_result"]
        tag = {"pass": "", "fail": "  FAIL", "equal": ""}[res]
        ax.text(x + 0.008, y + 0.5, r[key] + tag, fontsize=7.4, color=INK, va="center", fontweight="bold" if res == "fail" else "normal")
    ax.text(0.643, y + 0.5, r["rationale"], fontsize=7.4, color=INK, va="center")
fig.text(0.02, 0.945, "Neither larger stand passes every check yet", fontsize=10, fontweight="bold", color=INK, va="center")
fig.text(0.02, 0.875, "Picks per plot against v6 (positive is better), 10 plots per tower or crop, 40 for tomato. No humanoid or dog fell in any run.", fontsize=6.6, color=SUB, va="center")
fig.text(0.02, 0.825, "0.45 m fails 2 of 8 checks, 0.47 m fails 1 of 8. Rules were written before the runs; nothing is frozen.", fontsize=6.6, color=SUB, va="center")
fig.savefig("f14_stageA_table_1211.png", dpi=300)
import PIL.Image as I
im = I.open("f14_stageA_table_1211.png"); im.thumbnail((1000, 1000)); im.save("f14_stageA_table_1211_small.png")
print("ok")
