"""Beat studio: renders project.json into a mixed, mastered beat.

  python3 studio.py render [project.json]          render the whole beat (writes renders/vNNN.*)
  python3 studio.py render sessions/NNN-name       a v2 session: its layers (project/<layer>.json) merged, then rendered
  python3 studio.py render project.json --solo T   render only track T (and its sends)
  python3 studio.py listen                         ears on the latest render (overview)
  python3 studio.py listen --bars 17-24            zoom into a bar range (hi-res + timing roll)
  python3 studio.py listen --section hook1         zoom into a section
  python3 studio.py listen --mono / --lowpass      the 'squint' checks
  python3 studio.py listen --clarity [--section S] --genre G   stems: layer census, masking, EQ map (engine/clarity.py)
  python3 studio.py listen --seams / --coherence   form: section seams, the through-line (engine/seams.py)
  python3 studio.py listen --tension --events --loops --ring   the ride: tension, events, loops, ringing (engine/tension.py)
  python3 studio.py listen --intonation [--tracks a,b]   every pitched stem's notes in cents, by YIN (engine/intonation.py)
"""
import sys, os, json, time, glob, re, argparse, hashlib
import numpy as np
import soundfile as sf
import pedalboard as pb
import pyloudnorm as pyln

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import instruments as I
import oversample as OS  # every waveshaper runs oversampled (engine/oversample.py)
from hand import Hand, midi_to_hz

SR = I.SR
WORK = os.environ.get("BEAT_DIR", os.getcwd())
RENDERS = os.path.join(WORK, "renders")

DRUM_TYPES = set(I.DRUMS)
BANK_TYPES = {"bank", "bankkit"}  # the instrument bank (engine/bank.py): sampled instruments through sfizz / FluidSynth
DRUM_TYPES.add("bankkit")         # a bank kit piece takes step strings like any drum
DEFAULT_GAIN = {"kokle": -7, "dudas": -13, "tridksnis": -12, "trembita": -9, "lira": -11, "cimbalom": -8, "fiddle": -9, "nai": -10, "darbuka": -6, "oud": -6, "ney": -10, "kick": -1, "snare": -4, "clap": -5, "hat": -13, "openhat": -15, "rim": -8, "shaker": -16,
                "snap": -8, "tom": -6, "crash": -14, "cowbell": -14, "808": -2, "bass": -4, "lead": -12,
                "ep": -9, "piano": -8, "pad": -14, "strings": -13, "choir": -14, "bell": -14, "musicbox": -12,
                "pluck": -10, "organ": -14, "sine": -10, "vinyl": -6, "tape": -6, "rain": -10}
DEFAULT_GAIN.update({"supersaw": -12, "trancebass": -6, "clubkick": -1, "kitkick": -2, "kitsnare": -2, "kittom": -6,
                     "kithat": -15, "kitride": -17, "kitcrash": -16, "eguitar": -11, "cleanguitar": -11, "ebass": -6,
                     "vox": -9})
DEFAULT_GAIN.update({"handclap": -5})
DEFAULT_GAIN.update({"bank": 0, "bankkit": 0})  # bank levels live in each definition's preset gain_db
DEFAULT_GAIN.update({"vox2": -9})
DEFAULT_GAIN.update({"violin": -8, "acguitar": -7, "toba": -4})
DEFAULT_GAIN.update({"celesta": -12, "glockenspiel": -12, "cello": -12, "viola": -10, "strings_section": -17,
                     "vibraphone": -14})
DEFAULT_GAIN.update({"polysynth": -12, "sub": -4, "kicksub": -1, "kickpunch": -8, "kickclick": -6, "metalhat": -13,
                     "air": -20})
DEFAULT_GAIN.update({"acid": -6, "snare909": -1, "clap909": -7, "ride909": -19})
DEFAULT_GAIN.update({"fmgrowl": -10, "wavetable": -10, "sampler": 0})
DEFAULT_GAIN.update({"kick909": -1, "hat909": -12, "openhat909": -14, "tom909": -6, "rim909": -9, "conga": -7,
                     "bongo": -8})  # engine/techno.py
DEFAULT_GAIN.update({"brass": -12, "woodwind": -10, "timpani": -6, "bassdrum": -6, "taiko": -5, "suscymbal": -16,
                     "braam": -9, "impact": -4, "whoosh": -14, "shepard": -14, "vox2choir": -10, "accordion": -9})
# bass-music voices and fx (engine/bass.py, engine/bassfx.py; docs/MANUAL.md "Bass music")
BASS_TONAL = ("fmgrowl", "wavetable", "sampler")
# orchestral and trailer voices (engine/orchestra.py; docs/MANUAL.md "Orchestra and trailer"): they read the note's
# articulations ("/stab", "/sfz", "/swell", "/rip", "/fall", "/roll", "/cresc", "/dim")
ORCH_TONAL = ("brass", "woodwind", "timpani", "suscymbal", "braam", "whoosh", "shepard", "accordion")
# jazz rhythm section (engine/jazz.py; docs/MANUAL.md "Jazz, fitted"): the tonal voices read articulations ("/x",
# "/sl") and slide on "~"; brushes reads the tempo (a sweep's length in beats)
JAZZ_TONAL = ("upright", "archtop")
JAZZ_DRUMS = ("brushes",)
DEFAULT_GAIN.update({"upright": -9, "archtop": 0, "jazzride": -8, "jazzhat": -10, "jazzsnare": -8, "brushes": -2,
                     "jazzkick": -14, "jazztom": -9})  # a trio balance at default levels [H]
# brushes by stroke, from engine version 3 (MANUAL "engine"): the struck brush at the sweep's -2 played 17 dB over it by
# the loudest 50 ms at one velocity (036 G3: 12.5-15.2 dB by section stem); at -16 a tap sits about 3 dB over it [H]
BRUSH_GAIN = {"sweep": -2, "tap": -16, "slap": -16}
DEFAULT_GAIN["jazzpiano"] = -3  # engine/jazz.py: the acoustic piano fitted to the Iowa piano; level with `piano` at vel 0.6 [H]
DEFAULT_GAIN["sax"] = -6  # engine/sax.py: the solo saxophone; level with `jazzpiano` at vel 0.6 [H]
BASS_FX = ("multiband", "fold", "asym", "hardclip", "comb", "flanger", "resonator", "autofilter", "autopan", "vowel",
           "vocoder")

# Opt-in production features (stacks, buses, returns, role EQ, ott/dyneq/clip/mseq, correlated humanizing) live in
# engine/mixbus.py; _CTX carries the render's events and genre to the fx that need them (dyneq, role EQ).
import mixbus as MB  # noqa: E402
import stemcache as SC  # noqa: E402
_CTX = {"events": {}, "genre": None}


# ------------------------------------------------------------------ helpers

def db(x):
    return 10 ** (x / 20)


def pan_stereo(mono, pan):
    pan = float(np.clip(pan, -1, 1))
    a = (pan + 1) * np.pi / 4
    return np.stack([mono * np.cos(a), mono * np.sin(a)]) * np.sqrt(2)


def widen(st, width):
    if width <= 0:
        return st
    d = int(0.011 * SR)
    mid = (st[0] + st[1]) / 2
    side = (st[0] - st[1]) / 2
    delayed = np.concatenate([np.zeros(d, dtype=np.float32), mid[:-d]])
    side = side + (mid - delayed) * 0.5 * width
    return np.stack([mid + side, mid - side])


def wow_flutter(st, amount):
    n = st.shape[1]
    t = np.arange(n) / SR
    d = (0.0015 * amount * np.sin(2 * np.pi * 0.45 * t) + 0.0003 * amount * np.sin(2 * np.pi * 6.3 * t)) * SR
    idx = np.clip(np.arange(n) - d - 0.002 * SR * amount, 0, n - 1)
    return np.stack([np.interp(idx, np.arange(n), ch) for ch in st]).astype(np.float32)


def gate_curve(n, bpm, pattern, bars=1, depth=1.0, duty=0.8, smooth_ms=3.0):
    """Trance gate: a step pattern repeating from bar 1 (string length / bars = grid, like drum steps).
    Open steps (x, X, o, digits = level) stay open for `duty` of the step, then close to 1 - depth."""
    s = re.sub(r"[\s|]", "", pattern)
    steps = len(s)
    bar_n = 4 * 60.0 / bpm * SR
    step_n = bar_n * bars / steps
    lv = np.array([0.0 if c in ".-_" else {"X": 1.0, "x": 1.0, "o": 0.55, "g": 0.35}.get(c, int(c) / 9 if c.isdigit() else 1.0)
                   for c in s])
    pos = np.arange(n) / step_n
    k = np.floor(pos).astype(np.int64)
    frac = pos - k
    level = lv[k % steps] * (frac < duty)
    g = (1 - depth) + depth * level
    w = max(1, int(smooth_ms / 1000 * SR))
    if w > 1:
        from scipy.ndimage import uniform_filter1d
        g = uniform_filter1d(g, w)
    return g.astype(np.float32)


def room_fx(st, size=0.3, mix=0.25, damp=0.5):
    """Small-room ambience: early reflections (multi-tap, filtered) plus a short tail. For acoustic drums."""
    taps = [(0.0071, 0.55, -0.3), (0.0113, 0.45, 0.35), (0.0167, 0.38, -0.5), (0.0229, 0.3, 0.55), (0.0311, 0.24, -0.15),
            (0.0397, 0.18, 0.25)]
    n = st.shape[1]
    mono = st.mean(0)
    er = np.zeros((2, n), dtype=np.float32)
    k = 0.5 + 1.2 * size
    for d, g, pan in taps:
        i = int(d * k * SR)
        if i >= n:
            continue
        er[0, i:] += mono[:n - i] * g * (1 - pan) * 0.7
        er[1, i:] += mono[:n - i] * g * (1 + pan) * 0.7
    er = pb.Pedalboard([pb.HighpassFilter(150), pb.LowpassFilter(9000 - 5000 * damp)])(er, SR)
    tail = pb.Pedalboard([pb.Reverb(0.15 + 0.35 * size, damp, 1.0, 0.0, 1.0), pb.HighpassFilter(200)])(st, SR)
    wet = er + tail * 0.6
    return (st * (1 - mix * 0.5) + wet * mix).astype(np.float32)


def apply_fx(st, fx_list, bpm, owner=None):
    """st: (2, n) float32. fx_list: list of dicts. owner: the track, layer ("track.layer") or bus whose chain this
    is (section automation of the shimmer / granular / suppress fx looks it up)."""
    chain = []
    beat = 60.0 / bpm

    def flush(x):
        nonlocal chain
        if chain:
            x = pb.Pedalboard(chain)(x, SR)
            chain = []
        return x
    for fx in fx_list or []:
        k = fx["type"]
        if k in ("hpf", "lpf") and fx.get("slope"):  # steeper filters (opt-in; plain hpf/lpf stay first-order)
            st = MB.butter(flush(st), k, fx.get("hz", 120 if k == "hpf" else 5000), fx["slope"])
        elif k in ("shimmer", "granular", "suppress"):
            st = _space_fx(flush(st), fx, owner)
        elif k in BASS_FX:
            import bassfx as BFX
            st = BFX.apply(flush(st), fx, bpm, lambda x, fl: apply_fx(x, fl, bpm, owner))
        elif k in ("curve", "transient", "widen"):  # engine/dubstep2.py (2026-11-26, opt-in)
            import dubstep2 as D2
            st = D2.apply(flush(st), fx)
        elif k in ("ott", "dyneq", "clip", "mseq"):
            st = flush(st)
            if k == "ott":
                st = MB.ott(st, fx)
            elif k == "dyneq":
                st = MB.dyneq(st, fx, _CTX["events"])
            elif k == "clip":
                st = MB.clip(st, fx)
            else:
                st = MB.mseq(st, fx, lambda x, fl: apply_fx(x, fl, bpm))
        elif k == "hpf":
            chain.append(pb.HighpassFilter(fx.get("hz", 120)))
        elif k == "lpf":
            chain.append(pb.LowpassFilter(fx.get("hz", 5000)))
        elif k == "eq":
            chain.append(pb.PeakFilter(fx["hz"], fx.get("gain_db", 0), fx.get("q", 1.0)))
        elif k == "lowshelf":
            chain.append(pb.LowShelfFilter(fx.get("hz", 200), fx.get("gain_db", 0)))
        elif k == "highshelf":
            chain.append(pb.HighShelfFilter(fx.get("hz", 6000), fx.get("gain_db", 0)))
        elif k == "comp":
            chain.append(pb.Compressor(fx.get("threshold_db", -18), fx.get("ratio", 4), fx.get("attack_ms", 10), fx.get("release_ms", 120)))
        elif k == "drive":  # pedalboard's Distortion is tanh(gain x); here the same curve, oversampled
            g = 10 ** (float(fx.get("db", 10)) / 20)
            x_in = flush(st)
            st = OS.tanh_gain(x_in, g)
            if fx.get("makeup") is not None:  # opt-in (retro 031 G13): without it the output is as before
                st = _drive_makeup(x_in, st, fx["makeup"])
        elif k == "velocity":  # a velocity-to-level map (retro 031 G19): opt-in, between a sustainer and a drive
            st = _velocity_map(flush(st), fx, owner)
        elif k == "bitcrush":
            chain.append(pb.Bitcrush(fx.get("bits", 10)))
        elif k == "chorus":
            chain.append(pb.Chorus(fx.get("rate", 0.8), fx.get("depth", 0.25), 7.0, 0.0, fx.get("mix", 0.5)))
        elif k == "phaser":
            chain.append(pb.Phaser(fx.get("rate", 0.5), fx.get("depth", 0.5), 1300, 0.0, fx.get("mix", 0.5)))
        elif k == "delay":
            chain.append(pb.Delay(fx.get("beats", 0.75) * beat, fx.get("feedback", 0.3), fx.get("mix", 0.25)))
        elif k == "reverb":
            chain.append(pb.Reverb(fx.get("size", 0.6), fx.get("damping", 0.5), fx.get("mix", 0.25), 1 - fx.get("mix", 0.25) * 0.5, 1.0))
        elif k == "gain":
            chain.append(pb.Gain(fx.get("db", 0)))
        elif k == "pitch":
            chain.append(pb.PitchShift(fx.get("semitones", 0)))
        elif k == "srr":
            chain.append(pb.Resample(fx.get("hz", 16000), pb.Resample.Quality.ZeroOrderHold))
        elif k == "ir":  # a sampled space or cabinet: convolution with a bank impulse response (engine/bank.py)
            st = flush(st)
            wet = _ir_wet(st, fx)
            m = float(fx.get("mix", 0.25))
            st = (st * (1 - m) + wet * m).astype(np.float32)
        elif k in ("gate", "room"):
            st = flush(st)
            if k == "gate":
                st = st * gate_curve(st.shape[1], bpm, fx.get("pattern", "x.x.x.x.x.x.x.x."), fx.get("bars", 1),
                                     fx.get("depth", 1.0), fx.get("duty", 0.8), fx.get("smooth_ms", 3.0))
            else:
                st = room_fx(st, fx.get("size", 0.3), fx.get("mix", 0.25), fx.get("damping", 0.5))
            st = st.astype(np.float32)
        elif k in ("lofi", "tremolo", "sat", "width"):
            st = flush(st)
            if k == "lofi":
                a = fx.get("amount", 0.5)
                st = wow_flutter(st, a)
                st = pb.Pedalboard([pb.LowpassFilter(14000 - 9000 * a), pb.HighpassFilter(40 + 80 * a),
                                    pb.Resample(int(32000 - 14000 * a))])(st, SR)
                st = OS.tanh_norm(st, 1 + a)
            elif k == "tremolo":
                t = np.arange(st.shape[1]) / SR
                rate = fx.get("rate", 4.0)
                dep = fx.get("depth", 0.3)
                st = st * np.stack([1 - dep * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)),
                                    1 - dep * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t + np.pi))])
            elif k == "sat":
                a = fx.get("amount", 0.3)
                st = OS.tanh_norm(st, 1 + 3 * a)
            elif k == "width":
                st = widen(st, fx.get("amount", 0.5))
            st = st.astype(np.float32)
        else:
            raise ValueError(f"unknown fx type '{k}'")
    return flush(st).astype(np.float32)


def _drive_makeup(x_in, y, makeup):
    """drive's make-up gain: "auto" scales the output to the input's RMS (over the whole signal, both channels), so
    the drive changes the tone and not the level at any `db`; a number is a fixed make-up in dB; null/absent: none."""
    if makeup == "auto":
        r_in = float(np.sqrt(np.mean(np.square(x_in, dtype=np.float64))))
        r_out = float(np.sqrt(np.mean(np.square(y, dtype=np.float64))))
        return (y * np.float32(r_in / r_out)).astype(np.float32) if r_in > 0 and r_out > 0 else y
    if isinstance(makeup, (int, float)) and not isinstance(makeup, bool):
        return (y * np.float32(db(float(makeup)))).astype(np.float32)
    raise ValueError(f'drive: "makeup" is "auto" or a number of dB, not {makeup!r}')


VELOCITY_RANGE_DB = 12.0  # the velocity map's default span from vel 0 to 1, in dB (hand-tuned)
VELOCITY_SMOOTH_MS = 5.0  # the level's move into each new note (hand-tuned: no click on a held note's tail)


def velocity_gain(events, n, range_db=VELOCITY_RANGE_DB, ref=1.0, smooth_ms=VELOCITY_SMOOTH_MS):
    """The velocity map's gain curve (dB, n samples): from each note's onset to the next one, range_db x (vel - ref)
    (notes starting within 30 ms are a chord: the loudest counts); the move into each note takes smooth_ms, ending
    on the onset; before the first note, the first note's level."""
    on = sorted((float(e["t"]), float(e.get("vel", 1.0))) for e in events)
    groups = []
    for t, v in on:
        if groups and t - groups[-1][0] < 0.03:
            groups[-1][1] = max(groups[-1][1], v)
        else:
            groups.append([t, v])
    if not groups:
        return np.zeros(n)
    sm = max(smooth_ms, 0.0) / 1000
    xs, ys = [], []
    for i, (t, v) in enumerate(groups):
        g = range_db * (v - ref)
        if i:
            xs.append(max(t - sm, xs[-1] + 1e-6))
            ys.append(ys[-1])
        xs.append(max(t, xs[-1] + 1e-6) if xs else t)
        ys.append(g)
    return np.interp(np.arange(n) / SR, xs, ys)


def _velocity_map(st, fx, owner):
    """fx `{"type": "velocity", "range_db": 12, "ref": 1.0, "smooth_ms": 5}`: the owner track's level follows its
    notes' velocities (velocity_gain). Put it after a sustainer (a hard `comp`) and before `drive`: the compressor
    evens the notes, this gives the touch back where the drive still hears it (retro 031 G19)."""
    evs = _CTX.get("events") or {}
    key = owner if owner in evs else str(owner or "").split(".")[0]
    if key not in evs:
        raise ValueError(f'fx velocity on "{owner}": only on a track (or a stack layer) that plays notes')
    g = velocity_gain(evs[key], st.shape[1], float(fx.get("range_db", VELOCITY_RANGE_DB)), float(fx.get("ref", 1.0)),
                      float(fx.get("smooth_ms", VELOCITY_SMOOTH_MS)))
    return (st * db(g)[None, :]).astype(np.float32)


def box_same_decim(a, w, step):
    """np.convolve(a, np.ones(w) / w, mode="same")[::step] from a cumulative sum: the same moving average at the
    decimated points only (speed pass 2026-11-26: the direct convolution was O(n x w) per track; the values agree to
    float rounding, about 1e-12 relative; used for meta and the ears, never for audio)."""
    a = np.asarray(a, dtype=np.float64)
    n = len(a)
    if n < w:
        return np.convolve(a, np.ones(w) / w, mode="same")[::step]
    c = np.concatenate([[0.0], np.cumsum(a)])
    i = np.arange(0, n, step)
    hi = np.minimum(i + (w - 1) // 2, n - 1)
    lo = np.maximum(i + (w - 1) // 2 - w + 1, 0)
    return (c[hi + 1] - c[lo]) / w


_K_SOS = None


def _k_sos():
    """The BS.1770 K-weighting (pyloudnorm's high shelf and high pass at SR) as one second-order-sections array."""
    global _K_SOS
    if _K_SOS is None:
        m = pyln.Meter(SR)
        _K_SOS = np.array([np.concatenate([f.b * f.passband_gain, f.a]) for f in m._filters.values()])
    return _K_SOS


def _g4(env):
    """An envelope as a list of 4-significant-digit floats (0.03 dB at worst: the meta stays small)."""
    return [float(f"{v:.4g}") for v in env]


class StemMeter:
    """What the render's meta keeps of each signal that reaches the mix (meta and the ears only, never audio):
    `stems_rms` (tracks: RMS of the mono fold per 2205 samples, as before), `buses_rms` and `returns_rms` (the same for
    each bus after its processing and each return as it enters the mix, after the arrangement's `silence` exits),
    `k_rms` {tracks, buses, returns}: the K-weighted (BS.1770) envelope, sqrt of the channels' summed mean square per
    2205 samples (the square is a block's z of BS.1770, ready for gated loudness), and `peaks_db` {tracks, buses,
    returns}: each signal's unclipped sample peak in dBFS (floats never clip inside the engine)."""

    def __init__(self, total_n):
        self.total_n = total_n
        self.rms = {"tracks": {}, "buses": {}, "returns": {}}
        self.k = {"tracks": {}, "buses": {}, "returns": {}}
        self.peaks = {"tracks": {}, "buses": {}, "returns": {}}
        self.gate = None
        self.cache = None  # a stemcache.StemCache: the envelopes of a signal measured before are read back

    def add(self, kind, name, st, gate=False):
        from scipy import signal as _sg
        pk = float(np.abs(st).max()) if st.size else 0.0
        self.peaks[kind][name] = round(float(20 * np.log10(pk)), 2) if pk > 0 else None
        g = self.gate if gate else None
        x = st if g is None else st * g[None, :st.shape[1]]
        key = None
        if self.cache is not None:  # the envelopes depend on the samples alone: keyed on their hash
            x = np.ascontiguousarray(x)
            key = SC.digest("meter", hashlib.sha256(x.view(np.uint8)).hexdigest(), x.shape, str(x.dtype))
            hit = self.cache.get(key)
            if hit is not None:
                self.rms[kind][name], self.k[kind][name] = hit[1]["rms"], hit[1]["k"]
                return
        self.rms[kind][name] = _g4(np.sqrt(np.maximum(box_same_decim(x.mean(0) ** 2, 2205, 2205), 0.0)))
        z = sum(_sg.sosfilt(_k_sos(), x[c].astype(np.float64)) ** 2 for c in range(x.shape[0]))
        self.k[kind][name] = _g4(np.sqrt(np.maximum(box_same_decim(z, 2205, 2205), 0.0)))
        if key is not None:
            self.cache.put(key, {}, {"rms": self.rms[kind][name], "k": self.k[kind][name]})

    def meta(self):
        return dict(buses_rms=self.rms["buses"], returns_rms=self.rms["returns"], k_rms=self.k, peaks_db=self.peaks)


def silence_gate(P, sec_by_name, total_n, beat, window):
    """The gain curve of the arrangement's `silence` exits (the whole-mix move at the end of render), or None."""
    ranges = []
    for sec in P["arrangement"]:
        S = sec_by_name[sec["name"]]
        b = int(S["end"] * SR)
        if window and (b <= 0 or b > total_n):
            continue
        sl = (sec.get("exit") or {}).get("silence")
        if sl:
            ranges.append((b - int(sl * S.get("beat_end", beat) * SR), b))
    return fade_gate(total_n, ranges) if ranges else None


def fade_gate(n, ranges, fade=0.012):
    """Gain curve that is 0 inside ranges (sample tuples), with short fades."""
    g = np.ones(n, dtype=np.float32)
    f = int(fade * SR)
    for a, b in ranges:
        a, b = max(0, a), min(n, b)
        if b <= a:
            continue
        g[a:b] = 0
        lo = max(0, a - f)
        g[lo:a] = np.minimum(g[lo:a], np.linspace(1, 0, a - lo))
        hi = min(n, b + f // 3)
        g[b:hi] = np.minimum(g[b:hi], np.linspace(0, 1, hi - b))
    return g


def _ramp_pts(v):
    """A track's section `lpf` / `hpf` / `gain_db` value as its list of points: a number, [from, to] or [a, b, c, ...];
    a trailing "log" (the form inst/fx automation takes) is accepted and dropped: these sweeps are always geometric."""
    if not isinstance(v, list):
        return [v, v]
    pts = [float(x) for x in (v[:-1] if v and v[-1] == "log" else v)]
    if not pts:
        raise ValueError(f"section auto: empty ramp {v!r}")
    return pts * 2 if len(pts) == 1 else pts


def _sweep(fn, st, a, b, pts, lo):
    """block_lpf / block_hpf through evenly spaced points (two points: one sweep, exactly as before)."""
    pts = [max(p, lo) for p in pts]
    k = len(pts) - 1
    for i in range(k):
        st = fn(st, a + (b - a) * i // k, a + (b - a) * (i + 1) // k, pts[i], pts[i + 1])
    return st


def block_lpf(st, a, b, f0, f1):
    """Sweep a low-pass from f0 to f1 over samples [a,b) (in place)."""
    from scipy import signal
    a, b = max(0, a), min(st.shape[1], b)
    B = 1024
    zis = [np.zeros((1, 2)), np.zeros((1, 2))]
    for s in range(a, b, B):
        fr = f0 * (f1 / f0) ** ((s - a) / max(b - a, 1))
        sos = signal.butter(2, min(max(fr, 30), SR * 0.45), btype="low", fs=SR, output="sos")
        e = min(s + B, b)
        for c in range(2):
            y, zis[c] = signal.sosfilt(sos, st[c, s:e], zi=zis[c])
            st[c, s:e] = y
    return st


def block_hpf(st, a, b, f0, f1):
    """Sweep a high-pass from f0 to f1 over samples [a,b) (in place). Trance builds thin the music out this way."""
    from scipy import signal
    a, b = max(0, a), min(st.shape[1], b)
    B = 1024
    zis = [np.zeros((1, 2)), np.zeros((1, 2))]
    for s in range(a, b, B):
        fr = f0 * (f1 / f0) ** ((s - a) / max(b - a, 1))
        sos = signal.butter(2, min(max(fr, 10), SR * 0.45), btype="high", fs=SR, output="sos")
        e = min(s + B, b)
        for c in range(2):
            y, zis[c] = signal.sosfilt(sos, st[c, s:e], zi=zis[c])
            st[c, s:e] = y
    return st


def limit(x, ceiling_db=-1.0, look=0.004, release=0.09):
    """Look-ahead peak limiter with smooth release. x: (2, n)."""
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    c = db(ceiling_db)
    peak = np.abs(x).max(0)
    need = np.minimum(1.0, c / (peak + 1e-9))
    w = max(1, int(look * SR))
    g = minimum_filter1d(need, size=2 * w + 1)
    # release: let gain recover slowly (computed on a decimated grid)
    D = 32
    gd = g[::D].copy()
    a = np.exp(-D / (release * SR))
    cur = 1.0
    for i in range(len(gd)):
        v = gd[i]
        cur = v if v < cur else v + (cur - v) * a
        gd[i] = cur
    g2 = np.repeat(gd, D)[:len(g)]
    g2 = np.minimum(g2, g)
    g2 = uniform_filter1d(g2, size=w)
    y = x * g2
    return np.clip(y, -c, c).astype(np.float32)


def quick_sat(mix, ms):
    """The quick master's tape (wow and flutter, then tanh) and saturation; both shapers oversampled (engine/oversample.py)."""
    if ms.get("tape", 0):
        mix = wow_flutter(mix, ms["tape"] * 0.5)
        mix = OS.tanh_norm(mix, 1 + ms["tape"])
    if ms.get("sat", 0.15):
        a = ms.get("sat", 0.15)
        mix = OS.tanh_norm(mix, 1 + 2 * a).astype(np.float32)
    return mix


def quick_dynamics(P):
    """The dynamics path of the quick master (the one `render` puts on every render): "contour" or "normal".
    `master.dynamics` in the project names it; without it a project on engine 2 or later (brief "engine", MANUAL
    "engine") follows its genre's release master (engine/genres.json `master.dynamics`, through the mix layer's
    `genre`), and a project on engine 1 keeps the plain chain it was made with (retro 030 G14)."""
    d = (P.get("master") or {}).get("dynamics")
    if d is None and int(P.get("engine") or 1) >= 2 and P.get("genre"):
        import master as _m
        g = _m.load_genres().get(P["genre"])
        d = ((g or {}).get("master") or {}).get("dynamics")
    return "contour" if d == "contour" else "normal"


def master_quick(mix, ms, tail, solo=False, dynamics="normal", premaster=None):
    """The quick master: high-pass, glue, tape and saturation, the end fade, then the gain to `ms["lufs"]` through the
    limiter. On dynamics "contour" (retro 030 G14) a slow gain then puts each moment's short-term loudness back where
    the premaster had it, as the release master's contour path does (master.py `_restore_contour`, the same window,
    gate and +-6 dB range), solved through the limiter; a solo render keeps its real level and the plain chain."""
    chain = [pb.HighpassFilter(25)]
    if ms.get("glue", True):
        chain.append(pb.Compressor(ms.get("glue_threshold_db", -14), 2.0, 25, 200))
    mix = pb.Pedalboard(chain)(mix, SR)
    mix = quick_sat(mix, ms)
    # end fade
    fo = int(min(tail, 2.5) * SR)
    mix[:, -fo:] *= np.linspace(1, 0, fo) ** 2
    meter = pyln.Meter(SR)
    target = ms.get("lufs", -10.5)
    src = mix.copy()
    L0 = meter.integrated_loudness(src.T)
    if np.isfinite(L0) and not solo:  # solo renders keep their real level so tracks can be compared
        g = target - L0
        for _ in range(4):
            mix = limit(src * db(g), -1.0)
            L = meter.integrated_loudness(mix.T)
            if abs(L - target) < 0.3:
                break
            g += target - L
    if dynamics == "contour" and premaster is not None and not solo and np.isfinite(L0):
        mix = _quick_contour(mix, premaster, fo, meter)
    return mix


# The quick master's contour (retro 030 G14): the largest cut it makes, in dB. The release master's +-6 dB
# (master.CONTOUR_MAX_DB) acts before a clipper and limiter that give back little; this cut acts after the limiter, where
# a plain chain at the quick master's loudness lifted a quiet intro by up to 7.5 LU on a 7 LU form (the test fixture).
# Hand-tuned [H].
QUICK_CONTOUR_MAX_DB = 12.0


def _quick_contour(y, premaster, fo, meter):
    """The quick master's contour (retro 030 G14): the release master's correction loop (master.py
    `_restore_contour`: 3 s K-weighted short-term envelope, the 20 LU gate, the update smoothed over the window) on
    the limited quick master. The reference is the premaster's envelope with the same end fade. A limiter cannot lift,
    so the gain only lowers, after the limiter, measured from the moment the chain lifted least: the loud sections
    keep the quick master's level, the quieter ones go back down to where the premaster had them, and the track lands
    under `lufs` by what the plain chain had borrowed from the form."""
    import master as _m
    from scipy.ndimage import uniform_filter1d
    pre = premaster.astype(np.float64).copy()
    pre[:, -fo:] *= np.linspace(1, 0, fo) ** 2
    ref = _m._st_env(pre, meter)
    gate = ref > ref.max() - _m.CONTOUR_GATE_LU
    corr = np.zeros(len(ref))
    w = int(_m.CONTOUR_WIN_S / _m.CONTOUR_HOP_S)
    gf = gate.astype(float)
    out = y
    for _ in range(_m.CONTOUR_RUNS):
        e = _m._st_env(out, meter)[:len(ref)]
        d = np.zeros(len(ref))
        d[:len(e)] = e - ref[:len(e)]
        d -= d[gate].min()
        d = np.where(gate, d, 0.0)
        if d.max() <= 0.5:
            break
        upd = uniform_filter1d(d * gf, w, mode="nearest") / np.maximum(uniform_filter1d(gf, w, mode="nearest"), 1e-3)
        corr = np.clip(corr - np.where(gate, upd, 0.0), -QUICK_CONTOUR_MAX_DB, 0.0)
        out = (y * _m._contour_gain(corr, y.shape[1])).astype(np.float32)
    return out


def tapestop(mix, a, b):
    """Slow playback to a halt over [a, b); silence after until b."""
    n = b - a
    if n <= 10:
        return mix
    r = np.linspace(1, 0, n) ** 1.3
    pos = a + np.cumsum(r)
    for c in range(2):
        mix[c, a:b] = np.interp(pos, np.arange(mix.shape[1]), mix[c])
    return mix


def brake(mix, a, b, curve=1.3, level=0.5, fade_ms=12.0):
    """The dict form of exit `tapestop` (since 2026-11-27): the playback slows to a halt over [a, b), its level
    falling with the speed (a tape head's output follows the tape's speed: gain = speed ** `level`, 0 keeps the
    level), faded out over the last `fade_ms` so the halt never holds a DC value; nothing after b is touched, so
    a `hold` window before the section end plays whatever the project leaves there (cut tracks are silent)."""
    n = b - a
    if n <= 10:
        return mix
    r = np.linspace(1, 0, n) ** curve
    pos = a + np.cumsum(r)
    g = r ** level if level else np.ones(n)
    f = min(n, int(fade_ms / 1000 * SR))
    if f > 1:
        g[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
    for c in range(2):
        mix[c, a:b] = np.interp(pos, np.arange(mix.shape[1]), mix[c]) * g
    return mix


# ------------------------------------------------------------------ render

# Random streams. By default (every project made before 2026-11-25) the hand draws its humanizing from one generator
# seeded by the project seed, and every instrument draws from the shared module generator instruments.RNG, in the
# order tracks are scheduled and rendered: adding, removing or reordering a track shifts the random phases, timing
# and velocities of the others. A project with "seeds": "per-track" gives every track its own streams, seeded from
# the project seed and the track's name (the hand's and the instruments'), plus one for the transition fx bus, so a
# track renders the same whatever else is in the project. Opt-in, so every published project renders bit for bit
# as before.
def per_track_seeds(P):
    mode = P.get("seeds", "shared")
    if mode not in ("shared", "per-track"):
        raise ValueError(f'"seeds" must be "shared" (default) or "per-track", not {mode!r}')
    return mode == "per-track"


def track_rng(P, name, stream):
    """The generator of one track's stream (0 = the hand's, 1 = the instruments'), in per-track seed mode."""
    import zlib
    return np.random.default_rng([int(P.get("seed", 1)) & 0xFFFFFFFF, zlib.crc32(name.encode("utf-8")), stream])


def schedule(P, hand):
    """Expand arrangement into per-track event lists + section map."""
    tracks = P["tracks"]
    patterns = P["patterns"]
    per_track = per_track_seeds(P)
    shared_rng, rngs = hand.rng, {}

    def use(tname):  # per-track seeds: the hand draws from this track's own stream
        if per_track:
            if tname not in rngs:
                rngs[tname] = track_rng(P, tname, 0)
            hand.rng = rngs[tname]
    bar = hand.bar_sec()
    events = {k: [] for k in tracks}
    holds = {k: [] for k in tracks}  # texture on-ranges (sec)
    sections = []
    chord_state = {}
    t = 0.0
    bar_i = 0
    for sec in P["arrangement"]:
        bars = sec["bars"]
        s0 = t
        sections.append(dict(name=sec["name"], start=s0, end=s0 + bars * bar, bar0=bar_i + 1, bars=bars))
        fills = sec.get("fill") or {}
        fill_pat = patterns.get(fills["pattern"]) if isinstance(fills, dict) and fills.get("pattern") else None
        fill_bars = (fill_pat or {}).get("bars", 1)
        play_as = sec.get("play_as") or {}   # pattern -> the copy this section plays (v2 section-scoped articulation)
        for pname in sec.get("play", []):
            if pname not in patterns:
                raise ValueError(f"section '{sec['name']}' plays unknown pattern '{pname}'")
            if play_as.get(pname) not in (None, pname):
                if play_as[pname] not in patterns:
                    raise ValueError(f"section '{sec['name']}': play_as {pname} -> unknown pattern '{play_as[pname]}'")
                pname = play_as[pname]
            pat = patterns[pname]
            pb_ = pat.get("bars", 1)
            reps = int(np.ceil(bars / pb_))
            ph = 0.0
            if pat.get("free"):  # free-running (engine/techno.py): the loop keeps the song's clock across sections
                import techno as TK
                ph = TK.free_phase(pat, bar_i)
                reps = int(np.ceil((bars + ph) / pb_))
            for r in range(reps):
                pstart_bar = r * pb_ - ph
                if pstart_bar >= bars:
                    break
                t0 = s0 + pstart_bar * bar
                for tname, part in pat.items():
                    if tname in ("bars", "free"):
                        continue
                    if tname not in tracks:
                        raise ValueError(f"pattern '{pname}' uses unknown track '{tname}'")
                    in_fill = fill_pat is not None and tname in fill_pat and pstart_bar + pb_ > bars - fill_bars
                    tr = tracks[tname]
                    use(tname)
                    typ = tr["inst"]["type"]
                    new = []
                    if typ in I.TEXTURES:
                        holds[tname].append((t0, t0 + min(pb_, bars - pstart_bar) * bar))
                        continue
                    if typ in DRUM_TYPES:
                        new = hand.drum_events(part, pb_, t0, tr)
                    elif isinstance(part, dict) and "chords" in part:
                        cs = chord_state.setdefault(tname, {})
                        new = hand.chord_events(part, pb_, t0, tr, cs)
                    else:
                        spec = part["notes"] if isinstance(part, dict) else part
                        new = hand.note_events(spec, t0, tr)
                    lim = s0 + bars * bar
                    if in_fill:
                        lim = min(lim, s0 + (bars - fill_bars) * bar)
                    if ph:
                        new = [e for e in new if e["t"] >= s0 - 1e-4]
                    events[tname] += [e for e in new if e["t"] < lim - 1e-4]
        if fill_pat is not None:
            t0 = s0 + (bars - fill_bars) * bar
            for tname, part in fill_pat.items():
                if tname in ("bars", "free"):
                    continue
                tr = tracks[tname]
                use(tname)
                typ = tr["inst"]["type"]
                if typ in DRUM_TYPES:
                    new = hand.drum_events(part, fill_bars, t0, tr)
                elif isinstance(part, dict) and "chords" in part:
                    new = hand.chord_events(part, fill_bars, t0, tr, chord_state.setdefault(tname, {}))
                else:
                    new = hand.note_events(part["notes"] if isinstance(part, dict) else part, t0, tr)
                events[tname] += new
        t += bars * bar
        bar_i += bars
    hand.rng = shared_rng
    if any(isinstance(tr.get("humanize"), dict) for tr in tracks.values()):  # opt-in correlated humanizing
        MB.apply_humanize(P, events, tracks, t, bar)
    if any(sec.get("bpm") for sec in P["arrangement"]):
        return _tempo_warp(P, hand, events, holds, sections, t)
    return events, holds, sections, t


def _tempo_warp(P, hand, events, holds, sections, total):
    """Per-section tempo: a section's "bpm" (a number, or [from, to] = a tempo ramp across the section, linear in
    beats) replaces the project bpm there. Events are scheduled on the project's grid first, then every time is
    mapped onto the real clock, so swing, humanizing, rolls and note lengths scale with the local tempo. Only runs
    when a section sets "bpm"; projects without it are untouched."""
    beat0 = 60.0 / P["bpm"]
    segs = []  # (nominal start, nominal end, real start, b0, b1, beats)
    real = 0.0
    for sec, S in zip(P["arrangement"], sections):
        b = sec.get("bpm") or P["bpm"]
        b0, b1 = (float(b[0]), float(b[-1])) if isinstance(b, (list, tuple)) else (float(b), float(b))
        U = S["bars"] * 4.0
        segs.append((S["start"], S["end"], real, b0, b1, U))
        real += _ramp_time(U, b0, b1, U)
    def W(t):
        for (a, e, r, b0, b1, U) in segs:
            if t < e or (a, e, r, b0, b1, U) == segs[-1]:
                if t < a and a == segs[0][0]:
                    return r + (t - a) / beat0 * 60.0 / b0
                u = (t - a) / beat0
                if u <= U:
                    return r + _ramp_time(u, b0, b1, U)
                return r + _ramp_time(U, b0, b1, U) + (u - U) * 60.0 / b1
        return t
    for name, evs in events.items():
        for ev in evs:
            t0 = ev["t"]
            ev["t"] = W(t0)
            if "dur" in ev:
                ev["dur"] = W(t0 + ev["dur"]) - ev["t"]
    for name in holds:
        holds[name] = [(W(a), W(b)) for a, b in holds[name]]
    for S, (a, e, r, b0, b1, U) in zip(sections, segs):
        S["start"], S["end"] = W(a), W(e)
        S["bpm"] = [b0, b1] if b0 != b1 else b0
        S["beat_start"], S["beat_end"] = 60.0 / b0, 60.0 / b1
    n16 = int(round(total / (beat0 / 4)))
    hand.grid16 = [round(W(k * beat0 / 4), 5) for k in range(n16 + 1)]
    return events, holds, sections, W(total)


def _ramp_time(u, b0, b1, U):
    """Seconds from the section start to beat u when the tempo moves linearly (in beats) from b0 to b1 over U beats."""
    if abs(b1 - b0) < 1e-9:
        return u * 60.0 / b0
    k = (b1 - b0) / U
    return 60.0 / k * np.log((b0 + k * u) / b0)


def _role_fx(tr, role=None):
    """The role EQ preset of a track or layer with `"eq"` ("auto" or a dict of overrides), from the project genre's
    map (engine/eqmaps.json via mixbus.role_eq). Nothing without "eq" (or with "eq": "none")."""
    spec = tr.get("eq")
    if not spec or spec == "none":
        return []
    role = role or tr.get("role")
    genre = (spec.get("genre") if isinstance(spec, dict) else None) or _CTX.get("genre")
    if not genre:
        _warn_once("eq-genre", 'warning: "eq": "auto" needs the project\'s "genre" (or "eq": {"genre": ...}); '
                   "role EQ presets skipped")
        return []
    fx = MB.role_eq(genre, role, spec)
    if not fx:
        _warn_once(f"eq-{genre}-{role}", f"warning: no EQ map entry for role '{role}' in genre '{genre}'")
    return fx


_WARNED = set()


def _warn_once(key, msg):
    if key not in _WARNED:
        _WARNED.add(key)
        print(msg, file=sys.stderr)


# ------------------------------------------------------------------ section automation of sounds (since 2026-11-25)
# A section's `auto` for a track can also move the instrument's own parameters (`"inst": {"<param or path>": value}`,
# read at each note's onset), the parameters of its shimmer, granular and suppress fx (`"fx": {"<fx id or type>":
# {...}}`, per sample), and a shimmer or granular return's (`"return:<name>": {...}`). Values: a number (held
# through the section), [from, to] (a ramp), [a, b, c, ...] (evenly spaced points), with "log" last for a geometric
# ramp. Only projects that use these keys reach this code (docs/MANUAL.md "SECTION", "Automating sounds").

def auto_value(v, x):
    """A section automation value at x (0-1 through the section)."""
    if not isinstance(v, list):
        return v
    log = bool(v) and v[-1] == "log"
    pts = [float(a) for a in (v[:-1] if log else v)]
    if len(pts) == 1:
        return pts[0]
    pos = min(max(float(x), 0.0), 1.0) * (len(pts) - 1)
    i = min(int(pos), len(pts) - 2)
    fr = pos - i
    a, b = pts[i], pts[i + 1]
    if log and a > 0 and b > 0:
        return a * (b / a) ** fr
    return a + (b - a) * fr


def auto_values(v, x):
    """auto_value for an array of positions."""
    x = np.clip(np.asarray(x, dtype=np.float64), 0.0, 1.0)
    if not isinstance(v, list):
        return np.full(len(x), float(v))
    log = bool(v) and v[-1] == "log"
    pts = np.array([float(a) for a in (v[:-1] if log else v)])
    if len(pts) == 1:
        return np.full(len(x), pts[0])
    grid = np.linspace(0, 1, len(pts))
    if log and np.all(pts > 0):
        return np.exp(np.interp(x, grid, np.log(pts)))
    return np.interp(x, grid, pts)


def _auto_index(P, sections):
    """Every instrument, fx and return automation of the project: {key: [(start s, end s, param, value), ...]}."""
    idx = {}
    for sec, S in zip(P["arrangement"], sections):
        for owner, au in (sec.get("auto") or {}).items():
            if not isinstance(au, dict):
                continue
            if owner.startswith("return:"):
                for k, v in au.items():
                    if k not in ("gain_db", "lpf", "hpf", "mute"):
                        idx.setdefault(("ret", owner[len("return:"):]), []).append((S["start"], S["end"], k, v))
                continue
            for path, v in (au.get("inst") or {}).items():
                idx.setdefault(("inst", owner), []).append((S["start"], S["end"], path, v))
            for fid, d in (au.get("fx") or {}).items():
                for k, v in (d or {}).items():
                    idx.setdefault(("fx", owner, fid), []).append((S["start"], S["end"], k, v))
    return idx


def _set_path(q, path, val):
    """Set q[a][b][c] for the path "a.b.c" (list items by index: "lfo.0.depth"); missing dict levels are made."""
    keys = str(path).split(".")
    cur = q
    for i, k in enumerate(keys):
        last = i == len(keys) - 1
        if isinstance(cur, list):
            j = int(k)
            if not 0 <= j < len(cur):
                raise ValueError(f'auto "inst": "{path}": item {j} does not exist (the list has {len(cur)})')
            if last:
                cur[j] = val
            else:
                cur = cur[j]
        else:
            if last:
                cur[k] = val
            else:
                if cur.get(k) is None:
                    cur[k] = {}
                cur = cur[k]


def _inst_at(p, owners, t):
    """The instrument params of one note at time t: p with every value a section around t automates (a copy), and a
    signature of the changes (for caches); p itself and () when nothing moves."""
    import copy
    idx = _CTX.get("auto") or {}
    q, sig = None, ()
    for ow in owners:
        for a, b, path, v in idx.get(("inst", ow), ()):
            if a - 0.03 <= t < b - 0.03:  # a note played up to 30 ms early (humanized, a chord's spread) is the next section's
                if q is None:
                    q = copy.deepcopy(p)
                val = auto_value(v, (t - a) / max(b - a, 1e-9))
                _set_path(q, path, val)
                sig += ((path, val if not isinstance(val, (list, dict)) else repr(val)),)
    return (q, sig) if q is not None else (p, ())


def _auto_curves(key, kind, cfg, n):
    """Per-sample curves of the automated parameters of one shimmer / granular / suppress fx or return: the section's
    value inside each section that names the parameter, the fx's own value (or its default) elsewhere."""
    import spacefx as SF
    out = {}
    ents = (_CTX.get("auto") or {}).get(key, ()) if key else ()
    for a, b, k, v in ents:
        if k not in out:
            base = cfg.get(k, SF.DEFAULTS[kind].get(k))
            if base is None or isinstance(base, (list, dict, str, bool)):
                raise ValueError(f'auto: "{k}" of a {kind} cannot be automated (numbers only: '
                                 f'{", ".join(sorted(SF.AUTOMATABLE[kind]))})')
            if k not in SF.AUTOMATABLE[kind]:
                raise ValueError(f'auto: "{k}" of a {kind} cannot be automated ({", ".join(sorted(SF.AUTOMATABLE[kind]))})')
            out[k] = np.full(n, float(base))
        i0, i1 = max(0, int(a * SR)), min(n, int(b * SR))
        if i1 > i0:
            out[k][i0:i1] = auto_values(v, (np.arange(i0, i1) - a * SR) / max((b - a) * SR, 1.0))
    return out


def _space_fx(st, fx, owner):
    """The shimmer, granular and suppress fx on a track, layer or bus (engine/spacefx.py)."""
    import spacefx as SF
    k = fx["type"]
    n = st.shape[1]
    cv = _auto_curves(("fx", owner, fx.get("id", k)), k, fx, n) if owner else {}
    if k == "suppress":
        return SF.suppress(st, fx, cv)
    if k == "shimmer":
        wet = SF.shimmer(MB.predelay(st, float(fx.get("predelay_ms", 0))), fx, cv)
        hp, lp = fx.get("hpf", 250), fx.get("lpf", 12000)
        if hp:
            wet = MB.butter(wet, "hpf", hp, 12)
        if lp:
            wet = MB.butter(wet, "lpf", lp, 12)
    else:
        wet = SF.granular(st, fx, cv, seed=_CTX.get("seed", 1), owner=owner or "fx", sections=_CTX.get("sections"))
    mix = cv["mix"] if "mix" in cv else float(fx.get("mix", SF.DEFAULTS[k]["mix"]))
    return (st * (1 - mix) + wet * mix).astype(np.float32)


def _return_moves(P, rn, wet, sec_by_name, n):
    """`"auto": {"return:<name>": {"gain_db": ..., "lpf": ..., "hpf": ..., "mute": ...}}` on a named return's output."""
    for sec in P["arrangement"]:
        au = (sec.get("auto") or {}).get(f"return:{rn}")
        if not au or not any(k in au for k in ("gain_db", "lpf", "hpf", "mute")):
            continue
        S = sec_by_name[sec["name"]]
        a, b = int(S["start"] * SR), int(S["end"] * SR)
        if b <= 0 or a >= n:
            continue
        wet = _window_auto(wet, au, a, b, n)
    return wet


def _sampler_source(name, p, bpm):
    """The audio a `sampler` plays: its `source` track rendered on its own (instrument, stack and fx; before its
    sidechain, section moves and sends), cut to `from_bar` (1-based) for `bars` bars. Rendered once per render and
    cached; the random streams of the other tracks are left exactly as they were (the source's own stream in
    per-track mode; the shared stream saved and restored otherwise). A sampler can play another sampler (serial
    resampling)."""
    C = _CTX.get("src_ctx")
    src = p.get("source")
    if not src or C is None or src not in C["P"]["tracks"]:
        raise ValueError(f"track '{name}': sampler needs \"source\": the name of another track")
    cache = _CTX.setdefault("sample_cache", {})
    if src not in cache:
        if src in C["resolving"] or src == name:
            raise ValueError(f"track '{name}': sampler source cycle through '{src}'")
        C["resolving"].add(src)
        P = C["P"]
        tail = 3.0
        n_full = int((C["total"] + tail) * SR)
        rng_obj = I.RNG
        state = I.RNG.bit_generator.state
        if C["per_track"]:
            I.RNG = track_rng(P, src, 1)
        try:
            cache[src] = render_track(src, P["tracks"][src], C["events"][src], C["holds"][src], n_full, P["bpm"])
        finally:
            I.RNG = rng_obj
            if not C["per_track"]:
                I.RNG.bit_generator.state = state
            C["resolving"].discard(src)
    full = cache[src]
    bar = 4 * 60.0 / bpm
    a = int(round((float(p.get("from_bar", 1)) - 1) * bar * SR))
    b = a + int(round(float(p.get("bars", 1)) * bar * SR))
    return np.ascontiguousarray(full[:, max(a, 0):max(b, 0)])


def _prev_pitch(sorted_evs, e):
    """The pitch a slid note comes from: the nearest note of the previous onset (chord) before it."""
    t = e["t"] - 0.03
    prev = [x for x in sorted_evs if x["t"] < t]
    if not prev:
        return None
    t1 = prev[-1]["t"]
    grp = [x["midi"] for x in prev if x["t"] > t1 - 0.03]
    return min(grp, key=lambda m: abs(m - e["midi"]))


def _layer_events(evs, L, parent_is_drum):
    """A stack layer's copy of the parent's events: `notes` all / lowest / highest (per chord), `offset_ms`, `vel`
    (a factor), and for a tonal layer under drum steps a fixed `note` held `len` 16ths."""
    from hand import note_to_midi
    out = [dict(e) for e in evs]
    sel = L.get("notes", "all")
    if sel in ("lowest", "highest") and out and "midi" in out[0]:
        out.sort(key=lambda e: e["t"])
        groups, cur = [], [out[0]]
        for e in out[1:]:
            if e["t"] - cur[0]["t"] < 0.03:  # a chord's notes (spread a few ms by the hand)
                cur.append(e)
            else:
                groups.append(cur)
                cur = [e]
        groups.append(cur)
        pick = min if sel == "lowest" else max
        out = [pick(g, key=lambda e: e["midi"]) for g in groups]
    off = float(L.get("offset_ms", 0)) / 1000
    vs = float(L.get("vel", 1.0))
    for e in out:
        e["t"] = e["t"] + off
        if "vel" in e:
            e["vel"] = float(np.clip(e["vel"] * vs, 0.03, 1.0))
        if parent_is_drum and "midi" not in e and L.get("note"):
            e["midi"] = note_to_midi(L["note"])
            e["dur"] = float(L.get("len", 2)) * 60.0 / _CTX["bpm"] / 4
            e["glide"] = False
    return out


def stack_type(tr):
    """How a stack's pattern is read: as its own `inst` if it has one, else as its first layer's instrument."""
    if tr.get("inst"):
        return tr["inst"]["type"]
    return tr["layers"][0]["inst"]["type"]


# ------------------------------------------------------------------ the stem cache (engine/stemcache.py, 2026-12-01)
# Keys on the stage's own data, plus the process state the engine's instruments carry from track to track: the
# shared random stream, the cymbal washes (instruments._wash keeps variants filled from that stream and rotates
# through them) and the acoustic guitar's named streams. The state each stage leaves is stored with its audio and
# put back on a hit, so every later track draws exactly what it draws in a fresh render.
_POST_KEYS = {"gain_db", "level_db", "pan", "width", "fx", "eq", "role", "send_reverb", "send_delay", "sends",
              "reverb_predelay_ms", "sidechain", "choke_by", "bus", "mute"}   # never read by the instrument stage
_TRACK_POST_KEYS = {"send_reverb", "send_delay", "sends", "reverb_predelay_ms", "sidechain", "choke_by", "bus",
                    "mute", "level_db"}  # read only by render() after the track (level_db: _track_cached, after it)
_ARR_SIG = {}


def _arr_sig(a):
    k = id(a)
    if k not in _ARR_SIG or _ARR_SIG[k][0] is not a:
        _ARR_SIG[k] = (a, hashlib.sha256(np.ascontiguousarray(a).view(np.uint8)).hexdigest())
    return _ARR_SIG[k][1]


def _state_key():
    """The carried state, as key material (the random streams' states, the washes' contents and positions)."""
    wash = {repr(k): (list(v) if k and k[0] == "_i" else [_arr_sig(a) for a in v]) for k, v in I._WASH.items()}
    ag = {repr(k): g.bit_generator.state for k, g in getattr(I, "_AG_RNG", {}).items()}
    key = [type(I.RNG.bit_generator).__name__, I.RNG.bit_generator.state, wash, ag]
    if I._HC_CALLS:  # the hand claps' call counts (only once a clap has played: other keys stay as they were)
        key.append(sorted((repr(k), v) for k, v in I._HC_CALLS.items()))
    return key


def _state_snap():
    return dict(wash={k: (len(v), v[0] if k and k[0] == "_i" else None) for k, v in I._WASH.items()},
                ag={k: g.bit_generator.state for k, g in getattr(I, "_AG_RNG", {}).items()},
                hc=dict(I._HC_CALLS), warned=set(_WARNED), hcw=set(getattr(I, "_HC_WARNED", ())))


def _state_delta(snap):
    """What a stage changed in the carried state (stored with its audio)."""
    wash = {}
    for k, v in I._WASH.items():
        if snap["wash"].get(k) != (len(v), v[0] if k and k[0] == "_i" else None):
            wash[k] = list(v)
    ag = {k: g.bit_generator.state for k, g in getattr(I, "_AG_RNG", {}).items()
          if snap["ag"].get(k) != g.bit_generator.state}
    hc = {k: v for k, v in I._HC_CALLS.items() if snap["hc"].get(k) != v}
    return dict(rng=I.RNG.bit_generator.state, wash=wash, ag=ag, hc=hc, warned=_WARNED - snap["warned"],
                hcw=set(getattr(I, "_HC_WARNED", ())) - snap["hcw"])


def _state_apply(d):
    I.RNG.bit_generator.state = d["rng"]
    for k, v in d["wash"].items():
        I._WASH[k] = list(v)
    for k, st in d["ag"].items():
        g = I._AG_RNG.get(k)
        if g is None:
            g = I._AG_RNG[k] = np.random.default_rng(int(k[1]))
        g.bit_generator.state = st
    I._HC_CALLS.update(d.get("hc") or {})
    _WARNED.update(d["warned"])
    if d["hcw"]:
        I._HC_WARNED.update(d["hcw"])


# ------------------------------------------------------------------ render state (2026-12-02)
# Every render starts from the state a fresh process starts from, so a render's audio never depends on what the same
# process rendered before it (a check run after another check, an invalidation run that runs fewer checks). Reset:
# the shared random stream (instruments.RNG, from its import seed), the state carried from track to track (the
# cymbal washes, the hand-clap call counts, the acoustic guitar's named streams) and the memo caches whose value is
# not a pure function of their key (keyed by a rounded value but computed from the exact one: the first caller in a
# process fixed the value). Caches keyed by everything they are computed from (wavetables, IRs from a seed, the
# 909/techno ROM sounds) stay: they are only faster.
_IMPURE_CACHES = (("instruments", "_AC_BODY"), ("jazz", "_PCACHE"), ("jazz", "_ARCH"), ("jazz", "_PROOM"),
                  ("orchestra", "_ENV_CACHE"), ("violin", "_BODY"))


def reset_render_state():
    """Put the process state every render reads back to a fresh process's (render() calls it first)."""
    I.RNG = np.random.default_rng(I.RNG_SEED)
    I._WASH.clear()
    I._HC_CALLS.clear()
    I._AG_RNG.clear()
    for mod, name in _IMPURE_CACHES:
        m = sys.modules.get(mod)
        if m is not None and hasattr(m, name):
            getattr(m, name).clear()


def _cached_stage(C, key, label, run):
    """run() -> (arrays, meta): from the cache on a hit (the carried state and the stage's prints restored),
    else run, stored (when it took at least C.min_sec: a cheap stage is not worth the disk) and returned."""
    import pickle
    hit = C.get(key, label)
    if hit is not None:
        arrays, meta = hit
        d = pickle.loads(arrays.pop("_state").tobytes())
        if "hc" in d:  # an entry stored before the clap counts were carried (2026-12-02) is run again
            _state_apply(d)
            SC.replay(meta.pop("_log", None))
            return arrays, meta
        if C.hits and C.hits[-1] == label:
            C.hits.pop()
            C.misses.append(label)
    snap = _state_snap()
    t0 = time.time()
    with SC.Capture() as cap:
        arrays, meta = run()
    if time.time() - t0 >= C.min_sec:
        state = np.frombuffer(pickle.dumps(_state_delta(snap), protocol=4), np.uint8)
        C.put(key, dict(arrays, _state=state), dict(meta, _log=cap.log))
    return arrays, meta


def _uses_sampler(tr):
    return any((i or {}).get("type") == "sampler"
               for i in [tr.get("inst")] + [L.get("inst") for L in tr.get("layers") or []])


def _sampler_sig(tr, depth=0):
    """Key material for what a track's `sampler`s play (since 2026-12-02 a sampler track is cached too): per source,
    the source's own track key when this render already made it (the loop's copy is what the sampler reads), else
    everything the sampler's on-demand render of it reads (its data, notes, holds, automation, bank files and, in
    turn, its own sources). None when a source cannot be keyed (a cycle, or one deeper than 8 hops: rendered)."""
    out = []
    P = (_CTX.get("src_ctx") or {}).get("P")
    if P is None or depth > 8:
        return None
    for i in [tr.get("inst")] + [L.get("inst") for L in tr.get("layers") or []]:
        if (i or {}).get("type") != "sampler":
            continue
        src = i.get("source")
        if src not in P["tracks"]:
            return None
        tk = (_CTX.get("track_keys") or {}).get(src)
        if tk is not None and src in (_CTX.get("sample_cache") or {}):
            out.append((src, "rendered", tk, P["tracks"][src].get("level_db")))
            continue
        C = _CTX["src_ctx"]
        str_ = P["tracks"][src]
        sub = _sampler_sig(str_, depth + 1) if _uses_sampler(str_) else []
        if sub is None:
            return None
        auto = {repr(k): v for k, v in (_CTX.get("auto") or {}).items()
                if k[0] in ("inst", "fx") and (k[1] == src or str(k[1]).startswith(src + "."))}
        out.append((src, "demand", str_, C["events"][src], C["holds"][src], C["total"], auto,
                    SC.bank_signature(str_, _CTX.get("genre")), sub))
    return out


def _hook_recorders(calls, forward):
    """Hooks that record every call (kind, args, array) and, with forward, pass it on to the render's own hooks."""
    out = {}
    for kind in ("layer_hook", "dry_hook"):
        real = _CTX.get(kind)
        if real is None:
            continue

        def rec(*a, _kind=kind, _real=real):
            calls.append((_kind, list(a[:-1]), a[-1]))
            if forward:
                _real(*a)
        out[kind] = rec
    return out


def _replay_hooks(calls):
    for kind, args, x in calls:
        h = _CTX.get(kind)
        if h is not None:
            h(*args, x)


def _track_cached(name, tr, evs, holds, total_n, P):
    """render_track through the stem cache (the whole track: instrument, layers, gain, pan, width, role EQ, fx; the
    track's `level_db` after the chain is applied to the cached signal, so a fader move reuses it). With the ears'
    hooks set (a layer hook on a stack, a dry hook on any track) the signals they were handed are stored with the
    track and handed again on a hit, so `listen --clarity` / `--intonation` after a mix change read the cache too."""
    C = _CTX.get("stem_cache")
    if C is None:
        return render_track(name, tr, evs, holds, total_n, P["bpm"])
    src = _sampler_sig(tr) if _uses_sampler(tr) else None
    if _uses_sampler(tr) and src is None:
        return render_track(name, tr, evs, holds, total_n, P["bpm"])
    hooked = bool(_CTX.get("dry_hook") or (tr.get("layers") and _CTX.get("layer_hook")))
    auto = {repr(k): v for k, v in (_CTX.get("auto") or {}).items()
            if k[0] in ("inst", "fx") and (k[1] == name or str(k[1]).startswith(name + "."))}
    trk = {k: v for k, v in tr.items() if k not in _TRACK_POST_KEYS}
    core = {k: v for k, v in tr.items() if k != "level_db"}
    dyn = _CTX.get("events") if '"dyneq"' in json.dumps(tr) else None  # a dynamic EQ keyed by other tracks' hits
    parts = ["track", name, trk, evs, holds, total_n, P["bpm"], SR, OS.factor(), auto, _CTX.get("sections"),
             _CTX.get("seed"), _CTX.get("genre"), per_track_seeds(P), dyn, _state_key(),
             SC.bank_signature(trk, _CTX.get("genre"))]
    if src:
        parts.append(["sampler", src])
    if hooked:  # the hooks' signals are stored too: another entry than the plain track's
        parts.append(["hooks", bool(_CTX.get("dry_hook")), bool(tr.get("layers") and _CTX.get("layer_hook"))])
    key = SC.digest(*parts)
    _CTX.setdefault("track_keys", {})[name] = key
    if not hooked:
        arrays, _ = _cached_stage(C, key, ("track", name),
                                  lambda: ({"st": render_track(name, core, evs, holds, total_n, P["bpm"])}, {}))
        return post_level(arrays["st"], tr)
    ran = []

    def run():
        calls = []
        saved = {k: _CTX.get(k) for k in ("layer_hook", "dry_hook")}
        _CTX.update(_hook_recorders(calls, forward=True))
        try:
            st = render_track(name, core, evs, holds, total_n, P["bpm"])
        finally:
            _CTX.update(saved)
        ran.append(1)
        arrays = {"st": st}
        for i, (_, _, x) in enumerate(calls):
            arrays[f"h{i}"] = x
        return arrays, {"hooks": [(k, a) for k, a, _ in calls]}
    arrays, meta = _cached_stage(C, key, ("track", name), run)
    if not ran:  # a hit: hand the hooks what a render would have
        _replay_hooks([(k, a, arrays[f"h{i}"]) for i, (k, a) in enumerate(meta.get("hooks") or [])])
    return post_level(arrays["st"], tr)


def render_stack(name, tr, evs, holds, total_n, bpm):
    """A track with `"layers"`: every layer plays the track's notes with its own instrument, octave, level, pan,
    width, role EQ and fx; the layers are summed into the stack's bus, which runs the track's own `fx`, `gain_db`
    (no per-type default: the layers carry those), `pan` (balance) and `width`. Sends, sidechain, choke and section
    automation then act on the bus like on any track."""
    parent_is_drum = stack_type(tr) in DRUM_TYPES
    acc = np.zeros((2, total_n), dtype=np.float32)
    for i, L in enumerate(tr["layers"]):
        if L.get("mute"):
            continue
        lname = L.get("name") or f"layer{i + 1}"
        inst = dict(L["inst"])
        semis = 12 * float(L.get("octave", 0)) + float(L.get("semi", 0))
        if semis:
            inst["transpose"] = inst.get("transpose", 0) + semis
        role = L.get("role")
        fx = _role_fx(dict(L, eq=L.get("eq", "auto")), role) if role else []
        ltr = {"inst": inst, "gain_db": L.get("gain_db", 0), "pan": L.get("pan", 0), "width": L.get("width", 0),
               "fx": fx + list(L.get("fx") or []), "_stack": name}
        if _CTX.get("layer_rng"):
            _CTX["layer_rng"](f"{name}.{lname}")
        x = render_track(f"{name}.{lname}", ltr, _layer_events(evs, L, parent_is_drum), holds, total_n, bpm)
        if _CTX.get("layer_hook"):
            _CTX["layer_hook"](name, lname, role, x)
        acc += x
    st = acc * np.float32(db(tr.get("gain_db", 0)))
    p = float(np.clip(tr.get("pan", 0), -1, 1))
    if p:
        a = (p + 1) * np.pi / 4
        st = (st * np.array([[np.cos(a)], [np.sin(a)]]) * np.sqrt(2)).astype(np.float32)
    if tr.get("width"):
        st = widen(st, tr["width"])
    return post_level(apply_fx(st, _role_fx(tr) + list(tr.get("fx") or []), bpm, owner=name), tr)


def default_gain(inst):
    """An instrument's default level in dB; `_engine` (put there by _engine_prepare) turns on version 3's."""
    if inst["type"] == "brushes" and inst.get("_engine", 1) >= 3:
        return BRUSH_GAIN.get(inst.get("stroke", "sweep"), BRUSH_GAIN["tap"])
    return DEFAULT_GAIN.get(inst["type"], -10)


def _hit_vel(vel, rr, engine):
    """The velocity a synthesized drum hit is rendered at (hits are cached by it): 24 steps, 12 for round-robin
    pieces. From engine 3 a hit under 0.25 takes steps of 0.01, never 0: in twelfths every hit from .042 to .125
    sounded as .083 and a softer one was silent (038 G3)."""
    if engine >= 3 and vel < 0.25:
        return max(round(vel * 100), 1) * 0.24  # in 24ths, as below
    return 2 * round(vel * 12) if rr > 1 else round(vel * 24)


def render_track(name, tr, evs, holds, total_n, bpm):
    if tr.get("layers"):
        return render_stack(name, tr, evs, holds, total_n, bpm)
    if tr.get("eq") and tr["eq"] != "none":
        tr = dict(tr, fx=_role_fx(tr) + list(tr.get("fx") or []))
    typ = tr["inst"]["type"]
    C = _CTX.get("stem_cache")
    if C is None or typ == "sampler":
        mono, st_buf, pfx = _inst_stage(name, tr, evs, holds, total_n, bpm)
    else:  # the instrument stage from the stem cache when nothing it reads has changed (engine/stemcache.py)
        owners = ([tr["_stack"]] if tr.get("_stack") else []) + [name]
        auto = {o: (_CTX.get("auto") or {}).get(("inst", o)) for o in owners}
        key = SC.digest("inst", name, {k: v for k, v in tr.items() if k not in _POST_KEYS}, evs, holds, total_n,
                        bpm, SR, OS.factor(), auto, _state_key(), SC.bank_signature(tr["inst"], _CTX.get("genre")))

        def run():
            mono, st_buf, pfx = _inst_stage(name, tr, evs, holds, total_n, bpm)
            return {"mono": mono if mono.any() else None, "st_buf": st_buf}, {"pfx": pfx}
        arrays, meta = _cached_stage(C, key, ("inst", name), run)
        mono = arrays["mono"] if arrays.get("mono") is not None else np.zeros(total_n, dtype=np.float32)
        st_buf, pfx = arrays.get("st_buf"), meta["pfx"]
    if pfx:  # the definition's processing preset runs before the role EQ and the track's own fx
        tr = dict(tr, fx=pfx + list(tr.get("fx") or []))
    gain = default_gain(tr["inst"]) + tr.get("gain_db", 0)
    st = pan_stereo(mono * db(gain), tr.get("pan", 0)).astype(np.float32)
    if st_buf is not None:  # stereo sources: pan acts as balance
        a = (float(np.clip(tr.get("pan", 0), -1, 1)) + 1) * np.pi / 4
        st = st + (st_buf * db(gain) * np.array([[np.cos(a)], [np.sin(a)]]) * np.sqrt(2)).astype(np.float32)
    if tr.get("width"):
        st = widen(st, tr["width"])
    if _CTX.get("dry_hook") and not tr.get("_stack"):
        _CTX["dry_hook"](name, st)
    st = apply_fx(st, tr.get("fx"), bpm, owner=name)
    return post_level(st, tr)


def post_level(st, tr):
    """A track's `level_db` (mix, since 2026-12-02): its level after the whole chain (the definition's preset, the
    role EQ, the track's fx), where `gain_db` sets the level into it and so, through a compressor, drive or clip,
    the drive rather than the level. Absent or 0: the signal untouched."""
    v = tr.get("level_db")
    return st * np.float32(db(v)) if v else st


def _pedal_hat(name, typ, p):
    """A hat's params for a pedal-hat step (`p`/`P` in its step string): `kithat` with `"pedal": true`, `jazzhat`
    with the foot stroke; any other drum has no pedal (write the hat track, or a bank kit hat with a pedal
    articulation)."""
    if typ == "kithat":
        return dict(p, pedal=True)
    if typ == "jazzhat":
        return dict(p, stroke="foot")
    raise ValueError(f"track '{name}': a pedal-hat step (p/P) plays on a kithat or jazzhat track (or a bank kit hat "
                     f"with a pedal articulation), not on '{typ}'")


def _inst_stage(name, tr, evs, holds, total_n, bpm):
    """A track's (or a stack layer's) instrument: its notes played and its whole-track processor (the guitar amp),
    before gain, pan, width and fx. -> (mono, stereo buffer or None, the bank definition's fx preset)."""
    typ = tr["inst"]["type"]
    pfx = []
    p = tr["inst"]
    mono = np.zeros(total_n, dtype=np.float32)
    st_buf = None
    owners = ([tr["_stack"]] if tr.get("_stack") else []) + [name]
    autod = bool(_CTX.get("auto")) and any(("inst", o) in _CTX["auto"] for o in owners)
    if typ in BANK_TYPES:  # a sampled instrument: rendered whole by its player, stereo (pan acts as balance)
        import bank as BK
        if autod:
            _warn_once(f"auto-bank-{name}", f"warning: track '{name}': section \"inst\" automation does not reach bank "
                       "instruments; ignored")
        vib = {k[4:]: tr[k] for k in ("vib_onset", "vib_bloom") if tr.get(k) is not None}
        st_buf, pfx = BK.render_track(name, dict(p, _vib=vib) if vib else p, evs, total_n, bpm)
        pfx = list(pfx or [])
    elif typ in DRUM_TYPES:
        fn = I.DRUMS[typ]
        engine = p.get("_engine", 1)
        p = {k: v for k, v in p.items() if k != "_engine"}  # some drums seed their hits from their params
        if typ == "clap" and p.get("spread", 0.009) > 0.05:  # warning only: the sound stays as it was
            print(f"warning: track '{name}': clap spread={p['spread']} is in seconds (default 0.009 = 9 ms between "
                  "bursts); over 0.05 the bursts become separate hits off the beat. Use handclap (spread_ms) "
                  "for a truer clap", file=sys.stderr)
        cache = {}
        rr = int(p.get("rr", 4)) if typ in getattr(I, "ROUND_ROBIN", ()) else 0
        for j, e in enumerate(sorted(evs, key=lambda e: e["t"])):
            key = (_hit_vel(e["vel"], rr, engine), round(e.get("ps", 0) * 4))
            if rr > 1:  # round-robin kit pieces: 12 velocity layers x rr variants
                key = key + (j % rr,)
            pe = p if typ not in JAZZ_DRUMS else dict(p, _bpm=bpm)
            if autod:  # section automation of the instrument: this hit's params
                pe, sig = _inst_at(p, owners, e["t"])
                key = key + sig
            if e.get("art") == "pedal":  # a pedal-hat step (`p`/`P`, retro 031 G15): the hat's foot chick
                pe = _pedal_hat(name, typ, pe)
                key = key + ("pedal",)
            if key not in cache:
                cache[key] = fn(pe, key[0] / 24, key[1] / 4)
            x = cache[key]
            i = max(0, int(e["t"] * SR))  # hits pushed before 0:00 play at 0:00
            if i >= total_n:
                continue
            m = min(len(x), total_n - i)
            if tr.get("choke"):
                mono[i:] *= 0  # monophonic: a new hit cuts the previous ring (open hats)
            mono[i:i + m] += x[:m]
    elif typ in I.MONO:
        evs = sorted(evs, key=lambda e: e["t"])
        notes = [dict(t0=max(0, int(e["t"] * SR)), n=int(e["dur"] * SR), f=midi_to_hz(e["midi"] + p.get("transpose", 0)),
                      vel=e["vel"], glide=e.get("glide", False)) for e in evs]
        for nt, e in zip(notes, evs):
            if "art" in e:  # violin: articulations written after the note length
                nt["art"] = e["art"]
            if typ == "acid":  # accents, and the note's automated params
                if e.get("acc"):
                    nt["acc"] = True
                if autod:
                    pa = _inst_at(p, owners, e["t"])[1]
                    if pa:
                        nt["pa"] = dict(pa)
        if autod and typ != "acid":
            _warn_once(f"auto-mono-{typ}", f"warning: track '{name}': section \"inst\" automation does not reach the "
                       f"monophonic '{typ}' (it reaches acid, polyphonic and drum instruments); ignored")
        mono = I.mono_voice(typ, p, notes, total_n)
        if mono.ndim == 2:  # a stereo monophonic voice: pan acts as balance
            st_buf, mono = mono, np.zeros(total_n, dtype=np.float32)
    elif typ in I.TONAL:
        fn = I.TONAL[typ]
        modern = typ == "polysynth" or (typ == "supersaw" and p.get("model", 1) == 2)
        bassv = typ in BASS_TONAL                              # bass-music voices (engine/bass.py)
        slide = (modern and p.get("glide_ms") is not None) or bassv or typ in JAZZ_TONAL  # opt-in on polysynth / supersaw model 2
        accent = modern and bool(p.get("accent"))              # opt-in: `!` deepens the filter envelope
        synced = modern and any(isinstance(L.get("rate"), str) for L in (p.get("lfo") or []))
        sevs = sorted(evs, key=lambda e: e["t"]) if slide else None
        src = _sampler_source(name, p, bpm) if typ == "sampler" else None
        for e in evs:
            pe = p
            if autod:  # section automation of the instrument: this note's params
                pe = _inst_at(p, owners, e["t"])[0]
            if bassv or synced or (modern and e.get("art")):  # tempo, onset and per-note tokens for synced mods
                pe = dict(pe, _bpm=bpm, _t0=e["t"], _art=e.get("art"))
            elif (typ in ORCH_TONAL or typ in JAZZ_TONAL) and e.get("art"):
                pe = dict(pe, _art=e["art"])
            if typ == "jazzpiano":  # the sustain pedal changes on the beat grid: the note's onset and the tempo
                pe = dict(pe, _bpm=bpm, _t0=e["t"])
            if src is not None:
                pe = dict(pe, _src=src)
            if slide and e.get("glide"):
                m0 = _prev_pitch(sevs, e)
                if m0 is not None:
                    pe = dict(pe, _glide_from=midi_to_hz(m0 + pe.get("transpose", 0)))
            if accent and e.get("acc"):
                pe = dict(pe, _accent=True)
            x = fn(pe, midi_to_hz(e["midi"] + pe.get("transpose", 0)), e["vel"], max(e["dur"], 0.02))
            i = max(0, int(e["t"] * SR))  # hits pushed before 0:00 play at 0:00
            if i >= total_n:
                continue
            if x.ndim == 2:  # stereo instruments (supersaw)
                if st_buf is None:
                    st_buf = np.zeros((2, total_n), dtype=np.float32)
                m = min(x.shape[1], total_n - i)
                st_buf[:, i:i + m] += x[:, :m]
                continue
            m = min(len(x), total_n - i)
            mono[i:i + m] += x[:m]
    elif typ in I.TEXTURES:
        if autod:
            _warn_once(f"auto-tex-{typ}", f"warning: track '{name}': section \"inst\" automation does not reach textures; ignored")
        if holds:
            src = I.TEXTURES[typ](p, total_n)
            g = np.zeros(total_n, dtype=np.float32)
            for a, b in holds:
                g[int(a * SR):int(b * SR)] = 1
            k = int(0.05 * SR)
            g = np.convolve(g, np.ones(k) / k, mode="same").astype(np.float32)
            mono = src * g
    else:
        raise ValueError(f"track '{name}': unknown instrument type '{typ}'")
    post = getattr(I, "POST", {}).get(typ)
    if post is not None:  # whole-track processor (guitar amp): sees the summed chord, like a real amp
        y = post(p, mono)
        if y.ndim == 2:
            st_buf = y if st_buf is None else st_buf + y
            mono = np.zeros(total_n, dtype=np.float32)
        else:
            mono = y
    return mono, st_buf, pfx


def _window(events, holds, sections, total, window, pre):
    """Events, holds and sections of the span [t0 - pre, t1), shifted so the span starts at 0 (a window render).
    Returns them with the new total and the offset."""
    t0, t1 = window
    off = max(0.0, t0 - pre)
    t1 = min(t1, total)
    ev = {k: [dict(e, t=e["t"] - off) for e in v if off - 1e-9 <= e["t"] < t1] for k, v in events.items()}
    ho = {k: [(max(a, off) - off, min(b, t1) - off) for a, b in v if b > off and a < t1] for k, v in holds.items()}
    se = [dict(S, start=S["start"] - off, end=S["end"] - off) for S in sections]
    return ev, ho, se, t1 - off, off


def _window_auto(st, au, a, b, n):
    """A section's automation in a window render, where the section may start before the window (a < 0) or end after
    it (b > n): the ramps and sweeps keep the values they have at the window's edges."""
    a1, b1 = max(a, 0), min(b, n)
    span = max(b - a, 1)

    def at(v0, v1, p, log=False):
        x = (p - a) / span
        return v0 * (v1 / v0) ** x if log else v0 + (v1 - v0) * x
    if au.get("mute"):
        st[:, a1:b1] = 0
    gdb = au.get("gain_db")
    if gdb is not None:
        gp = _ramp_pts(gdb)
        if len(gp) == 2:
            g0, g1 = gp
            st[:, a1:b1] *= db(np.linspace(at(g0, g1, a1), at(g0, g1, b), b - a1)).astype(np.float32)[:b1 - a1]
        else:
            xs = (np.arange(a1, b1) - a) / span
            st[:, a1:b1] *= db(np.interp(xs, np.linspace(0, 1, len(gp)), gp)).astype(np.float32)
    for key, fn, lo in (("lpf", block_lpf, 30), ("hpf", block_hpf, 10)):
        v = au.get(key)
        if v:
            pts = [max(p, lo) for p in _ramp_pts(v)]
            if len(pts) == 2:
                f0, f1 = pts
                st = fn(st, a1, b1, at(f0, f1, a1, True), at(f0, f1, b1, True))
            else:  # piecewise: each segment clipped to the window
                k = len(pts) - 1
                for i in range(k):
                    sa, sb = a + (b - a) * i // k, a + (b - a) * (i + 1) // k
                    ca, cb = max(sa, a1), min(sb, b1)
                    if cb > ca:
                        g = lambda p: pts[i] * (pts[i + 1] / pts[i]) ** ((p - sa) / max(sb - sa, 1))
                        st = fn(st, ca, cb, g(ca), g(cb))
    return st


def _presets(P):
    """Tracks with a `"preset"` (engine/dubstep2.py, 2026-11-26) get the preset's instrument, layers and fx filled in;
    a project without one is returned as it is."""
    if not any(isinstance(tr, dict) and tr.get("preset") for tr in P.get("tracks", {}).values()):
        return P
    import dubstep2 as D2
    return D2.apply_presets(P)


def _bank_prepare(P):
    """Bank instruments (`type` bank / bankkit, engine/bank.py) resolved: a pool role becomes its definition, an
    own-synth definition becomes that synth; a project without one is returned as it is."""
    if not any((i or {}).get("type") in BANK_TYPES for tr in P.get("tracks", {}).values()
               for i in [tr.get("inst")] + [L.get("inst") for L in tr.get("layers") or []]):
        return P
    import bank as BK
    return BK.prepare_project(P)


def _rumble_setup(P):
    """Tracks with `"rumble"` (engine/techno.py, 2026-11-26) get a rumble return keyed by their hits and a send to it;
    a project without one is returned as it is."""
    if not any(isinstance(tr, dict) and tr.get("rumble") not in (None, False) for tr in P.get("tracks", {}).values()):
        return P
    import techno as TK
    return TK.apply_rumble(P)


def _prepare(P):
    """A stack track without its own `inst` reads its pattern as its first layer's instrument: give the scheduler a
    copy of the project where it has one (the project itself is not changed)."""
    if not any(tr.get("layers") and not tr.get("inst") for tr in P["tracks"].values()):
        return P
    tracks = {k: (dict(tr, inst={"type": stack_type(tr)}) if tr.get("layers") and not tr.get("inst") else tr)
              for k, tr in P["tracks"].items()}
    return dict(P, tracks=tracks)


def _engine_prepare(P):
    """Mark the synthesized drums of a project on engine 3 or later with its version (`_engine` in their inst), so the
    render and the stem cache's keys see it; an older project is returned as it is."""
    engine = int(P.get("engine") or 1)
    if engine < 3:
        return P

    def mark(tr):
        inst = tr.get("inst")
        if inst and inst.get("type") in I.DRUMS:
            tr = dict(tr, inst=dict(inst, _engine=engine))
        if tr.get("layers"):
            tr = dict(tr, layers=[mark(L) for L in tr["layers"]])
        return tr
    return dict(P, tracks={k: mark(tr) for k, tr in P["tracks"].items()})


def _sidechain(st, sc, events, total_n):
    g = np.ones(total_n, dtype=np.float32)
    depth, rel = sc.get("depth", 0.6), sc.get("release_ms", 140) / 1000
    k = np.arange(int(rel * 5 * SR)) / SR
    curve = 1 - depth * np.exp(-k / rel)
    att = int(0.003 * SR)
    curve[:att] = np.minimum(curve[:att], np.linspace(1, 1 - depth, att))
    for e in events[sc["source"]]:
        i = int(e["t"] * SR) - att
        if 0 <= i < total_n:
            m = min(len(curve), total_n - i)
            g[i:i + m] = np.minimum(g[i:i + m], curve[:m])
    st *= g
    return st


def _section_moves(P, name, st, sec_by_name, whole, total_n, beat):
    """Per-section automation and exits that touch the track (or bus) `name`."""
    for sec in P["arrangement"]:
        S = sec_by_name[sec["name"]]
        a, b = int(S["start"] * SR), int(S["end"] * SR)
        if whole is not None:  # window render: sections outside the span do nothing; clip the rest
            if b <= 0 or a >= total_n:
                continue
            au = (sec.get("auto") or {}).get(name)
            if au:
                st = _window_auto(st, au, a, b, total_n)
            a = max(a, 0)
        au = (sec.get("auto") or {}).get(name) if whole is None else None
        if au:
            if au.get("mute"):
                st[:, a:b] = 0
            gdb = au.get("gain_db")
            if gdb is not None:
                gp = _ramp_pts(gdb)
                if len(gp) == 2:
                    st[:, a:b] *= db(np.linspace(gp[0], gp[1], b - a)).astype(np.float32)
                else:
                    st[:, a:b] *= db(np.interp(np.linspace(0, 1, b - a), np.linspace(0, 1, len(gp)), gp)).astype(np.float32)
            lpf = au.get("lpf")
            if lpf:
                pts = _ramp_pts(lpf)
                if len(pts) == 2:  # the original call, unchanged
                    st = block_lpf(st, a, b, pts[0], pts[1])
                else:
                    st = _sweep(block_lpf, st, a, b, pts, 0)
            hpf = au.get("hpf")
            if hpf:
                st = _sweep(block_hpf, st, a, b, _ramp_pts(hpf), 10)
        ex = sec.get("exit") or {}
        cut = ex.get("cut")
        bt_e = S.get("beat_end", beat)  # the local beat in a tempo-mapped section
        if cut and (cut.get("tracks") in ("all", ["all"]) or name in cut.get("tracks", [])):
            st *= fade_gate(total_n, [(b - int(cut["beats"] * bt_e * SR), b)])
        xl = ex.get("lpf")
        if xl and name in xl.get("tracks", []):
            st = block_lpf(st, b - int(xl["beats"] * bt_e * SR), b, 18000, xl.get("to_hz", 400))
    return st


class _CutSends:
    """One group of exit cuts (retro 031 G20): the tracks and buses a cut names (`"tracks": [...]` or "all") and its
    holes (timeline samples, as _section_moves gates them). The render sums what those sources send into separate
    buffers; from each hole's start each return plays without what they sent before the hole: wet(all) minus
    wet(their sends up to the hole), through the cut's 12 ms fade (exact for a linear return; before the hole nothing
    changes; what they send after the hole sounds). A cut with `"tails": true` keeps the tails."""

    def __init__(self, names, holes):
        self.names, self.holes, self.buf = names, holes, {}

    def has(self, name):
        return self.names == "all" or name in self.names

    def add(self, which, x):
        if np.any(x):
            if which in self.buf:
                self.buf[which] += x
            else:
                self.buf[which] = x.copy()


def _cut_groups(P, sec_by_name, beat):
    """The exit cuts whose sends stop with them, grouped by the tracks they name -> [_CutSends]."""
    groups = {}
    for sec in P["arrangement"]:
        cut = (sec.get("exit") or {}).get("cut")
        if not cut or cut.get("tails"):
            continue
        S = sec_by_name[sec["name"]]
        b = int(S["end"] * SR)
        tr = cut.get("tracks")
        key = "all" if tr in ("all", ["all"]) else frozenset(tr or [])
        groups.setdefault(key, []).append((b - int(cut["beats"] * S.get("beat_end", beat) * SR), b))
    return [_CutSends(k, v) for k, v in groups.items()]


def _uncut(wet, which, proc, groups, n, A):
    """A return's output without the cut sources' tails (_CutSends): for each hole, what they sent since the previous
    hole, through the return (`proc`), is taken out from the hole's start on (the cut's fade, then for good: a tail
    does not come back after the hole). `which` names the input buffer, A the render's first sample on the
    timeline."""
    for g in groups:
        xg = g.buf.get(which)
        if xg is None:
            continue
        prev = 0
        for a, b in sorted(g.holes):
            a, b = a - A, b - A
            lo, hi, prev = max(prev, 0), min(b, n), b
            if a >= n:
                break
            if hi <= lo or not np.any(xg[:, lo:hi]):
                continue
            seg = np.zeros_like(xg)
            seg[:, lo:hi] = xg[:, lo:hi]
            gone = 1 - fade_gate(n, [(a, n)])
            s0 = int(np.flatnonzero(gone > 0)[0]) if np.any(gone > 0) else n
            if s0 >= n:
                continue
            wc = proc(seg)
            wet = np.array(wet, copy=True)
            wet[:, s0:] = wet[:, s0:] - wc[:, s0:] * gone[s0:]
    return wet


def _sends_with_cuts(sends, name, groups, rev_bus, del_bus, returns_in):
    """Run a source's sends (`sends(rev, delay, returns)` adds into them) into the render's buses, and, when an exit
    cut names the source, into that cut's buffers too (_CutSends). The buses get the same sums either way."""
    mine = [g for g in groups if g.has(name)]
    if not mine:
        sends(rev_bus, del_bus, returns_in)
        return
    t_rev, t_del = np.zeros_like(rev_bus), np.zeros_like(del_bus)
    t_ret = {r: np.zeros_like(x) for r, x in returns_in.items()}
    sends(t_rev, t_del, t_ret)
    rev_bus += t_rev
    del_bus += t_del
    for r, x in t_ret.items():
        returns_in[r] += x
    for g in mine:
        g.add("(reverb)", t_rev)
        g.add("(delay)", t_del)
        for r, x in t_ret.items():
            g.add(r, x)


def _send_rides(P, name, sec_by_name, total_n, beat):
    """Section automation of a track's (or bus's) named sends: `"auto": {"<track>": {"sends": {"<return>": v}}}` in
    a section, v a number (the send for the whole section) or a list of [from beat, to beat, amount] windows counted
    from the section's first beat (a throw: the send opens on the phrase's last word). Outside a ride the static
    send holds. Returns {return: gain envelope (total_n,)} for the returns that have a ride; each window's edges
    ramp over 10 ms so a throw does not click."""
    out = {}
    static = (P["tracks"].get(name) or (P.get("buses") or {}).get(name) or {}).get("sends") or {}
    ramp = max(1, int(0.010 * SR))
    for sec in P["arrangement"]:
        rides = (((sec.get("auto") or {}).get(name) or {}).get("sends") or {})
        if not rides:
            continue
        S = sec_by_name[sec["name"]]
        bs, be = S.get("beat_start", beat), S.get("beat_end", beat)
        U = S["bars"] * 4.0 if "bars" in S else None

        def t_of(u):
            if bs == be or not U:
                return S["start"] + u * bs
            return S["start"] + _ramp_time(u, 60.0 / bs, 60.0 / be, U)
        for rn, v in rides.items():
            env = out.get(rn)
            if env is None:
                env = out[rn] = np.full(total_n, float(static.get(rn, 0) or 0), dtype=np.float32)
            wins = [(0, None, v)] if isinstance(v, (int, float)) else v
            for w in wins:
                if not (isinstance(w, (list, tuple)) and len(w) == 3):
                    raise ValueError(f'section "{sec["name"]}" auto "{name}" sends "{rn}": a number or '
                                     f'[[from beat, to beat, amount], ...], not {w!r}')
                b0, b1, amt = w
                a = int(round((S["start"] if b1 is None else t_of(b0)) * SR))
                b = int(round((S["end"] if b1 is None else t_of(b1)) * SR))
                a1, b2 = max(a, 0), min(b, total_n)
                if b2 <= a1:
                    continue
                base = env[a1:b2].copy()
                seg = np.full(b2 - a1, float(amt), dtype=np.float32)
                k = min(ramp, (b2 - a1) // 2)
                if k > 0:
                    x = np.linspace(0, 1, k, dtype=np.float32)
                    seg[:k] = base[:k] + (seg[:k] - base[:k]) * x
                    seg[-k:] = seg[-k:] + (base[-k:] - seg[-k:]) * x
                env[a1:b2] = seg
    return out


def _named_sends(st, tr, returns_in, total_n, rides=None):
    """`"sends": {"hall": 0.2, ...}`: into the project's named returns (mix.returns); `reverb_predelay_ms` applies.
    `rides`: {return: envelope} from the sections' send automation (_send_rides), in place of the static amount."""
    rides = rides or {}
    for rn in list(tr.get("sends") or {}) + [r for r in rides if r not in (tr.get("sends") or {})]:
        amt = (tr.get("sends") or {}).get(rn, 0)
        if rn not in returns_in:
            raise ValueError(f'send to unknown return "{rn}" (define it in mix.returns)')
        if rn in rides:
            returns_in[rn] += st * rides[rn][None, :st.shape[1]]
        elif amt:
            returns_in[rn] += st * amt


def _bus_order(buses):
    """Buses in processing order: a bus that feeds another (`"bus": "<name>"`) comes before it."""
    order, seen = [], set()

    def visit(b, path=()):
        if b in seen:
            return
        if b in path:
            raise ValueError(f"bus cycle: {' -> '.join(path + (b,))}")
        nxt = (buses.get(b) or {}).get("bus")
        if nxt:
            if nxt not in buses:
                raise ValueError(f'bus "{b}" feeds unknown bus "{nxt}"')
            visit(nxt, path + (b,))
        seen.add(b)
        order.append(b)
    for b in buses:
        visit(b)
    return order[::-1]


def _ir_wet(x, cfg):
    """`"type": "ir"` (a return or an fx): x convolved with a bank impulse response, named by `ir` (a definition of
    kind ir in engine/bank.json) or by `role` in the genre's pool; the definition's preset, the pool's override and
    the keys beside it (`length_s`, `start_ms`, `fade_ms`, `gain_db`) shape the response."""
    import bank as BK
    did, d, entry = BK.resolve_ir(cfg, _CTX.get("genre"))
    preset = dict((entry or {}).get("override") or {})
    preset.update({k: cfg[k] for k in BK.IR_PRESET_KEYS if k in cfg})
    return BK.convolve_ir(x, did, d, preset)


def _process_return(rn, cfg, x, beat, duck_env):
    """A named return (mix.returns): `type` reverb (size, damping, predelay_ms, width), delay (beats, feedback,
    pingpong, offset_ms), shimmer, granular, hall (engine/spacefx.py; hall's defaults hpf 80 Hz / lpf 10 kHz) or ir (a bank
    impulse response: `ir` or `role`; no filters by default), then hpf / lpf (12 dB/oct; defaults 250 Hz / 7 kHz for reverbs, 300 Hz / 3.5 kHz for
    delays), `fx` (any fx chain: an eq cut at 300-600 Hz, ott...), `duck` ({key, depth_db, attack_ms, release_ms}:
    the return dips while the key plays), return_db."""
    typ = cfg.get("type", "reverb")
    x = MB.predelay(x, float(cfg.get("predelay_ms", 0)))
    if typ == "reverb":
        wet = pb.Pedalboard([pb.Reverb(cfg.get("size", 0.75), cfg.get("damping", 0.55), 1.0, 0.0,
                                       cfg.get("width", 1.0))])(x, SR)
        hp, lp = cfg.get("hpf", 250), cfg.get("lpf", 7000)
    elif typ in ("shimmer", "granular"):  # engine/spacefx.py; section automation by "return:<name>"
        import spacefx as SF
        cv = _auto_curves(("ret", rn), typ, cfg, x.shape[1])
        if typ == "shimmer":
            wet = SF.shimmer(x, cfg, cv)
            hp, lp = cfg.get("hpf", 250), cfg.get("lpf", 12000)
        else:
            wet = SF.granular(x, cfg, cv, seed=_CTX.get("seed", 1), owner=f"return:{rn}", sections=_CTX.get("sections"))
            hp, lp = cfg.get("hpf", 0), cfg.get("lpf", 0)
    elif typ == "ir":  # a sampled room: convolution with a bank impulse response (engine/bank.py load_ir)
        wet = _ir_wet(x, cfg)
        hp, lp = cfg.get("hpf", 0), cfg.get("lpf", 0)
    elif typ == "hall":  # engine/spacefx.py: early reflections + a diffuse tail (the cinematic strand's room)
        import spacefx as SF
        wet = SF.hall(x, cfg)
        hp, lp = cfg.get("hpf", 80), cfg.get("lpf", 10000)
    elif typ == "delay":
        if cfg.get("pingpong"):
            wet = MB.pingpong(x, beat, cfg.get("beats", 0.75), cfg.get("feedback", 0.35), cfg.get("offset_ms", 0.0))
        else:
            d = cfg.get("beats", 0.75) * beat + cfg.get("offset_ms", 0.0) / 1000
            wet = pb.Pedalboard([pb.Delay(d, cfg.get("feedback", 0.35), 1.0)])(x, SR)
        hp, lp = cfg.get("hpf", 300), cfg.get("lpf", 3500)
    elif typ == "rumble":  # engine/techno.py: reverb -> distortion -> low-pass, mono, ducked on the key's hits
        import techno as TK
        key = cfg.get("key")
        evs = (_CTX.get("events") or {}).get(key)
        if evs is None:
            raise ValueError(f'return "{rn}": a rumble needs "key": the kick track whose hits duck it')
        wet = TK.rumble(x, cfg, beat, [e["t"] for e in evs])
        hp, lp = 0, 0
    else:
        raise ValueError(f'return "{rn}": type must be reverb, delay, shimmer, granular, hall, ir or rumble')
    if hp:
        wet = MB.butter(wet, "hpf", hp, 12)
    if lp:
        wet = MB.butter(wet, "lpf", lp, 12)
    wet = apply_fx(wet.astype(np.float32), cfg.get("fx"), 60.0 / beat)
    if cfg.get("gate"):  # gated reverb: the wet passes while the return's input plays, plus a hold
        import bassfx as BFX
        wet = BFX.gate_wet(wet, x, cfg["gate"])
    du = cfg.get("duck")
    if du:
        if du.get("key") not in duck_env:
            raise ValueError(f'return "{rn}": duck key "{du.get("key")}" is not a track or bus')
        e = MB.follower_db(duck_env[du["key"]], du.get("attack_ms", 10.0), du.get("release_ms", 250.0))
        wet = wet * MB.duck_curve(e, du.get("depth_db", 6.0))[None, :].astype(np.float32)
    return (wet * db(cfg.get("return_db", 0 if typ == "rumble" else -4))).astype(np.float32)


def performed(P):
    """The project as the render performs it: -> (P prepared (presets, rumble, stacks), the
    hand, (events, holds, sections, total)). `events[track]` are the performed note events after the arrangement,
    swing, humanizing, chords, strums and the tempo map (dicts t, dur, midi, vel, glide, art...; drum hits t,
    vel, ps), the same draws `render` makes. `render` starts with it; tools/export_midi.py reads it."""
    P = _prepare(_engine_prepare(_rumble_setup(_bank_prepare(_presets(P)))))
    hand = Hand(P["bpm"], P.get("swing", 0.5), P.get("seed", 1), P.get("engine"))
    return P, hand, schedule(P, hand)


def _bus_chain(bname, B, x, bpm):
    """A group bus's own chain on its summed input: gain, pan, width, fx (with their automation)."""
    st = x * np.float32(db(B.get("gain_db", 0)))
    if B.get("pan"):
        a = (float(np.clip(B["pan"], -1, 1)) + 1) * np.pi / 4
        st = (st * np.array([[np.cos(a)], [np.sin(a)]]) * np.sqrt(2)).astype(np.float32)
    if B.get("width"):
        st = widen(st, B["width"])
    return apply_fx(st, B.get("fx"), bpm, owner=bname)


def _bus_cached(bname, B, x, bpm):
    """_bus_chain through the stem cache (2026-12-02), keyed on the bus's input samples and everything its chain reads,
    so a change elsewhere in the mix (another bus, a return, a send, the master) reuses a bus's processed output:
    on 030 the drum bus's compressor, saturation and oversampled clipper took 17 s of a 52 s warm render."""
    C = _CTX.get("stem_cache")
    if C is None or not np.any(x):
        return _bus_chain(bname, B, x, bpm)
    cfg = {k: B.get(k) for k in ("gain_db", "pan", "width", "fx")}
    auto = {repr(k): v for k, v in (_CTX.get("auto") or {}).items()
            if k[0] in ("inst", "fx") and (k[1] == bname or str(k[1]).startswith(bname + "."))}
    dyn = _CTX.get("events") if '"dyneq"' in json.dumps(cfg) else None
    sig = hashlib.sha256(np.ascontiguousarray(x).view(np.uint8)).hexdigest()
    key = SC.digest("bus", bname, cfg, sig, x.shape, bpm, SR, OS.factor(), auto, _CTX.get("sections"),
                    _CTX.get("seed"), _CTX.get("genre"), dyn, _state_key(), SC.bank_signature(cfg, _CTX.get("genre")))
    arrays, _ = _cached_stage(C, key, ("bus", bname), lambda: ({"st": _bus_chain(bname, B, x, bpm)}, {}))
    return arrays["st"]


# ------------------------------------------------------------------ section renders (2026-12-02)
# The pre-roll, measured 2026-12-02 as the largest difference between the span's premaster and the full render's: on
# 030's chorus1 (an IR room, plate, slap and throw returns, two compressed buses) 2 s -114 dBFS, 4 s and more below
# -156; on tools/test_render_speed.py's project (the shared reverb at size 0.7, a gated return, a compressed bus),
# verse1 / hook2: 1 s -49 / -59, 2 s -67 / -76, 4 s -97 / -129, 6 s -129 / -139, 8 s -139 / -151 dBFS. The shared
# reverb needs about 4 s to fall below -90; 8 s leaves a margin for longer halls and feedback delays, at about 0.1 s
# of render time. The post-roll holds the quick master's 2.5 s end fade outside the span.
SECTION_PRE_ROLL = 8.0
SECTION_POST_ROLL = 3.0


def _section_span(sections, names, total, tail=3.0):
    """The samples a section render runs on: [A, B) of the timeline (the span, SECTION_PRE_ROLL before it from a whole
    second, SECTION_POST_ROLL after it), the output [o0, o1) within it, the span's times."""
    names = [n for x in names for n in str(x).split(",") if n.strip()]
    order = [s["name"] for s in sections]
    bad = [n for n in names if n not in order]
    if bad or not names:
        raise ValueError(f"render --section: no section {', '.join(bad) or '(none given)'}; the arrangement has "
                         f"{', '.join(order)}")
    idx = sorted({order.index(n) for n in names})
    if idx != list(range(idx[0], idx[-1] + 1)):
        raise ValueError(f"render --section {','.join(names)}: the sections must be adjacent (render each on its own)")
    t0, t1 = sections[idx[0]]["start"], sections[idx[-1]]["end"]
    last = idx[-1] == len(sections) - 1
    off = max(0.0, float(np.floor(t0 - SECTION_PRE_ROLL)))
    total_n = int((total + tail) * SR)
    A = int(round(off * SR))
    end = total_n if last else int(round(t1 * SR))
    B = total_n if last else min(total_n, end + int(SECTION_POST_ROLL * SR))
    return dict(names=[order[i] for i in idx], t0=t0, t1=t1, off=off, A=A, B=B, o0=int(round(t0 * SR)) - A,
                o1=end - A, last=last)


def _section_out(P, mix, so, out_sections, events, hand, stems_rms, meter_, quick_master, tail, total, t_start,
                 solo=None):
    """A section render's output: the premaster cut to the span; the quick master levelled on the span (and its
    post-roll, where the end fade falls). A solo keeps its real level (master_quick's solo chain)."""
    o0, o1 = so["o0"], so["o1"]
    pre = np.ascontiguousarray(mix[:, o0:o1])
    t0 = so["t0"]
    meta = dict(bpm=P["bpm"], sections=[S for S in out_sections if S["name"] in so["names"]],
                duration=(o1 - o0) / SR, stems_rms=stems_rms, rms_hop=2205 / SR,
                events={k: [dict(t=round(e["t"] - t0, 4), v=round(e["vel"], 2), m=e.get("midi")) for e in v
                            if t0 <= e["t"] < t0 + (o1 - o0) / SR] for k, v in events.items()},
                render_sec=round(time.time() - t_start, 1), solo=solo,
                section_render=dict(sections=so["names"], span=[t0, so["t1"]], pre_roll=round(t0 - so["off"], 6),
                                    post_roll=round((so["B"] - so["A"] - o1) / SR, 6), full_duration=total,
                                    includes_tail=so["last"]),
                **meter_.meta())
    if getattr(hand, "grid16", None):
        meta["grid16"] = [g - t0 for g in hand.grid16 if t0 <= g < t0 + (o1 - o0) / SR]
    if not quick_master:
        meta["_premaster"] = pre
        return pre, meta
    m = master_quick(mix[:, o0:].copy(), P.get("master", {}), tail, bool(solo), quick_dynamics(P), mix[:, o0:].copy())
    meta["_premaster"] = pre
    return np.clip(m[:, :o1 - o0], -1, 1).astype(np.float32), meta


# ------------------------------------------------------------------ parallel track render (2026-12-02)
# In per-track seed mode every track starts from its own random stream, so the tracks are independent but for the
# state the instruments carry from track to track (cymbal washes, the acoustic guitar's named streams, clap counts,
# the impure memo caches). The tracks render in forked workers, each from a fresh process state; the parent takes
# them in project order, puts back what each one changed in that state (as a cache hit does) and renders again,
# itself, any track that touched state an earlier track had touched (there the serial order decides what it reads).
# The output is the serial render's, sample for sample (tools/test_render_speed.py). Shared-seed mode, a solo, a
# sampler track (it plays another track's render) and a render inside a worker stay serial. A track's cache key holds
# the carried state it starts from, so a worker's key (fresh state) can differ from the serial render's: switching
# between the two renders such a track again once; each mode reuses its own entries.
_PAR = {}
# Memory per process, for a track of REF_SEC and scaled by the track's length (a longer track's stems are longer).
# Measured 2026-12-02 on 030 (3:25, 23 tracks, 3 workers, no cache): the parent peaked at 2.1 GB RSS, each worker
# at 1.75 GB RSS of which the pages shared with the parent are part; the machine's MemAvailable fell by 4.0 GB in all
# (a serial render: 2.6 GB). So about 0.65 GB a worker really; 1.4 GB keeps a margin for heavier tracks.
REF_SEC = 205.0
WORKER_MB = 1400
RESERVE_MB = 2500      # left free for the parent: the mix, the buses, the returns and the master


def _mem_available_mb():
    try:
        with open("/proc/meminfo") as f:
            for ln in f:
                if ln.startswith("MemAvailable:"):
                    return int(ln.split()[1]) // 1024
    except OSError:
        pass
    return None


def render_workers(n_tracks, seconds=REF_SEC):
    """How many worker processes render the tracks: $SPECTRE_RENDER_WORKERS (0 or 1: serial), else the cores this
    process may use, the tracks there are, and what free memory holds (MemAvailable less RESERVE_MB, WORKER_MB each,
    both scaled by the track's length against REF_SEC, never below it)."""
    import multiprocessing as mp
    if mp.current_process().daemon or _PAR.get("in_worker") or _patched():
        return 1
    env = os.environ.get("SPECTRE_RENDER_WORKERS", "").strip()
    if env:
        try:
            return max(1, min(int(env), n_tracks))
        except ValueError:
            pass
    try:
        cores = len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        cores = os.cpu_count() or 1
    mem = _mem_available_mb()
    k = max(1.0, float(seconds) / REF_SEC)
    by_mem = cores if mem is None else int((mem - RESERVE_MB * k) // (WORKER_MB * k))
    return int(max(1, min(cores, n_tracks, by_mem)))


def _patched():
    """Whether a caller wrapped the render path in this process (a check capturing stage inputs: mix.aliasing wraps
    apply_fx, render_track and the amps in instruments.POST). The wrappers record into the caller's memory, which a
    forked worker never hands back, so such a render stays serial."""
    o = _ORIG_HOOKS
    if not o:
        return False
    g = globals()
    return (g.get("apply_fx") is not o["apply_fx"] or g.get("render_track") is not o["render_track"]
            or any(I.POST.get(k) is not v for k, v in o["post"].items()))


_ORIG_HOOKS = {}


def _impure_keys():
    out = {}
    for mod, nm in _IMPURE_CACHES:
        m = sys.modules.get(mod)
        out[(mod, nm)] = set(getattr(m, nm, None) or {}) if m is not None else set()
    return out


def _par_track(name):
    """A worker's task: one track from a fresh process state -> its audio, what it changed in the carried state and
    the memo caches, its prints and hook calls, its cache key and the cache's bookkeeping."""
    P, events, holds, total_n = _PAR["P"], _PAR["events"], _PAR["holds"], _PAR["total_n"]
    _PAR["in_worker"] = True
    reset_render_state()
    I.RNG = track_rng(P, name, 1)
    C = _CTX.get("stem_cache")
    if C is not None:
        C.hits, C.misses, C.written = [], [], 0
    calls = []
    _CTX.update(_hook_recorders(calls, forward=False))
    before = _impure_keys()
    snap = _state_snap()
    with SC.Capture(tee=False) as cap:
        st = _track_cached(name, P["tracks"][name], events[name], holds[name], total_n, P)
    impure = {}
    for (mod, nm), ks in before.items():
        m = sys.modules.get(mod)
        if m is not None and hasattr(m, nm):
            new = {k: v for k, v in getattr(m, nm).items() if k not in ks}
            if new:
                impure[(mod, nm)] = new
    return dict(name=name, st=st, delta=_state_delta(snap), impure=impure, log=cap.log, calls=calls,
                key=(_CTX.get("track_keys") or {}).get(name),
                cache=(C.hits, C.misses, C.written) if C is not None else None)


def _touched(R):
    d = R["delta"]
    t = {("wash", k) for k in d["wash"]} | {("ag", k) for k in d["ag"]} | {("hc", k) for k in d["hc"]}
    for (mod, nm), new in R["impure"].items():
        t |= {(mod, nm, k) for k in new}
    return t


def _par_apply(R):
    """Put a worker's track into this process as a cache hit does: prints, hook calls, carried state, memo caches."""
    SC.replay(R["log"])
    _replay_hooks(R["calls"])
    _state_apply(R["delta"])
    for (mod, nm), new in R["impure"].items():
        __import__(mod)
        getattr(sys.modules[mod], nm).update(new)
    if R["key"] is not None:
        _CTX.setdefault("track_keys", {})[R["name"]] = R["key"]
    C = _CTX.get("stem_cache")
    if C is not None and R["cache"]:
        C.hits += R["cache"][0]
        C.misses += R["cache"][1]
        C.written += R["cache"][2]


class _ParTracks:
    """The worker pool and its results, taken in project order: take(name) waits for that track."""

    def __init__(self, P, names, events, holds, total_n):
        import multiprocessing as mp
        self.todo = [n for n in names if not P["tracks"][n].get("mute") and not _uses_sampler(P["tracks"][n])]
        self.n = (render_workers(len(self.todo), total_n / SR) if per_track_seeds(P) and len(self.todo) >= 2
                  else 1)
        self.pool, self.res, self.seen, self.redone = None, {}, set(), []
        if self.n < 2:
            return
        _PAR.update(P=P, events=events, holds=holds, total_n=total_n)
        sys.stdout.flush()
        sys.stderr.flush()
        import warnings
        with warnings.catch_warnings():  # Python 3.12+ warns on fork() in a process with threads (the BLAS pool, idle)
            warnings.simplefilter("ignore", DeprecationWarning)
            self.pool = mp.get_context("fork").Pool(self.n)
        self.it = self.pool.imap_unordered(_par_track, self.todo, chunksize=1)

    def take(self, name):
        """The track's audio when a worker rendered it and it stands as is (its state put back); None: render it here."""
        if self.pool is None or name not in self.todo:
            return None
        while name not in self.res:
            R = next(self.it)
            self.res[R["name"]] = R
        R = self.res.pop(name)
        t = _touched(R)
        if t & self.seen:  # it touched state an earlier track left: the serial order decides what it reads
            self.seen |= t
            self.redone.append(name)
            return None
        self.seen |= t
        _par_apply(R)
        return R["st"]

    def rendered_here(self, snap, before):
        """A track rendered in this process: what it touched counts for the tracks after it."""
        if self.pool is None:
            return
        d = _state_delta(snap)
        t = {("wash", k) for k in d["wash"]} | {("ag", k) for k in d["ag"]} | {("hc", k) for k in d["hc"]}
        for (mod, nm), ks in before.items():
            m = sys.modules.get(mod)
            if m is not None and hasattr(m, nm):
                t |= {(mod, nm, k) for k in getattr(m, nm) if k not in ks}
        self.seen |= t

    def close(self):
        if self.pool is not None:
            self.pool.terminate()
            self.pool.join()
            self.pool = None
        _PAR.clear()


def render(P, solo=None, out_prefix=None, quiet=False, stem_hook=None, window=None, pre_roll=None, layer_hook=None,
           cache=None, quick_master=True, dry_hook=None, section=None, keep=None):
    """Render a project. `stem_hook(name, st)` (optional) is called with every track's final stereo signal as it goes
    into the mix, and with the returns "(reverb)", "(delay)" and "(fx)"; it must not change them. `window=(t0, t1)`
    (seconds) renders only that span plus a pre-roll (default two bars) for the ears' stem analysis: the result
    starts `meta["window_offset"]` seconds into the track, has no quick master, and its random draws differ from a
    full render (the stems are the same sounds, not the same samples). `cache`: a stemcache.StemCache to read
    unchanged tracks from and store new ones in (full renders only; with a layer_hook a stack's layers run their
    chains from their cached instrument stages, so the hook sees them; the output is identical either way).
    `quick_master=False` stops at the premaster and returns it as a window render does (meta with `_premaster`, no
    quick master; the ears' clarity reads the premaster only). `dry_hook(name, st)` (optional) is called with a
    track's instrument output before its inserts (the definition's preset, the role EQ, the track's fx; not for a
    stack): the ears' intonation reads pitch there, where no filter has shaped it; a track's whole-chain cache is
    stored with it: a hit hands the hook what the render would have).

    `section=[names]` (adjacent sections of the arrangement) renders only their span, as the full render has it: the
    tracks render whole (from the cache, on the workers), then the sends, buses, returns, transition fx and mix moves
    run on the span with SECTION_PRE_ROLL seconds before it (the reverbs, delays and compressors fill up) and
    SECTION_POST_ROLL after it (the end fade falls there), and the result is cut to the span (the last section keeps
    the track's tail). The premaster equals the full render's over the span to below -90 dBFS
    (tools/test_render_speed.py); the quick master is levelled on the span alone. meta["section_render"] gives the
    span; meta's sections and events count from the span's start.

    `keep={names}` (optional, a layer render: engine/gameloop.py) renders every track as usual but lets only the named
    tracks, and the transition fx when "(fx)" is named, reach the sends, buses and mix: the others still key their
    duckers, so the layer's returns duck as in the full mix. Leaving it out (None) renders the whole mix."""
    t_start = time.time()
    reset_render_state()
    P, hand, (events, holds, sections, total) = performed(P)
    whole, offset = None, 0.0
    if window is not None:
        whole = dict(events=events, holds=holds, total=total)
        pre = 2 * 4 * 60.0 / P["bpm"] if pre_roll is None else pre_roll
        events, holds, sections, total, offset = _window(events, holds, sections, total, window, pre)
    sec_out = None
    if section:
        if window is not None:
            raise ValueError("render: a section render is a full render's span (no window)")
        sec_out = _section_span(sections, section, total)
    per_track = per_track_seeds(P)
    shared_rng = I.RNG
    _CTX.update(auto=_auto_index(P, sections), sections=sections, seed=P.get("seed", 1), sample_cache={},
                src_ctx=dict(P=P, events=(whole or {}).get("events", events), holds=(whole or {}).get("holds", holds),
                             total=(whole or {}).get("total", total), per_track=per_track_seeds(P), resolving=set(),
                             sources={(i or {}).get("source") for tr in P["tracks"].values()
                                      for i in [tr.get("inst")] + [L.get("inst") for L in tr.get("layers") or []]
                                      if (i or {}).get("type") == "sampler"} - {None}))
    _CTX.update(stem_cache=cache if window is None else None)
    _CTX.update(events=events, genre=P.get("genre"), bpm=P["bpm"], layer_hook=layer_hook, dry_hook=dry_hook,
                layer_rng=(lambda nm: setattr(I, "RNG", track_rng(P, nm, 1))) if per_track else None)
    tail = 3.0
    total_n = int((total + tail) * SR)
    # everything after the tracks runs on samples [A, B) of the timeline (a section render's span and rolls; else all)
    A, B = (sec_out["A"], sec_out["B"]) if sec_out else (0, total_n)
    dn_n = B - A
    o0, o1 = (sec_out["o0"], sec_out["o1"]) if sec_out else (0, dn_n)  # the output, in [A, B)'s samples
    tracks = P["tracks"]
    mix_cfg = P.get("mix", {})
    rv = mix_cfg.get("reverb", {})
    dl = mix_cfg.get("delay", {})
    rev_bus = np.zeros((2, dn_n), dtype=np.float32)
    del_bus = np.zeros((2, dn_n), dtype=np.float32)
    mix = np.zeros((2, dn_n), dtype=np.float32)
    stems_rms = {}
    beat = 60.0 / P["bpm"]
    sec_by_name = {s["name"]: s for s in sections}
    cut_sends = _cut_groups(P, sec_by_name, beat) if not solo else []
    out_sections = sections
    if sec_out:
        out_sections = [dict(S, start=S["start"] - sec_out["t0"], end=S["end"] - sec_out["t0"]) for S in sections]
    meter_ = StemMeter(o1 - o0)  # the meta's per-signal envelopes and peaks (never the audio)
    meter_.gate = None if solo else silence_gate(P, {s["name"]: s for s in out_sections}, o1 - o0, beat,
                                                 whole is not None or sec_out is not None)
    meter_.cache = _CTX.get("stem_cache")
    if sec_out:  # the meter reads the output span only
        _add = meter_.add
        meter_.add = lambda kind, nm, x, gate=False: _add(kind, nm, x[:, o0:o1], gate)
    buses = P.get("buses") or {}
    bus_in = {b: np.zeros((2, dn_n), dtype=np.float32) for b in buses}
    returns_cfg = mix_cfg.get("returns") or {}
    returns_in = {r: np.zeros((2, dn_n), dtype=np.float32) for r in returns_cfg}
    duck_keys = {(c.get("duck") or {}).get("key") for c in list(returns_cfg.values()) + [rv, dl]} - {None}
    duck_env = {}
    names = list(tracks)
    if solo:
        names = [solo]
    par = _ParTracks(P, names, events, holds, total_n) if not solo else None
    try:
        for name in names:
            tr = tracks[name]
            if tr.get("mute"):
                continue
            if per_track:
                I.RNG = track_rng(P, name, 1)
            st = par.take(name) if par is not None else None
            if st is None:
                snap, before = (_state_snap(), _impure_keys()) if par is not None and par.pool is not None else (None, None)
                st = _track_cached(name, tr, events[name], holds[name], total_n, P)
                if snap is not None:
                    par.rendered_here(snap, before)
            if whole is None and name in _CTX["src_ctx"]["sources"] and name not in _CTX["sample_cache"]:
                _CTX["sample_cache"][name] = st.copy()  # a sampler plays this track: reuse this render
            # choke: another track's hits cut this track's ring (closed hat chokes the open hat)
            cb = tr.get("choke_by")
            if cb and cb in events:
                own = np.sort(np.array([e["t"] for e in events[name]] or [1e9]))
                ranges = []
                for e in events[cb]:
                    tc = e["t"]
                    k = np.searchsorted(own, tc + 0.012)
                    prev_own = own[k - 1] if k > 0 else None
                    if prev_own is None or prev_own > tc - 0.012:
                        continue  # nothing of ours ringing (or we hit together)
                    nxt = own[k] if k < len(own) else total_n / SR
                    ranges.append((int(tc * SR), int(nxt * SR) - int(0.002 * SR)))
                if ranges:
                    st *= fade_gate(total_n, ranges, fade=0.008)
            # sidechain ducking from another track's hit times
            sc = tr.get("sidechain")
            if sc and sc.get("source") in events:
                st = _sidechain(st, sc, events, total_n)
            # per-section automation and exits that touch this track
            st = _section_moves(P, name, st, sec_by_name, whole, total_n, beat)
            if sec_out:  # from here on, the span and its rolls
                st = np.ascontiguousarray(st[:, A:B])
            if keep is not None and name not in keep:  # a layer render: this track stays out of the sends and the mix
                if name in duck_keys:
                    duck_env[name] = st.mean(0)
                continue
            def track_sends(rev_bus, del_bus, returns_in):
                pd_n = int(tr.get("reverb_predelay_ms", 0) / 1000 * SR)  # the reverb hears this track later
                if pd_n > 0 and tr.get("send_reverb", 0):
                    rev_bus[:, pd_n:] += st[:, :-pd_n] * tr["send_reverb"]
                else:
                    rev_bus += st * tr.get("send_reverb", 0)
                del_bus += st * tr.get("send_delay", 0)
                rides = {k: v[A:B] for k, v in _send_rides(P, name, sec_by_name, total_n, beat).items()}
                if tr.get("sends") or rides:
                    _named_sends(MB.predelay(st, tr.get("reverb_predelay_ms", 0)), tr, returns_in, dn_n, rides)
            _sends_with_cuts(track_sends, name, cut_sends, rev_bus, del_bus, returns_in)
            if tr.get("bus"):  # a group bus: summed there, processed after every track
                if tr["bus"] not in bus_in:
                    raise ValueError(f'track "{name}" routes to unknown bus "{tr["bus"]}" (define it in "buses")')
                bus_in[tr["bus"]] += st
            else:
                mix += st
            if name in duck_keys:
                duck_env[name] = st.mean(0)
            if stem_hook is not None:
                stem_hook(name, st)
            env = np.sqrt(np.maximum(box_same_decim(st[:, o0:o1].mean(0) ** 2, 2205, 2205), 0.0))
            stems_rms[name] = env.tolist()
            meter_.add("tracks", name, st, gate=True)
    finally:
        if par is not None:
            par.close()
    if par is not None and par.n > 1 and not quiet:
        print(f"render: tracks on {par.n} workers" + (f" ({len(par.redone)} rendered again here: {', '.join(par.redone)})"
                                                       if par.redone else ""), file=sys.stderr)
    whole_dn, sec_dn = whole, sec_by_name
    if sec_out:  # the buses' and returns' automation and the dynamic EQ's hits, on the span's clock
        off = sec_out["off"]
        sec_list = [dict(S, start=S["start"] - off, end=S["end"] - off) for S in sections]
        sec_dn = {S["name"]: S for S in sec_list}
        whole_dn = dict(events=events, holds=holds, total=total)
        _CTX.update(events={k: [dict(e, t=e["t"] - off) for e in v] for k, v in events.items()}, sections=sec_list,
                    auto=_auto_index(P, sec_list))
    # group buses ("buses"): each sums its tracks (and buses), then fx, gain, pan, width, sidechain, section moves and
    # sends, like a track, and goes on to the mix or to the bus it names
    for bname in _bus_order(buses):
        B = buses[bname] or {}
        st = _bus_cached(bname, B, bus_in[bname], P["bpm"])
        sc = B.get("sidechain")
        if sc and sc.get("source") in events:
            if sec_out:  # the full timeline's gain curve, cut to the span
                st = st * _sidechain(np.ones((1, total_n), dtype=np.float32), sc, events, total_n)[:, A:B]
            else:
                st = _sidechain(st, sc, events, total_n)
        st = _section_moves(P, bname, st, sec_dn, whole_dn, dn_n, beat)

        def bus_sends(rev_bus, del_bus, returns_in):
            rev_bus += st * B.get("send_reverb", 0)
            del_bus += st * B.get("send_delay", 0)
            rides = {k: v[A:B] for k, v in _send_rides(P, bname, sec_by_name, total_n, beat).items()}
            if B.get("sends") or rides:
                _named_sends(st, B, returns_in, dn_n, rides)
        _sends_with_cuts(bus_sends, bname, cut_sends, rev_bus, del_bus, returns_in)
        meter_.add("buses", bname, st, gate=True)
        if B.get("bus"):
            bus_in[B["bus"]] += st
        else:
            mix += st
        if bname in duck_keys:
            duck_env[bname] = st.mean(0)
    # transition fx (risers, impacts, reverse cymbals) live on their own bus
    fxb = np.zeros((2, dn_n), dtype=np.float32)
    if per_track:
        I.RNG = track_rng(P, "(fx)", 1)
    if not solo:
        for sec in P["arrangement"]:
            S = sec_by_name[sec["name"]]
            a, b = int(S["start"] * SR) - A, int(S["end"] * SR) - A
            if whole is not None and (b <= 0 or a >= total_n):
                continue
            en = sec.get("enter") or {}
            ex = sec.get("exit") or {}

            def put(x, at, g):
                if at < 0 and sec_out:  # a section render: what falls before the pre-roll is cut off, not moved
                    x = x[..., -at:]
                at = max(0, at)
                if x.ndim == 2:  # stereo transitions ("fx_model": 2)
                    m = min(x.shape[1], dn_n - at)
                    if m > 0:
                        fxb[:, at:at + m] += x[:, :m] * g
                    return
                m = min(len(x), dn_n - at)
                if m > 0:
                    fxb[:, at:at + m] += x[:m] * g
            TR = I
            if P.get("fx_model", 1) == 2:  # engine/dubstep2.py: stereo, fitted to reference transitions (opt-in)
                import dubstep2 as TR
            if en.get("impact"):
                put(TR.impact(), a, db(-6) * en["impact"])
            if en.get("crash"):
                put(I.crash({}, 1.0), a, db(-12) * en["crash"])
            bt_s, bt_e = S.get("beat_start", beat), S.get("beat_end", beat)
            if en.get("downlifter"):
                put(TR.downlifter(en["downlifter"] * bt_s), a, db(-14))
            if ex.get("riser"):
                x = TR.riser(ex["riser"] * bt_e)
                put(x, b - x.shape[-1], db(-14))
            if ex.get("reverse"):
                x = TR.reverse_cymbal(ex["reverse"] * bt_e)
                put(x, b - x.shape[-1], db(-12))
            if ex.get("rise"):
                x = TR.pitch_riser(ex["rise"] * bt_e)
                put(x, b - x.shape[-1], db(-18))
        if keep is not None and "(fx)" not in keep:  # a layer render without the transition fx
            fxb[:] = 0
        mix += fxb * 0.9
        if stem_hook is not None and np.any(fxb):
            stem_hook("(fx)", fxb * 0.9)
        if np.any(fxb):
            meter_.add("returns", "(fx)", fxb * 0.9, gate=True)
        rev_bus += fxb * 0.4
        extra = ("fx", "duck", "predelay_ms", "hpf", "pingpong", "offset_ms", "width")
        if np.any(rev_bus):
            if any(k in rv for k in extra):  # opt-in return processing on the shared reverb
                def rev_proc(x):
                    return _process_return("reverb", dict(rv, type="reverb"), x, beat, duck_env)
            else:
                def rev_proc(x):
                    return pb.Pedalboard([pb.HighpassFilter(250), pb.Reverb(rv.get("size", 0.75), rv.get("damping", 0.55),
                                                                            1.0, 0.0, 1.0),
                                          pb.LowpassFilter(rv.get("lpf", 7000))])(x, SR) * db(rv.get("return_db", -4))
            wet = _uncut(rev_proc(rev_bus), "(reverb)", rev_proc, cut_sends, dn_n, A)
            mix += wet
            meter_.add("returns", "(reverb)", wet, gate=True)
            if stem_hook is not None:
                stem_hook("(reverb)", wet)
        if np.any(del_bus):
            if any(k in dl for k in extra):
                def del_proc(x):
                    return _process_return("delay", dict(dl, type="delay", return_db=dl.get("return_db", -6)), x, beat,
                                           duck_env)
            else:
                def del_proc(x):
                    return pb.Pedalboard([pb.HighpassFilter(300), pb.Delay(dl.get("beats", 0.75) * beat,
                                                                           dl.get("feedback", 0.35), 1.0),
                                          pb.LowpassFilter(dl.get("lpf", 3500))])(x, SR) * db(dl.get("return_db", -6))
            wet = _uncut(del_proc(del_bus), "(delay)", del_proc, cut_sends, dn_n, A)
            mix += wet
            meter_.add("returns", "(delay)", wet, gate=True)
            if stem_hook is not None:
                stem_hook("(delay)", wet)
        for rn, cfg in returns_cfg.items():  # named returns (mix.returns)
            if np.any(returns_in[rn]):
                def ret_proc(x, rn=rn, cfg=cfg):
                    wet = _process_return(rn, cfg, x, beat, duck_env)
                    if any(f"return:{rn}" in (sec.get("auto") or {}) for sec in P["arrangement"]):
                        wet = _return_moves(P, rn, wet, sec_dn, dn_n)
                    return wet
                wet = _uncut(ret_proc(returns_in[rn]), rn, ret_proc, cut_sends, dn_n, A)
                mix += wet
                meter_.add("returns", f"({rn})", wet, gate=True)
                if stem_hook is not None:
                    stem_hook(f"({rn})", wet)
        # section-level whole-mix moves
        for sec in P["arrangement"]:
            S = sec_by_name[sec["name"]]
            a, b = int(S["start"] * SR) - A, int(S["end"] * SR) - A
            if whole_dn is not None and (b <= 0 or b > dn_n):  # window or section: only exits that end inside it
                continue
            ex = sec.get("exit") or {}
            bt_e = S.get("beat_end", beat)
            ts = ex.get("tapestop")
            if isinstance(ts, dict):  # the brake: {"beats", "hold", "curve", "level", "fade_ms"} (opt-in)
                e = b - int(ts.get("hold", 0) * bt_e * SR)
                mix = brake(mix, e - int(ts.get("beats", 1) * bt_e * SR), e, ts.get("curve", 1.3), ts.get("level", 0.5),
                            ts.get("fade_ms", 12.0))
            elif ts:
                mix = tapestop(mix, b - int(ts * bt_e * SR), b)
            if ex.get("silence"):
                mix *= fade_gate(dn_n, [(b - int(ex["silence"] * bt_e * SR), b)])
    if mix_cfg.get("premaster_db"):  # the mix bus trim (since 2026-12-02): after every bus, return and exit move
        mix = mix * np.float32(db(mix_cfg["premaster_db"]))
    if per_track:
        I.RNG = shared_rng
    _CTX["stem_cache"] = None
    if sec_out:
        return _section_out(P, mix, sec_out, out_sections, events, hand, stems_rms, meter_, quick_master, tail,
                            total, t_start, solo)
    if whole is not None or not quick_master:  # window render (or asked): the premaster only (no quick master)
        meta = dict(bpm=P["bpm"], sections=sections, duration=total, window_offset=offset, stems_rms=stems_rms,
                    rms_hop=2205 / SR, render_sec=round(time.time() - t_start, 1), solo=solo, _premaster=mix,
                    **meter_.meta())
        return mix, meta
    premaster = mix.copy()
    # master
    ms = P.get("master", {})
    mix = master_quick(mix, ms, tail, solo, quick_dynamics(P), premaster)
    mix = np.clip(mix, -1, 1).astype(np.float32)
    meta = dict(bpm=P["bpm"], sections=sections, duration=total, stems_rms=stems_rms, rms_hop=2205 / SR,
                events={k: [dict(t=round(e["t"], 4), v=round(e["vel"], 2), m=e.get("midi")) for e in v] for k, v in events.items()},
                render_sec=round(time.time() - t_start, 1), solo=solo, **meter_.meta())
    if getattr(hand, "grid16", None):  # tempo-mapped project: the real time of every 16th, for the ears
        meta["grid16"] = hand.grid16
    if any((tr.get("inst") or {}).get("type") in BANK_TYPES or any((L.get("inst") or {}).get("type") in BANK_TYPES
           for L in tr.get("layers") or []) for tr in P["tracks"].values()) or '"ir"' in json.dumps(
            [P.get("mix"), P.get("buses"), [(tr.get("fx"), tr.get("layers")) for tr in P["tracks"].values()]]):
        import bank as BK
        meta["bank"] = BK.used(P)  # [{track, def, library}]: what the credits derive from
    meta["_premaster"] = premaster
    return mix, meta


VERSIONS_FILE = ".versions.json"  # {"last": N}: the highest render number given out here (hidden: `rm v*` keeps it)


def _version_marks():
    """Where the high-water mark is kept: renders/.versions.json, and in a v2 session (a .v2/ folder beside renders/)
    also .v2/.versions.json, so it survives even a renders/ folder deleted whole."""
    out = [os.path.join(RENDERS, VERSIONS_FILE)]
    if os.path.isdir(os.path.join(WORK, ".v2")):
        out.append(os.path.join(WORK, ".v2", VERSIONS_FILE))
    return out


def next_version():
    """Reserve the next render number. Numbers are never reused (2026-12-02): before, the number was the highest
    versioned file left in renders/ plus one, so a render deleted whole gave its number to the next one, and outputs
    measured on the deleted render (listen runs, check results) were read for the new one. Now it is one past the
    highest of the files there and the high-water mark (_version_marks), and the mark is written at once, under a
    lock, so two renders of one folder never get the same number either."""
    import fcntl
    os.makedirs(RENDERS, exist_ok=True)
    marks = _version_marks()
    with open(os.path.join(RENDERS, ".versions.lock"), "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        # count every versioned file (wav, json, mp3, png): WAVs are deleted at clean-up, the rest stay
        vs = [int(m.group(1)) for f in glob.glob(os.path.join(RENDERS, "v*"))
              for m in [re.match(r"v(\d+)\.", os.path.basename(f))] if m]
        for p in marks:
            try:
                with open(p) as f:
                    vs.append(int(json.load(f)["last"]))
            except (OSError, ValueError, KeyError, TypeError):
                pass
        v = max(vs, default=0) + 1
        for p in marks:
            tmp = f"{p}.{os.getpid()}.tmp"
            with open(tmp, "w") as f:
                json.dump({"last": v}, f)
            os.replace(tmp, p)
    return v


def load_project(path):
    """The project to render. A file is a v1 project.json and loads exactly as before. A v2 session (its folder, its
    project/ folder, or a project.json path that does not exist beside a project/ folder) is merged from its layer
    files, sessions/NNN/project/<layer>.json (engine/v2/layers.py; docs/MANUAL.md "Layered projects")."""
    if os.path.isfile(path):
        return json.load(open(path))
    from v2 import layers as V2L
    if V2L.project_dir(path) is None:
        raise SystemExit(f"no project: {path} is neither a project.json nor a v2 session")
    return V2L.load_project(path)


def section_tag(names):
    """The file tag of a section render: sec-<names joined by +>, each name cut to file-safe characters."""
    return "sec-" + "+".join(re.sub(r"[^A-Za-z0-9_-]+", "_", n) for n in names)


def solo_dir(project):
    """Where a solo render goes: renders/ beside the project it renders (a project.json's folder, a v2 session's
    folder; a project.json inside a renders/ folder: that folder), so a solo of a project outside sessions/ never
    lands in the repository's renders/ (retro 031 G10). For the default project ($BEAT_DIR/project.json) this is
    $BEAT_DIR/renders, as before."""
    path = os.path.abspath(project)
    if os.path.isfile(path):
        home = os.path.dirname(path)
        return home if os.path.basename(home) == "renders" else os.path.join(home, "renders")
    from v2 import layers as V2L
    pdir = V2L.project_dir(path)
    if pdir is not None:
        pdir = os.path.abspath(pdir)
        return os.path.join(os.path.dirname(pdir) if os.path.basename(pdir) == "project" else pdir, "renders")
    return RENDERS


def _render_home(project):
    """Point this process's renders (RENDERS, the version marks beside it) at the project's own folder, as solo_dir
    picks it, when no BEAT_DIR says where to work: a session rendered from the repository root wrote its render and
    latest.json into the repository's renders/ (036). A project in the current folder renders where it always did."""
    global WORK, RENDERS
    if "BEAT_DIR" not in os.environ:
        RENDERS = solo_dir(project)
        WORK = os.path.dirname(RENDERS)


def cmd_render_section(args, P, cache):
    """`render --section A[,B]` (repeatable): each flag is one span (adjacent sections), rendered as the full render
    has it and written as renders/vNNN.sec-<names>.wav (+ .premaster.wav, .meta.json, .project.json) under a fresh
    number. latest.json is never touched: a section render is never the latest full render. With --solo T: the
    track alone over the span, written as solo_T.sec-<names>.wav (+ .meta.json) beside the project (solo_dir),
    no version number."""
    out = []
    for spec in args.section:
        names = [n.strip() for n in spec.split(",") if n.strip()]
        mix, meta = render(P, cache=cache, section=names, solo=args.solo)
        names = meta["section_render"]["sections"]
        if args.solo:
            d = solo_dir(args.project)
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, f"solo_{args.solo}.{section_tag(names)}.wav")
            sf.write(path, mix.T, SR, subtype="PCM_16")
            meta.pop("_premaster")
            json.dump(meta, open(path.replace(".wav", ".meta.json"), "w"))
            a, b = meta["section_render"]["span"]
            print(f"rendered {path}  solo {args.solo}  section {','.join(names)}  {a:.2f}-{b:.2f}s "
                  f"({meta['render_sec']}s)")
            out.append(path)
            continue
        v = next_version()
        path = os.path.join(RENDERS, f"v{v:03d}.{section_tag(names)}.wav")
        json.dump(P, open(path.replace(".wav", ".project.json"), "w"), indent=1)
        sf.write(path, mix.T, SR, subtype="PCM_16")
        pre = meta.pop("_premaster")
        sf.write(path.replace(".wav", ".premaster.wav"), pre.T, SR, subtype="FLOAT")
        json.dump(meta, open(path.replace(".wav", ".meta.json"), "w"))
        a, b = meta["section_render"]["span"]
        print(f"rendered {os.path.basename(path)}  section {','.join(names)}  {a:.2f}-{b:.2f}s of "
              f"{meta['section_render']['full_duration']:.1f}s  ({meta['render_sec']}s)")
        out.append(path)
    if cache is not None:
        cache.evict()
        print(cache.summary())
    return out


def cmd_render(args):
    P = load_project(args.project)
    _render_home(args.project)
    cache = None
    if not args.no_cache and SC.enabled_by_env():
        cache = SC.StemCache()
    if getattr(args, "section", None):
        return cmd_render_section(args, P, cache)
    mix, meta = render(P, solo=args.solo, cache=cache)
    if cache is not None:
        cache.evict()
        print(cache.summary())
    if args.solo:
        d = solo_dir(args.project)
        path = os.path.join(d, f"solo_{args.solo}.wav")
        os.makedirs(d, exist_ok=True)
    else:
        v = next_version()
        path = os.path.join(RENDERS, f"v{v:03d}.wav")
        json.dump(P, open(os.path.join(RENDERS, f"v{v:03d}.project.json"), "w"), indent=1)
    sf.write(path, mix.T, SR, subtype="PCM_16")
    pre = meta.pop("_premaster")
    if not args.solo:
        sf.write(path.replace(".wav", ".premaster.wav"), pre.T, SR, subtype="FLOAT")
    json.dump(meta, open(path.replace(".wav", ".meta.json"), "w"))
    if not args.solo:  # a solo render must not become "latest": listen should keep hearing the mix
        json.dump(dict(wav=path), open(os.path.join(RENDERS, "latest.json"), "w"))
    m, s = divmod(meta["duration"], 60)
    print(f"rendered {path if args.solo else os.path.basename(path)}  {int(m)}:{s:04.1f}  ({meta['render_sec']}s)")
    print("sections:", ", ".join(f"{x['name']}[bars {x['bar0']}-{x['bar0'] + x['bars'] - 1}]" for x in meta["sections"]))
    if meta.get("grid16"):
        print("tempo:", ", ".join(f"{x['name']} {x['bpm']}" for x in meta["sections"]))


def main():
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # piping into head must not crash
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    r = sub.add_parser("render")
    r.add_argument("project", nargs="?", default=os.path.join(WORK, "project.json"),
                   help="a project.json (v1), or a v2 session folder or its project/ folder (default: "
                   "$BEAT_DIR/project.json, or $BEAT_DIR/project/ when there is no project.json)")
    r.add_argument("--solo", help="render only this track (and its buses), at its real level, to "
                   "solo_<T>.wav in renders/ beside the project (never the latest render); with --section: "
                   "solo_<T>.sec-<names>.wav over the span")
    r.add_argument("--no-cache", dest="no_cache", action="store_true",
                   help="render every track from scratch, without reading or writing the stem cache "
                   "(engine/stemcache.py; also SPECTRE_STEM_CACHE=0). The output is identical either way")
    r.add_argument("--section", action="append", metavar="NAME[,NAME...]",
                   help="render only these adjacent sections, exactly as the full render has them (the tracks whole, "
                   "the mix on the span with a pre-roll), to renders/vNNN.sec-<names>.wav; never the latest render. "
                   "Repeat the flag for more spans (one file each)")
    l = sub.add_parser("listen")
    l.add_argument("--bars")
    l.add_argument("--section")
    l.add_argument("--mono", action="store_true")
    l.add_argument("--lowpass", action="store_true")
    l.add_argument("--wav")
    l.add_argument("--terse", action="store_true",
                   help="overview: the sections as one line of LUFS instead of the full table (the header, the "
                   "warnings and ear.png as always)")
    l.add_argument("--phone", action="store_true",
                   help="phone-speaker check: top end vs the genre curve, noise-likeness, worst moments per section")
    l.add_argument("--genre", help="with --phone: the genre whose target curve to compare with (default hiphop); with "
                   "--clarity: the genre whose EQ map and target to check against")
    l.add_argument("--strand", help="with --phone or --clarity: the genre's strand (engine/genres.json "
                   "`master_by_strand`): its target curve, as the master takes it (the v2 checks pass brief.strand)")
    l.add_argument("--clarity", action="store_true",
                   help="stem analysis of a section (default: the loudest; --section NAME, --section all, --bars): "
                   "layer census, masked and own share per stem, occupancy, low-mid build-up, crest per region, "
                   "flags against the genre's EQ map (engine/eqmaps.json); writes clarity.json")
    l.add_argument("--window", action="store_true",
                   help="with --clarity and several sections: one window render per section (two bars of pre-roll, "
                   "the old way) instead of one full render cut into sections")
    l.add_argument("--peaks", help="with --clarity: the peak sections, comma-separated (default: within 3 dB of the "
                   "loudest; the v2 checks pass the form's highest declared energy, form.marks.sections.<s>.energy)")
    l.add_argument("--seams", action="store_true",
                   help="every section boundary: the step in ten dimensions (level, low end, balance, brightness, "
                   "pulse, density, groove, timbre, harmony, width) and in carried sounds, how much of it was "
                   "prepared, flags for forced seams (engine/seams.py)")
    l.add_argument("--coherence", action="store_true",
                   help="the through-line: section x section similarity (motifs, pitch, palette, timbre), the "
                   "motivic two-block split, a flag when the track splits into two songs (engine/seams.py)")
    l.add_argument("--tension", action="store_true",
                   help="per-bar tension curve (loudness, pitch/brightness, onsets, harmony, noise sweeps); every "
                   "respiro and build: its rise into the drop, flags a dull one (engine/tension.py)")
    l.add_argument("--events", action="store_true",
                   help="what the loop did not predict: freezes, kick stops, fills, hits (highlights) and changes, "
                   "how freezes are approached, flags an event drought (engine/tension.py)")
    l.add_argument("--loops", action="store_true",
                   help="runs of near-identical bars (events + audio), flags runs longer than the genre's norm "
                   "(engine/tension.py)")
    l.add_argument("--ring", action="store_true",
                   help="persistent narrowband tones standing out of the mix, named by stem (a window render) and "
                   "notes; flags a long, loud ring (engine/tension.py)")
    l.add_argument("--intonation", action="store_true",
                   help="every pitched track's stem note by note, by YIN, in cents off equal temperament (A4 = 440): "
                   "the attack (first 0.1 s), the settled part (0.2 s on) and the heard pitch (energy-weighted "
                   "mean); per track median and 10-90%%; the gap between tracks on the same pitch class together "
                   "(--section / --bars limit the span; report-only; engine/intonation.py; writes intonation.json)")
    l.add_argument("--tracks", help="with --intonation: only these tracks, comma-separated; with --ring or --ring-at: "
                   "listen to the sum of these tracks' stems only (a full render of the render's project through the "
                   "render cache)")
    l.add_argument("--no-stems", dest="no_stems", action="store_true",
                   help="with --ring: skip the window render that names the stem")
    l.add_argument("--map", help="with --seams/--coherence/--tension/--events/--loops/--ring: the section map (a vNNN.meta.json or a project.json), "
                   "e.g. to analyse a published MP3 given with --wav")
    import meters; meters.add_args(l)  # noqa: E702  --levels, --peak-bars, --contour, --ring-at (engine/meters.py)
    import lowlevel; lowlevel.add_args(l)  # noqa: E702  --low-level, --ref-level (engine/lowlevel.py)
    m = sub.add_parser("master")
    m.add_argument("version", nargs="?", help="e.g. v027 (default: latest)")
    m.add_argument("--genre", help="genre configuration (engine/genres.json): trap, hiphop, trance, trance_radio, rock, joc, caroling, "
                   "latinpop, chamberscore, dubstep; required unless --target is given; sets target, lufs, tp, eq and translate")
    m.add_argument("--lufs", type=float)
    m.add_argument("--tp", type=float)
    m.add_argument("--eq", type=float)
    m.add_argument("--translate", type=float)
    m.add_argument("--target", help="tonal target curve override (beat = the trap curve), e.g. trance_2015, hiphop_2015, "
                   "rock_2015, the reference curves in engine/targets.json, or the older hiphop, trance, rock")
    m.add_argument("--strand", help="the genre's strand (engine/genres.json `master_by_strand`), e.g. --genre latinpop "
                   "--strand bolero; `master.py --help` lists them")
    m.add_argument("--dynamics", choices=("normal", "keep", "contour"), help="keep: the dynamic path (no multiband, "
                   "light glue, no clipper); contour: the normal chain with the input's section loudness put back; "
                   "default: the genre's or strand's")
    m.add_argument("--end-fade", type=float, metavar="S", help="fade the last S seconds out first (a premaster cut while "
                   "a note rings; the quick master fades 2.5)")
    m.add_argument("--published", action="store_true",
                   help="the genre's settings from before its era target (what its released tracks were mastered with)")
    m.add_argument("--legacy-master", action="store_true",
                   help="master version 1: reproduces the masters released before 2026-11-24 exactly")
    a = ap.parse_args()
    if a.cmd == "render":
        cmd_render(a)
    elif a.cmd == "master":
        import subprocess
        v = a.version or os.path.basename(json.load(open(os.path.join(RENDERS, "latest.json")))["wav"])[:-4]
        pre = os.path.join(RENDERS, f"{v}.premaster.wav")
        if not os.path.exists(pre):
            raise SystemExit(f"no premaster for {v}: re-render it (studio.py render renders/{v}.project.json)")
        if a.genre is None and a.target is None:
            import master as _m
            raise SystemExit("master: no genre given. Use --genre " + "|".join(_m.load_genres()) +
                             " (see engine/genres.json and docs/GENRE-CONVENTIONS.md).")
        flags = []
        for k in ("genre", "strand", "dynamics", "target", "lufs", "tp", "eq", "translate", "end_fade"):
            if getattr(a, k) is not None:
                flags += ["--" + k.replace("_", "-"), str(getattr(a, k))]
        if a.legacy_master:
            flags.append("--legacy-master")
        if a.published:
            flags.append("--published")
        rc = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "master.py"), pre]
                            + flags).returncode
        if rc:  # master.py printed why (an unknown genre, strand or target): stop without a traceback
            raise SystemExit(rc)
        out = pre.replace(".premaster.wav", ".master.wav")
        mp3 = out.replace(".wav", ".mp3")
        # the MP3 encoder adds inter-sample overshoot (0.2-0.7 dB, docs/agents/mastering.md "MP3 true peak"): measure the file
        # that ships; while it is not 0.05 dB under the master's ceiling (unrounded), trim the encoder's input by the
        # excess and encode again (master.encode_mp3). The trim is in the report (mp3_trim_db); the WAV is untouched.
        import master as _m
        rp = out.replace(".wav", ".report.json")
        rep = json.load(open(rp))
        ceiling = float((rep.get("settings") or {}).get("tp", -1.0))
        tp_mp3, trim = _m.encode_mp3(out, mp3, ceiling)
        rep["out"]["mp3_true_peak"] = tp_mp3
        rep["out"]["mp3_trim_db"] = trim
        json.dump(rep, open(rp, "w"), indent=1)
        print(f"mp3: {mp3}  (true peak of the MP3 {tp_mp3} dBTP" + (f", trimmed {trim} dB before encoding)" if trim
                                                                        else ")"))
    elif a.cmd == "listen":
        import ear
        ear.listen(a, RENDERS)
    else:
        ap.print_help()


def _timed_main():
    """main() with its wall time logged to the v2 session's timing log (engine/v2/times.py), when there is one."""
    import time as _time
    t0 = _time.monotonic()
    try:
        main()
    finally:
        cmd = sys.argv[1] if len(sys.argv) > 1 else None
        if cmd in ("render", "listen", "master"):
            try:
                from v2 import times as TM
                path = next((x for x in sys.argv[2:] if not x.startswith("-") and os.path.exists(x)), None)
                TM.log(TM.session_of(path) or TM.session_of(os.environ.get("BEAT_DIR")), cmd,
                       _time.monotonic() - t0, args=" ".join(sys.argv[2:])[:200] or None)
            except Exception:
                pass


_ORIG_HOOKS.update(apply_fx=apply_fx, render_track=render_track, post=dict(I.POST))

if __name__ == "__main__":
    _timed_main()
