"""Planned memory design in the lab style (12-04, at the lab director's ask that the drawing show long-term memory as
a summary).

Same model as highlevel_bw.py, with short-term and long-term memory in separate panels and the parts not built yet
drawn dashed: consolidation after each run, the summary it writes, cued recall of notebook lines, and the summary
entering every decision as a prior. The JEPA state z_t is dotted (built, but off in the final model). Solid = in the current model.

    python highlevel_planned_bw.py      (writes highlevel_planned_bw.png at 300 dpi and highlevel_planned_bw.pdf)
"""
import os
import sys

sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402


def main():
    stem = sys.argv[1] if len(sys.argv) > 1 else "highlevel_planned_bw"
    fig, ax = lf.canvas(7.2, 4.25, 100, 59)
    T = lambda *a, **k: lf.text(ax, *a, **k)  # noqa: E731

    # observation
    lf.box(ax, 0.4, 24, 14.2, 12.5, "Observation $o_t$", "robots, crate,\nplant faces in view")

    # JEPA pretraining (dashed panel)
    lf.group(ax, 18, 44.5, 43, 13.2, "JEPA pretraining")
    lf.box(ax, 20, 46.2, 11, 6.5, "Encoder $E$")
    lf.box(ax, 36, 46.2, 10, 6.5, "Predictor $P$")
    lf.arrow(ax, (31, 49.45), (36, 49.45))
    T(33.5, 51.2, "$z_t$", size=8.5)
    T(48.9, 49.45, "$\\hat{z}_{t+1\\,\\mathrm{s}}$ vs. $E(o_{t+1\\,\\mathrm{s}})$", size=7.8, ha="left")
    lf.arrow(ax, (46, 49.45), (48.5, 49.45))
    lf.arrow(ax, (7.25, 36.5), (20, 48.4), rad=-0.25)

    # short-term memory
    lf.group(ax, 18, 29, 45, 13, "Short-term memory: raw detail of right now")
    lf.box(ax, 20, 30.5, 17, 7.5, "Step window", "last 48 steps (4.8 s)", detail_size=7.2)
    lf.tokens(ax, 40.5, 32.9, 19, 2.7, 24)
    T(50, 37.4, "step tokens $x_{t-47}, \\dots, x_t$", size=7.6)
    lf.arrow(ax, (37, 34.25), (40.3, 34.25))
    lf.arrow(ax, (14.6, 34.25), (20, 34.25))
    T(17.3, 35.8, "$x_t$", size=8)

    # long-term memory
    lf.group(ax, 18, 1.0, 45, 26, "Long-term memory: episodes, then a summary")
    lf.box(ax, 20, 13, 16.5, 9.5, "Notebook", "one line each time\na plant face leaves\nthe G1's view",
           detail_size=7.0)
    lf.box(ax, 20, 2.5, 16.5, 8, "Consolidation", "after each run", dashed=True, detail_size=7.0)
    lf.arrow(ax, (28.25, 13), (28.25, 10.7), dashed=True)
    lf.tokens(ax, 40.5, 17.5, 19, 2.7, 16, fill=lf.LIGHT)
    T(50, 22.0, "notebook tokens $m_1, \\dots, m_{32}$", size=7.6)
    T(50, 14.6, "now: 24 face slots + 8 lines\nnext: picked by the current state", size=6.6, color=lf.DARK)
    lf.arrow(ax, (36.5, 18.85), (40.3, 18.85))
    lf.box(ax, 40.5, 2.5, 19, 8, "Summary", "a few lines per aisle\nside and farm day", dashed=True,
           detail_size=6.8)
    lf.arrow(ax, (36.5, 6.5), (40.3, 6.5), dashed=True)
    lf.arrow(ax, (7.25, 24), (20, 17.75), rad=0.25)

    # decision transformer
    lf.box(ax, 67, 11, 13, 29, None)
    T(73.5, 29.5, "Causal\ndecision\ntransformer", size=8.8, weight="bold")
    T(73.5, 19.5, "reads both\ntoken streams", size=7.3, color=lf.DARK)
    lf.arrow(ax, (59.7, 34.25), (67, 34.25))
    lf.arrow(ax, (59.7, 18.85), (67, 18.85))
    # summary as a prior on every decision (planned)
    lf.path(ax, [(59.5, 6.5), (73.5, 6.5), (73.5, 11)], dashed=True)
    T(66.6, 7.9, "prior", size=7.0, color=lf.DARK, style="italic")
    # z_t, off in the final model
    lf.path(ax, [(25.5, 46.2), (25.5, 43.25), (69, 43.25), (69, 40)], dashed="dotted")
    T(70.2, 42.4, "$z_t$ (off in the\nfinal model)", size=7.2, color=lf.DARK, style="italic", ha="left")

    # outputs
    lf.box(ax, 83, 40, 16, 8.5, "Team decisions $a_t$", "where the G1 and\nthe dogs go next", detail_size=7.0)
    lf.box(ax, 83, 14, 16, 17.5, None)
    T(91, 28.2, "Plants ahead", size=8.8, weight="bold")
    T(91, 22.4, "one query per plant\n$q_1, \\dots, q_8$ reads\nthe notebook tokens", size=7.0, color=lf.DARK)
    T(91, 16.6, "will the G1 stand\nthere later?", size=7.2, style="italic")
    lf.arrow(ax, (80, 37), (83, 44.25))
    lf.arrow(ax, (80, 22), (83, 22))

    # line key (top right)
    for y, d, label in [(57.0, False, "in the current model"), (54.0, True, "planned, not built yet"),
                        (51.0, "dotted", "turned off in the final model")]:
        ax.plot([66, 70.5], [y, y], color=lf.BLACK, lw=lf.LW, linestyle=lf.linestyle(d))
        T(71.5, y, label, size=7.2, ha="left")

    lf.save(fig, stem)


if __name__ == "__main__":
    main()
