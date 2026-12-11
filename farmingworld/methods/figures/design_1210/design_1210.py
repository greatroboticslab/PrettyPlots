"""All-around design diagram for the farm system (12-10): what is built, what is planned, how the parts call each other.
Lab style (labfig.py: one font, one line weight, solid = built and in use, dashed = planned, dotted = built
but not used by the team). Two outputs from one script:
    python design_1210.py          writes design_1210_color.(png|pdf) and design_1210_gray.(png|pdf)
Color only marks WHICH PART (farm, bodies, model, control, cluster); the line style still says built or planned, so the
gray version (for papers) and a black-and-white print carry the same meaning.
Palette: categorical slots 1, 2, 3 and 7 of the validated reference set (blue, orange, aqua, violet), checked with the
palette validator (adjacent and all-pairs pass); every panel is labeled directly, so color is never the only cue.
Facts drawn, each from code: server.py (the farm drives the body over TCP, one message per 0.02 s step), run_farm.ps1
(starts the body server and the farm build with a seed), mujoco_master.py (the MuJoCo side alone: check, plot, run, batch,
merge, hamilton), train_team.py through train_hamilton.sbatch (model training on the cluster GPU), slurm/mujoco/*.sbatch
(array jobs call the same master script), team_run.py (the planner and the team; --record writes the episodes the model
trains on). Planned items come from the lab director's asks: one control script that calls the tools, farms from real GPS
coordinates, many farms (10,000), and a model that picks the stands."""
import os
import sys
sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

PALETTE = {  # name: (panel tint, edge, dark ink for the panel label)
    "farm": ("#e3f6f1", "#00b894", "#006b57"),
    "body": ("#e5eefb", "#257de0", "#14509c"),
    "model": ("#fdebe0", "#f47230", "#a5470f"),
    "control": ("#eeeafb", "#6a4ce2", "#43299b"),
    "cluster": ("#efefef", "#7a7a7a", "#333333"),
    "tool": ("#ffffff", "#333333", "#333333"),
}


def colors(mode, name):
    tint, edge, dark = PALETTE[name]
    if mode == "gray":
        return lf.PANEL, (lf.MID if name != "tool" else lf.BLACK), lf.DARK
    return tint, edge, dark


def draw(mode):
    color = mode == "color"
    fig, ax = lf.canvas(7.2, 6.0 if color else 5.76, 100, 83.3 if color else 80)

    def panel(x, y, w, h, label, name, dashed=False):
        tint, edge, dark = colors(mode, name)
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8", fc=tint, ec=edge,
                                    lw=1.1, linestyle=lf.linestyle(dashed)))
        lf.text(ax, x + 1.3, y + h - 1.3, label, size=8.4, weight="bold", ha="left", va="top", color=dark)

    def box(x, y, w, h, title, detail, name, state="solid", fill=None):
        tint, edge, dark = colors(mode, name)
        e = edge if color else lf.BLACK
        lf.box(ax, x, y, w, h, title, detail, fill=fill or lf.WHITE, dashed=(state == "dashed"), edge=e,
               lw=1.1 if color else lf.LW, title_size=8.6, detail_size=7.4)
        if state == "dotted":
            ax.patches[-1].set_linestyle(lf.linestyle("dotted"))

    ink = colors(mode, "control")[1] if color else lf.BLACK     # the planned tool calls are violet in color

    # ---- title (color version only; the paper version leaves it to the caption)
    if color:
        lf.text(ax, 1.5, 81.4, "Farm system design: what is built and what comes next", size=10.5, weight="bold",
                ha="left")

    # ---- top: the control script that does not exist yet
    tint, edge, dark = colors(mode, "control")
    box(6, 72, 88, 7, "Master control script", "one entry point: start a farm, run a plot, collect results; calls each tool like an agent calls tools",
        "control", "dashed", fill=tint if color else lf.WHITE)

    # ---- tool entry points (built)
    box(1.5, 57, 31.5, 8, "run_farm.ps1", "farm and bodies together, given a seed", "tool")
    box(36.5, 57, 29.5, 8, "mujoco_master.py", "bodies alone, no farm needed", "tool")
    box(69.5, 57, 29, 8, "train_team.py", "trains the model on the cluster GPU", "tool")
    for x in (17, 51.25, 84):
        lf.arrow(ax, (x, 72), (x, 65.3), dashed=True, color=ink)
    lf.text(ax, 53.2, 68.6, "tool calls (planned)", size=7, color=colors(mode, "control")[2] if color else lf.DARK,
            ha="left", style="italic")

    # ---- three panels
    panel(1.5, 19.5, 27, 32.5, "Farm, Unity", "farm")
    panel(35.5, 19.5, 32, 32.5, "Bodies and team, MuJoCo", "body")
    panel(74, 19.5, 24.5, 32.5, "Model and memory, GPU", "model")
    # panel A
    box(3.5, 40.5, 23, 7, "Real farm maps", "spawn from GPS coordinates", "farm", "dashed")
    box(3.5, 31, 23, 7, "Farm world", "MTSU map, plants, fruit", "farm")
    box(3.5, 21.5, 23, 7, "Video and data", "frames, logs", "farm")
    lf.arrow(ax, (15, 40.5), (15, 38.3), dashed=True)
    lf.arrow(ax, (15, 31), (15, 28.7))
    # panel B
    box(37.5, 40.5, 28, 7, "Planner", "moves the team: stands, tour", "body")
    box(37.5, 31, 28, 7, "G1 and Go2 dogs", "bodies, hands, trays", "body")
    box(37.5, 21.5, 28, 7, "Plots", "made up, follow the farm layout", "body")
    lf.arrow(ax, (51.5, 40.5), (51.5, 38.3))
    lf.arrow(ax, (51.5, 28.5), (51.5, 30.7))
    # panel C
    box(76, 40.5, 20.5, 7, "World model", "predicts, not in the loop", "model", "dotted")
    box(76, 31, 20.5, 7, "Notebook memory", "recent and older notes", "model", "dotted")
    box(76, 21.5, 20.5, 7, "Recorded runs", "episodes for training", "model")
    lf.arrow(ax, (86.25, 38.3), (86.25, 40.2))
    lf.arrow(ax, (86.25, 28.7), (86.25, 30.7))

    # ---- links between the panels
    lf.arrow(ax, (26.5, 36.6), (37.5, 36.6))          # the farm drives the body ...
    lf.arrow(ax, (37.5, 32.4), (26.5, 32.4))          # ... and the body answers with its pose
    lf.text(ax, 32.0, 34.5, "TCP\n0.02 s", size=6.4, color=lf.DARK)
    lf.arrow(ax, (76, 44), (65.5, 44), dashed=True)   # planned: the model picks the stands
    lf.text(ax, 70.75, 46.3, "planned", size=6.6, color=lf.DARK, style="italic")
    lf.path(ax, [(65.5, 34.5), (68.8, 34.5), (68.8, 25), (76, 25)])
    lf.text(ax, 71.4, 26.9, "record", size=6.6, color=lf.DARK, style="italic")

    # ---- entry points feed the panels
    lf.arrow(ax, (14, 57), (14, 52.3))
    lf.path(ax, [(31, 57), (31, 54.6), (42, 54.6), (42, 52.3)])
    lf.arrow(ax, (56, 57), (56, 52.3))
    lf.arrow(ax, (86, 57), (86, 52.3))

    # ---- the cluster runs the same commands, many at once
    panel(1.5, 4, 97, 9.5, "Hamilton cluster (SLURM): the same commands, many at once", "cluster")
    box(3.5, 5.3, 30, 5, "Plot arrays, a seed per task", None, "cluster")
    box(36, 5.3, 30, 5, "GPU training jobs", None, "cluster")
    box(68.5, 5.3, 28.5, 5, "10,000 farms", None, "cluster", "dashed")
    lf.arrow(ax, (51.5, 13.5), (51.5, 19.2))
    lf.arrow(ax, (86.25, 13.5), (86.25, 19.2))

    # ---- key, words spelled out
    for x, ls, label in ((2, False, "solid: built and in use"), (34, True, "dashed: planned, not built"),
                         (66, "dotted", "dotted: built, not used by the team")):
        ax.plot([x, x + 5], [1.6, 1.6], color=lf.BLACK, lw=lf.LW, linestyle=lf.linestyle(ls))
        lf.text(ax, x + 6.3, 1.6, label, size=7, color=lf.DARK, ha="left")
    lf.save(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), "design_1210_" + mode))


if __name__ == "__main__":
    for m in ("color", "gray"):
        draw(m)
    print("ok")
