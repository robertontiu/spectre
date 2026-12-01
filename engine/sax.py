"""Solo jazz saxophone, synthesised (no samples, no trained models): `sax`, a monophonic line (tenor or alto).

Additive module (2026-11-29; docs/MANUAL.md "Jazz, fitted", `sax`). Registered in engine/instruments.py as a MONO voice
and used only when a track names it. The line is one breath-driven oscillator bank per phrase: the phase runs on
across slurred notes (no re-attack), while the harmonic levels, read from engine/sax_data.json for the fingered note
and the moment's dynamic, move with it. engine/sax_data.json is fitted by examples/production/jazz/sax_fit.py from
recorded saxophones (engine/third_party.json `refs-sax` and `refs-sax-phil`, measured only; nothing of them is played):

  tenor   MTG Good-sounds (CC BY 3.0, Universitat Pompeu Fabra): every semitone G#2-E5, two takes, one dynamic;
  alto    University of Iowa MIS: every semitone Db3-Ab5 at pp, mf and ff (one gain); Philharmonia Orchestra samples:
          legato and tongued-slur phrases, pianissimo subtone / normal pairs, crescendo-decrescendo notes.

What is measured (sax_fit.py): the steady harmonic levels per note and dynamic (alto; the tenor's pp and ff are the
alto's measured change from mf, read 5 semitones lower in pitch and frequency: the same fingering on the larger
horn), the breath between the harmonics, the level per dynamic, the attack (rise time per dynamic, the upper
harmonics' later arrival, the onset pitch), the release, the vibrato's rate and the AM it carries, the slur's and the
tongued slur's transition time and level dip, and the subtone's darkening and added air. From the literature: the jazz
vibrato's depth (Abesser & Pfleiderer 2014, DAFx-14: saxophonists' median modulation range 40.8 cents peak to peak for
Coleman Hawkins, the widest; longer notes slower and wider) and its late start on long notes (ibid., after Pfleiderer
2009 on "Body and Soul"). Values marked [H] are hand-tuned (no published or measured figure was found).

Articulations (after the note length, `4~/scoop,fall`):
  s, sl            slur into this note even after a gap        t      tongue this note inside a phrase (soft "d";
                                                               a repeated pitch is tongued unless slurred)
  br               breathe before this note (a new attack)     cut    end the note with the tongue (short release)
  scoop, scoop-2   start below and bend up (semitones, default -1)
  fall, fall-7     fall off the end of the note (default -5)   doit, doit+4   rise off the end (default +5)
  g-1, g+2, g=C5   a grace note slurred into this one          acc    accent (also `!`)
  swell, cresc     grow across the note                        dim    fade across the note
  vib, vib+30      vibrato from the start (depth in cents)     nv     no vibrato
  growl, growl=0.8 growl on this note                          sub    subtone on this note whatever the dynamic
"""
import json
import os
import warnings

import numpy as np
from scipy import signal

import oversample as OS

try:
    from numba import njit
except Exception:  # pragma: no cover - numba ships with librosa; keep a slow path just in case
    def njit(*a, **k):
        def wrap(f):
            return f
        return wrap if not (a and callable(a[0])) else a[0]

SR = 44100
_HERE = os.path.dirname(os.path.abspath(__file__))
_DATA = None
# sounding ranges (written Bb3-F#6; the tenor sounds a major ninth lower, the alto a major sixth): Ab2-E5 and Db3-A5
VOICES = {"tenor": dict(lo=44, hi=76, shift=5), "alto": dict(lo=49, hi=81, shift=0)}
DYNS = np.array([0.3, 0.6, 1.0])        # the engine's pp, mf, ff
FMAX = 12000.0                          # harmonics measured up to 12 kHz
HOPC = 32                               # control-rate hop (0.73 ms)
REGC = {"low": 54.0, "mid": 65.5, "high": 76.0}   # centres of sax_fit.py's alto registers (Db3-B3, C4-B4, C5-Ab5)
# the pitch path of a change of note is a raised cosine this many times the measured transition time (sax_fit.py
# times a change from leaving the first note by 30 cents to arriving within 30 cents of the second): calibrated closed
# loop so that a model phrase of steps of 1-3 semitones, put through the same analysis, measures what the recordings
# did (examples/production/jazz/sax_check.py)
SLUR_K, TONGUE_K = 2.5, 2.3
_WARNED = set()


def _data():
    global _DATA
    if _DATA is None:
        with open(os.path.join(_HERE, "sax_data.json")) as fh:
            _DATA = json.load(fh)
    return _DATA


def _warn(key, msg):
    if key not in _WARNED:
        _WARNED.add(key)
        print(msg)


# ------------------------------------------------------------------ the measured tables

def _band_val(row, f):
    """A third-octave row (on sax_data.json `bands`) read at frequencies f (interpolated in log frequency)."""
    x = np.log2(np.maximum(f, 1.0) / 100.0) * 3
    return np.interp(x, np.arange(len(row)), np.asarray(row, float))


_TAB = {}


def _tables(voice):
    """{midi: (3, K) dB per dynamic layer, re a total harmonic power of 1}, the noise rows (3, bands) dB re the
    harmonic sum, the gain law and the attack."""
    if voice in _TAB:
        return _TAB[voice]
    D = _data()
    A = D[voice]["anchors"]
    raw = {}
    for a in A:
        raw.setdefault((a["midi"], a["dyn"]), []).append(np.array(a["h"], float))
    lay = {}
    if voice == "alto":
        for (m, d), hs in raw.items():
            K = min(len(h) for h in hs)
            lay[(m, d)] = 10 * np.log10(np.mean([10 ** (h[:K] / 10) for h in hs], 0))
        ms = sorted({m for m, _ in lay})
        for d in DYNS:  # a missing note: the mean of its neighbours (by harmonic number)
            for m in ms:
                if (m, d) not in lay:
                    nb = [lay[(q, d)] for q in (m - 1, m + 1) if (q, d) in lay]
                    K = min(len(h) for h in nb)
                    lay[(m, d)] = np.mean([h[:K] for h in nb], 0)
    else:
        tilt = D["alto"]["dyn_tilt"]
        sh = VOICES[voice]["shift"]
        for (m, d), hs in raw.items():
            K = min(len(h) for h in hs)
            mf = 10 * np.log10(np.mean([10 ** (h[:K] / 10) for h in hs], 0))  # the two takes, power mean
            f0 = 440 * 2 ** ((m - 69) / 12)
            fk = f0 * np.arange(1, K + 1) * 2 ** (sh / 12)                   # where the alto's tilt was measured
            ma = m + sh
            cs = np.array(list(REGC.values()))
            w = np.interp(ma, cs, [0, 1, 2])
            lay[(m, 0.6)] = mf
            for d, tag in ((0.3, "pp"), (1.0, "ff")):
                rows = [_band_val(tilt[f"{r}_{tag}"], fk) for r in REGC]
                i0 = int(min(w, 1.0))
                fr = w - i0
                lay[(m, d)] = mf + rows[i0] * (1 - fr) + rows[min(i0 + 1, 2)] * fr
        ms = sorted({m for m, _ in lay})
    tab = {}
    for m in ms:
        K = min(len(lay[(m, d)]) for d in DYNS)
        L = np.stack([lay[(m, d)][:K] for d in DYNS])
        L = L - 10 * np.log10((10 ** (L / 10)).sum(1, keepdims=True))   # each layer: total harmonic power 1
        tab[m] = L
    # noise: per dynamic layer, the median over the voice's notes (NaN-aware), gaps from the nearest band
    noise = []
    for d in DYNS:
        rows = [np.array([np.nan if v is None else v for v in a["noise"]], float) for a in A if a["dyn"] == d]
        if not rows:  # the tenor's pp / ff: its mf row plus the alto's change
            noise.append(None)
            continue
        with warnings.catch_warnings():  # a band that is empty in every note stays NaN, filled by _fill
            warnings.simplefilter("ignore", RuntimeWarning)
            noise.append(_fill(np.nanmedian(np.array(rows), 0)))
    if noise[0] is None:
        alto = _tables("alto")["noise"]
        noise = [noise[1] + (alto[0] - alto[1]), noise[1], noise[1] + (alto[2] - alto[1])]
    g = D["alto"]["gain"]  # the level of pp and ff re mf, Iowa (one gain): the tenor borrows it
    att = D[voice]["attack"]
    ra = D["alto"]["attack"]["rise_ms_by_dyn"]
    k = att["rise_ms"] / D["alto"]["attack"]["rise_ms"]  # tenor: the alto's law scaled to the tenor's median
    rise = [ra["pp"] * k, ra["mf"] * k, ra["ff"] * k]
    gm = att["group_ms"]
    delay = {grp: max(0.0, gm[grp] - gm["1"]) for grp in gm}
    _TAB[voice] = dict(tab=tab, ms=np.array(ms), noise=np.array(noise), gain=[g["pp"], 0.0, g["ff"]], rise=rise,
                       delay=delay, onset_cents=att["onset_cents"])
    return _TAB[voice]


def _fill(v):
    v = np.array(v, float)
    ok = np.where(np.isfinite(v))[0]
    return np.interp(np.arange(len(v)), ok, v[ok])


def _gain_db(dyn, g):
    """Level (dB re mf) at a dynamic: through the measured pp / mf / ff, the pp-mf slope continued below pp."""
    dyn = np.asarray(dyn, float)
    lo = g[0] + (dyn - 0.3) * (g[1] - g[0]) / 0.3
    return np.where(dyn < 0.3, lo, np.interp(dyn, DYNS, g))


def _note_table(T, midi):
    ms = T["ms"]
    m = int(np.clip(round(midi), ms[0], ms[-1]))
    return T["tab"][m]


# ------------------------------------------------------------------ articulations

_KEYS = ("scoop", "growl", "swell", "cresc", "fall", "doit", "cut", "sub", "dim", "acc", "vib", "nv", "br", "sl",
         "g", "s", "t")


def _parse_art(art):
    out = {}
    for a in art or []:
        a = a.strip()
        if not a:
            continue
        for key in _KEYS:
            if a == key or (a.startswith(key) and a[len(key)] in "+-="):
                rest = a[len(key):]
                out[key] = rest if rest else True
                break
        else:
            raise ValueError(f"sax: unknown articulation '{a}' (one of {', '.join(_KEYS)})")
    return out


def _interval(v, default, base_midi=None):
    """'+2' -> 2, '-1' -> -1, '=C#5' -> semitones from base, True -> default."""
    if v is True or v is None or v == "":
        return float(default)
    if isinstance(v, str) and v.startswith("="):
        from hand import note_to_midi
        return float(note_to_midi(v[1:]) - base_midi)
    return float(v)


def _amount(v, default):
    """'growl' -> default, 'growl=0.8' -> 0.8."""
    if v is True or v is None or v == "":
        return float(default)
    return float(str(v).lstrip("=+"))


def _rc(x):
    """Raised cosine 0 -> 1 over x in [0, 1]."""
    x = np.clip(x, 0.0, 1.0)
    return 0.5 - 0.5 * np.cos(np.pi * x)


# ------------------------------------------------------------------ the oscillator bank

@njit(cache=True)
def _bank(ph, amp, ph0, hop):
    """sum_k a_k(t) sin(2 pi k ph(t) + ph0_k); amp is (K, frames) at the control rate, linearly interpolated."""
    n = ph.shape[0]
    K = amp.shape[0]
    y = np.zeros(n)
    tp = 2.0 * np.pi
    for i in range(n):
        j = i // hop
        fr = (i - j * hop) / hop
        p = tp * ph[i]
        s = 0.0
        for k in range(K):
            a = amp[k, j] * (1.0 - fr) + amp[k, j + 1] * fr
            if a > 1e-7:
                s += a * np.sin((k + 1) * p + ph0[k])
        y[i] = s
    return y


def _noise_fir(rows_db, bands, taps=1023):
    """FIR filters whose third-octave energy, on unit white noise, is 10^(row/10) (re a harmonic power of 1)."""
    out = []
    edges = np.array(bands)
    for row in rows_db:
        bw = edges * (2 ** (1 / 6) - 2 ** (-1 / 6))
        g = np.sqrt(10 ** (np.asarray(row) / 10) / (bw / (SR / 2)))
        fr = np.r_[0.0, 60.0, edges, 15000.0, SR / 2] / (SR / 2)
        gn = np.r_[0.0, 0.0, g, g[-1] * 0.3, 0.0]
        out.append(signal.firwin2(taps, fr, gn))
    return out


# ------------------------------------------------------------------ the line

def sax_line(p, notes, total_n):
    voice = p.get("voice", "tenor")
    if voice not in VOICES:
        raise ValueError(f"sax: voice must be one of {sorted(VOICES)}, not {voice!r}")
    D = _data()
    T = _tables(voice)
    V = VOICES[voice]
    seed = int(p.get("seed", 3))
    rng = np.random.default_rng([seed, 1 if voice == "tenor" else 2])
    breath = float(p.get("breath", 1.0))
    subtone = float(p.get("subtone", 1.0))
    growl0 = float(p.get("growl", 0.0))
    vib_delay = float(p.get("vib_delay", 0.35))     # [H] plain, then vibrato (Abesser & Pfleiderer 2014, after Pfleiderer 2009)
    vib_fade = float(p.get("vib_fade", 0.35))       # [H]
    vib_rate = float(p.get("vib_rate", D["vibrato"]["mf"]["rate_hz"]))
    vib_depth = float(p.get("vib_depth", 20.0))     # cents, peak: half of the 40.8-cent range (Abesser & Pfleiderer 2014)
    vib_min = float(p.get("vib_min", 0.45))         # [H] notes shorter than this get none unless `/vib`
    am_per_cent = D["vibrato"]["mf"]["am_db"] / D["vibrato"]["mf"]["extent_cents"]  # Iowa: the AM a vibrato carries
    bright = float(p.get("bright", 0.0))            # dB per octave above 1 kHz
    leg = D["legato"]
    slur_ms = float(p.get("slur_ms", leg["legato"]["transition_ms"]))
    tongue_ms = float(p.get("tongue_ms", leg["tongued-slur"]["transition_ms"]))
    slur_dip = float(p.get("slur_dip", leg["legato"]["dip_db"]))
    tongue_dip = float(p.get("tongue_dip", leg["tongued-slur"]["dip_db"]))
    gap_ms = float(p.get("slur_gap_ms", 60.0))      # [H] a gap up to this joins two notes into one breath
    release_ms = float(p.get("release_ms", D["alto"]["attack"]["release_ms"]))  # -3 to -20 dB (alto; the tenor's includes its room)
    att_scale = float(p.get("attack", 1.0))
    scoop_all = float(p.get("scoop", 0.0))          # semitones of scoop on every phrase-opening note
    scoop_ms = float(p.get("scoop_ms", 90.0))       # [H]
    fall_ms = float(p.get("fall_ms", 320.0))        # [H]
    grace_ms = float(p.get("grace_ms", 55.0))       # [H]
    cents = float(p.get("cents", 0.0))
    out = np.zeros(total_n)
    if not notes:
        return out.astype(np.float32)

    # notes: midi, onset, end, articulations; monophonic (an overlap ends the earlier note)
    ns = []
    for nt in sorted(notes, key=lambda e: e["t0"]):
        midi = 69 + 12 * np.log2(nt["f"] / 440.0)
        a = _parse_art(nt.get("art"))
        if nt.get("acc"):
            a["acc"] = True
        if midi < V["lo"] - 0.5 or midi > V["hi"] + 0.5:
            _warn(f"sax-range-{voice}", f"warning: sax: a note ({midi:.0f}) lies outside the {voice}'s sounding range "
                  f"({V['lo']}-{V['hi']}, MIDI); it plays on the nearest measured note's spectrum")
        ns.append(dict(t0=nt["t0"], t1=nt["t0"] + max(nt["n"], int(0.03 * SR)), midi=midi, vel=float(nt["vel"]),
                       a=a, glide=bool(nt.get("glide"))))
    for i in range(len(ns) - 1):
        if ns[i]["t1"] > ns[i + 1]["t0"]:
            ns[i]["t1"] = ns[i + 1]["t0"]
            ns[i]["over"] = True
    # phrases: notes joined by slurs or tongued slurs, one breath each
    phrases, cur = [], [ns[0]]
    ns[0]["join"] = None
    for prev, nt in zip(ns, ns[1:]):
        a, pa = nt["a"], prev["a"]
        ends = any(k in pa for k in ("fall", "doit", "cut"))
        close = nt["t0"] - prev["t1"] <= gap_ms / 1000 * SR or prev.get("over")
        if ("br" not in a) and not ends and (close or "s" in a or "sl" in a or nt["glide"]):
            same = abs(nt["midi"] - prev["midi"]) < 0.5 and not ("s" in a or "sl" in a or nt["glide"])
            nt["join"] = "tongue" if ("t" in a or same) else "slur"   # a repeated pitch is tongued
            if nt["join"] == "slur":
                prev["t1"] = nt["t0"]  # the air runs on through the gap
            cur.append(nt)
        else:
            nt["join"] = None
            phrases.append(cur)
            cur = [nt]
    phrases.append(cur)

    bands = D["bands"]
    firs = _noise_fir(T["noise"], bands)
    sub_rows = D["subtone"]
    sub_noise_fir = _noise_fir([T["noise"][0] + _band_val(sub_rows["noise_db"], np.array(bands) * 2 ** (V["shift"] / 12))],
                               bands)[0]
    rel_rate = 17.0 / max(release_ms, 1.0) * 1000   # dB/s (the measured -3 to -20 dB time)

    for ph_notes in phrases:
        s0 = ph_notes[0]["t0"]
        last = ph_notes[-1]
        a_last = last["a"]
        tail_s = 0.03 if "cut" in a_last else 60.0 / rel_rate
        if "fall" in a_last or "doit" in a_last:
            tail_s = max(tail_s, fall_ms / 1000 * 0.6)
        s1 = min(total_n, last["t1"] + int(tail_s * SR))
        n = s1 - s0
        if n <= 0:
            continue
        t = np.arange(n) / SR
        semis = np.zeros(n)
        dyn = np.zeros(n)
        env = np.ones(n)          # the air (linear)
        vibw = np.zeros(n)        # vibrato depth (cents) over time
        vibph = np.zeros(n)
        growl = np.full(n, growl0)
        subw = np.zeros(n)        # subtone forced by `/sub`
        fing = np.zeros(n, dtype=np.int64)   # index of the fingered note
        fw = np.ones(n)           # weight of the fingered note against the previous one (a slur's crossfade)
        prev_m = None
        for j, nt in enumerate(ph_notes):
            a0, a1 = nt["t0"] - s0, min(nt["t1"], s1) - s0
            nxt = ph_notes[j + 1]["t0"] - s0 if j + 1 < len(ph_notes) else n
            b = min(max(nxt, a1), n)               # this note's span (to the next onset, or to the phrase's end)
            if a0 >= n:
                break
            seg = slice(a0, b)
            tl = t[seg] - t[a0]
            dur = max((a1 - a0) / SR, 0.03)
            m = nt["midi"]
            a = nt["a"]
            # pitch: the note, a grace before it, a slur or tongue into it from the previous note
            target = np.full(b - a0, m)
            if "g" in a:
                gn = int(min(grace_ms / 1000, 0.5 * dur) * SR)
                gi = _interval(a["g"], -1, round(m))
                tr = int(slur_ms * SLUR_K / 1000 * SR)
                target[:gn + tr] = m + gi * (1 - _rc((np.arange(min(gn + tr, len(target))) - gn) / max(tr, 1)))
            if prev_m is not None and nt["join"]:
                ms_ = slur_ms if nt["join"] == "slur" else tongue_ms
                tr = int(ms_ * (SLUR_K if nt["join"] == "slur" else TONGUE_K) / 1000 * SR)
                k = min(tr, len(target))
                if "g" not in a:
                    target[:k] = prev_m + (target[:k] - prev_m) * _rc(np.arange(k) / max(tr, 1))
                fw[a0:a0 + k] = _rc(np.arange(k) / max(tr, 1))
                fw[a0 + k:b] = 1.0
                # the level dips through the change (measured: the 10 ms envelope's minimum)
                dip = slur_dip if nt["join"] == "slur" else tongue_dip
                wd = int(max(2 * ms_ / 1000 * SR, 0.03 * SR))
                c = a0 + tr // 2
                lo, hi = max(0, c - wd // 2), min(n, c + wd // 2)
                bump = np.sin(np.pi * (np.arange(hi - lo) + 0.5) / max(hi - lo, 1)) ** 2
                env[lo:hi] *= 10 ** (-dip * bump / 20)
            semis[seg] = target
            fing[seg] = j
            # onset pitch (an attack or a tongued note): from below, settling (measured over 10-40 ms; shape [H])
            if not nt["join"] or nt["join"] == "tongue":
                semis[seg] += T["onset_cents"] / 0.39 / 100 * np.exp(-tl / 0.025)
            sc = _interval(a.get("scoop"), -1) if "scoop" in a else (-scoop_all if (scoop_all and not nt["join"]) else 0)
            if sc:
                semis[seg] += sc * (1 - _rc(tl / (scoop_ms / 1000)))
            # the end: fall or doit (the air fades as it goes)
            for key, dflt in (("fall", -5), ("doit", 5)):
                if key in a:
                    amt = _interval(a[key], dflt)
                    fs = max(0.6 * dur, dur - 0.25)
                    fl = fall_ms / 1000
                    x = np.clip((tl - fs) / fl, 0, 1)
                    semis[seg] += amt * x ** 2
                    env[seg] *= np.where(tl > fs, 10 ** (-30 * x ** 1.5 / 20), 1.0)
            # dynamic over the note
            v = float(np.clip(nt["vel"], 0.05, 1.0))
            T_ = max(dur, 0.05)
            shape = np.ones(b - a0)
            if "swell" in a or "cresc" in a:
                shape = 0.55 + 0.45 * np.clip(tl / T_, 0, 1) ** 1.3     # [H] -5 dB to the written dynamic
            elif "dim" in a:
                shape = 1.0 - 0.45 * np.clip(tl / T_, 0, 1)
            if "acc" in a:
                shape = shape * (1 + 0.3 * np.exp(-tl / 0.12))           # [H]
            dyn[seg] = v * shape
            # vibrato: late on long notes (or from the start with /vib); none with /nv
            if "nv" not in a and (dur >= vib_min or "vib" in a):
                depth = _interval(a.get("vib"), vib_depth) if "vib" in a else vib_depth
                depth *= rng.uniform(0.9, 1.1)                          # [H] note to note
                rate = vib_rate * rng.uniform(0.97, 1.03)
                dl = 0.05 if "vib" in a else vib_delay
                vibw[seg] = depth * _rc((tl - dl) / vib_fade)
                vibph[seg] = 2 * np.pi * rate * tl + rng.uniform(0, 2 * np.pi)
            if "growl" in a:
                growl[seg] = _amount(a["growl"], 0.6)
            if "sub" in a:
                subw[seg] = 1.0
            prev_m = semis[b - 1] if b > a0 else m
        # dynamic across a slur moves with the fingers
        k = int(0.03 * SR)
        dyn = np.convolve(np.r_[np.full(k, dyn[0]), dyn, np.full(k, dyn[-1])], np.ones(k) / k, "same")[k:-k]
        dyn = np.clip(dyn, 0.03, 1.15)
        # the breath's attack at the phrase's start (rise time per dynamic, measured) and the release after the end
        d0 = float(dyn[min(int(0.05 * SR), n - 1)])
        rise = float(np.interp(d0, DYNS, T["rise"])) / 1000 * att_scale
        R = rise / 0.59                                              # 10-90 % of a raised cosine is 0.59 of it
        env *= _rc(t / max(R, 1e-3))
        e_end = min(last["t1"], s1) - s0
        if e_end < n:
            tt = t[e_end:] - t[e_end]
            rate = 600.0 if "cut" in a_last else rel_rate
            env[e_end:] *= 10 ** (-rate * tt / 20)
        # pitch
        semis += vibw / 100 * np.sin(vibph) + cents / 100
        f = 440.0 * 2 ** ((semis - 69) / 12)
        ph = np.cumsum(f) / SR
        # control rate: harmonic levels of the fingered note (crossfaded on a slur) at the moment's dynamic
        nF = n // HOPC + 2
        fi = np.minimum(np.arange(nF) * HOPC, n - 1)
        fmin = min(440 * 2 ** ((nt["midi"] - 69) / 12) for nt in ph_notes)
        K = int(min(FMAX / (fmin * 2 ** (-2 / 12)), 0.45 * SR / (fmin * 1.5)))
        tabs = []
        for nt in ph_notes:
            L = _note_table(T, nt["midi"])
            Lp = np.full((3, K), -200.0)
            kk = min(K, L.shape[1])
            Lp[:, :kk] = L[:, :kk]
            tabs.append(Lp)
        tabs = np.array(tabs)                                         # (notes, 3, K)
        dF = dyn[fi]
        pos = np.interp(dF, DYNS, [0.0, 1.0, 2.0])
        i0 = np.minimum(pos.astype(int), 1)
        fr = (pos - i0)[:, None]
        jF = fing[fi]
        wF = fw[fi][:, None]
        jP = np.maximum(jF - 1, 0)

        def at(jj):
            return tabs[jj, i0] * (1 - fr) + tabs[jj, i0 + 1] * fr

        LdB = np.where(wF >= 1.0, at(jF), 10 * np.log10(np.maximum(
            (1 - wF) * 10 ** (at(jP) / 10) + wF * 10 ** (at(jF) / 10), 1e-30)))
        f0F = f[fi][:, None]
        fk = f0F * np.arange(1, K + 1)[None, :]
        # subtone: below mf it darkens (measured pp subtone - pp normal, per harmonic frequency) [H: the crossover]
        ws = np.maximum(subtone * np.clip((0.55 - dF) / 0.25, 0, 1), subw[fi])[:, None]
        sub = np.minimum(_band_val(sub_rows["harm_db"], fk * 2 ** (V["shift"] / 12)), 0.0)
        hold = np.minimum.accumulate(sub, axis=1)                    # above its deepest band, held there [H]
        LdB = LdB + ws * hold
        if bright:
            LdB = LdB + bright * np.log2(np.maximum(fk, 1000.0) / 1000.0)
        # the upper harmonics arrive later in an attack (measured per group)
        tF = t[fi]
        dl = np.zeros(K)
        for grp, ms_ in T["delay"].items():
            lo_, hi_ = (int(x) for x in grp.split("-")) if "-" in grp else (int(grp), int(grp))
            dl[lo_ - 1:hi_] = ms_ / 1000
        if len(T["delay"]):
            top = max(int(g.split("-")[-1]) for g in T["delay"])
            dl[top:] = T["delay"]["8-15"] / 1000 if "8-15" in T["delay"] else 0.0
        base = _rc(tF / max(R, 1e-3))[:, None]
        late = _rc((tF[:, None] - dl[None, :]) / max(R, 1e-3))
        LdB = LdB + 20 * np.log10(np.clip(late / np.maximum(base, 1e-3), 1e-4, 1.0))
        G = _gain_db(dF, T["gain"])
        am = 1 + (am_per_cent * vibw[fi] * np.sin(vibph[fi])) / 8.7   # dB -> linear, small
        amp = 10 ** ((LdB + G[:, None]) / 20) * (env[fi] * am)[:, None] * np.sqrt(2)
        amp[fk >= min(FMAX * 1.25, 0.45 * SR)] = 0.0
        ph0 = rng.uniform(0, 2 * np.pi, K)
        y = _bank(ph, np.ascontiguousarray(amp.T), ph0, HOPC)
        # breath: the measured air between the harmonics per dynamic, reed-synchronous [H: the 40 % modulation]
        if breath > 0:
            wn = rng.standard_normal(n + 1022)
            lay = [signal.fftconvolve(wn, h, "valid") for h in firs]
            pd = np.interp(dyn, DYNS, [0.0, 1.0, 2.0])
            ii = np.minimum(pd.astype(int), 1)
            frr = pd - ii
            nz = np.choose(ii, lay[:2]) * (1 - frr) + np.choose(ii, lay[1:]) * frr
            wsub = np.maximum(subtone * np.clip((0.55 - dyn) / 0.25, 0, 1), subw)
            if wsub.any():
                nz = nz * (1 - wsub) + signal.fftconvolve(wn, sub_noise_fir, "valid") * wsub
            mod = 0.6 + 0.4 * np.cos(np.pi * ph) ** 2
            nz *= mod / 0.82 * breath * 10 ** (_gain_db(dyn, T["gain"]) / 20) * env
            # the tongue: a short burst of air at each attack [H: -26 dB, 6 ms]
            for nt in ph_notes:
                if not nt["join"] or nt["join"] == "tongue":
                    i = nt["t0"] - s0
                    m_ = min(n - i, int(0.03 * SR))
                    if m_ > 0:
                        bt = rng.standard_normal(m_) * np.exp(-np.arange(m_) / (0.006 * SR))
                        bt = signal.sosfilt(signal.butter(2, [1500, 7000], btype="band", fs=SR, output="sos"), bt)
                        y[i:i + m_] += bt * 0.05 * 10 ** (G[min(i // HOPC, nF - 1)] / 20)
            y = y + nz
        # growl: a hummed tone through the reed (intermodulation, rougher air, a little saturation) [H]
        if growl.any():
            hum = (110.0 if voice == "tenor" else 150.0) * (1 + 0.01 * np.sin(2 * np.pi * 0.7 * t))
            hp = np.cumsum(hum) / SR
            jit = signal.sosfilt(signal.butter(1, 60, fs=SR, output="sos"), rng.standard_normal(n)) * 2.0
            mod = 1 + growl * (0.55 * np.sin(2 * np.pi * hp) + 0.25 * jit)
            pk = np.max(np.abs(y)) + 1e-9
            yg = OS.tanh_gain(y * mod * (1 + 1.5 * growl) / pk, 1.0) * pk / (1 + 0.6 * growl)
            wg = np.clip(growl / 0.1, 0, 1)
            y = y * (1 - wg) + yg * wg
        out[s0:s1] += y[:s1 - s0]
    return (out * 0.35).astype(np.float32)
