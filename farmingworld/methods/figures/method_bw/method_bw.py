"""Detailed method figure in the lab style (12-04): what the team sees, how the notebook is written and read, and the
per-plant queries. Same facts as method_overview_diagram.py (the color draft) and the 12-04 memory paper draft.

    python method_bw.py      (writes method_bw.png at 300 dpi and method_bw.pdf)
"""
import os
import sys

sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402


def main():
    stem = sys.argv[1] if len(sys.argv) > 1 else "method_bw"
    fig, ax = lf.canvas(7.2, 3.9, 100, 54)
    T = lambda *a, **k: lf.text(ax, *a, **k)  # noqa: E731

    # farm simulation
    lf.box(ax, 1, 14, 15, 30, None)
    T(8.5, 40.8, "Farm simulation", size=8.8, weight="bold")
    T(8.5, 28.0, "G1 picks, Go2 dogs\ncarry the loads\nto the crate\n\n3 plots per job,\n2 farm days\n\n"
      "day 1: each plant\nall ripe or all green;\nnext farm day: the\ngreen ones are ripe", size=7.0, color=lf.DARK)

    # short-term lane
    lf.group(ax, 20, 33.5, 46, 19, "Short-term memory: what the team sees now")
    lf.box(ax, 22, 36, 22, 12.5, "Step observation (10 Hz)",
           "robots, tray loads, crate;\n6 nearest plant faces within 2 m\n(place from the G1, side,\nripe and green fruit)",
           detail_size=6.8)
    lf.tokens(ax, 47, 40.6, 17, 2.6, 24)
    T(55.5, 45.6, "48 step tokens", size=7.6, weight="bold")
    T(55.5, 37.6, "the last 4.8 s", size=7.0, color=lf.DARK)
    lf.arrow(ax, (44, 41.9), (46.8, 41.9))
    lf.arrow(ax, (16, 41.9), (22, 41.9))

    # long-term lane
    lf.group(ax, 20, 1.5, 46, 29.5, "Long-term memory: the job notebook")
    lf.box(ax, 22, 4, 20.5, 22.5, None)
    T(32.25, 23.6, "Notebook (one per job)", size=8.4, weight="bold")
    T(32.25, 14.6, "kept across all 6 runs, so day 1\nis still there on the next farm day\n\n"
      "each time a plant face leaves\nthe G1's view, one line:\nface, place, time since seen,\nripe and green fruit",
      size=6.7, color=lf.DARK)
    T(32.25, 5.6, "(plus event lines: stand left,\nfruit let go, dog moves)", size=6.2, color=lf.MID)
    lf.box(ax, 45, 13.5, 19, 13, None)
    T(54.5, 23.6, "Read 32 lines", size=8.4, weight="bold")
    T(54.5, 18.0, "24 face slots: latest line per\nface along the G1's aisle\n+ 8 recent or nearby lines;\n"
      "place from the G1, standardized", size=6.5, color=lf.DARK)
    lf.tokens(ax, 46, 6.2, 17, 2.6, 16, fill=lf.LIGHT)
    T(54.5, 10.8, "32 notebook tokens", size=7.6, weight="bold")
    lf.arrow(ax, (42.5, 20), (45, 20))
    lf.arrow(ax, (54.5, 13.5), (54.5, 12.3))
    lf.arrow(ax, (8.5, 14), (22, 12), rad=0.25)
    T(13.0, 8.6, "face leaves\nview", size=6.6, color=lf.DARK, style="italic")

    # decision transformer
    lf.box(ax, 69.5, 6, 11.5, 39, None)
    T(75.25, 31, "Causal\ndecision\ntransformer", size=8.6, weight="bold")
    T(75.25, 18.5, "reads step\nand notebook\ntokens\ntogether", size=6.9, color=lf.DARK)
    lf.arrow(ax, (64.2, 41.9), (69.5, 41.9))
    lf.arrow(ax, (63.2, 7.5), (69.5, 7.5))

    # outputs
    lf.box(ax, 84, 35.5, 15, 9.5, "Team decisions", "where the G1 and\nthe dogs go next", detail_size=6.8)
    lf.box(ax, 84, 6, 15, 26, None)
    T(91.5, 29.0, "Plants ahead", size=8.6, weight="bold")
    T(91.5, 20.6, "when the G1 leaves a\nstand: one query for\neach of the next 8\nplants on the face it\nis working, reading\n"
      "the notebook tokens", size=6.7, color=lf.DARK)
    T(91.5, 10.0, "will the G1 stand\nthere later in\nthe run?", size=7.0, style="italic")
    lf.arrow(ax, (81, 40.25), (84, 40.25))
    lf.arrow(ax, (81, 19), (84, 19))

    lf.save(fig, stem)


if __name__ == "__main__":
    main()
