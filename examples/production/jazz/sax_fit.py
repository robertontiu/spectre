#!/usr/bin/env python3
"""Fit `sax` (engine/sax.py) to recorded saxophones (2026-11-29; docs/MANUAL.md "Jazz, fitted", `sax`).

References (engine/third_party.json `refs-sax` and `refs-sax-phil`, measured only, never played in a track):
  tenor   MTG Good-sounds dataset on Freesound (CC BY 3.0, Universitat Pompeu Fabra): two takes of every semitone
          G#2-E5 (sounding), one dynamic (the dataset's "good" sounds, a steady mezzo-forte), Neumann U87, A4 = 442 Hz;
          the HQ previews (MP3 128 kbps).
  alto    University of Iowa MIS (AltoSax.NoVib/Vib.{pp,mf,ff}.{Db3B3,C4B4,C5Ab5}.aiff: every semitone Db3-Ab5
          sounding, three dynamics, one gain: the levels compare across dynamics);
          Philharmonia Orchestra sound samples (alto: their terms allow any use but resale of the samples as such):
          pianissimo normal / subtone pairs (C#4-E4), mezzo-forte legato and tongued-slur phrases, cresc-decresc notes.

Writes engine/sax_data.json:
  <voice>.anchors  per recorded note: f0, dynamic (pp 0.3, mf 0.6, ff 1.0), the level of each harmonic in the
                   steady part (median over 46 ms frames from 0.4 s to 0.3 s before the end, the peak within +-3 % of
                   k f0, up to 12 kHz), dB re the strongest; `level` the steady RMS in dB (Iowa only: one gain);
                   `noise` the energy between the harmonics per third octave (100 Hz-12.5 kHz), dB re the harmonic sum
                   (the breath, the reed's turbulence and the room: an upper bound for the breath);
  <voice>.attack   medians over the notes: `rise_ms` (10-90 % of the 5 ms RMS envelope), the time each harmonic
                   group (k 1, 2-3, 4-7, 8-15) takes to reach -6 dB re its steady level, the pitch over the first
                   10-40 ms re the steady pitch (cents), `release_ms` (-3 to -20 dB at the end of the note);
  alto.dyn_tilt    the harmonic levels at pp and ff minus mf, per third octave of harmonic frequency, by register
                   (low Db3-B3, mid C4-B4, high C5-Ab5): soft = dark, loud = bright, as measured; tenor borrows them
                   by register (the same fingerings, a scaled bore; the MTG notes have one dynamic);
  alto.gain        steady level of pp and ff re mf (dB);
  vibrato          the Iowa Vib notes: rate (Hz, the FM spectrum's peak 3-9 Hz), extent (cents, peak), the AM it
                   carries (dB, peak), per dynamic;
  legato           the Philharmonia phrases: the time the pitch takes between two notes (from leaving the first note
                   by 30 cents to arriving within 30 cents of the second; 23 ms frames, less the time the same analysis
                   reads for an instantaneous change), and the level dip (dB re the mean of the two notes, 10 ms
                   envelope); slurred vs tongued-slur;
  subtone          pianissimo subtone minus pianissimo normal, per third octave (harmonics) and for the noise;
  cresc            within one swelled note (the cresc-decresc notes): dB of harmonic level above 1.5 kHz gained per dB
                   of overall level (the brightness law of a swell), median over notes.

    python3 examples/production/jazz/sax_fit.py     # writes engine/sax_data.json (atomically), prints the fit
"""
import glob
import json
import os
import re
import subprocess

import numpy as np
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
CACHE = os.environ.get("SPECTRE_CACHE", os.path.expanduser("~/.cache/spectre"))
REF = os.path.join(CACHE, "refs", "sax")
SR = 44100
FMAX = 12000.0
BANDS = 100 * 2 ** (np.arange(0, 22) / 3)          # 100 Hz - 12.7 kHz, third octaves
NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
DYN = {"pp": 0.3, "mf": 0.6, "ff": 1.0}
NFFT = 2048
HOP = 512


def load(p):
    if not os.path.exists(p):
        raise SystemExit(f"missing {p}: python3 tools/engine_assets.py install refs-sax (Philharmonia files: refs-sax-phil, see its manual steps)")
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def midi_of(name):
    m = re.match(r"([A-G])(b|#|s)?(-?\d)", name)
    return NAMES[m.group(1)] + {"b": -1, "#": 1, "s": 1, None: 0}[m.group(2)] + 12 * (int(m.group(3)) + 1)


def hz(m, a4=440.0):
    return a4 * 2 ** ((m - 69) / 12)


def env_db(x, ms=5):
    k = max(1, int(ms / 1000 * SR))
    e = np.sqrt(np.convolve(x ** 2, np.ones(k) / k, "same")) + 1e-12
    return 20 * np.log10(e)


def segments(x, thr_db=-35, min_gap=0.25, min_len=0.6):
    """Notes in a file of several (Iowa): runs of the 23 ms envelope within thr_db of the file's peak."""
    ed = env_db(x, 23)
    on = ed > ed.max() + thr_db
    d = np.diff(on.astype(int))
    st, en = list(np.where(d == 1)[0]), list(np.where(d == -1)[0])
    if on[0]:
        st = [0] + st
    if on[-1]:
        en = en + [len(x) - 1]
    segs = []
    for a, b in zip(st, en):
        if segs and a - segs[-1][1] < min_gap * SR:
            segs[-1] = (segs[-1][0], b)
        else:
            segs.append((a, b))
    return [(max(0, a - int(0.01 * SR)), min(len(x), b + int(0.15 * SR))) for a, b in segs if b - a > min_len * SR]


def f0_of(x, hint, span=1.5):
    """The steady f0 near `hint` (within +-span semitones): the candidate whose first six harmonics carry the most
    (a harmonic sum: an octave error scores only half the harmonics)."""
    seg = x[int(0.4 * SR):int(0.4 * SR) + 32768]
    if len(seg) < 8192:
        seg = x[:min(len(x), 32768)]
    seg = seg * np.hanning(len(seg))
    N = 1 << 18
    X = np.abs(np.fft.rfft(seg, N)) ** 2
    df = SR / N
    cands = hint * 2 ** (np.linspace(-span, span, int(200 * span) + 1) / 12)
    score = [sum(X[int(k * c * 0.997 / df):int(k * c * 1.003 / df) + 2].max() for k in range(1, 7)) for c in cands]
    return float(cands[int(np.argmax(score))])


def stft(x, nfft=NFFT, hop=HOP):
    f, t, Z = signal.stft(x, SR, window="hann", nperseg=nfft, noverlap=nfft - hop, boundary=None, padded=False)
    return f, t, np.abs(Z)


def track_f0(x, f0, lo=-14.0, hi=14.0, nfft=NFFT, hop=HOP):
    """Frame-wise f0 (Hz) from the strongest of harmonics 1-3, refined by parabolic interpolation; NaN in silence."""
    f, t, S = stft(x, nfft, hop)
    df = f[1]
    ed = 20 * np.log10(S.sum(0) + 1e-12)
    out = np.full(len(t), np.nan)
    flo, fhi = f0 * 2 ** (lo / 12), f0 * 2 ** (hi / 12)
    for j in range(len(t)):
        if ed[j] < ed.max() - 40:
            continue
        best = None
        for k in (1, 2, 3):
            m = (f > k * flo) & (f < k * fhi)
            if not m.any():
                continue
            i = np.where(m)[0][np.argmax(S[m, j])]
            if best is None or S[i, j] > best[0]:
                a, b, c = np.log(S[i - 1:i + 2, j] + 1e-12)
                d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0.0
                best = (S[i, j], (i + d) * df / k)
        out[j] = best[1]
    return t, out


def harm_levels(x, f0, t0, t1):
    """Median harmonic levels (dB) over the frames in [t0, t1) and the inter-harmonic noise per third octave (dB re
    the harmonic sum)."""
    f, t, S = stft(x)
    sel = (t >= t0) & (t < t1)
    S = S[:, sel]
    K = int(FMAX // f0)
    P = S ** 2
    lv = np.zeros((K, S.shape[1]))
    for k in range(1, K + 1):
        w = max(0.03 * k * f0, 1.5 * f[1])
        m = (f > k * f0 - w) & (f < k * f0 + w)
        lv[k - 1] = 10 * np.log10(P[m].max(0) + 1e-20)
    lvm = np.median(lv, 1)
    # between the harmonics: bins farther than 0.3 f0 from every harmonic
    dist = np.abs(f / f0 - np.round(f / f0)) * f0
    nm = (dist > 0.3 * f0) & (f > 80)
    Pm = np.median(P, 1)
    harm_sum = (10 ** (lvm / 10)).sum() * 2.5  # the peak bin is ~ 1/2.5 of a Hann lobe's energy
    noise = []
    for b in BANDS:
        mb = nm & (f >= b * 2 ** (-1 / 6)) & (f < b * 2 ** (1 / 6))
        full = (f >= b * 2 ** (-1 / 6)) & (f < b * 2 ** (1 / 6))
        if mb.sum() < 2:
            noise.append(np.nan)
            continue
        noise.append(10 * np.log10(Pm[mb].mean() * full.sum() / harm_sum + 1e-20))
    return lvm - lvm.max(), np.array(noise), lvm


def attack(x, f0, steady_lv):
    """rise_ms, the -6 dB times of harmonic groups, the onset pitch (cents), from a note starting near 0."""
    ed = env_db(x, 5)
    st = np.median(ed[int(0.4 * SR):int(0.9 * SR)])
    on = int(np.argmax(ed > st - 40))
    lin = 10 ** ((ed - st) / 20)
    i10 = int(np.argmax(lin[on:] > 0.1)) + on
    i90 = int(np.argmax(lin[on:] > 0.9)) + on
    rise = (i90 - i10) / SR * 1000
    # harmonic groups, 2 ms hop analysis with a 10 ms window
    n = int(0.010 * SR)
    hop = int(0.002 * SR)
    groups = {"1": (1, 1), "2-3": (2, 3), "4-7": (4, 7), "8-15": (8, 15)}
    tg = {}
    seg = x[i10:i10 + int(0.4 * SR)]
    frames = [seg[j:j + n] * np.hanning(n) for j in range(0, len(seg) - n, hop)]
    F = np.abs(np.fft.rfft(frames, 8192)) ** 2
    ff = np.fft.rfftfreq(8192, 1 / SR)
    for g, (a, b) in groups.items():
        if b * f0 > FMAX:
            continue
        m = np.zeros(len(ff), bool)
        for k in range(a, b + 1):
            m |= (ff > k * f0 - f0 * 0.3) & (ff < k * f0 + f0 * 0.3)
        e = 10 * np.log10(F[:, m].sum(1) + 1e-20)
        ref = np.median(e[-40:])
        j = int(np.argmax(e > ref - 6))
        tg[g] = j * hop / SR * 1000
    # onset pitch: 10-40 ms after the 10 % point vs 0.4-0.9 s
    t, tr = track_f0(x[i10:i10 + int(1.0 * SR)], f0, -3, 3)
    ok = ~np.isnan(tr)
    early = np.nanmedian(np.where((t > 0.01 + NFFT / SR / 2) & (t < 0.04 + NFFT / SR / 2) & ok, tr, np.nan))
    late = np.nanmedian(np.where((t > 0.4) & ok, tr, np.nan))
    cents = 1200 * np.log2(early / late) if np.isfinite(early) and np.isfinite(late) else np.nan
    # release: from -3 to -20 dB re the steady level at the end (lower, the recording's room takes over)
    tail = ed[int(0.5 * SR):]
    last = int(np.where(tail > st - 3)[0][-1]) if (tail > st - 3).any() else 0
    after = tail[last:]
    k20 = int(np.argmax(after < st - 20)) if (after < st - 20).any() else -1
    rel = k20 / SR * 1000 if k20 > 0 else np.nan
    return dict(rise_ms=rise, groups=tg, onset_cents=cents, release_ms=rel)


def third_oct_of_harm(f0, lv, ref_lv):
    """Harmonic-level differences (lv - ref_lv, dB) pooled per third octave of harmonic frequency."""
    fk = f0 * np.arange(1, len(lv) + 1)
    out = []
    for b in BANDS:
        m = (fk >= b * 2 ** (-1 / 6)) & (fk < b * 2 ** (1 / 6))
        out.append(float(np.mean(lv[m] - ref_lv[m])) if m.any() else np.nan)
    return np.array(out)


def notes_tenor():
    out = []
    for p in sorted(glob.glob(os.path.join(REF, "tenor-mtg", "*.mp3"))):
        sid = int(os.path.basename(p)[:-4])
        take = 0 if sid <= 359213 else 1
        # sounds 359181-359213 and 359214-359246: two takes of G#2 .. E5 (33 notes each), in order
        m = 44 + (sid - 359181) % 33
        x = load(p)
        a, b = segments(x)[0]
        out.append(dict(x=x[a:b], midi=m, dyn=0.6, src=f"tenor-mtg/{sid}.mp3", take=take, a4=442.0))
    return out


def notes_alto(vib=False):
    out = []
    tag = "Vib" if vib else "NoVib"
    for p in sorted(glob.glob(os.path.join(REF, "alto-iowa", f"AltoSax.{tag}.*.aiff"))):
        dyn, rng = re.search(r"\.(pp|mf|ff)\.([A-G]b?\d)([A-G]b?\d)\.aiff", p).group(1, 2), None
        lo, hi = re.search(r"\.(pp|mf|ff)\.([A-G]b?\d)([A-G]b?\d)\.aiff", p).group(2, 3)
        x = load(p)
        segs = segments(x)
        best = {}
        for a, b in segs:
            if b - a < 1.2 * SR:
                continue
            y = x[a:b]
            # the pitch: nearest semitone of a harmonic-sum f0 within the file's range (each file spans < an octave)
            fm = f0_of(y, hz((midi_of(lo) + midi_of(hi)) / 2), (midi_of(hi) - midi_of(lo)) / 2 + 0.6)
            m = int(round(69 + 12 * np.log2(fm / 440)))
            if not (midi_of(lo) <= m <= midi_of(hi)):
                continue
            if m not in best or b - a > len(best[m]):
                best[m] = y
        for m, y in sorted(best.items()):
            out.append(dict(x=y, midi=m, dyn=DYN[dyn[0]], src=os.path.relpath(p, REF), take=0, a4=440.0))
    return out


def anchors(notes, level=True):
    res, atts = [], []
    for nt in notes:
        x = nt["x"]
        f0 = f0_of(x, hz(nt["midi"], nt["a4"]))
        dur = len(x) / SR
        lv, nz, raw = harm_levels(x, f0, 0.4, max(0.8, dur - 0.45))
        a = dict(f0=round(f0, 2), midi=nt["midi"], dyn=nt["dyn"], src=nt["src"], take=nt["take"],
                 h=[round(float(v), 1) for v in lv], noise=[None if not np.isfinite(v) else round(float(v), 1) for v in nz])
        if level:
            seg = x[int(0.4 * SR):int(max(0.8, dur - 0.45) * SR)]
            a["level"] = round(float(10 * np.log10(np.mean(seg ** 2))), 2)
        res.append(a)
        atts.append(attack(x, f0, lv))
    return res, atts


def pool_attack(atts, dyns=None):
    g = {}
    for a in atts:
        for k, v in a["groups"].items():
            g.setdefault(k, []).append(v)
    med = lambda v: round(float(np.nanmedian(v)), 1)
    return dict(rise_ms=med([a["rise_ms"] for a in atts]),
                group_ms={k: med(v) for k, v in g.items()},
                onset_cents=med([a["onset_cents"] for a in atts]),
                release_ms=med([a["release_ms"] for a in atts]),
                rise_ms_iqr=[round(float(np.nanpercentile([a["rise_ms"] for a in atts], q)), 1) for q in (25, 75)],
                rise_ms_by_dyn={} if dyns is None else
                {k: med([a["rise_ms"] for a, d in zip(atts, dyns) if d == v]) for k, v in DYN.items() if v in dyns},
                n=len(atts))


def smooth(v):
    """A third-octave row: a running median of 5 over the measured bands (one band can hold a single harmonic, and a
    single harmonic's notch or peak is not the register's tilt), fewer than three measured bands in the window: the value nearest 0 dB; then gaps filled from the nearest band below (0 below
    the first)."""
    v = np.array(v, float)
    out = np.full_like(v, np.nan)
    for i in range(len(v)):
        w = v[max(0, i - 2):i + 3]
        w = w[np.isfinite(w)]
        if np.isfinite(v[i]) and len(w) >= 3:
            out[i] = np.median(w)
        elif np.isfinite(v[i]):  # one or two bands: the one nearer 0 dB (no evidence for a notch)
            out[i] = w[np.argmin(np.abs(w))]
    last = 0.0
    for i in range(len(out)):
        if np.isfinite(out[i]):
            last = out[i]
        else:
            out[i] = last
    return out


REG = {"low": (49, 59), "mid": (60, 71), "high": (72, 80)}   # alto Db3-B3, C4-B4, C5-Ab5


def dyn_tilt(A):
    """pp/ff minus mf, per third octave of harmonic frequency, by register; and the level of pp/ff re mf."""
    by = {(a["midi"], a["dyn"]): a for a in A}
    tilt, gain = {}, {}
    for reg, (lo, hi) in REG.items():
        for d in (0.3, 1.0):
            rows, gl = [], []
            for m in range(lo, hi + 1):
                if (m, d) in by and (m, 0.6) in by:
                    a, r = by[(m, d)], by[(m, 0.6)]
                    K = min(len(a["h"]), len(r["h"]))
                    rows.append(third_oct_of_harm(a["f0"], np.array(a["h"][:K]), np.array(r["h"][:K])))
                    gl.append(a["level"] - r["level"])
            rows = np.array(rows)
            v = smooth(np.nanmedian(rows, 0))
            tilt[f"{reg}_{'pp' if d < 0.5 else 'ff'}"] = [round(float(q), 1) for q in v]
            gain.setdefault("pp" if d < 0.5 else "ff", []).extend(gl)
    return tilt, {k: round(float(np.median(v)), 1) for k, v in gain.items()}


def vibrato():
    out = {}
    for nt in notes_alto(vib=True):
        x = nt["x"]
        f0 = f0_of(x, hz(nt["midi"]))
        t, tr = track_f0(x, f0, -2, 2)
        ed = env_db(x, 20)
        sel = (t > 0.5) & (t < len(x) / SR - 0.5) & ~np.isnan(tr)
        if sel.sum() < 60:
            continue
        c = 1200 * np.log2(tr[sel] / np.median(tr[sel]))
        c = c - np.polyval(np.polyfit(t[sel], c, 2), t[sel])
        fr = 1 / (HOP / SR)
        F = np.abs(np.fft.rfft(c * np.hanning(len(c)), 4096))
        ff = np.fft.rfftfreq(4096, 1 / fr)
        m = (ff > 3) & (ff < 9)
        rate = float(ff[m][np.argmax(F[m])])
        # extent: peak deviation = sqrt(2) x RMS of the band-passed contour
        sos = signal.butter(2, [rate * 0.6, rate * 1.5], btype="band", fs=fr, output="sos")
        cb = signal.sosfiltfilt(sos, c)
        ext = float(np.sqrt(2) * np.std(cb[10:-10]))
        e = ed[(t[sel] * SR).astype(int)]
        eb = signal.sosfiltfilt(sos, e - e.mean())
        am = float(np.sqrt(2) * np.std(eb[10:-10]))
        # onset: when the band-passed extent first reaches half its median (s after the note's start)
        out.setdefault(nt["dyn"], []).append((rate, ext, am))
    res = {}
    for d, v in out.items():
        v = np.array(v)
        res[{0.3: "pp", 0.6: "mf", 1.0: "ff"}[d]] = dict(rate_hz=round(float(np.median(v[:, 0])), 2),
                                                          extent_cents=round(float(np.median(v[:, 1])), 1),
                                                          am_db=round(float(np.median(v[:, 2])), 2), n=len(v))
    return res


LNFFT, LHOP = 1024, 128      # 23 ms frames every 2.9 ms for the transitions


def _transitions(x, m0):
    """(transition ms, level dip dB) of each change of note in a phrase."""
    t, tr = track_f0(x, hz(m0), -14, 14, LNFFT, LHOP)
    ed = env_db(x, 10)
    with np.errstate(invalid="ignore", divide="ignore"):
        c = 12 * np.log2(tr / 440) + 69
    near = np.abs(c - np.round(c)) < 0.3          # within 30 cents of a semitone
    lab = np.where(near, np.round(c), np.nan)
    runs, j = [], 0
    while j < len(lab):                           # stable stretches: the same semitone for >= 60 ms
        if np.isnan(lab[j]):
            j += 1
            continue
        k = j
        while k + 1 < len(lab) and lab[k + 1] == lab[j]:
            k += 1
        if (k - j + 1) * LHOP / SR >= 0.06:
            runs.append((j, k, lab[j]))
        j = k + 1
    out = []
    for (a0, a1, n1), (b0, b1, n2) in zip(runs, runs[1:]):
        gap = (b0 - a1) * LHOP / SR
        if n1 == n2 or gap > 0.15:                # a repeated note, or a breath or rest: not a transition
            continue
        i1, i2 = int(t[a1] * SR), int(t[b0] * SR)
        lvl = (np.median(ed[int(t[a0] * SR):i1]) + np.median(ed[i2:int(t[b1] * SR)])) / 2
        out.append((gap * 1000, lvl - ed[i1:i2 + 1].min() if i2 > i1 else 0.0))
    return out


def legato():
    """The Philharmonia phrases' note changes; `bias_ms` is what the tracker reads for an instantaneous change (a
    synthetic step through the same analysis), subtracted from the medians."""
    tt = np.arange(int(1.2 * SR)) / SR
    ph = np.cumsum(np.where(tt < 0.6, hz(69), hz(71))) / SR
    step = sum(0.5 ** k * np.sin(2 * np.pi * k * ph) for k in range(1, 8))
    bias = float(np.median([g for g, _ in _transitions(step, 69)]))
    res = {"bias_ms": round(bias, 1)}
    for kind in ("legato", "tongued-slur"):
        rows = []
        for p in sorted(glob.glob(os.path.join(REF, "alto-phil", f"*phrase_mezzo-forte_{kind}.mp3"))):
            rows += _transitions(load(p), midi_of(os.path.basename(p).split("_")[1]))
        tt_, dips = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
        res[kind] = dict(transition_ms=round(float(np.median(tt_) - bias), 1),
                         transition_ms_iqr=[round(float(np.percentile(tt_, q) - bias), 1) for q in (25, 75)],
                         dip_db=round(float(np.median(dips)), 1), n=len(rows))
    return res


def subtone():
    rows, nrows = [], []
    for p in sorted(glob.glob(os.path.join(REF, "alto-phil", "*_pianissimo_subtone.mp3"))):
        q = p.replace("subtone", "normal")
        if not os.path.exists(q):
            continue
        m = midi_of(os.path.basename(p).split("_")[1])
        xs, xn = load(p), load(q)
        f0 = f0_of(xn, hz(m))
        ts, tn = len(xs) / SR, len(xn) / SR
        ls, ns, rs = harm_levels(xs, f0, 0.15, max(0.3, ts - 0.2))
        ln, nn, rn = harm_levels(xn, f0, 0.15, max(0.3, tn - 0.2))
        K = min(len(rs), len(rn))
        # re each note's own fundamental: the shape, not the level
        rows.append(third_oct_of_harm(f0, rs[:K] - rs[0], rn[:K] - rn[0]))
        nrows.append(ns - nn)
    v = smooth(np.nanmedian(np.array(rows), 0))
    nv = smooth(np.nanmedian(np.array(nrows), 0))
    return dict(harm_db=[round(float(q), 1) for q in v], noise_db=[round(float(q), 1) for q in nv], n=len(rows))


def cresc():
    slopes = []
    for p in sorted(glob.glob(os.path.join(REF, "alto-phil", "*very-long_cresc-decresc_normal.mp3"))):
        x = load(p)
        m = midi_of(os.path.basename(p).split("_")[1])
        f0 = f0_of(x, hz(m))
        f, t, S = stft(x)
        P = S ** 2
        tot = 10 * np.log10(P.sum(0) + 1e-20)
        hi = 10 * np.log10(P[f > 1500].sum(0) + 1e-20)
        lo = 10 * np.log10(P[(f > f0 * 0.7) & (f < f0 * 1.3)].sum(0) + 1e-20)
        sel = tot > tot.max() - 25
        if sel.sum() < 50:
            continue
        b = np.polyfit(tot[sel], (hi - lo)[sel], 1)[0]
        slopes.append(b)
    return dict(bright_db_per_db=round(float(np.median(slopes)), 2),
                iqr=[round(float(np.percentile(slopes, q)), 2) for q in (25, 75)], n=len(slopes))


def main():
    res = {"_about": "Measured saxophone model for engine/sax.py, written by examples/production/jazz/sax_fit.py "
                     "(2026-11-29). Harmonic levels in dB re the strongest harmonic; third-octave rows on `bands`. "
                     "Sources: MTG Good-sounds tenor (CC BY 3.0), Iowa MIS alto, Philharmonia alto; measured only.",
           "bands": [round(float(b), 1) for b in BANDS]}
    for voice, notes, lvl in (("tenor", notes_tenor(), False), ("alto", notes_alto(), True)):
        A, att = anchors(notes, level=lvl)
        res[voice] = dict(anchors=A, attack=pool_attack(att, [a["dyn"] for a in A]))
        print(voice, len(A), "anchors; attack", res[voice]["attack"])
    tilt, gain = dyn_tilt(res["alto"]["anchors"])
    res["alto"]["dyn_tilt"] = tilt
    res["alto"]["gain"] = gain
    print("dyn gain re mf", gain)
    for k, v in tilt.items():
        print(" tilt", k, v)
    res["vibrato"] = vibrato()
    print("vibrato", res["vibrato"])
    res["legato"] = legato()
    print("legato", res["legato"])
    res["subtone"] = subtone()
    print("subtone", res["subtone"])
    res["cresc"] = cresc()
    print("cresc", res["cresc"])
    p = os.path.join(REPO, "engine", "sax_data.json")
    with open(p + ".tmp", "w") as fh:
        json.dump(res, fh, separators=(",", ":"))
    os.replace(p + ".tmp", p)
    print("wrote", p, os.path.getsize(p), "bytes")


if __name__ == "__main__":
    main()
