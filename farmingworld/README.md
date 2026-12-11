# farmingworld

Figures and tables from the lab's FarmingWorld simulation work (a humanoid picking robot with robot dog helpers on simulated crop plots), sorted into methods and results. Each item has its own folder holding the script that draws it, the data file it reads (.csv), the PNG and, for figures, the vector PDF. labfig.py is the shared lab figure style.

Date: 2026-12-11.

Status: the numbers come from the runs of 2026-12-10 to 2026-12-11. The final robot setting is not frozen yet, so numbers and captions may still change.

## Tree

```
farmingworld/
  README.md
  labfig.py
  methods/
    figures/
      fig1_system/
    tables/                      (empty for now)
  results/
    figures/
      f1_pick_speed/
      f3_memory_replay/
      f4_where_fruit_went/
      f5_falls_hits/
      f7_s4b/
      f8_all_crops/
      f9_towers_3600/
      f10_cherry_stall_split/
      f11_ablation_v6_hedge/
      f12_posture_search_diag/
      s1_v6_vs_v5/
      s2_first_round/
      s2_journal_style/
      s2_confirm/
      s4a_seeds/
    tables/
      f13_cherry_search_table/
      f14_stageA_table/
      table_s4a_memory_seeds/
      table_s4c_memory_skip/
```

## How to rerun a figure or table

Run each script from its own folder, for example:

```
cd results/figures/f1_pick_speed
python f1_pick_speed_1210.py
```

Most scripts open their csv and save their PNG and PDF by plain file name, so run them from their own folder and the outputs land next to the script. The two table scripts table_s4a_1210.py and table_s4c_1210.py take the output name as an argument, for example `python table_s4a_1210.py table_s4a_1210.png`. Scripts that use labfig.py look for it in the nearest folder above them, so keep labfig.py at the top of farmingworld. Some scripts also write a small preview PNG (name_small.png); it is not part of this set.

Requirements: Python 3, numpy, matplotlib, Pillow and the Arial font.

Check on 2026-12-11 (Python 3.11, matplotlib 3.9.2): every script listed below was rerun once from a copy of this folder. All ran without error, every PNG matched the PNG shipped here pixel for pixel, and every PDF matched apart from its creation date.

## Methods

### methods/figures

| Folder | What it shows | Script | Data source | Why methods |
|---|---|---|---|---|
| fig1_system | How the system parts connect: the Unity farm, the MuJoCo body server with the planner and team, and the scripts that start runs on a PC or the cluster | fig1_system.py | None: a diagram drawn from the code layout, no numbers | Explains how the system is built |

### methods/tables

No table yet. Tables about settings, switches and the test protocol go here, one folder per table.

## Results

### results/figures

| Folder | What it shows | Script | Data source | Why results |
|---|---|---|---|---|
| f1_pick_speed | Tomatoes picked against seconds a tomato, one dot per run, four robot settings | f1_pick_speed_1210.py | f1_pick_speed_1210.csv: run totals of 40 simulated tomato plots, five start jitters and 40 fresh plots per setting | Measured picks and speed |
| f3_memory_replay | Seconds saved and fruit missed when the memory picks which plant faces to skip | f3_memory_replay_1210.py | f3_memory_replay_1210.csv: replay of recorded team runs, mean and range of three training seeds | Measured value of the memory |
| f4_where_fruit_went | Why the tomatoes that were not picked were left, per setting | f4_where_fruit_went_1210.py | f4_where_fruit_went_1210.csv: counts from one run of 40 simulated tomato plots (14,400 tomatoes) per setting | Measured losses |
| f5_falls_hits | Dog falls with exact 95% ranges, and plots with a hard hit per start jitter | f5_falls_hits_1210.py | f5_falls_hits_1210.csv: counts from five start jitters of 40 simulated tomato plots (200 plot runs) per setting | Measured safety |
| f7_s4b | Held out accuracy of the memory model with encoder items added, against bars written before the read | f7_s4b_1210.py | f7_s4b_1210.csv: scores on held out jobs, one training seed | Outcome of a memory test |
| f8_all_crops | Picked fruit against version 6 on six crop and tower arms | f8_all_crops_1210.py | f8_all_crops_1210.csv: totals of 10 simulated plots per arm and setting | Outcome on other crops |
| f9_towers_3600 | Picked fruit per plot minus version 6 on two towers at the 3,600 s cap | f9_towers_3600_1210.py | f9_towers_3600_1210.csv: per plot results of 10 simulated tower plots per setting | Outcome on towers |
| f10_cherry_stall_split | Cherry tomato picks split by whether the run hit the time cap | f10_cherry_stall_split_1210.py | f10_cherry_stall_split_1210.csv: sums over 40 simulated cherry tomato plots, split after the fact | Outcome on cherry tomato |
| f11_ablation_v6_hedge | Change in picks and seconds when one team part is turned off | f11_ablation_v6_hedge_1210.py | f11_ablation_v6_hedge_1210.csv: paired per plot results of 40 simulated tomato plots per arm | Ablation outcome |
| f12_posture_search_diag | Cherry tomatoes picked in 600 s on four plots with and without the posture search, and the seconds spent waiting for a posture | f12_posture_search_diag_1211.py | f12_posture_search_diag_1211.csv: four cherry tomato plots, 600 s each, one run per plot and setting | Diagnostic outcome, not a pass test |
| s1_v6_vs_v5 | Version 6 against version 5: tomatoes picked, seconds a tomato, and tomatoes left by reason | s1_v6_vs_v5.py | s1_v6_vs_v5.csv: totals of 40 simulated tomato plots, start jitter 0 (typed numbers, see below) | Outcome that made version 6 the base |
| s2_first_round | Version 6 and three changes: tomatoes picked and seconds a tomato against the 88% and 3.3 s goals | s2_first_round.py | s2_first_round.csv: totals of 40 simulated tomato plots per setup, start jitter 0 (typed numbers, see below) | Outcome of the first S2 round |
| s2_journal_style | The same S2 first round drawn in a journal style: picks per plot, gain over version 6, seconds a tomato | s2_journal_style.py | s2_per_plot_1210.csv: per plot results of 40 simulated tomato plots per setup | Outcome, second drawing of s2_first_round |
| s2_confirm | The version 7 candidate (version 6 with half margins and 0.45 m stands) over six start jitters and 40 fresh plots, with the freeze rule checks | s2_confirm_1210.py | Numbers typed in the script; s2_confirm_1210.csv lists them (see below) | Outcome, a snapshot from 12-10 12:50 PM |
| s4a_seeds | Memory model on three seeds: correct answers for plants never seen, seen minutes ago, seen a day ago and in view, for no memory, learned memory and a simple rule | s4a_seeds_1210.py | s4a_seeds_1210.csv: held out scores of three seeds, each holding out 36 of 240 jobs (typed numbers, see below) | Measured value of the memory |

### results/tables

| Folder | What it shows | Script | Data source | Why results |
|---|---|---|---|---|
| f13_cherry_search_table | Cherry tomato, 40 plots, 2,400 s: the larger stands with and without the posture search against version 6 | f13_cherry_search_table_1211.py | f13_cherry_search_table_1211.csv | Outcome table |
| f14_stageA_table | The two posture search settings against version 6 on eight checks over crops and towers, pass or fail | f14_stageA_table_1211.py | f14_stageA_table_1211.csv | Outcome table |
| table_s4a_memory_seeds | Memory against no memory on three seeds, with a rationale column | table_s4a_1210.py | table_s4a_1210.csv (typed numbers, see below) | Outcome table |
| table_s4c_memory_skip | Fruit missed when the robot skips plants using memory, replay on three seeds, with a rationale column | table_s4c_1210.py | table_s4c_1210.csv (typed numbers, see below) | Outcome table |

## Typed numbers

Some older scripts had their numbers typed in by hand from the run notes instead of reading a data file. Each now has a csv next to it holding those numbers copied verbatim; the first line of the csv says "typed in the original script from the run notes, not recomputed here". They were not recomputed from the raw runs.

- s1_v6_vs_v5.py, s2_first_round.py, s4a_seeds_1210.py, table_s4a_1210.py, table_s4c_1210.py: now read their csv. The values and the pictures are unchanged (checked pixel for pixel).
- s2_confirm_1210.py: still uses the numbers typed in the script, because the same numbers are also typed into its labels and captions. s2_confirm_1210.csv lists them but is not read, so editing it does not change the figure.
- s2_journal_style.py: reads s2_per_plot_1210.csv, but the overall seconds a tomato per setup (agg_spt) and the check totals are typed in the script.
- Captions and notes in several scripts (for example f7, f9, f13, f14) also carry numbers typed from the run notes. If a csv changes, check the caption text too.

## Known caveats

- f7_s4b: the caption says the trained-on control is 100%; the data are 99.9 and 100.0.
- f1_pick_speed: the csv labels the version 5 band rows "start 0 to 5" while the figure and the note say five start jitters.
- s2_confirm is a snapshot from 12-10 12:50 PM. Start jitter 4 then had 39 of 40 plots (hollow dot, hard plots "?"). The full start 4 run in f1_pick_speed reads 91.42% and 4.147 s.
- f12_posture_search_diag is a diagnostic on four plots, not a pass test. In f14_stageA_table neither larger stand passes every check yet.
- f13, f14 and the two table_s4 tables are PNG only (no PDF). The two table_s4 PNGs are 120 dpi as drawn; all other PNGs are 300 dpi.
- table_s4a_1210 and table_s4c_1210 are renamed copies of the working files; the content is the same.
