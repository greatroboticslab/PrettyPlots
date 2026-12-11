"""Paper 1, figure 1: the system (12-10). Lab style (figure_style/labfig.py). Diagram only, no data.
Facts it draws, each from code: g1/wbc/server.py (the farm drives the body over TCP in lockstep, one message per 0.02 s
step, answered with the whole body's pose), g1/wbc/run_farm.ps1 (starts the body server and the farm build with a seed),
mujoco_master.py (the MuJoCo side alone, no farm: assets, check, plot, still, run, batch, merge, hamilton),
slurm/mujoco/*.sbatch (the cluster calls the same master script), team_run.py (the planner and team stand-alone)."""
import os
import sys
sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402

fig, ax = lf.canvas(7.2, 4.6, 100, 66)

# top: the one script that does not exist yet (planned)
lf.box(ax, 32, 58, 36, 6, "Top-level control script", None, dashed=True)
# panels
lf.group(ax, 2, 24, 28, 29, "Farm, Unity")
lf.group(ax, 42, 24, 56, 29, "Body server and team, MuJoCo")
lf.box(ax, 4.5, 39, 23, 10, "Video and data", "frames, logs")
lf.box(ax, 4.5, 27, 23, 10, "Farm world", "plants, fruit, cameras")
lf.box(ax, 45, 40, 50, 9, "Planner and team", "stand spots, aisle tour, who goes where")
lf.box(ax, 45, 27, 15, 9, "G1 body", "controller, hands")
lf.box(ax, 62.5, 27, 15, 9, "Go2 dogs", "trays, spare")
lf.box(ax, 80, 27, 15, 9, "World model", "off in the loop")
ax.patches[-1].set_linestyle(lf.linestyle("dotted"))   # built, not used by the team (labfig.box draws only solid or dashed)
# inside the panels
lf.arrow(ax, (52.5, 40), (52.5, 36))
lf.arrow(ax, (70, 40), (70, 36))
lf.arrow(ax, (16, 37), (16, 39))
# the link: the farm drives the body, the body answers with its pose
lf.arrow(ax, (27.5, 34.2), (45, 34.2))
lf.arrow(ax, (45, 29.8), (27.5, 29.8))
lf.text(ax, 36.2, 32.0, "TCP, every 0.02 s", size=7, color=lf.DARK)
# bottom row
lf.box(ax, 2, 6, 28, 9, "run_farm.ps1", "starts farm and bodies, given a seed")
lf.box(ax, 34, 6, 26, 9, "Master script", "check, run, batch, merge")
lf.box(ax, 74, 6, 24, 9, "Hamilton (SLURM)", "array jobs")
lf.arrow(ax, (16, 15), (16, 24))
lf.path(ax, [(30, 10.5), (32, 10.5), (32, 19), (48, 19), (48, 24)])
lf.arrow(ax, (54, 15), (54, 24))
lf.text(ax, 55.3, 19.7, "no farm needed", size=7, color=lf.DARK, ha="left")
lf.arrow(ax, (74, 10.5), (60, 10.5))
lf.text(ax, 67, 12.7, "same commands", size=7, color=lf.DARK)
# planned control: calls both as tools
lf.path(ax, [(32, 61), (16, 61), (16, 53)], dashed=True)
lf.path(ax, [(68, 61), (84, 61), (84, 53)], dashed=True)
# line key, words spelled out
for x, ls, label in ((2, False, "solid: built and in use"), (34, True, "dashed: planned, not built"),
                      (66, "dotted", "dotted: built, not used by the team")):
    ax.plot([x, x + 5], [1.6, 1.6], color=lf.BLACK, lw=lf.LW, linestyle=lf.linestyle(ls))
    lf.text(ax, x + 6.3, 1.6, label, size=7, color=lf.DARK, ha="left")
lf.save(fig, "fig1_system")
print("ok")
