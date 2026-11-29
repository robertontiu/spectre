#!/usr/bin/env python3
"""Check `sax` (engine/sax.py) against the recorded saxophones it was fitted to, and against held-out ones (2026-11-29).

Third-octave distance as docs/MANUAL.md reports it for `brass` and `woodwind` (examples/production/cinematic/build.py:
Welch spectrum 0.3-1.3 s after the onset, 50 Hz-12.7 kHz, both normalised to their total, the mean absolute difference
over the bands within 30 dB of the reference's loudest; the median over notes), for the model and for the two stand-ins
used so far, `woodwind` clarinet and `brass` trumpet (one player), each at the reference's pitch and dynamic, 1.6 s.

  fitted     tenor: the MTG notes (both takes, the model is fitted to their mean); alto: the Iowa notes (pp, mf, ff)
  held out   tenor: take A against take B (the recordings' own spread, the floor a mean can reach);
             alto: the Philharmonia 1 s forte notes (another player, horn and room; measured 0.3-0.9 s, dyn 0.8)
  behaviour  attack rise time (10-90 %), the slur's transition and dip, the brightness gained per dB of a crescendo,
             each against what sax_fit.py measured on the recordings.

    python3 examples/production/jazz/sax_check.py
"""
import glob
import os
import sys

import numpy as np
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
import sax_fit as F  # noqa: E402
import sax as S  # noqa: E402
import orchestra as O  # noqa: E402

SR = F.SR
BANDS = 50 * 2 ** (np.arange(0, 25) / 3)


def trim(x):
    e = np.convolve(x ** 2, np.ones(441) / 441, "same")
    return x[int(np.argmax(e > e.max() * 1e-3)):]


def third_oct(x, t0, t1):
    seg = np.asarray(x, dtype=np.float64)[int(t0 * SR):int(t1 * SR)]
    f, P = signal.welch(seg, SR, nperseg=min(8192, len(seg)))
    lv = np.array([P[(f >= b * 2 ** (-1 / 6)) & (f < b * 2 ** (1 / 6))].sum() for b in BANDS])
    lv = 10 * np.log10(lv + 1e-30)
    return lv - 10 * np.log10((10 ** (lv / 10)).sum())


def dist(ref, y, t0=0.3, t1=1.3):
    a, b = third_oct(ref, t0, t1), third_oct(y, t0, t1)
    m = a > a.max() - 30
    return float(np.mean(np.abs(a[m] - b[m])))


def model(voice, f, dyn, dur=1.6, **kw):
    p = dict(voice=voice, vib_depth=0.0, **kw)   # the references are straight tones
    y = S.sax_line(p, [dict(t0=0, n=int(dur * SR), f=f, vel=dyn, glide=False)], int((dur + 0.8) * SR))
    return trim(y.astype(np.float64))


def stand_ins(f, dyn):
    w = O.woodwind({"instrument": "clarinet", "vibrato": 0.0}, f, dyn, 1.6)
    b = O.brass({"section": "trumpet", "players": 1}, f, dyn, 1.6)
    return trim(np.asarray(w, float).mean(0)), trim(np.asarray(b, float).mean(0))


def table(name, rows):
    r = np.array(rows)
    print(f"{name:34s} n={len(r):3d}  sax {np.median(r[:, 0]):5.1f}  clarinet {np.median(r[:, 1]):5.1f}  "
          f"trumpet {np.median(r[:, 2]):5.1f} dB   (sax mean {np.mean(r[:, 0]):.1f}, worst {np.max(r[:, 0]):.1f})")
    return np.median(r, 0)


def by_register(name, rows, mids, edges):
    r, m = np.array(rows), np.array(mids)
    for lo, hi in edges:
        s = (m >= lo) & (m <= hi)
        if s.any():
            print(f"   {name} MIDI {lo}-{hi}: sax {np.median(r[s, 0]):.1f}  clarinet {np.median(r[s, 1]):.1f}  "
                  f"trumpet {np.median(r[s, 2]):.1f}  (n={s.sum()})")


def main():
    res = {}
    # tenor, fitted: both takes
    rows, mids, takes = [], [], {}
    for nt in F.notes_tenor():
        ref = trim(nt["x"])
        f = F.hz(nt["midi"], 442.0)
        y = model("tenor", f, 0.6, cents=1200 * np.log2(442 / 440))
        w, b = stand_ins(f, 0.6)
        rows.append([dist(ref, y), dist(ref, w), dist(ref, b)])
        mids.append(nt["midi"])
        takes.setdefault(nt["midi"], {})[nt["take"]] = ref
    res["tenor"] = table("tenor (MTG, both takes)", rows)
    by_register("tenor", rows, mids, [(44, 55), (56, 67), (68, 76)])
    floor = [dist(v[0], v[1]) for v in takes.values() if len(v) == 2]
    print(f"   tenor take A against take B (the recordings' own spread): median {np.median(floor):.1f} dB")
    # alto, fitted: Iowa pp / mf / ff
    rows, mids, iowa_ff = [], [], {}
    for nt in F.notes_alto():
        if nt["dyn"] == 1.0:
            iowa_ff[nt["midi"]] = trim(nt["x"])
        ref = trim(nt["x"])
        f = F.hz(nt["midi"])
        y = model("alto", f, nt["dyn"])
        w, b = stand_ins(f, nt["dyn"])
        rows.append([dist(ref, y), dist(ref, w), dist(ref, b)])
        mids.append(nt["midi"])
    res["alto"] = table("alto (Iowa, pp/mf/ff)", rows)
    by_register("alto", rows, mids, [(49, 59), (60, 71), (72, 80)])
    # alto, held out: Philharmonia forte, 1 s
    rows, floor = [], []
    for p in sorted(glob.glob(os.path.join(F.REF, "alto-phil", "*_1_forte_normal.mp3"))):
        m = F.midi_of(os.path.basename(p).split("_")[1])
        if m > 81:
            continue
        ref = trim(F.load(p))
        f = F.hz(m)
        y = model("alto", f, 0.8)
        w, b = stand_ins(f, 0.8)
        rows.append([dist(ref, y, 0.3, 0.9), dist(ref, w, 0.3, 0.9), dist(ref, b, 0.3, 0.9)])
        if m in iowa_ff:
            floor.append(dist(ref, iowa_ff[m], 0.3, 0.9))
    res["alto_held_out"] = table("alto held out (Philharmonia, f)", rows)
    print(f"   Iowa ff against Philharmonia f, the same notes (the collections' own spread): median {np.median(floor):.1f} dB")

    # behaviour
    D = S._data()
    for voice in ("tenor", "alto"):
        rr = []
        for m in range(S.VOICES[voice]["lo"] + 2, S.VOICES[voice]["hi"] - 1, 4):
            for dyn in (0.3, 0.6, 1.0):
                y = model(voice, F.hz(m), dyn)
                rr.append((dyn, F.attack(y, F.hz(m), None)["rise_ms"]))
        rr = np.array(rr)
        meas = D[voice]["attack"]
        print(f"{voice} attack rise 10-90 %: model " + ", ".join(
            f"{k} {np.median(rr[rr[:, 0] == d, 1]):.0f}" for k, d in (("pp", 0.3), ("mf", 0.6), ("ff", 1.0)))
              + f" ms; recordings {meas['rise_ms_by_dyn']} (median {meas['rise_ms']})")
    # a slurred phrase through the same transition analysis as the recordings
    seq = [67, 69, 71, 72, 74, 72, 71, 69, 67, 69, 71, 74, 72, 70, 69, 67]
    for voice in ("alto",):
        notes = [dict(t0=int(i * 0.4 * SR), n=int(0.38 * SR), f=F.hz(m), vel=0.6, glide=False) for i, m in enumerate(seq)]
        y = S.sax_line(dict(voice=voice, vib_depth=0.0), notes, int(len(seq) * 0.4 * SR + SR)).astype(float)
        tr = F._transitions(y, 67)
        notes_t = [dict(nt, art=["t"]) for nt in notes]
        y2 = S.sax_line(dict(voice=voice, vib_depth=0.0), notes_t, int(len(seq) * 0.4 * SR + SR)).astype(float)
        tr2 = F._transitions(y2, 67)
        bias = D["legato"]["bias_ms"]
        print(f"{voice} slur: model {np.median([a for a, _ in tr]) - bias:.0f} ms, dip {np.median([b for _, b in tr]):.1f} dB"
              f" (recordings {D['legato']['legato']['transition_ms']} ms, {D['legato']['legato']['dip_db']} dB); "
              f"tongued: {np.median([a for a, _ in tr2]) - bias:.0f} ms, dip {np.median([b for _, b in tr2]):.1f} dB "
              f"(recordings {D['legato']['tongued-slur']['transition_ms']} ms, {D['legato']['tongued-slur']['dip_db']} dB)")
    # brightness per dB of a crescendo, as sax_fit.cresc measures it
    for voice in ("tenor", "alto"):
        sl = []
        for m in range(S.VOICES[voice]["lo"] + 3, S.VOICES[voice]["hi"] - 2, 5):
            f0 = F.hz(m)
            parts = []  # steady notes from pp to ff, end to end (the model's dynamic layers, as a crescendo would sweep)
            for dyn in np.linspace(0.3, 1.0, 8):
                parts.append(model(voice, f0, dyn, 1.0)[int(0.3 * SR):int(0.9 * SR)])
            fq, t, Z = signal.stft(np.concatenate(parts), SR, nperseg=2048, noverlap=1536)
            P = np.abs(Z) ** 2
            tot = 10 * np.log10(P.sum(0) + 1e-20)
            hi = 10 * np.log10(P[fq > 1500].sum(0) + 1e-20)
            lo = 10 * np.log10(P[(fq > f0 * 0.7) & (fq < f0 * 1.3)].sum(0) + 1e-20)
            ok = tot > tot.max() - 25
            sl.append(np.polyfit(tot[ok], (hi - lo)[ok], 1)[0])
        print(f"{voice} brightness: {np.median(sl):.2f} dB above 1.5 kHz (re the fundamental) per dB of level "
              f"(alto recordings, within a crescendo: {D['cresc']['bright_db_per_db']}, IQR {D['cresc']['iqr']})")


if __name__ == "__main__":
    main()
