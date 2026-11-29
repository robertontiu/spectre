#!/usr/bin/env python3
"""Fit `jazzpiano` (engine/jazz.py) to the Iowa MIS piano (2026-11-29; docs/MANUAL.md "Jazz, fitted", `jazzpiano`).

References: engine/third_party.json `refs-jazz-iowa`, piano/Piano.{pp,mf,ff}.{C2,C4,C5}.aiff (measured only,
never played in a track). Writes engine/jazzpiano_data.json:

  notes    per reference note (C2, C4, C5): the measured fundamental and inharmonicity B (f_k = k f0 sqrt(1 + B k^2),
           fitted by least squares on the partials within 50 dB of the loudest, 0-0.5 s after the onset);
  levels   per note and dynamic: every partial's level at the onset, dB re the note's loudest partial: the prompt
           sound's line (0.04-0.4 s, the aftersound subtracted) extrapolated to 0 s, on the partial's envelope by complex
           demodulation at its measured frequency (4th-order low-pass at min(20 Hz, 0.3 f0)); within 15 dB of the
           recording's floor: -100;
  decay    per note and partial, pooled over the three dynamics (median): the two-stage decay of Weinreich (1977):
           r1 the prompt sound's rate (dB/s, 0.04-0.4 s, after subtracting the aftersound), r2 the aftersound's rate
           (dB/s, a line fitted over 1.5-8 s where 10 dB over the floor; flatter than 0.5 dB/s = the floor, dropped), a2
           the aftersound's level extrapolated to the onset (dB re the prompt line's); from the 8th partial up smoothed over neighbouring partials (running median of 5);
  gain     the level of each dynamic re ff (RMS of the first 0.5 s, mean of the three notes) and the exponent p of
           level = vel ** p that matches it at vel 0.3 / 0.6 / 1.0 (the engine's pp / mf / ff).

    python3 examples/production/jazz/piano_fit.py     # writes engine/jazzpiano_data.json (atomically), prints the fit
"""
import json
import os
import sys

import numpy as np
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit as F  # noqa: E402

SR = F.SR
NOTES = {"C2": 65.406, "C4": 261.626, "C5": 523.251}
DYNS = {"pp": 0.3, "mf": 0.6, "ff": 1.0}
FMAX = 16000.0
HOP = 0.01


def load(dyn, note):
    x = signal.sosfilt(signal.butter(2, 30, btype="high", fs=SR, output="sos"), F.load(f"piano/Piano.{dyn}.{note}.aiff"))
    return F.onset(x, -30)


def find_partials(x, f0, t1=0.5):
    """Partial frequencies (tracked upward with a running fit of f0 and B), and f0, B."""
    seg = x[:int(t1 * SR)]
    N = len(seg)
    S = np.abs(np.fft.rfft(seg * np.hanning(N), 4 * N))
    f = np.fft.rfftfreq(4 * N, 1 / SR)
    Sd = 20 * np.log10(S / S.max() + 1e-12)
    ks, fs, ls = [], [], []
    f0e, B = f0, 0.0
    for k in range(1, 400):
        pred = k * f0e * np.sqrt(1 + B * k * k)
        if pred > FMAX:
            break
        m = (f > pred - 0.25 * f0) & (f < pred + 0.25 * f0)
        j = int(np.argmax(np.where(m, S, 0)))
        ks.append(k), fs.append(f[j]), ls.append(Sd[j])
        kk, ff, ll = np.array(ks), np.array(fs), np.array(ls)
        ok = ll > ll.max() - 50
        if ok.sum() >= 3:
            sol = np.linalg.lstsq(np.c_[kk[ok] ** 2, kk[ok] ** 4], ff[ok] ** 2, rcond=None)[0]
            if sol[0] > 0 and sol[1] >= 0:
                f0e, B = float(np.sqrt(sol[0])), float(sol[1] / sol[0])
    return np.array(fs), f0e, B


def penv(x, fk, bw):
    """The partial's level over time (dB, one value per HOP), by complex demodulation."""
    t = np.arange(len(x)) / SR
    sos = signal.butter(4, bw, btype="low", fs=SR, output="sos")
    c = signal.sosfiltfilt(sos, x * np.cos(2 * np.pi * fk * t))
    s = signal.sosfiltfilt(sos, x * np.sin(2 * np.pi * fk * t))
    a = 2 * np.sqrt(c ** 2 + s ** 2)
    h = int(HOP * SR)
    return 20 * np.log10(a[::h] + 1e-12)


def fit_decay(e, floor):
    """a1 (dB, the prompt line at the onset), r1, r2 (dB/s, positive = falling) and a2 (dB re a1) from a partial's
    dB envelope. The first 40 ms are skipped: the demodulator smears the hammer's broadband knock over them."""
    t = np.arange(len(e)) * HOP
    fl = floor + 10
    late = (t >= 1.5) & (t <= 8.0) & (e > fl)
    r2, b2 = np.nan, np.nan
    if late.sum() > 80:
        sl, ic = np.polyfit(t[late], e[late], 1)
        if -sl > 0.5:  # flatter: the floor, not the string
            r2, b2 = float(-sl), float(ic)
    early = (t >= 0.04) & (t <= 0.4) & (e > fl)
    if early.sum() < 5:
        return np.nan, np.nan, r2, np.nan
    p = 10 ** (e[early] / 10)
    if np.isfinite(b2):
        p = p - 10 ** ((b2 - r2 * t[early]) / 10)
    ok = p > 10 ** ((fl - 10) / 10)
    if ok.sum() < 5:
        return np.nan, np.nan, r2, np.nan
    sl, a1 = np.polyfit(t[early][ok], 10 * np.log10(p[ok]), 1)
    a1 = float(max(a1, e[early][0]))
    return a1, float(-sl), r2, (b2 - a1 if np.isfinite(b2) else np.nan)


def runmed(v, w=5):
    v = np.array(v, dtype=float)
    out = v.copy()
    for i in range(len(v)):
        s = v[max(0, i - w // 2):i + w // 2 + 1]
        s = s[np.isfinite(s)]
        out[i] = np.median(s) if len(s) else np.nan
    return out


def main():
    data = dict(about="Fitted by examples/production/jazz/piano_fit.py from engine/third_party.json `refs-jazz-iowa` "
                      "(Iowa MIS piano, pp/mf/ff on C2, C4, C5; measured only). See that script for the method.",
                notes={}, levels={}, decay={}, gain={})
    rms = {d: [] for d in DYNS}
    for note, f0n in NOTES.items():
        xs = {d: load(d, note) for d in DYNS}
        for d, x in xs.items():
            rms[d].append(20 * np.log10(np.sqrt(np.mean(x[:int(0.5 * SR)] ** 2))))
        fs, f0, B = find_partials(xs["ff"], f0n)
        K = len(fs)
        bw = min(20.0, 0.3 * f0)
        data["notes"][note] = dict(f0=round(f0, 3), B=float(f"{B:.4e}"), partials=K)
        dec = {d: [] for d in DYNS}
        for d, x in xs.items():
            x = x[:int(12 * SR)]
            lv, dd = [], []
            for fk in fs:
                e = penv(x, fk, bw)
                fl = float(np.median(e[-int(1.5 / HOP):]))  # the last 1.5 s of 12: the floor (or the tail's level)
                a1, r1, r2, a2 = fit_decay(e, fl)
                if not np.isfinite(a1):  # no clean line (a beat across the window): the level at 40-100 ms
                    a1 = float(e[int(0.04 / HOP):int(0.1 / HOP)].max())
                lv.append(a1 if a1 > fl + 15 else -200.0)
                dd.append((r1, r2, a2) if lv[-1] > -200 else (np.nan, np.nan, np.nan))
            dec[d] = dd
            lv = np.array(lv)
            lv = np.maximum(lv - lv.max(), -100.0)
            data["levels"][f"{note}.{d}"] = [round(float(v), 1) for v in lv]
        D = np.nanmedian(np.array([dec[d] for d in DYNS]), axis=0)  # K x 3, pooled over dynamics
        r1, r2, a2 = (np.r_[D[:7, i], runmed(D[:, i])[7:]] for i in range(3))  # the low partials kept as measured
        # gaps: carry the last valid value up the series (high partials below the floor at every dynamic)
        for v, dflt in ((r1, 60.0), (r2, 10.0), (a2, -40.0)):
            last = dflt
            for i in range(len(v)):
                if np.isfinite(v[i]):
                    last = v[i]
                else:
                    v[i] = last
        r1 = np.maximum(r1, r2)  # the prompt sound never falls slower than the aftersound
        data["decay"][note] = dict(r1=[round(float(v), 2) for v in r1], r2=[round(float(v), 2) for v in r2],
                                   a2=[round(float(v), 1) for v in np.minimum(a2, 0.0)])
        print(f"{note}: f0 {f0:.2f} Hz  B {B:.2e}  partials {K}  (ff within 60 dB: "
              f"{int((np.array(data['levels'][note + '.ff']) > -60).sum())})")
        for k in (1, 2, 3, 4, 6, 8, 12, 16, 24):
            if k <= K:
                print(f"   k{k:2d} {fs[k-1]:7.0f} Hz  L pp/mf/ff "
                      + "/".join(f"{data['levels'][f'{note}.{d}'][k-1]:.0f}" for d in DYNS)
                      + f" dB   r1 {r1[k-1]:5.1f}  r2 {r2[k-1]:5.1f} dB/s  a2 {a2[k-1]:5.1f} dB")
    g = {d: float(np.mean(rms[d]) - np.mean(rms["ff"])) for d in DYNS}
    lv = np.array([g["pp"], g["mf"]])
    p = float(np.sum(lv * 20 * np.log10([0.3, 0.6])) / np.sum((20 * np.log10([0.3, 0.6])) ** 2))
    data["gain"] = dict(dB={d: round(v, 1) for d, v in g.items()}, p=round(p, 2))
    print(f"level re ff: pp {g['pp']:.1f}, mf {g['mf']:.1f} dB -> level = vel ** {p:.2f}")
    path = os.path.join(F.REPO, "engine", "jazzpiano_data.json")
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(data, fh, separators=(",", ":"))
        fh.write("\n")
    os.replace(tmp, path)
    print("wrote", path)


if __name__ == "__main__":
    sys.exit(main())
