"""F15: share of the fruit picked, by farmer type (12-11). Each farmer type is a crop mix and a growing system; the pick rate of a type is the
share-weighted mean of the pick rate per crop (2,400 s runs, 10 to 40 plots per crop; inputs in f15_crop_inputs_1211.csv, mixes in f15_farmer_mix_1211.csv).
The shares of harvest time are estimates, not survey data. Writes f15_farmer_combinations_1211.csv and .png.
CUDA_VISIBLE_DEVICES=-1 python -I f15_farmer_combinations_1211.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

CROPS = ["tomato", "cherry tomato", "cucumber", "pepper", "strawberry", "lettuce tower"]
SETS = ["v6", "0.45 m + search", "0.47 m + search"]
crop = {}
for r in csv.DictReader(open("f15_crop_inputs_1211.csv", encoding="utf-8")):
    crop[(r["crop"], r["setting"])] = int(r["picked"]) / int(r["fruit"])
rows = []
for r in csv.DictReader(open("f15_farmer_mix_1211.csv", encoding="utf-8")):
    tot = sum(float(r[c]) for c in CROPS)
    vals = [sum(float(r[c]) * crop[(c, s)] for c in CROPS) / tot * 100 for s in SETS]
    mix = ", ".join("{} {:g}".format(c.replace(" tomato", "").replace(" tower", "") if c != "tomato" else c, float(r[c])) for c in CROPS if float(r[c]) > 0)
    rows.append((r["farmer"], r["system"], mix, vals))
WHY = {
    "Strawberry only": "No setting picks a strawberry yet (0 of 2,100)",
    "Cucumber only": "Both search settings pick 3 to 4 points more",
    "Field tomato and pepper": "The gain is tomato; pepper stays near 34 percent",
    "High tunnel tomato and cucumber": "Best case: 5 to 6 points above v6",
    "High tunnel everything": "The 15 percent strawberry share gets 0, so 85 is the cap",
    "Diversified market farm": "Strawberry and pepper hold every setting down",
    "Tower greens": "Behind v6 at 2,400 s, ahead at 3,600 s (90 vs 96 percent)",
}
with open("f15_farmer_combinations_1211.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["farmer", "system", "mix_share_of_harvest_time", "v6", "p45_0.45m_search", "p47_0.47m_search", "why"])
    for name, sysm, mix, v in rows:
        w.writerow([name, sysm, mix, "{:.1f}".format(v[0]), "{:.1f}".format(v[1]), "{:.1f}".format(v[2]), WHY[name]])

plt.rcParams["font.family"] = "Arial"
INK, SUB, HEAD = "#1a1a1a", "#555555", "#e4e0f7"
UP, DOWN, EQ = "#e3f4ee", "#fbe3e0", "#efefef"
n = len(rows)
fig = plt.figure(figsize=(9.2, 4.9))
ax = fig.add_axes([0.02, 0.07, 0.96, 0.72]); ax.set_xlim(0, 1); ax.set_ylim(0, n + 1); ax.axis("off")
cols = [("Farmer type", 0.0), ("v6", 0.385), ("0.45 m + search", 0.455), ("0.47 m + search", 0.57), ("Why", 0.685)]
ax.add_patch(Rectangle((0, n), 1, 1, color=HEAD))
for name, x in cols:
    ax.text(x + 0.006, n + 0.5, name, fontsize=8, fontweight="bold", color=INK, va="center")
for i, (name, sysm, mix, v) in enumerate(rows):
    y = n - 1 - i
    ax.plot([0, 1], [y, y], color="#d8d8d8", lw=0.5)
    ax.text(0.006, y + 0.68, name, fontsize=8, fontweight="bold", color=INK, va="center")
    ax.text(0.006, y + 0.30, "{} | {}".format(sysm, mix), fontsize=6.0, color=SUB, va="center")
    ax.text(0.391, y + 0.5, "{:.1f}".format(v[0]), fontsize=8, color=INK, va="center")
    for k, x in ((1, 0.455), (2, 0.57)):
        d = v[k] - v[0]
        shade = EQ if abs(d) < 0.05 else (UP if d > 0 else DOWN)
        ax.add_patch(Rectangle((x, y + 0.04), 0.108, 0.92, color=shade))
        ax.text(x + 0.006, y + 0.5, "{:.1f}  ({:+.1f})".format(v[k], d), fontsize=8, color=INK, va="center", fontweight="bold" if d > 0.05 else "normal")
    ax.text(0.69, y + 0.5, WHY[name], fontsize=6.9, color=INK, va="center")
fig.text(0.02, 0.945, "Share of the fruit picked, by farmer type (percent)", fontsize=11, fontweight="bold", color=INK, va="center")
fig.text(0.02, 0.885, "Each farmer type is a crop mix and growing system. Pick rate = share-weighted mean of the per crop pick rates, 2,400 s runs.", fontsize=6.8, color=SUB, va="center")
fig.text(0.02, 0.84, "Green: above v6, red: below v6 (points in brackets). No humanoid fell in these runs (one dog fell once, v6 cucumber). Strawberry on the tower farm is counted at 0, as measured.", fontsize=6.8, color=SUB, va="center")
fig.text(0.02, 0.035, "The shares of harvest time are estimates, not survey data. Search settings are new settings made after the earlier reads. Per crop pick rates: f15_crop_inputs_1211.csv.", fontsize=6.4, color=SUB, va="center")
fig.savefig("f15_farmer_combinations_1211.png", dpi=300)
print("ok")
