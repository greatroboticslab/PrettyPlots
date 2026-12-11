"""Chart (12-04): how the training recipe changes what the no-memory team model learns (memory test v2).

Tuning-job curves from recipe_curves.txt (read from the training logs on Hamilton), one line per recipe, with the
step early stopping kept. Optional held-out results are printed in the legend.

    python recipe_chart.py      (reads recipe_curves.txt, writes recipe_chart.png at 300 dpi and recipe_chart.pdf)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, GRID = "#1f2328", "#57606a", "#e6e6e6"
COLORS = ["#8c959f", "#257de0", "#f47230", "#2da44e", "#b0306a"]
PANELS = [(3, "in view now (no memory needed for the plant)"), (2, "seen minutes ago (needs memory)")]


def load(path):
    runs = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("|")
        key, label, kept = parts[0], parts[1], int(parts[2])
        pts = [tuple(float(v) for v in p.split()) for p in parts[3:] if p.strip()]
        runs.append((key, label, kept, pts))
    return runs


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "recipe_curves.txt"
    out = sys.argv[2] if len(sys.argv) > 2 else "recipe_chart.png"
    runs = load(src)
    fig, axes = plt.subplots(1, len(PANELS), figsize=(11.5, 4.2))
    for ax, (col, title) in zip(axes, PANELS):
        for (key, label, kept, pts), c in zip(runs, COLORS):
            xs = [p[0] for p in pts]
            ys = [p[col] for p in pts]
            ax.plot(xs, ys, color=c, lw=2, label=label)
            if kept in xs:
                i = xs.index(kept)
                ax.scatter([xs[i]], [ys[i]], s=50, color=c, edgecolor="white", linewidth=1.5, zorder=3)
        ax.set_title(title, color=INK, fontsize=10, loc="left")
        ax.set_xlabel("decision training steps (thousands)", color=INK2, fontsize=9)
        ax.grid(color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color("#bbbbbb")
        ax.tick_params(colors=INK2, labelsize=8)
    axes[0].set_ylabel("tuning jobs: labels right (%)", color=INK2, fontsize=9)
    hd, lb = axes[0].get_legend_handles_labels()
    fig.legend(hd, lb, loc="lower center", ncol=min(3, len(lb)), frameon=False, fontsize=8.5)
    fig.suptitle("No-memory team model: what each training change does on 4 tuning jobs (dot = step kept)",
                 color=INK, fontsize=11.5, x=0.01, ha="left")
    rows = (len(lb) + 2) // 3
    fig.tight_layout(rect=(0, 0.05 + 0.045 * rows, 1, 0.94))
    fig.savefig(out, dpi=300, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
