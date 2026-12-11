# PrettyPlots

Figures and tables from the lab's FarmingWorld simulation work: a humanoid picking robot with robot dog helpers, harvesting simulated crop plots. Everything lives in [farmingworld/](farmingworld/), sorted into **methods** and **results**. Each figure or table has its own folder with the script that draws it, the data file it reads, the PNG and, for figures, the vector PDF, so any of them can be redrawn from there.

| | |
|---|---|
| ![How the system parts connect](farmingworld/methods/figures/fig1_system/fig1_system.png) | ![Tomatoes picked against speed](farmingworld/results/figures/f1_pick_speed/f1_pick_speed_1210.png) |
| **Methods.** How the farm, the body server, the planner and the cluster scripts connect. | **Results.** Tomatoes picked against seconds a tomato, one dot per run of 40 plots. |
| ![Checks of the two larger stand settings](farmingworld/results/tables/f14_stageA_table/f14_stageA_table_1211.png) | ![Share of fruit picked by farmer type](farmingworld/results/tables/f15_farmer_combinations/f15_farmer_combinations_1211.png) |
| **Results.** The two larger stand settings against version 6 on eight checks over crops and towers. | **Results.** Share of the fruit picked for seven farmer types (crop mix and growing system). |

## What is where

| Folder | Holds | Items |
|---|---|---|
| [farmingworld/methods/figures](farmingworld/methods/figures) | System and memory model diagrams | 8 |
| [farmingworld/methods/tables](farmingworld/methods/tables) | Settings and protocol tables (none yet) | 0 |
| [farmingworld/results/figures](farmingworld/results/figures) | Measured picks, speed, falls, losses, memory tests and the earlier memory paper charts | 22 |
| [farmingworld/results/tables](farmingworld/results/tables) | Outcome tables with a rationale column | 5 |

[farmingworld/README.md](farmingworld/README.md) lists every item with what it shows and where its numbers come from, which numbers were typed in by hand, and the known caveats.

## Redraw one

```
cd farmingworld/results/figures/f1_pick_speed
python f1_pick_speed_1210.py
```

Run a script from its own folder; the PNG and PDF land next to it. Needs Python 3, numpy, matplotlib, Pillow and the Arial font. `labfig.py` is the shared lab figure style and stays at the top of `farmingworld/`.

## Status

The numbers come from the runs of 2026-12-10 and 2026-12-11. The final robot setting is not frozen yet, so numbers and captions may still change. The items dated 2026-12-04 come from the earlier memory paper work and show one training seed or pilot runs.

## Related repositories

- [farmingmujoco](https://github.com/greatroboticslab/farmingmujoco): the MuJoCo robot simulator and the scripts that run it. The 0.45 m and 0.47 m stand settings and the posture search in these results are its options `FW_RESTAND_MIN` and `FW_POSTURE_SEARCH`, both off by default.
- [FarmSimulatorBlender](https://github.com/greatroboticslab/FarmSimulatorBlender): the crop and plant models.
