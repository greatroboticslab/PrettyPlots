# PrettyPlots

Lab figures, each shipped with the script that draws it and the data it reads. One folder per figure: the script, its data file (.csv), the PNG (300 dpi) and the vector PDF. labfig.py is the shared lab style; a script that uses it finds it in this top folder.

How to run one: `cd s2_journal_style` then `python s2_journal_style.py`. The script redraws its PNG and PDF in its own folder (some also write a small preview PNG).

Requirements: python 3, numpy, matplotlib.

| Folder | What it shows | Data source |
|---|---|---|
| s2_journal_style | Tomatoes picked per plot, gain over version 6, and seconds a tomato for five setups | Per plot results of 40 simulated tomato plots per setup |
| fig1_system | Diagram of the system parts and how they connect | None: a diagram drawn from the code layout, no numbers |
