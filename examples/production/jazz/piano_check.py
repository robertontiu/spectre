#!/usr/bin/env python3
"""Check `jazzpiano` (engine/jazz.py) against the Iowa MIS piano it was fitted to (piano_fit.py), beside the old `piano`.

For C2, C4, C5 at pp / mf / ff (engine velocity 0.3 / 0.6 / 1.0), the key held 8 s (the references are held notes),
`jazzpiano` dry (`room` 0, `spread` 0; the two channels summed): the time to fall 20 and 40 dB (50 ms RMS), the spectral
centroid over 0-50 ms, 50-300 ms and 0.5-1.5 s, the crest factor over the first second, the level of each dynamic re ff
(RMS of the first 0.5 s), and the mean absolute third-octave distance over 1 ms-8 s (check.py's table_diff, cells
within 60 dB of the peak from 10 ms on). Measured on the recordings the model was fitted to: a fit, not a blind test.
It also times a 15 s pedalled arpeggio.

    python3 examples/production/jazz/piano_check.py [--plots DIR]
"""
import argparse
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check as C  # noqa: E402
import fit as F  # noqa: E402
import jazz as J  # noqa: E402  (engine/ is on the path through check)
import instruments as I  # noqa: E402

SR = F.SR
NOTES = (("C2", 65.406), ("C4", 261.626), ("C5", 523.251))
DYNS = (("pp", 0.3), ("mf", 0.6), ("ff", 1.0))
DRY = {"room": 0, "spread": 0}


def new(f, vel, dur=8.0):
    return J.jazzpiano(dict(DRY, max_len=9.0), f, vel, dur).sum(0).astype(float)


def old(f, vel, dur=8.0):
    return I.piano({}, f, vel, dur).astype(float)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plots")
    a = ap.parse_args()
    wins = [(0.0, 0.05), (0.05, 0.3), (0.5, 1.5)]
    dist = {"old": [], "new": []}
    lev = {k: {d: [] for d, _ in DYNS} for k in ("ref", "old", "new")}
    pplots = []
    for note, f0 in NOTES:
        for dyn, vel in DYNS:
            ref = C.load_ref(f"piano/Piano.{dyn}.{note}.aiff", -30)[:int(9 * SR)]
            so, sn = old(f0, vel), new(f0, vel)
            print(f" {note} {dyn}:")
            for nm, x in (("ref", ref), ("old", so), ("new", sn)):
                line = C.row(nm, x, wins)
                if nm != "ref":
                    d, _, _ = C.table_diff(ref, x, 8.0, -30)
                    dist[nm].append(d)
                    line += f"  third-oct {d:4.1f} dB"
                print(line)
                lev[nm][dyn].append(20 * np.log10(np.sqrt(np.mean(x[:int(0.5 * SR)] ** 2)) + 1e-20))
            if dyn == "mf" and note in ("C2", "C4"):
                pplots.append((f"{note} mf (new)", ref, sn, 3.0, 6000))
    print("third-octave distance, mean over the 9 notes: old %.1f dB, new %.1f dB" % (np.mean(dist["old"]), np.mean(dist["new"])))
    for nm in ("ref", "old", "new"):
        ff = np.mean(lev[nm]["ff"])
        print(f" level re ff ({nm}): pp {np.mean(lev[nm]['pp']) - ff:6.1f}  mf {np.mean(lev[nm]['mf']) - ff:6.1f} dB")
    # speed: a 15 s pedalled arpeggio in 8ths at 140 bpm (Eb major), fresh cache
    J._PCACHE.clear()
    t = time.time()
    ch = [[51, 55, 58, 62, 63, 67, 70, 74], [46, 50, 53, 56, 58, 62, 65, 68], [51, 55, 58, 60, 63, 67, 70, 72],
          [44, 48, 51, 55, 56, 60, 63, 67]]
    for b in range(9):
        for s in range(8):
            m = ch[b % 4][s]
            J.jazzpiano({"pedal": 4, "_t0": b * 60 / 140 * 4 + s * 30 / 140, "_bpm": 140}, 440 * 2 ** ((m - 69) / 12),
                        0.6, 0.2)
    print(f"72 pedalled notes rendered in {time.time() - t:.1f} s")
    if a.plots:
        os.makedirs(a.plots, exist_ok=True)
        C.spec_plot(os.path.join(a.plots, "jazzpiano.png"), pplots, "jazzpiano: Iowa reference vs engine")
        print("plots in", a.plots)


if __name__ == "__main__":
    sys.exit(main())
