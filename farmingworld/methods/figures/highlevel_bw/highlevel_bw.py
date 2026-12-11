"""High-level figure in the lab style (12-04): JEPA + causal decision transformer + memory (short and long term).

Same facts as highlevel_diagram.py (the color draft): JEPA encoder over one step, predictor 1 s ahead in latent space;
decision transformer reads the last 48 steps (4.8 s) and 32 notebook lines (24 face slots + 8); one query per plant
ahead; in the final memory model the JEPA state is off (dashed).

    python highlevel_bw.py      (writes highlevel_bw.png at 300 dpi and highlevel_bw.pdf)
"""
import os
import sys

sys.path.insert(0, next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k) for k in range(6)) if os.path.isfile(os.path.join(p, "labfig.py"))))  # nearest folder at or above this script that holds labfig.py
import labfig as lf  # noqa: E402


def main():
    stem = sys.argv[1] if len(sys.argv) > 1 else "highlevel_bw"
    fig, ax = lf.canvas(7.2, 3.55, 100, 49.3)
    T = lambda *a, **k: lf.text(ax, *a, **k)  # noqa: E731

    # observation
    lf.box(ax, 1, 18.5, 12.5, 12.5, "Observation $o_t$", "robots, crate,\nplant faces in view")

    # JEPA pretraining (dashed panel)
    lf.group(ax, 18, 35.3, 43, 13.2, "JEPA pretraining", dashed=True)
    lf.box(ax, 20, 37, 11, 6.5, "Encoder $E$")
    lf.box(ax, 36, 37, 10, 6.5, "Predictor $P$")
    lf.arrow(ax, (31, 40.25), (36, 40.25))
    T(33.5, 42.0, "$z_t$", size=8.5)
    T(48.9, 40.25, "$\\hat{z}_{t+1\\,\\mathrm{s}}$ vs. $E(o_{t+1\\,\\mathrm{s}})$", size=7.8, ha="left")
    lf.arrow(ax, (46, 40.25), (48.5, 40.25))
    lf.arrow(ax, (7.25, 31), (20, 39.2), rad=-0.25)

    # memory panel
    lf.group(ax, 18, 1.5, 43, 31.3, "Memory")
    lf.box(ax, 20, 18.8, 17, 8.5, "Short-term memory", "last 48 steps (4.8 s)")
    lf.box(ax, 20, 3.2, 17, 12.8, "Long-term memory", "job notebook: one line\neach time a plant face\nleaves the G1's view",
           detail_size=7.2)
    # token rows
    lf.tokens(ax, 40.5, 21.7, 18.5, 2.7, 24)
    T(49.75, 26.4, "step tokens $x_{t-47}, \\dots, x_t$", size=7.6)
    lf.tokens(ax, 40.5, 7.9, 18.5, 2.7, 16, fill=lf.LIGHT)
    T(49.75, 12.6, "notebook tokens $m_1, \\dots, m_{32}$", size=7.6)
    T(49.75, 5.4, "24 face slots + 8 other lines", size=6.9, color=lf.DARK)
    lf.arrow(ax, (37, 23.05), (40.3, 23.05))
    lf.arrow(ax, (37, 9.25), (40.3, 9.25))

    # observation into memory
    lf.arrow(ax, (13.5, 23.05), (20, 23.05))
    T(16.75, 24.6, "$x_t$", size=8)
    lf.arrow(ax, (7.25, 18.5), (20, 9.25), rad=0.25)

    # decision transformer
    lf.box(ax, 65, 5.5, 13, 24, None)
    T(71.5, 20.5, "Causal\ndecision\ntransformer", size=8.8, weight="bold")
    T(71.5, 11.0, "reads both\ntoken streams", size=7.3, color=lf.DARK)
    lf.arrow(ax, (59.2, 23.05), (65, 23.05))
    lf.arrow(ax, (59.2, 9.25), (65, 9.25))
    # z_t, off in the final model
    lf.path(ax, [(25.5, 37), (25.5, 34.05), (67, 34.05), (67, 29.5)], dashed=True)
    T(68.2, 33.2, "$z_t$ (off in the\nfinal model)", size=7.2, color=lf.DARK, style="italic", ha="left")

    # outputs
    lf.box(ax, 83, 31.5, 16, 8.5, "Team decisions $a_t$", "where the G1 and\nthe dogs go next", detail_size=7.0)
    lf.box(ax, 83, 7.0, 16, 17.5, None)
    T(91, 21.2, "Plants ahead", size=8.8, weight="bold")
    T(91, 15.4, "one query per plant\n$q_1, \\dots, q_8$ reads\nthe notebook tokens", size=7.0, color=lf.DARK)
    T(91, 9.6, "will the G1 stand\nthere later?", size=7.2, style="italic")
    lf.arrow(ax, (78, 25.5), (83, 34.0))
    lf.arrow(ax, (78, 15.0), (83, 15.0))

    lf.save(fig, stem)


if __name__ == "__main__":
    main()
