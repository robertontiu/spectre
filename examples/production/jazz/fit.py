#!/usr/bin/env python3
"""Fit the jazz rhythm section of engine/jazz.py to recordings (2026-11-28; docs/MANUAL.md "Jazz, fitted").

References: engine/third_party.json `refs-jazz-iowa` (University of Iowa MIS: double-bass pizzicato ff on E1, A1, D2, G2,
C3; a 21-inch ride struck with a stick on the bow at pp/mf/ff and on the bell at mf/ff; hi-hat foot close at mf/ff and a
stick on the closed hats at mf). Measured only, never used in a track. Writes engine/jazz_data.json:

  bands   per sound, the level of every third-octave band (100 Hz-16 kHz) at 24 times after the onset (1 ms-8 s,
          log-spaced), dB re the sound's loudest band-time cell. Where a band sinks into the recording's noise floor,
          its decay is carried on at the slope of its last clean stretch (the decay goes on; the floor is the room's).
          `jazzride` and `jazzhat` replay these envelopes on band-limited noise and inharmonic modes.
  upright the double bass: harmonic levels 20-60 ms after the pluck from all five notes, fitted as
          level = c_note + G(frequency) (G: the pluck's roll-off, the body and the radiation together, per
          third octave, smoothed; a roll-off by harmonic number cannot be told apart from G across notes); each harmonic's decay in dB/s, early (0.06-0.5 s) and late (0.5-2 s),
          pooled per third octave by frequency; the pitch fall at the attack (the second harmonic, first 90 ms vs 0.9 s).

    python3 examples/production/jazz/fit.py          # writes engine/jazz_data.json (atomically) and prints the fit
"""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
CACHE = os.environ.get("SPECTRE_CACHE", os.path.expanduser("~/.cache/spectre"))
REF = os.path.join(CACHE, "refs", "jazz")
SR = 44100
BANDS = np.array([100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000,
                  6300, 8000, 10000, 12500, 16000], dtype=float)
TP = np.geomspace(0.001, 8.0, 24)
NOTES = {"E1": 41.20, "A1": 55.00, "D2": 73.42, "G2": 98.00, "C3": 130.81}


def load(name):
    p = os.path.join(REF, name)
    if not os.path.exists(p):
        raise SystemExit(f"missing {p}: python3 tools/engine_assets.py install refs-jazz-iowa")
    x, sr = sf.read(p)
    assert sr == SR
    return x.mean(1) if x.ndim == 2 else x


def onset(x, thr_db=-30):
    k = int(0.002 * SR)
    e = np.sqrt(np.convolve(x ** 2, np.ones(k) / k, "same")) + 1e-12
    e = 20 * np.log10(e / e.max())
    i = int(np.argmax(e > thr_db))
    return x[max(0, i - int(0.002 * SR)):]


def band_sos(c):
    return signal.butter(3, [c * 2 ** (-1 / 6), min(c * 2 ** (1 / 6), SR * 0.47)], btype="band", fs=SR, output="sos")


def band_table(x, tmax, thr_db=-30):
    """dB table (bands x TP) of band power at each time, re the loudest cell; floor-limited cells extrapolated."""
    x = onset(x, thr_db)
    tail = x[-int(0.5 * SR):]
    tab = np.full((len(BANDS), len(TP)), np.nan)
    for b, c in enumerate(BANDS):
        y = signal.sosfilt(band_sos(c), x)
        p = y ** 2
        floor = np.mean(signal.sosfilt(band_sos(c), tail) ** 2) + 1e-20
        for j, t in enumerate(TP):
            if t > tmax:
                continue
            a, z = int(t * 0.8 * SR), max(int(t * 1.25 * SR), int(t * 0.8 * SR) + int(0.001 * SR))
            if z > len(p):
                continue
            v = np.mean(p[a:z])
            tab[b, j] = 10 * np.log10(v + 1e-20) if v > floor * 4 else np.nan  # 6 dB over the floor
    tab -= np.nanmax(tab)
    for b in range(len(BANDS)):  # carry each band's decay past the floor
        row = tab[b]
        ok = np.where(~np.isnan(row))[0]
        if len(ok) == 0:
            row[:] = -90
            continue
        last = ok[-1]
        if len(ok) >= 3:
            k = ok[-3:]
            slope = np.polyfit(TP[k], row[k], 1)[0]
        else:
            slope = -20.0
        slope = min(slope, -3.0)
        for j in range(last + 1, len(TP)):
            if TP[j] <= tmax:
                row[j] = row[last] + slope * (TP[j] - TP[last])
        first = ok[0]
        row[:first] = row[first]
        row[:] = np.maximum(row, -90)
    return np.round(tab, 2)


def fit_bands():
    out = {}
    for key, name, tmax, thr in [("ride_mf", "ride/21ride.stick.normal.mf.aif", 8.0, -30),
                                 ("ride_ff", "ride/21ride.stick.normal.ff.aif", 8.0, -30),
                                 ("bell_mf", "ride/21ride.stick.bell.mf.aif", 8.0, -30),
                                 ("bell_ff", "ride/21ride.stick.bell.ff.aif", 8.0, -30),
                                 ("foot_mf", "hat/hihat.footclose.mf.aif", 0.6, -12),  # the plates' clap, not the
                                 ("foot_ff", "hat/hihat.footclose.ff.aif", 0.6, -12),  # pedal's travel before it
                                 ("stick_mf", "hat/hihat.normal.mf.aif", 1.5, -20)]:
        tab = band_table(load(name), tmax, thr)
        tmax_i = int(np.searchsorted(TP, tmax, side="right"))
        out[key] = dict(src=name, tmax=tmax, L=tab[:, :tmax_i].tolist())
    return out


def harm_track(x, f0, kmax):
    """Harmonic levels (dB) at frame times, from an STFT with 0.2 s frames (10 ms hop)."""
    N, hop = int(SR * 0.2), int(SR * 0.01)
    f, t, Z = signal.stft(x, SR, nperseg=N, noverlap=N - hop, window="hann", boundary=None)
    A = 20 * np.log10(np.abs(Z) + 1e-12)
    lev = []
    for k in range(1, kmax + 1):
        b = np.where(np.abs(f - k * f0) <= max(0.025 * k * f0, f[1]))[0]
        lev.append(A[b].max(0))
    return t, np.array(lev)  # t: frame centres (s after the onset)


def fit_upright():
    rows, rates1, rates2, freqs, drops = [], [], [], [], []
    notes = [("bass/Bass.pizz.ff.sulE.E1.stereo.aif", "E1"), ("bass/Bass.pizz.ff.sulA.A1.stereo.aif", "A1"),
             ("bass/Bass.pizz.ff.sulD.D2.stereo.aif", "D2"), ("bass/Bass.pizz.ff.sulG.G2.stereo.aif", "G2"),
             ("bass/Bass.pizz.ff.sulG.C3.stereo.aif", "C3")]
    for ni, (name, nn) in enumerate(notes):
        x = onset(load(name))
        f0 = NOTES[nn]
        kmax = int(4000 // f0)
        t, lev = harm_track(x, f0, kmax)
        floor = np.median(lev[:, -5:], axis=1)
        j0 = np.argmin(abs(t - 0.12))  # frame covering ~20-220 ms
        for k in range(kmax):
            L0 = lev[k, j0]
            if L0 < floor[k] + 15:
                continue
            rows.append((ni, k + 1, f0 * (k + 1), L0))
            m1 = (t > 0.12) & (t < 0.5) & (lev[k] > floor[k] + 10)
            m2 = (t > 0.5) & (t < 2.0) & (lev[k] > floor[k] + 10)
            r1 = np.polyfit(t[m1], lev[k, m1], 1)[0] if m1.sum() > 4 else np.nan
            r2 = np.polyfit(t[m2], lev[k, m2], 1)[0] if m2.sum() > 4 else np.nan
            rates1.append(r1)
            rates2.append(r2)
            freqs.append(f0 * (k + 1))
        # pitch at the attack: second harmonic, zero-padded FFT peak with parabolic interpolation
        def h2(t0, w=0.09):
            n = int(w * SR)
            s = x[int(t0 * SR):int(t0 * SR) + n] * np.hanning(n)
            S = np.abs(np.fft.rfft(s, 2 ** 18))
            fr = np.fft.rfftfreq(2 ** 18, 1 / SR)
            b = np.where((fr > 2 * f0 * 0.95) & (fr < 2 * f0 * 1.05))[0]
            i = b[np.argmax(S[b])]
            a, c, d = np.log(S[i - 1:i + 2] + 1e-12)
            off = 0.5 * (a - d) / (a - 2 * c + d)
            return (fr[i] + off * (fr[1] - fr[0])) / 2
        drops.append(1200 * np.log2(h2(0.0) / h2(0.9)))
    # least squares: L = c_note + G(band), with a smoothness penalty on G
    gb = np.array([31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000,
                   2500, 3150, 4000])
    nN, nG = len(notes), len(gb)
    A, y = [], []
    for ni, k, f, L in rows:
        r = np.zeros(nN + nG)
        r[ni] = 1
        gi = np.interp(np.log(f), np.log(gb), np.arange(nG))  # linear interpolation between band anchors
        g0 = int(np.floor(gi))
        w = gi - g0
        r[nN + g0] += 1 - w
        if g0 + 1 < nG:
            r[nN + g0 + 1] += w
        A.append(r)
        y.append(L)
    lam = 3.0
    for g in range(1, nG - 1):  # second differences of G -> 0
        r = np.zeros(nN + nG)
        r[nN + g - 1], r[nN + g], r[nN + g + 1] = lam, -2 * lam, lam
        A.append(r)
        y.append(0.0)
    r = np.zeros(nN + nG)
    r[nN + 5] = 10.0  # anchor: G(100 Hz) = 0 dB (the scale is free)
    A.append(r)
    y.append(0.0)
    sol, *_ = np.linalg.lstsq(np.array(A), np.array(y), rcond=None)
    G = sol[nN:nN + nG]
    pred = np.array(A[:len(rows)]) @ sol
    resid = np.array([r[3] for r in rows]) - pred
    freqs, rates1, rates2 = np.array(freqs), np.array(rates1), np.array(rates2)
    R1, R2 = [], []
    for c in gb:
        m = (freqs > c * 2 ** -0.5) & (freqs < c * 2 ** 0.5)
        R1.append(float(np.nanmedian(rates1[m])) if np.isfinite(rates1[m]).any() else np.nan)
        R2.append(float(np.nanmedian(rates2[m])) if np.isfinite(rates2[m]).any() else np.nan)

    def fill(R):
        R = np.array(R, dtype=float)
        ok = np.isfinite(R)
        R = np.interp(np.log(gb), np.log(gb[ok]), R[ok])
        return np.minimum(np.minimum.accumulate(R), -1.0)  # a band decays no slower than the bands below it
    R1, R2 = fill(R1), fill(R2)
    out = dict(bands=gb.tolist(), G=np.round(G, 2).tolist(),
               R1=np.round(R1, 1).tolist(), R2=np.round(R2, 1).tolist(),
               drop_cents=[round(float(d), 1) for d in drops], fit_rms_db=round(float(np.sqrt(np.mean(resid ** 2))), 2),
               n_harmonics=len(rows))
    return out


def fit_peaks(name, path, t0=0.2, t1=1.2, lo=300, hi=12000, k=24, sep=1 / 6):
    """The strongest spectral peaks (the cymbal's audible partials) in a window of the decay: frequency (Hz) and level
    (dB re the strongest), from a spectrum of at least 1 Hz resolution, at least `sep` octave apart."""
    x = onset(load(path), -30)
    seg = x[int(t0 * SR):int(t1 * SR)]
    nfft = max(int(SR), len(seg))
    S = 20 * np.log10(np.abs(np.fft.rfft(seg * np.hanning(len(seg)), nfft)) + 1e-12)
    f = np.fft.rfftfreq(nfft, 1 / SR)
    hz = nfft / SR  # bins per Hz
    S = S - signal.medfilt(S, int(300 * hz) | 1)  # level above the local noise floor: a peak, not the bright region
    idx = signal.find_peaks(S, distance=max(1, int(20 * hz)))[0]
    idx = idx[(f[idx] >= lo) & (f[idx] <= hi)]
    idx = idx[np.argsort(S[idx])[::-1]]
    keep = []
    for i in idx:
        if all(abs(np.log2(f[i] / f[j])) > sep for j in keep):
            keep.append(i)
        if len(keep) >= k:
            break
    keep = sorted(keep)
    lv = S[keep] - S[keep].max()
    return dict(src=path, window=[t0, t1], f=[round(float(f[i]), 1) for i in keep], prom_db=np.round(lv, 1).tolist())


def fit_partials():
    return dict(ride=fit_peaks("ride", "ride/21ride.stick.normal.ff.aif", 0.3, 2.0, 300, 12000, 90, 1 / 30),
                bell=fit_peaks("bell", "ride/21ride.stick.bell.ff.aif", 0.1, 1.0, 400, 10000, 40, 1 / 24))


def main():
    data = dict(about="Fitted by examples/production/jazz/fit.py from engine/third_party.json `refs-jazz-iowa` "
                      "(University of Iowa MIS; measured only). Read by engine/jazz.py.",
                tp=np.round(TP, 6).tolist(), bands=BANDS.tolist(), sounds=fit_bands(), upright=fit_upright(),
                partials=fit_partials())
    u = data["upright"]
    print("upright: fit rms", u["fit_rms_db"], "dB over", u["n_harmonics"], "harmonics")
    print("  G   ", dict(zip(u["bands"], u["G"])))
    print("  R1  ", dict(zip(u["bands"], u["R1"])))
    print("  R2  ", dict(zip(u["bands"], u["R2"])))
    print("  drop cents (h2, 0-90 ms vs 0.9 s):", u["drop_cents"])
    for k, v in data["partials"].items():
        print(f"  {k} partials (Hz):", v["f"])
    p = os.path.join(REPO, "engine", "jazz_data.json")
    tmp = p + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(data, fh, indent=1)
        fh.write("\n")
    os.replace(tmp, p)
    print("wrote", p)


if __name__ == "__main__":
    sys.exit(main())
