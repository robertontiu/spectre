"""Jazz rhythm section, synthesised (no samples, no trained models): upright bass pizzicato, the jazz kit (ride, hi-hat,
stick snare, brushes, bop kick, toms) and the archtop comping guitar.

Additive module (2026-11-28; docs/MANUAL.md "Jazz, fitted"). Registered in engine/instruments.py through lazy wrappers
and used only when a track names one of these types. Where a number comes from a measurement it is read from
engine/jazz_data.json, which examples/production/jazz/fit.py fits from the University of Iowa MIS recordings
(engine/third_party.json `refs-jazz-iowa`, measured only; nothing of them is played): the upright's harmonic levels and
two-stage decay rates per frequency band and its attack pitch excess; the ride, bell and hi-hat third-octave envelopes
over time; the ride and bell partials. Values marked [H] are hand-tuned (no published or measured figure was found).

Drums take `f(p, vel, ps)`; tonal voices take `f(p, freq, vel, dur)` and read `_art` (articulations written after the
note length) and `_glide_from` (the previous pitch on a `~` note), which engine/studio.py passes to JAZZ_TONAL types.
`brushes` reads `_bpm` (passed to JAZZ_DRUMS types) so a sweep can be measured in beats.
"""
import json
import os

import numpy as np
from scipy import signal

import instruments as I

SR = I.SR
_HERE = os.path.dirname(os.path.abspath(__file__))
_DATA = None


def _data():
    global _DATA
    if _DATA is None:
        with open(os.path.join(_HERE, "jazz_data.json")) as fh:
            _DATA = json.load(fh)
    return _DATA


def _sos(kind, f, order=2):
    return signal.butter(order, f, btype=kind, fs=SR, output="sos")


def _filt(sos, x):
    return signal.sosfilt(sos, x).astype(np.float32)


def _fill_nan(L):
    """NaN cells of a band table (no signal over the noise floor) take the nearest valid value along time."""
    L = np.array(L, dtype=float)
    for r in L:
        ok = ~np.isnan(r)
        if not ok.any():
            r[:] = -90
        elif not ok.all():
            idx = np.arange(len(r))
            r[~ok] = np.interp(idx[~ok], idx[ok], r[ok])
    return L


# ---------------------------------------------------------------- band-envelope cymbals (ride, bell, hi-hat)
_BANK = {}
_BANK_SEC = 12.0


def _bank():
    """Unit-RMS third-octave noise bands, made once (12 s each) and read at random offsets per hit."""
    if "noise" not in _BANK:
        rng = np.random.default_rng(5101)
        n = int(_BANK_SEC * SR)
        out = []
        for fc in _data()["bands"]:
            lo, hi = fc * 2 ** (-1 / 6), min(fc * 2 ** (1 / 6), SR * 0.47)
            b = _filt(_sos("band", [lo, hi], 6), rng.standard_normal(n).astype(np.float32))  # steep: no leakage
            out.append(b / np.sqrt(np.mean(b[SR:] ** 2)))
        _BANK["noise"] = out
    return _BANK["noise"]


def _table(name):
    key = ("tab", name)
    if key not in _BANK:
        s = _data()["sounds"][name]
        L = _fill_nan(s["L"])
        tp = np.array(_data()["tp"][:L.shape[1]])
        # after the attack (the loudest cell in the first 100 ms) a band only decays: room noise and the
        # extrapolated tail of a quiet band would otherwise rise again
        for r in L:
            k = int(np.argmax(np.where(tp <= 0.1, r, -1e9)))
            r[k:] = np.minimum.accumulate(r[k:])
        _BANK[key] = (L, tp)
    return _BANK[key]


def _vel_table(mf, ff, vel):
    """Interpolate the mf and ff tables in dB by velocity (mf at 0.55, ff at 1.0); below mf the mf-to-ff difference
    is extended the other way (softer = darker), at most once more [H: the reference pp ride was unusable]."""
    Lm, tp = _table(mf)
    if ff is None:
        return Lm, tp
    Lf, _ = _table(ff)
    if vel >= 0.55:
        w = (vel - 0.55) / 0.45
        return Lm * (1 - w) + Lf * w, tp
    w = min((0.55 - vel) / 0.45, 1.0)
    L = Lm + np.clip(Lm - Lf, -6, 6) * w  # at most 6 dB per cell, and never louder than the mf table's peak
    return L - max(0.0, L.max() - Lm.max()), tp


def _band_cymbal(L, tp, n, decay=1.0, tilt=0.0, tune=1.0, partials=None, pitched=0.0, ping=1.0, t_lead=0.0015):
    """Replay a fitted band-envelope table on noise bands (and, optionally, inharmonic partials carrying a share
    `pitched` of each band's power). decay stretches the time axis after 30 ms; tilt is dB per octave about 1 kHz;
    tune shifts the envelopes and partials in frequency; ping scales the bands above 5 kHz in the first 30 ms."""
    bands = np.array(_data()["bands"])
    bank = _bank()
    t = np.arange(n) / SR + t_lead
    tt = np.where(t < 0.03, t, 0.03 + (t - 0.03) / max(decay, 0.05))
    lt = np.log(np.maximum(tt, tp[0]))
    ltp = np.log(tp)
    lb = np.log2(bands)
    off = int(I.RNG.integers(0, int((_BANK_SEC - n / SR - 0.1) * SR))) if n < (_BANK_SEC - 1) * SR else 0
    tail = tt > tp[-1]
    out = np.zeros(n, dtype=np.float32)
    for i, fc in enumerate(bands):
        src = np.log2(fc / tune)  # the table row this band reads, shifted by tune
        row = np.array([np.interp(src, lb, L[:, j]) for j in range(L.shape[1])])
        env = np.interp(lt, ltp, row) + tilt * np.log2(fc / 1000.0)
        if tail.any():  # past the table: keep the last slope
            sl = (row[-1] - row[-2]) / (ltp[-1] - ltp[-2])
            env[tail] = row[-1] + min(sl, 0) * (lt[tail] - ltp[-1])
        if ping != 1.0 and fc >= 5000:
            env = env + 20 * np.log10(max(ping, 1e-3)) * (t < 0.03)
        a = (10 ** (env / 20)).astype(np.float32)
        x = bank[i][off:off + n]
        if partials is not None and pitched > 0:
            fr, w = partials
            sel = (fr * tune >= fc * 2 ** (-1 / 6)) & (fr * tune < fc * 2 ** (1 / 6))
            if sel.any():
                tn = np.arange(n) / SR
                s = np.zeros(n, dtype=np.float32)
                for f_, w_ in zip(fr[sel] * tune, w[sel]):
                    s += (w_ * np.sin(2 * np.pi * f_ * tn + I.RNG.random() * 6.283)).astype(np.float32)
                s /= np.sqrt(np.mean(s ** 2)) + 1e-9
                x = np.sqrt(1 - pitched) * x + np.sqrt(pitched) * s
        out += x * a
    return out


def _partials(name):
    pr = _data()["partials"][name]
    return np.array(pr["f"]), 10 ** (np.array(pr["prom_db"]) / 20)


def jazzride(p, vel, ps=0.0):
    """Jazz ride (fitted to a 21" ride, stick tip, mf and ff): the stick 'ping' then a long wash whose energy settles
    around 600-800 Hz. bell 0-1 crossfades to the bell (fitted too); decay scales the ring (1 = measured, about
    -40 dB at 4.5 s); tone -1 dark .. +1 light (3 dB/octave tilt about 1 kHz [H]); ping scales the stick tip;
    sizzle 0-1 adds rivets [H]; tune shifts the cymbal in pitch (a bigger cymbal is lower)."""
    tune = p.get("tune", 1.0) * 2 ** (ps / 12)
    decay = float(p.get("decay", 1.0))
    bell = float(np.clip(p.get("bell", 0.0), 0, 1))
    n = I._n(min(7.5 * decay + 0.5, 9.0))
    out = np.zeros(n, dtype=np.float32)
    if bell < 1:
        L, tp = _vel_table("ride_mf", "ride_ff", vel)
        out += _band_cymbal(L, tp, n, decay, 3.0 * p.get("tone", 0.0), tune, _partials("ride"),
                            p.get("pitched", 0.6), p.get("ping", 1.0)) * np.sqrt(1 - bell)
    if bell > 0:
        L, tp = _vel_table("bell_mf", "bell_ff", vel)
        out += _band_cymbal(L, tp, n, decay, 3.0 * p.get("tone", 0.0), tune, _partials("bell"),
                            p.get("pitched_bell", 0.75), 1.0) * np.sqrt(bell) * 1.2
    sz = float(p.get("sizzle", 0.0))
    if sz > 0:  # rivets: loose metal buzzing on the plate as long as it moves [H]
        t = I._t(n)
        nz = I.bp(I.noise(n), 2500, 9000)
        buzz = (np.abs(np.sin(2 * np.pi * 31 * t + I.RNG.random() * 6)) ** 4).astype(np.float32)
        out += nz * buzz * np.exp(-t / (2.0 * decay)).astype(np.float32) * 0.05 * sz * np.minimum(t / 0.02, 1)
    out = I.hp(out, 250)
    return (out * 0.5 * vel ** 1.1).astype(np.float32)


def jazzhat(p, vel, ps=0.0):
    """Jazz hi-hat (fitted to a hi-hat at mf and ff). stroke: foot (the pedal 'chick' on 2 and 4, plates closing,
    -40 dB in about 0.17 s, a low-mid bump at 160-400 Hz) or stick (closed plates struck with the stick tip).
    tone tilts it (dB/octave about 1 kHz / 3 [H]), tune shifts it."""
    tune = p.get("tune", 1.0) * 2 ** (ps / 12)
    stroke = p.get("stroke", "foot")
    if stroke == "stick":
        L, tp = _vel_table("stick_mf", None, vel)
        L = L + 4.0 * (vel - 0.55) * np.log2(np.array(_data()["bands"]) / 1000.0)[:, None]  # harder = brighter [H]
        n = I._n(0.9 * p.get("decay", 1.0) + 0.05)
    else:
        L, tp = _vel_table("foot_mf", "foot_ff", vel)
        n = I._n(0.45)
    x = _band_cymbal(L, tp, n, p.get("decay", 1.0), 3.0 * p.get("tone", 0.0), tune, t_lead=0.001)
    x = I.hp(x, 120)
    return (x * (0.6 if stroke == "foot" else 0.5) * vel ** 1.1).astype(np.float32)


# ---------------------------------------------------------------- snare, brushes, kick, toms
# Snare head modes: Rossing 2001 (Acoust. Sci. & Tech. 22(3)) measured a snare's (0,1) pair at 168/193 Hz (high
# humidity) to 202/227 Hz (low), (1,1) at 333 Hz and (2,1) at 468 Hz: ratios to the upper (0,1) of 0.87, 1, 1.73, 2.42.
SNARE_MODES = np.array([168 / 193, 1.0, 333 / 193, 468 / 193, 2.92, 3.3, 3.82])


def _snare_head(n, tune, vel, body):
    fr = tune * SNARE_MODES * (1 + 0.02 * vel)  # harder hits stretch the head a little
    am = np.array([0.55, 1.0, 0.7, 0.5, 0.32, 0.25, 0.2])
    dc = np.array([0.05, 0.11, 0.07, 0.05, 0.035, 0.03, 0.025]) * body
    return I._modes(fr, am, dc, n)


def jazzsnare(p, vel, ps=0.0):
    """Jazz snare with sticks: a higher-tuned, open head (tune ~230 Hz upper (0,1) mode [H]; Rossing 2001 mode ratios)
    and looser, quieter wires than the rock kitsnare. stroke: stick (ghost notes at low velocity come out dark and
    wire-led), rimshot (stick on head and rim together: louder, a crack around 0.9-1.7 kHz), xstick (cross-stick: the
    stick's butt on the rim, a woody click, wires barely move). wires 0-1, decay = wire ring, body = head ring."""
    tune = p.get("tune", 230) * 2 ** (ps / 12)
    stroke = p.get("stroke", "stick")
    body = float(p.get("body", 1.0))
    n = I._n(0.7)
    t = I._t(n)
    if stroke == "xstick":
        click = I._modes([1150, 1720, 2480, 3350], [1.0, 0.7, 0.45, 0.3], [0.012, 0.009, 0.007, 0.005], n)  # [H]
        shell = I._modes([tune * 0.87, tune, 520], [0.5, 0.6, 0.3], [0.03, 0.05, 0.02], n)
        tick = I.bp(I.noise(n), 2000, 8000) * np.exp(-t / 0.0015) * 0.6
        wires = I.bp(I.noise(n), 2000, 8000) * np.exp(-t / 0.05) * 0.06 * p.get("wires", 0.6)
        x = click * 0.9 + shell * 0.5 + tick + wires
        return (I.soft(x.astype(np.float32), 0.05) * 0.5 * vel ** 1.1).astype(np.float32)
    head = _snare_head(n, tune, vel, body)
    dec = p.get("decay", 0.16)
    wires = I.bp(I.noise(n), 1800, 9000) * np.minimum(t / 0.003, 1) * np.exp(-t / (dec * (0.6 + 0.4 * vel)))
    wires = wires + I.bp(I.noise(n), 500, 1800) * np.exp(-t / 0.035) * 0.2
    stick = I.hp(I.noise(n), 2500) * np.exp(-t / 0.0012) * 0.7
    x = head * 0.9 + wires * p.get("wires", 0.6) * (0.55 + 0.45 * vel) + stick * (0.3 + 0.7 * vel)
    if stroke == "rimshot":
        crack = I._modes([920, 1250, 1630, 2400], [1.0, 0.6, 0.7, 0.35], [0.02, 0.015, 0.012, 0.008], n)  # [H]
        x = x * 1.15 + crack * 0.9 + I.hp(I.noise(n), 3000) * np.exp(-t / 0.003) * 0.6
    x = I.soft(x.astype(np.float32), 0.1)
    if vel < 0.6:  # ghost notes: a light stick, the head barely driven
        x = I.lp(x, 2500 + 14000 * vel)
    return (x * 0.5 * vel ** 1.15).astype(np.float32)


def brushes(p, vel, ps=0.0):
    """Wire brushes on the snare [H throughout: no published spectrum of a brush stroke was found].
    stroke: sweep (the brush dragged on the coated head: a sustained, breathing noise gesture of `beats` beats
    (default 1, read with the track's tempo), rising in ~40 ms and fading at the end; `circle` 0-1 the amplitude
    swell of a circular stroke), tap (the brush struck: a soft spray of wire impacts spread over ~6 ms, a little head
    and a short wire sizzle), or slap (a harder tap, more head). tone tilts it (dB/octave about 2 kHz / 3)."""
    stroke = p.get("stroke", "sweep")
    tone = float(p.get("tone", 0.0))
    tune = p.get("tune", 230) * 2 ** (ps / 12)
    if stroke == "sweep":
        beat = 60.0 / float(p.get("_bpm", 120))
        sec = max(0.1, float(p.get("beats", 1.0)) * beat)
        n = I._n(sec + 0.12)
        t = I._t(n)
        nz = I.noise(n)
        x = I.bp(nz, 900, 11000) + I.bp(nz, 3000, 7000) * 0.6  # brush wires on the coating
        x = x + I.bp(I.noise(n), 250, 900) * 0.12  # the head, lightly excited
        x = I.lp(x, 9000 + 3000 * tone)
        env = np.minimum(t / 0.04, 1) * np.clip((sec + 0.1 - t) / 0.1, 0, 1)
        c = float(p.get("circle", 0.5))
        env = env * (1 - 0.5 * c + 0.5 * c * np.sin(np.pi * np.clip(t / sec, 0, 1)) ** 2 * 1.2)
        x = x * env.astype(np.float32) * 0.22
    else:
        slap = stroke == "slap"
        n = I._n(0.45)
        t = I._t(n)
        spray = np.zeros(n, dtype=np.float32)
        for k in range(10):  # wires landing one after another
            d = int(I.RNG.uniform(0, 0.006) * SR)
            m = n - d
            spray[d:] += I.hp(I.noise(m), 2500) * np.exp(-np.arange(m) / (SR * 0.002)).astype(np.float32) * 0.15
        head = _snare_head(n, tune, vel, 0.7) * (0.45 if slap else 0.22)
        wires = I.bp(I.noise(n), 2000, 9000) * np.exp(-t / (0.09 if slap else 0.07)) * 0.5
        x = (spray + head + wires) * 5.0
        x = I.lp(x, 10000 + 3000 * tone)
    if tone:
        x = I.peq(x, 6000, 3.0 * tone, 0.5)
    if vel < 0.6:
        x = I.lp(x, 3000 + 12000 * vel)
    return (x * 0.55 * vel ** 1.1).astype(np.float32)


def jazzkick(p, vel, ps=0.0):
    """Bop bass drum [H tuning and decay; ideal-membrane mode ratios, Fletcher & Rossing 1998 ch. 18]: an 18" or 20"
    drum with both heads on and little damping, tuned high and played 'feathered' (soft on all four beats, felt
    beater). size 18 or 20 sets the default tune (75 / 64 Hz) and ring; tune overrides; decay ~0.35 s; beater 0-1."""
    size = float(p.get("size", 18))
    tune = p.get("tune", 75 * 18 / size) * 2 ** (ps / 12)
    decay = p.get("decay", 0.3 * size / 18)
    n = I._n(decay * 4 + 0.05)
    t = I._t(n)
    f = tune * (1 + 0.12 * vel * np.exp(-t / 0.02))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / decay)
    x += 0.35 * np.sin(ph * I.MEMBRANE[1] + 1) * np.exp(-t / (decay * 0.45))
    x += 0.22 * np.sin(ph * I.MEMBRANE[2] + 2) * np.exp(-t / (decay * 0.3))
    x += 0.12 * np.sin(ph * I.MEMBRANE[3] + 3) * np.exp(-t / (decay * 0.25))
    x += 0.4 * np.sin(2 * np.pi * tune * 1.03 * t + 0.5) * np.exp(-t / (decay * 1.2)) * (1 - np.exp(-t / 0.01))  # resonant head
    beater = float(p.get("beater", 0.3))
    x = x + I.bp(I.noise(n), 300, 3000) * np.exp(-t / 0.004) * 0.25 * beater * (0.3 + 0.7 * vel)
    return (I.soft(x.astype(np.float32), 0.05) * 0.9 * vel ** 1.2).astype(np.float32)


def jazztom(p, vel, ps=0.0):
    """Jazz tom [H tuning]: open, both heads, tuned high and ringing; the two heads' (0,1) modes a little apart beat
    slowly. kind rack (12", ~165 Hz) or floor (14", ~110 Hz); tune overrides; decay ~0.6 s."""
    rack = p.get("kind", "rack") == "rack"
    f0 = p.get("tune", 165 if rack else 110) * 2 ** (ps / 12)
    decay = p.get("decay", 0.55 if rack else 0.75)
    n = I._n(decay * 4)
    t = I._t(n)
    bend = 1 + 0.06 * vel * np.exp(-t / 0.06)
    ph = 2 * np.pi * np.cumsum(f0 * bend) / SR
    x = np.zeros(n, dtype=np.float32)
    for r, g, d in zip(I.MEMBRANE[:5], (1.0, 0.5, 0.35, 0.25, 0.18), (1.0, 0.5, 0.35, 0.3, 0.25)):
        x += (g * np.sin(ph * r + I.RNG.random() * 6) * np.exp(-t / (decay * d))).astype(np.float32)
    x += (0.5 * np.sin(2 * np.pi * f0 * 1.04 * t) * np.exp(-t / decay) * (1 - np.exp(-t / 0.015))).astype(np.float32)
    x += I.bp(I.noise(n), 1500, 7000) * np.exp(-t / 0.003) * 0.25 * (0.5 + vel)
    return (I.soft(x, 0.08) * 0.6 * vel ** 1.1).astype(np.float32)


# ---------------------------------------------------------------- upright bass, pizzicato
def _art_get(art, key):
    for a in art or []:
        if a == key or a.startswith(key + "="):
            return a.split("=", 1)[1] if "=" in a else ""
    return None


def upright(p, f, vel, dur):
    """Upright (double) bass, pizzicato. Additive harmonics fitted to the Iowa double-bass pizzicato ff (E1-C3):
    levels follow a smooth curve G(f) peaking near 80-100 Hz and falling ~30 dB by 500 Hz (the body's weak radiation
    below ~100 Hz: Helmholtz mode ~60 Hz, main top-plate mode ~110 Hz; Brown 2004, Askenfelt 1982), and each harmonic
    decays in two stages at measured per-band rates (low ~9-20 dB/s, highs ~60-70 dB/s first, then slower). The pitch
    starts sharp and settles (tension modulation, Tolonen et al. 2000; measured 12-57 cents on the open strings).
    Params: sustain (scales the ring; 0.7 = the references' median fall), tone (dB/octave about 100 Hz), thump 0-1 (the body knock [H]),
    finger 0-1 (finger noise [H]), snap 0-1 (the measured bright attack; 0 = a softer, rounder pluck), drop (scales
    the attack pitch excess), slide_ms (a `~` slide's time).
    Articulations: `/x` dead note (left hand muting: a short pitched thump), `/sl` or `/sl=-2` scoop from below."""
    U = _data()["upright"]
    art = p.get("_art") or []
    dead = _art_get(art, "x") is not None
    sc = _art_get(art, "sl")
    if dead:
        dur = min(dur, 0.09)
    rel = 0.05
    n = I._n(dur + rel)
    t = I._t(n).astype(np.float64)
    # pitch: attack excess, then slides
    nb = np.log(np.array([41.2, 55.0, 73.42, 98.0, 130.81]))
    cents = max(0.0, float(np.interp(np.log(f), nb, U["drop_cents"]))) * vel ** 2 * p.get("drop", 1.0)
    ratio = 2 ** (cents / 1200 * np.exp(-t / 0.06))
    sl_t = p.get("slide_ms", 70) / 1000.0
    start = None
    if p.get("_glide_from"):
        start = np.log2(p["_glide_from"] / f) * 12
    elif sc is not None:
        start = float(sc) if sc else -1.0
    if start is not None:
        u = np.clip(t / sl_t, 0, 1)
        ratio = ratio * 2 ** (start * (1 - u * u * (3 - 2 * u)) / 12)
    phase = 2 * np.pi * np.cumsum(f * ratio) / SR
    # harmonics
    gb = np.log(np.array(U["bands"]))
    K = int(min(4000 / f, 80))
    k = np.arange(1, K + 1)
    B = float(p.get("inharm", 2e-5))  # [H] a thick wound string: small stiffness
    fk = k * f * np.sqrt(1 + B * k * k)
    lf = np.log(fk)
    L0 = np.interp(lf, gb, U["G"]) + (p.get("tone", 0.0) + 4.0 * (vel - 1.0)) * np.log2(fk / 100.0)  # softer = darker [H]
    if dead:
        L0 = L0 - 10 * np.clip(np.log2(fk / 150.0), 0, None)
    # sustain 0.7 by default: the per-band rates are pooled over the five notes, the open D2 ringing far longer than
    # the rest; 0.7 matches the median broadband fall of the references (-20 dB at ~0.85 s, -30 dB at ~1.6 s)
    s = 1.0 / max(float(p.get("sustain", 0.7)), 0.05) * (6.0 if dead else 1.0)
    R1 = np.interp(lf, gb, U["R1"]) * s
    R2 = np.interp(lf, gb, U["R2"]) * s
    ok = L0 > -70
    y = np.zeros(n, dtype=np.float64)
    t1 = np.minimum(t, 0.5)
    t2 = np.maximum(t - 0.5, 0)
    # the attack, measured on the same references (third-octave level in the first 5-30 ms against 100-140 ms):
    # the upper harmonics start up to ~20-25 dB hotter (above ~500 Hz, most at 1-1.6 kHz) and fall within ~30 ms,
    # while the lowest (below ~90 Hz) build up over the first ~35 ms
    ex = np.clip(24 * np.log2(fk / 500.0) / np.log2(2.5), 0, 24) * float(p.get("snap", 1.0)) * vel
    rise = np.exp(-t / 0.035)
    att = np.exp(-t / 0.03)
    for kk, l0, r1, r2, e_, f_ in zip(k[ok], L0[ok], R1[ok], R2[ok], ex[ok], fk[ok]):
        a = 10 ** ((l0 + r1 * t1 + r2 * t2 + e_ * att) / 20)
        if f_ < 90:
            a = a * (1 - 0.8 * rise)
        y += a * np.sin(kk * np.sqrt(1 + B * kk * kk) * phase + 0.3 * kk)
    y *= 1 - np.exp(-t / 0.0015)  # the finger leaving the string [H]
    h = I._n(dur)
    if h < n:  # the left hand releases: the string is damped
        y[h:] *= np.exp(-np.arange(n - h) / (0.018 * SR))
    tf = t.astype(np.float32)
    th = float(p.get("thump", 0.5)) * (1.8 if dead else 1.0)
    if th > 0:  # the body's low modes knocked by the pluck [H levels; modes after Brown 2004, Guettler et al.]
        y += I._modes([62.0, 110.0, 180.0], [0.25, 0.3, 0.12], [0.05, 0.04, 0.025], n) * th * vel
    fn = float(p.get("finger", 0.5))
    if fn > 0:
        y += I.bp(I.noise(n), 700, 4500) * np.exp(-tf / 0.005) * 0.006 * fn * vel
    return (y * 0.7 * vel ** 1.15).astype(np.float32)


# ---------------------------------------------------------------- archtop guitar
def archtop(p, f, vel, dur):
    """Archtop jazz guitar, played acoustically for 4-to-the-bar comping (Freddie Green) or shell voicings: heavy
    flatwound strings (dark: loop low-pass s 0.45 [H]), a short ring (sustain t60 ~1 s at 220 Hz [H]), a pick, and the
    left hand releasing each chord after its length (chop 0-1: how hard the chord is choked [H]). The carved top and
    f-holes are the POST body `archtop_body`. Params: sustain, bright 0-1, pick 0-1, pluck_pos."""
    chop = float(p.get("chop", 0.6))
    rel = 0.05 * (1 - chop) + 0.01 * chop
    n = I._n(dur + rel)
    t60 = p.get("sustain", 1.0) * (220 / f) ** 0.4
    bright = float(p.get("bright", 0.3))
    s = 0.5 - 0.25 * bright
    L = max(4, int(SR / f))
    e = I.RNG.standard_normal(L).astype(np.float32) * np.hanning(L).astype(np.float32)
    e = _filt(_sos("low", min(700 + 6000 * bright * (0.4 + 0.6 * vel), SR * 0.45)), e)
    D = max(1, int(L * p.get("pluck_pos", 0.2)))
    e2 = e.copy()
    e2[D:] -= e[:-D]
    exc = np.zeros(n, dtype=np.float32)
    exc[:min(n, L)] = e2[:min(n, L)]
    y = I.ks_string(f, n, t60, exc, s)
    tt = I._t(n)
    pk = float(p.get("pick", 0.4))
    if pk > 0:
        y = y + I.bp(I.noise(n), 1500, 6000) * np.exp(-tt / 0.006) * 0.15 * pk * vel
    h = I._n(dur)
    if h < n:
        y[h:] *= np.exp(-np.arange(n - h) / I._n(max(rel / 4, 0.002)))
    return (y * vel * 0.6).astype(np.float32)


_ARCH = {}


def archtop_body(p, x):
    """POST for `archtop`: a modal body for a carved, f-hole archtop [H: no published archtop modal survey was found;
    the air mode near 100 Hz and top modes ~200-500 Hz follow the flat-top guitar (Fletcher & Rossing 1998 ch. 9),
    with the archtop's weaker lows and strong, quickly falling mids]. mic 0-1 darker to brighter."""
    mic = float(p.get("mic", 0.4))
    key = round(mic, 3)
    if key not in _ARCH:
        rng = np.random.default_rng(311)
        n = int(0.25 * SR)
        t = np.arange(n) / SR
        modes = [(108, -4 + 2 * mic, 12), (210, 0, 16), (290, -1, 18), (420, -2, 22), (560, -4, 26), (780, -6, 30)]
        fr = 850.0
        while fr < 7000:
            fr *= 2 ** rng.uniform(0.06, 0.14)
            lvl = -10 + rng.normal(0, 3) - 9 * max(0.0, np.log2(fr / 2200)) + 2 * mic * (fr > 1500)
            modes.append((fr, lvl, rng.uniform(20, 40)))
        ir = np.zeros(n)
        for f_, lv, q in modes:
            ir += 10 ** (lv / 20) * np.exp(-np.pi * f_ * t / q) * np.sin(2 * np.pi * f_ * t + rng.uniform(0, 6.28))
        ir[0] += 0.4
        ir /= np.sqrt((ir ** 2).sum()) * 4
        _ARCH[key] = ir.astype(np.float32)
    y = signal.oaconvolve(x, _ARCH[key])[:len(x)]
    y = signal.sosfilt(_sos("high", 90), y)
    y = signal.sosfilt(_sos("low", 7000 + 3000 * mic), y)
    return y.astype(np.float32)
