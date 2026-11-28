"""Check the jazz instruments (engine/jazz.py) against the references they were fitted to, and the existing piano
against the Iowa piano for jazz comping. Measured only: the references (engine/third_party.json `refs-jazz-iowa`)
are never played in a track.

For each sound it prints the reference and the synth side by side: the time to fall 20 and 40 dB (broadband,
50 ms RMS, the first crossing after the peak), the spectral centroid in three windows, the crest factor (peak over the RMS of the first second), and,
for the band-fitted cymbals, the mean absolute difference of the third-octave tables over the cells the reference
holds within 60 dB of its peak from 10 ms on, after aligning
the two tables' levels (median difference). With --plots DIR it also writes reference-vs-synth spectrograms there.

    python3 examples/production/jazz/check.py [--plots /tmp/somewhere]
"""
import argparse
import os
import sys

import numpy as np
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit as F  # noqa: E402
sys.path.insert(0, os.path.join(F.REPO, "engine"))
import instruments as I  # noqa: E402

SR = F.SR


def env_db(x):
    k = int(0.05 * SR)
    e = np.convolve(x ** 2, np.ones(k) / k, "same") + 1e-20
    e = 10 * np.log10(e)
    return e - e.max()


def fall(x, db):
    e = env_db(x)
    i0 = int(np.argmax(e))
    j = np.where(e[i0:] < db)[0]
    return (j[0] + i0) / SR if len(j) else len(x) / SR


def load_ref(path, thr):
    """A reference from its onset, with the recording's rumble below 30 Hz removed."""
    x = signal.sosfilt(signal.butter(2, 30, btype="high", fs=SR, output="sos"), F.load(path))
    return F.onset(x, thr)


def centroid(x, t0, t1):
    seg = x[int(t0 * SR):int(t1 * SR)]
    if len(seg) < 256:
        return float("nan")
    S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
    f = np.fft.rfftfreq(len(seg), 1 / SR)
    return float((S * f).sum() / (S.sum() + 1e-20))


def crest(x):
    seg = x[:SR]
    return 20 * np.log10(np.abs(seg).max() / (np.sqrt(np.mean(seg ** 2)) + 1e-20))


def row(name, x, wins):
    c = [centroid(x, a, b) for a, b in wins]
    return (f"  {name:6s} -20 dB {fall(x, -20):5.2f} s  -40 dB {fall(x, -40):5.2f} s  centroid "
            + " ".join(f"{v:6.0f}" for v in c) + f" Hz  crest {crest(x):4.1f} dB")


def table_diff(ref, syn, tmax, thr):
    A = F.band_table(ref, tmax, thr)
    B = F.band_table(np.concatenate([np.zeros(int(0.01 * SR)), syn, np.zeros(SR)]), tmax, thr)  # a silent tail: the floor
    m = (A > -60) & np.isfinite(A) & np.isfinite(B) & (F.TP[None, :A.shape[1]] >= 0.01)  # from 10 ms: no onset jitter
    off = float(np.median(B[m] - A[m]))  # each table is re its own loudest cell, a 1 ms spike: align the levels
    return float(np.mean(np.abs(A[m] - B[m] + off))), A, B


def spec_plot(path, pairs, title):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(len(pairs), 2, figsize=(11, 2.6 * len(pairs)), squeeze=False)
    for r, (lab, ref, syn, tmax, fmax) in enumerate(pairs):
        for c, (x, nm) in enumerate(((ref, "reference"), (syn, "synth"))):
            x = x[:int(tmax * SR)]
            f, t, S = signal.spectrogram(x, SR, nperseg=2048, noverlap=1536)
            S = 10 * np.log10(S + 1e-14)
            S -= S.max()
            ax[r, c].pcolormesh(t, f, S, vmin=-80, vmax=0, shading="auto", cmap="magma")
            ax[r, c].set_ylim(0, fmax)
            ax[r, c].set_title(f"{lab}: {nm}", fontsize=9)
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=80)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plots")
    a = ap.parse_args()
    import jazz as J
    wins_c = [(0.0, 0.03), (0.05, 0.3), (0.5, 1.5)]
    print("cymbals (ride stick tip mf/ff, bell mf/ff, hat foot mf/ff, hat stick mf):")
    plots = []
    for nm, path, vel, p, tmax, thr in [
            ("ride_mf", "ride/21ride.stick.normal.mf.aif", 0.55, {}, 8.0, -30),
            ("ride_ff", "ride/21ride.stick.normal.ff.aif", 1.0, {}, 8.0, -30),
            ("bell_mf", "ride/21ride.stick.bell.mf.aif", 0.55, {"bell": 1}, 8.0, -30),
            ("bell_ff", "ride/21ride.stick.bell.ff.aif", 1.0, {"bell": 1}, 8.0, -30),
            ("foot_mf", "hat/hihat.footclose.mf.aif", 0.55, {"stroke": "foot"}, 0.6, -12),
            ("foot_ff", "hat/hihat.footclose.ff.aif", 1.0, {"stroke": "foot"}, 0.6, -12),
            ("stick_mf", "hat/hihat.normal.mf.aif", 0.55, {"stroke": "stick"}, 1.5, -20)]:
        ref = load_ref(path, thr)
        fn = J.jazzride if nm[:4] in ("ride", "bell") else J.jazzhat
        syn = fn(p, vel, 0.0).astype(float)
        d, _, _ = table_diff(ref, syn, tmax, thr)
        print(f" {nm}: third-octave table distance {d:.1f} dB")
        print(row("ref", ref, wins_c))
        print(row("synth", syn, wins_c))
        if nm in ("ride_ff", "bell_ff", "foot_ff"):
            plots.append((nm, ref, syn, 4.0 if nm != "foot_ff" else 0.4, 16000))
    print("upright pizzicato ff (synth vel 1, held 3 s):")
    wins_b = [(0.0, 0.05), (0.05, 0.3), (0.5, 1.5)]
    bplots = []
    for note, f0 in F.NOTES.items():
        s = {"E1": "sulE", "A1": "sulA", "D2": "sulD", "G2": "sulG", "C3": "sulG"}[note]
        ref = load_ref(f"bass/Bass.pizz.ff.{s}.{note}.stereo.aif", -30)
        syn = J.upright({}, f0, 1.0, 3.0).astype(float)
        print(f" {note}:")
        print(row("ref", ref, wins_b))
        print(row("synth", syn, wins_b))
        if note in ("A1", "D2"):
            bplots.append((note, ref, syn, 2.5, 2000))
    print("piano (engine `piano`, held 3 s; vel 0.3 / 0.6 / 1.0 against Iowa pp / mf / ff):")
    pplots = []
    for note, f0 in (("C2", 65.41), ("C4", 261.63), ("C5", 523.25)):
        for dyn, vel in (("pp", 0.3), ("mf", 0.6), ("ff", 1.0)):
            ref = load_ref(f"piano/Piano.{dyn}.{note}.aiff", -30)
            syn = I.piano({}, f0, vel, 3.0).astype(float)
            print(f" {note} {dyn}:")
            print(row("ref", ref, wins_b))
            print(row("synth", syn, wins_b))
            if dyn == "mf" and note in ("C2", "C4"):
                pplots.append((f"{note} mf", ref, syn, 3.0, 5000))
    if a.plots:
        os.makedirs(a.plots, exist_ok=True)
        spec_plot(os.path.join(a.plots, "cymbals.png"), plots, "jazz cymbals: Iowa reference vs engine")
        spec_plot(os.path.join(a.plots, "upright.png"), bplots, "upright pizzicato: Iowa reference vs engine")
        spec_plot(os.path.join(a.plots, "piano.png"), pplots, "piano: Iowa reference vs engine `piano`")
        print("plots in", a.plots)


if __name__ == "__main__":
    sys.exit(main())
