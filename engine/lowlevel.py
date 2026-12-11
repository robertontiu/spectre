"""The low-level ear (retro 032 G4): what of the mix, and of each loop layer alone, stays audible when the track is
played quietly, and what drops out.

    studio.py listen --low-level [SPL] [--ref-level SPL] [--layers-map JSON] [--wav ...]

The mix is set to a playback level: its integrated loudness (BS.1770, pyloudnorm) is taken as `SPL` dB SPL (default
55, a quiet room [H]: the level 032's agent chose), and once more as the reference level (`--ref-level`, default 80,
the level film and game mixes are monitored at [H]: the 79-85 dB SPL calibration of film dubbing stages). Every
layer is measured with the same offset, so it keeps its place in the mix. For each, the active-time third-octave
spectrum (ISO 266 centres 25 Hz-12.5 kHz; the frames within ACTIVE_DB of the loud frames) is read against the
threshold of hearing in quiet (ISO 226:2003, Tf, free field, binaural): a band at or over the threshold is audible.
Reported: the bands audible at the low level, the bands that drop out (audible at the reference, not at the low
level), the band furthest over the threshold, and a verdict per layer: "audible", "thin" (bands drop out but the
layer stays), "gone" (nothing over the threshold at the low level).

Simplifications, stated: Tf is a pure-tone threshold, here compared with the power of a third-octave band (a band
of noise is heard near the tone threshold of its centre while it is narrower than a critical band, Zwicker &
Fastl 2007 ch. 2; wider above 500 Hz, where this reads slightly pessimistic); masking between bands and layers is not
modelled (mix.general clarity checks do that); the layers are the tracks' stems as they enter the mix (bus processing
left out), summed per layer. The layers come from the session's `mix.marks.loop_layers` (engine/gameloop.py
layer_tracks), else `--layers-map`, else one per top-level bus and per role (gameloop.default_layers).
"""
import json
import os

import numpy as np

# ISO 226:2003 threshold of hearing (Tf, dB SPL) at the third-octave centres
ISO226_TF = {20: 78.5, 25: 68.7, 31.5: 59.5, 40: 51.1, 50: 44.0, 63: 37.5, 80: 31.5, 100: 26.5, 125: 22.1, 160: 17.9,
             200: 14.4, 250: 11.4, 315: 8.6, 400: 6.2, 500: 4.4, 630: 3.0, 800: 2.2, 1000: 2.4, 1250: 3.5,
             1600: 1.7, 2000: -1.3, 2500: -4.2, 3150: -6.0, 4000: -5.4, 5000: -1.5, 6300: 6.0, 8000: 12.6,
             10000: 13.9, 12500: 12.3}
BANDS = [f for f in ISO226_TF if f >= 25]   # 20 Hz is narrower than the analysis resolves at this window
LOW_SPL = 55.0     # [H] a quiet room (032's choice)
REF_SPL = 80.0     # [H] a monitoring level (film/game mixing 79-85 dB SPL)
ACTIVE_DB = 20.0   # [H] a frame counts as active within this of the loud frames (95th percentile)
NFFT = 16384       # 2.7 Hz bins at 44.1 kHz: the 25 Hz band (22-28 Hz) holds two
HOP = 4096


def third_octave_db(y, sr, active_db=ACTIVE_DB, ref=None):
    """Band levels (dB, channels' summed mean square, Parseval-exact over the band) of y [ch, n] or [n], averaged
    over its active frames. `ref`: a mono power envelope whose frames decide which are active (the mix's, so a layer
    is read over the same time as the mix); else y's own. Returns (levels {centre: dB}, frame mask)."""
    y = np.atleast_2d(np.asarray(y, np.float64))
    n = y.shape[1]
    if n < NFFT:
        y = np.pad(y, ((0, 0), (0, NFFT - n)))
        n = NFFT
    w = np.hanning(NFFT)
    starts = np.arange(0, n - NFFT + 1, HOP)
    freqs = np.fft.rfftfreq(NFFT, 1 / sr)
    edges = {fc: (fc * 2 ** (-1 / 6), fc * 2 ** (1 / 6)) for fc in BANDS}
    idx = {fc: (freqs >= lo) & (freqs < hi) for fc, (lo, hi) in edges.items()}
    scale = 2.0 / (NFFT * np.sum(w ** 2))   # one-sided bins: the band's mean square
    P = np.zeros((len(starts), len(BANDS)))
    tot = np.zeros(len(starts))
    for c in range(y.shape[0]):
        for k, s0 in enumerate(starts):
            X = np.abs(np.fft.rfft(y[c, s0:s0 + NFFT] * w)) ** 2 * scale
            tot[k] += X.sum()
            for j, fc in enumerate(BANDS):
                P[k, j] += X[idx[fc]].sum()
    env = tot if ref is None else ref
    db = 10 * np.log10(env + 1e-30)
    act = db >= np.percentile(db, 95) - active_db
    lv = 10 * np.log10(P[act].mean(0) + 1e-30)
    return {fc: float(v) for fc, v in zip(BANDS, lv)}, act, tot


def audibility(levels, offset_db, spl_low=LOW_SPL, spl_ref=REF_SPL):
    """Which bands are over the threshold at each playback level, from band levels (dB re full scale) and the offset
    that puts the mix at the low level (a band's dB SPL = level + offset; at the reference, + spl_ref - spl_low)."""
    low, ref = {}, {}
    for fc, v in levels.items():
        low[fc] = v + offset_db - ISO226_TF[fc]
        ref[fc] = low[fc] + (spl_ref - spl_low)
    aud_low = [fc for fc in BANDS if low[fc] >= 0]
    aud_ref = [fc for fc in BANDS if ref[fc] >= 0]
    drop = [fc for fc in aud_ref if fc not in aud_low]
    best = max(BANDS, key=lambda fc: low[fc])
    verdict = "gone" if not aud_low else ("thin" if drop else "audible")
    if not aud_ref:
        verdict = "silent"   # not audible at the reference level either: nothing to lose
    return {"audible_low": aud_low, "audible_ref": aud_ref, "drop_out": drop, "verdict": verdict,
            "best_band": best, "best_margin_db": round(low[best], 1)}


def measure(mix, layers, sr, spl_low=LOW_SPL, spl_ref=REF_SPL):
    """mix [ch, n]; layers {name: [ch, n] or [n]} at the mix's scale. Returns {mix_lufs, offset_db, mix, layers}."""
    import pyloudnorm as pyln
    mix = np.atleast_2d(np.asarray(mix, np.float64))
    lufs = pyln.Meter(sr).integrated_loudness(mix.T if mix.shape[0] > 1 else mix[0])
    offset = spl_low - lufs    # the mix's integrated loudness plays at spl_low dB SPL
    lv, act, env = third_octave_db(mix, sr)
    out = {"mix_lufs": round(float(lufs), 2), "low_spl": spl_low, "ref_spl": spl_ref, "offset_db": round(offset, 2),
           "mix": audibility(lv, offset, spl_low, spl_ref), "layers": {}}
    for name, y in layers.items():
        if y is None:
            out["layers"][name] = None
            continue
        lv, _, _ = third_octave_db(y, sr, ref=env)
        out["layers"][name] = audibility(lv, offset, spl_low, spl_ref)
    return out


def _fmt_bands(b):
    """[80, 100, 125, 400] -> '80-125, 400 Hz' (runs of neighbouring third octaves joined)."""
    if not b:
        return "none"
    runs, cur = [], [b[0]]
    for fc in b[1:]:
        if BANDS.index(fc) == BANDS.index(cur[-1]) + 1:
            cur.append(fc)
        else:
            runs.append(cur)
            cur = [fc]
    runs.append(cur)
    return ", ".join(f"{r[0]:g}" if len(r) == 1 else f"{r[0]:g}-{r[-1]:g}" for r in runs) + " Hz"


def report(res):
    lines = [f"low-level ear: the mix ({res['mix_lufs']:.1f} LUFS) played at {res['low_spl']:g} dB SPL, against "
             f"{res['ref_spl']:g} dB SPL; threshold ISO 226:2003 (Tf), active-time third octaves"]
    rows = [("mix", res["mix"])] + list(res["layers"].items())
    for name, r in rows:
        if r is None:
            lines.append(f"  {name:12s} not measured (no stem: the transition fx render on the bus)")
            continue
        lines.append(f"  {name:12s} {r['verdict'].upper():8s} audible at {res['low_spl']:g}: {_fmt_bands(r['audible_low'])}")
        if r["drop_out"]:
            lines.append(f"  {'':12s} {'':8s} drops out below {res['ref_spl']:g}: {_fmt_bands(r['drop_out'])}")
        lines.append(f"  {'':12s} {'':8s} best band {r['best_band']:g} Hz, {r['best_margin_db']:+.1f} dB over the "
                     f"threshold at {res['low_spl']:g}")
    return "\n".join(lines)


# ------------------------------------------------------------------ listen wiring

def add_args(l):
    """The listen flags (studio.py's listen parser calls this)."""
    l.add_argument("--low-level", dest="low_level", nargs="?", const=LOW_SPL, type=float, metavar="SPL",
                   help="the low-level ear: which third octaves of the mix and of each loop layer stay over the "
                   f"threshold of hearing with the mix played at SPL dB SPL (default {LOW_SPL:g}) and what drops out "
                   "against --ref-level (engine/lowlevel.py)")
    l.add_argument("--ref-level", dest="ref_level", type=float, default=REF_SPL, metavar="SPL",
                   help=f"with --low-level: the reference playback level (default {REF_SPL:g} dB SPL)")
    l.add_argument("--layers-map", dest="layers_map", metavar="JSON",
                   help="with --low-level: {layer: [track or bus, ...]} (default: the session's mix.marks.loop_layers, "
                   "else one layer per top-level bus and per role)")
    l.add_argument("--low-json", dest="low_json", action="store_true", help="with --low-level: print JSON")


def wanted(a):
    return getattr(a, "low_level", None) is not None


def session_map(renders):
    """The session's mix.marks.loop_layers, read from its layer files (renders/ is in the session folder)."""
    p = os.path.join(os.path.dirname(os.path.abspath(renders)), "project", "mix.json")
    try:
        with open(p) as f:
            return ((json.load(f).get("marks") or {}).get("loop_layers")) or None
    except (OSError, ValueError):
        return None


def layer_stems(P, lmap):
    """{layer: stereo sum of its tracks' stems [2, n] or None} and the premaster, from one render of P."""
    import gameloop as GL
    import stemcache as SC
    import studio as ST
    groups = GL.layer_tracks(P, lmap) if lmap else GL.default_layers(P)
    if not lmap:
        groups = GL.layer_tracks(P, groups)
    owner = {t: ly for ly, ts in groups.items() for t in ts}
    acc = {}

    def hook(name, st):
        ly = owner.get(name)
        if ly is None:
            return
        x = np.atleast_2d(np.asarray(st, np.float64))
        if x.shape[0] == 1:
            x = np.vstack([x, x]) / np.sqrt(2)   # a mono stem panned centre
        y = acc.get(ly)
        if y is None:
            acc[ly] = x.copy()
        else:
            n = max(y.shape[1], x.shape[1])
            z = np.zeros((2, n))
            z[:, :y.shape[1]] += y
            z[:, :x.shape[1]] += x
            acc[ly] = z
    cache = SC.StemCache() if SC.enabled_by_env() else None
    _, m = ST.render(json.loads(json.dumps(P)), stem_hook=hook, cache=cache, quiet=True, quick_master=False)
    if cache is not None:
        cache.evict()
    pre = np.asarray(m["_premaster"], np.float64)
    n = pre.shape[1]
    out = {}
    for ly, ts in groups.items():
        if ly not in acc:
            out[ly] = None if all(t == "(fx)" for t in ts) else np.zeros((2, n))
            continue
        y = acc[ly][:, :n]
        out[ly] = np.pad(y, ((0, 0), (0, n - y.shape[1])))
    return out, pre


def run(a, renders, latest, meta):
    import studio as ST
    pj = latest.replace(".premaster.wav", ".project.json").replace(".master.wav", ".project.json")
    pj = pj.replace(".wav", ".project.json") if not pj.endswith(".project.json") else pj
    if not os.path.exists(pj):
        raise SystemExit(f"--low-level renders the layers from the render's project: no {pj}")
    with open(pj) as f:
        P = json.load(f)
    lmap = json.loads(a.layers_map) if getattr(a, "layers_map", None) else session_map(renders)
    stems, pre = layer_stems(P, lmap)
    res = measure(pre, stems, ST.SR, spl_low=a.low_level, spl_ref=a.ref_level)
    res["layers_from"] = "--layers-map" if getattr(a, "layers_map", None) else \
        ("mix.marks.loop_layers" if lmap else "default (buses and roles)")
    print(json.dumps(res, indent=1) if getattr(a, "low_json", False) else
          report(res) + f"\n  layers from {res['layers_from']}; the premaster of {os.path.basename(pj)[:4]}")
    return res
