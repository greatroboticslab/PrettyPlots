"""S1 (12-10): version 6 against version 5 on 40 tomato plots, jitter 0, same code copy (Hamilton team_tower2).
Data read from the cluster folder runs/s1_v5_tom40_1210 and s1_v6_tom40_1210 (jobs 89541 and 89540) with s1_summary_1210.py.
Grayscale lab style. Paper figures candidates: pick and speed trade-off, where the fruit went."""
import csv
import os
import sys
sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402,F401  (sets the font and the pdf settings)
import matplotlib.pyplot as plt  # noqa: E402

V5, V6 = "version 5", "version 6"
# the numbers once typed here now live in s1_v6_vs_v5.csv, copied verbatim (lines starting with # are notes)
T = {r["row"]: r for r in csv.DictReader(line for line in open("s1_v6_vs_v5.csv", encoding="utf-8") if not line.startswith("#"))}
picked = {V5: int(T["tomatoes picked"]["v5"]), V6: int(T["tomatoes picked"]["v6"])}; total = 14400
spt = {V5: float(T["seconds a tomato"]["v5"]), V6: float(T["seconds a tomato"]["v6"])}
reasons = [(k[len("left: "):], int(r["v5"]), int(r["v6"])) for k, r in T.items() if k.startswith("left: ")]
assert sum(r[1] for r in reasons) == 2959 and sum(r[2] for r in reasons) == 2163
fig = plt.figure(figsize=(7.2, 2.7))
ax1 = fig.add_axes([0.09, 0.2, 0.16, 0.62]); ax2 = fig.add_axes([0.34, 0.2, 0.16, 0.62]); ax3 = fig.add_axes([0.70, 0.2, 0.27, 0.62])
for ax in (ax1, ax2, ax3):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_linewidth(0.9)
fill = {V5: "white", V6: "#8a8a8a"}
for ax, vals, fmt, ttl, ylim in ((ax1, {k: 100.0 * v / total for k, v in picked.items()}, "%.1f%%", "Tomatoes picked", (0, 100)),
                                 (ax2, spt, "%.2f s", "Seconds a tomato", (0, 4.6))):
    for i, k in enumerate((V5, V6)):
        ax.bar(i, vals[k], width=0.6, color=fill[k], edgecolor="black", linewidth=0.9)
        ax.text(i, vals[k], fmt % vals[k], ha="center", va="bottom", fontsize=8)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["v5", "v6"]); ax.set_ylim(*ylim)
    ax.set_title(ttl, fontsize=8.8, fontweight="bold", loc="left")
ax1.set_ylabel("% of 14,400", fontsize=7.6)
y = list(range(len(reasons)))[::-1]
for yy, (name, a, b) in zip(y, reasons):
    ax3.barh(yy + 0.19, a, height=0.34, color="white", edgecolor="black", linewidth=0.9)
    ax3.barh(yy - 0.19, b, height=0.34, color="#8a8a8a", edgecolor="black", linewidth=0.9)
    ax3.text(max(a, b) + 25, yy, "%d to %d" % (a, b), va="center", fontsize=7)
ax3.set_yticks(y); ax3.set_yticklabels([r[0] for r in reasons], fontsize=7.6); ax3.set_xlim(0, 1500)
ax3.set_title("Tomatoes left, by reason", fontsize=8.8, fontweight="bold", loc="left")
ax3.tick_params(axis="x", labelsize=7.4)
fig.text(0.51, 0.93, "", fontsize=1)
fig.text(0.01, 0.015, "40 test plots, start jitter 0, no falls in either batch. White bars: version 5. Gray bars: version 6. Left over: 2,959 tomatoes (v5) and 2,163 (v6).", fontsize=7, color="#4a4a4a")
fig.savefig("s1_v6_vs_v5.png", dpi=300); fig.savefig("s1_v6_vs_v5.pdf")
print("ok")
