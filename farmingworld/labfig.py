"""Lab figure style (12-04, set up at the lab director's ask: black and white, clean, professional; the standard for our
paper diagrams). Import it from any diagram script:

    sys.path.insert(0, "<the folder that holds labfig.py>"); import labfig as lf
    fig, ax = lf.canvas(7.2, 3.4, 100, 47)      # inches, then drawing units
    lf.box(ax, x, y, w, h, "Title", "detail")   # white box, thin black line
    lf.group(ax, x, y, w, h, "Memory")          # light gray panel that holds boxes
    lf.arrow(ax, (x0, y0), (x1, y1))            # thin black arrow; dashed=True for a path that is off or optional
    lf.tokens(ax, x, y, w, h, n)                # a row of small token squares
    lf.save(fig, "name")                        # name.png (300 dpi) and name.pdf (vector, for the paper)

Rules (see README.md): grayscale only, one line weight, dashed = off or optional, gray panel = a group (memory,
pretraining), at most two short lines in a box, numbers go in the caption, variables in math ($o_t$, $z_t$).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

BLACK, DARK, MID, LIGHT, PANEL, WHITE = "#111111", "#4a4a4a", "#8a8a8a", "#cfcfcf", "#f0f0f0", "#ffffff"
LW = 0.9
FONT = ["Arial", "Helvetica", "DejaVu Sans"]

matplotlib.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": FONT, "font.size": 8.5,
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic", "mathtext.bf": "Arial:bold",
    "pdf.fonttype": 42, "svg.fonttype": "none",
})


def canvas(w_in, h_in, xmax, ymax):
    fig = plt.figure(figsize=(w_in, h_in))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.axis("off")
    return fig, ax


def text(ax, x, y, s, size=8.5, weight="normal", color=BLACK, ha="center", va="center", style="normal", **k):
    return ax.text(x, y, s, fontsize=size, fontweight=weight, color=color, ha=ha, va=va, fontstyle=style,
                   linespacing=1.25, **k)


def box(ax, x, y, w, h, title=None, detail=None, fill=WHITE, dashed=False, lw=LW, title_size=8.8, detail_size=7.6,
        edge=BLACK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.35", fc=fill, ec=edge, lw=lw,
                                linestyle=(0, (3, 2)) if dashed else "-"))
    cx = x + w / 2
    if title and detail:
        ty = y + h - 2.3                      # title sits a fixed distance below the top edge
        text(ax, cx, ty, title, size=title_size, weight="bold")
        text(ax, cx, (y + ty - 1.6) / 2, detail, size=detail_size, color=DARK)   # detail centered below it
    elif title:
        text(ax, cx, y + h / 2, title, size=title_size, weight="bold")


def group(ax, x, y, w, h, label, dashed=False, fill=PANEL, label_size=8.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.6", fc=fill,
                                ec=MID if not dashed else DARK, lw=LW, linestyle=(0, (4, 2.5)) if dashed else "-"))
    text(ax, x + 1.0, y + h - 1.3, label, size=label_size, weight="bold", ha="left", va="top", color=DARK)


def linestyle(dashed):
    """False = solid, True = dashed (planned or optional), "dotted" = built but turned off."""
    if dashed == "dotted":
        return (0, (1, 1.6))
    return (0, (3, 2)) if dashed else "-"


def arrow(ax, a, b, dashed=False, rad=0.0, color=BLACK, lw=LW, head=7):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=head, lw=lw, color=color,
                                 linestyle=linestyle(dashed), connectionstyle="arc3,rad=%g" % rad,
                                 shrinkA=0, shrinkB=0))


def path(ax, pts, dashed=False, color=BLACK, lw=LW, head=7):
    """Right-angle route: straight segments through pts, arrowhead on the last one."""
    ls = linestyle(dashed)
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw, linestyle=ls, solid_capstyle="butt")
    arrow(ax, pts[-2], pts[-1], dashed=dashed, color=color, lw=lw, head=head)


def tokens(ax, x, y, w, h, n, fill=WHITE, edge=BLACK, gap=0.18):
    cw = w / n
    for i in range(n):
        ax.add_patch(Rectangle((x + i * cw + cw * gap / 2, y), cw * (1 - gap), h, fc=fill, ec=edge, lw=0.5))


def save(fig, stem):
    fig.savefig(stem + ".png", dpi=300)
    fig.savefig(stem + ".pdf")
    plt.close(fig)
