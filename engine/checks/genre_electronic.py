"""Checks of the electronic genres techno, trance, psytrance and dubstep (docs/genres/<genre>/*.md "Checks needed").
Off in base.d/electronic.json, switched on by engine/genres/<genre>/checks.json with the doc's thresholds.

Declarations they read (all optional unless a rule makes the declaration the rule):
  brief: `strand`, `strand_detail` (a word or a list: acid, hard_groove, hypnotic...), `cut` (extended | radio),
      `proposed.key`
  form.marks.sections[sec] (or the arrangement entry):
      type        intro | build | breakdown | drop | drive | main | outro (else read from the name: "break..." is a
                  breakdown, "build", "drop", "intro", "outro"; anything else is main)
      widening    true: this drop is a peak made by widening, with no gap before it (trance)
      cut_in      true: this drop cuts in without a pre-drop gap (dubstep)
      sub_only    true: the sub plays alone here (dubstep: the riff check skips it)
      loop        "long": a long-loop drop (dubstep riddim)
      halftime    false: the drop's bars are not half time (dubstep)
      new_block   true: this section starts a new block although the section before has its type (two drops
                  back to back); otherwise adjacent sections of one type are one block (one drop, one breakdown)
      freeze      true, or a number of beats: a declared freeze or stop inside a drop (psytrance detail R2)
  palette.marks.kick_sub_apart: a reason, when the kick and the sub never sound at the same instant (dubstep)
  melody: `hook_ref` (a groove track) or marks.hook (a pattern or track name); marks.theme (a pattern name)
  harmony.marks.sections[chart].key / the project key: the root the kick is tuned to

Params may carry `by_strand` and `by_cut` dicts of overrides, applied before the check runs.
Audio: checks marked "render" read the session's render; palette checks of single sounds (kick, snare, sub,
mid-bass) render the sound alone, one bar, from the merged layers (a few seconds, no session render needed), without
its bus, sends or sidechain (docs/agents/known-limits.md). A kick layered over several tracks is measured per track:
the kick checks read the tracks with a low body and pass a top layer (its energy under 130 Hz more than 15 dB under
its whole) as such.
"""
import copy
import io
import contextlib
import re

import numpy as np

from .registry import check
from .music import R, skip, na, rnd
from .ctx import parse_key, pc_of
from .genre import fsec, secs, kind_of
from . import audio as A
from . import stem_spans as SS

SR = 44100
TOL = 0.26  # sixteenths
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
CLIP_FX = {"clip", "hardclip", "softclip", "saturate", "saturation", "asym", "fold", "drive", "tape", "distort",
           "distortion", "waveshaper", "clipper"}
SECTION_TYPES = ("intro", "build", "breakdown", "drop", "drive", "main", "outro")


# ====================================================================== brief, params, sections
def brief(ctx):
    return ctx.layer("brief") or {}


def bget(ctx, k):
    """A brief field the genre docs name (`strand_detail`, `cut`): at the top level (the genre's workflow.json
    `brief_keys` let layers.validate accept them there), or, in briefs written before that, under `constraints`."""
    b = brief(ctx)
    if b.get(k) is not None:
        return b[k]
    c = b.get("constraints")
    return c.get(k) if isinstance(c, dict) else None


def strand(ctx):
    return brief(ctx).get("strand") or "default"


def strand_detail(ctx):
    d = bget(ctx, "strand_detail") or []
    return [d] if isinstance(d, str) else list(d)


def cut(ctx):
    return bget(ctx, "cut") or "extended"


def ov(ctx, p):
    """p with its `by_strand[strand]`, `by_detail[detail]` and `by_cut[cut]` overrides applied."""
    q = {k: v for k, v in p.items() if k not in ("by_strand", "by_cut", "by_detail")}
    for key, vals in (("by_strand", [strand(ctx)]), ("by_detail", strand_detail(ctx)), ("by_cut", [cut(ctx)])):
        for v in vals:
            q.update((p.get(key) or {}).get(v) or {})
    return q


def sec_type(ctx, s):
    name = s["name"] if isinstance(s, dict) else s
    t = fsec(ctx, name, "type") or fsec(ctx, name, "kind")
    if t in SECTION_TYPES:
        return t
    n = str(name).lower()
    for key, typ in (("breakdown", "breakdown"), ("break", "breakdown"), ("build", "build"), ("drop", "drop"),
                     ("intro", "intro"), ("outro", "outro"), ("drive", "drive")):
        if key in n:
            return typ
    return "main"


def blocks(ctx, typ):
    """Runs of consecutive sections of one type (or of any type in a tuple/set): [{name, bar0, bars, start, end,
    secs}]. Adjacent sections of a type are one block (a drop written as `drop1a`, `drop1b` is one drop); a section
    marked `new_block: true` starts a new one (a second drop straight after the first)."""
    types = {typ} if isinstance(typ, str) else set(typ)
    out, cur = [], None
    for s in secs(ctx):
        if sec_type(ctx, s) in types:
            if cur and cur["bar0"] + cur["bars"] == s["bar0"] and not fsec(ctx, s["name"], "new_block"):
                cur["bars"] += s["bars"]
                cur["end"] = s["end"]
                cur["secs"].append(s["name"])
                continue
            cur = {"name": s["name"], "bar0": s["bar0"], "bars": s["bars"], "start": s["start"], "end": s["end"],
                   "secs": [s["name"]]}
            out.append(cur)
        else:
            cur = None
    return out


def total_bars(ctx):
    ss = secs(ctx)
    return (ss[-1]["bar0"] - 1 + ss[-1]["bars"]) if ss else 0


# ====================================================================== tracks
def prepared(ctx):
    s = ctx.schedule("written")
    return s["P"] if s else (ctx.P or {})


def ptrack(ctx, t):
    return (prepared(ctx).get("tracks") or {}).get(t) or ctx.tracks.get(t) or {}


def insts(ctx, t):
    """The instrument dicts of a track (its layers' for a stack)."""
    tr = ptrack(ctx, t)
    out = [tr["inst"]] if isinstance(tr.get("inst"), dict) else []
    out += [L.get("inst") for L in tr.get("layers") or [] if isinstance(L.get("inst"), dict)]
    return out


def kick_tracks(ctx):
    return [t for t in ctx.tracks if ctx.role(t) == "kick" or (ctx.is_drum(t) and kind_of(ctx, t) == "kick")
            or "kick" in ctx.inst_type(t)]


def sub_tracks(ctx):
    return [t for t in ctx.tracks if ctx.canon_role(t) in ("sub", "808") and t not in kick_tracks(ctx)]


def midbass_tracks(ctx):
    return [t for t in ctx.tracks if ctx.canon_role(t) == "upper-bass"]


def pitched_bass(ctx):
    return [t for t in ctx.bass_tracks() if t not in kick_tracks(ctx)]


def snare_tracks(ctx, clap=True):
    return [t for t in ctx.tracks if ctx.is_drum(t) and kind_of(ctx, t) == "snare"
            and (clap or (ctx.role(t) != "clap" and "clap" not in ctx.inst_type(t)))]


def rumble_returns(ctx):
    rets = ((prepared(ctx).get("mix") or {}).get("returns") or {})
    out = {k: v for k, v in rets.items() if isinstance(v, dict) and v.get("type") == "rumble"}
    for t, tr in (ctx.P or {}).get("tracks", {}).items():  # `"rumble": true` on a track, before preparation
        if tr.get("rumble") not in (None, False):
            cfg = dict(tr["rumble"]) if isinstance(tr["rumble"], dict) else {}
            out.setdefault(cfg.pop("name", "rumble"), dict(cfg, type="rumble", key=t))
    return out


def fx_types(tr):
    out = [f.get("type") for f in tr.get("fx") or [] if isinstance(f, dict)]
    for L in tr.get("layers") or []:
        out += [f.get("type") for f in L.get("fx") or [] if isinstance(f, dict)]
    return out


def buses(ctx):
    m = prepared(ctx).get("mix") or {}
    return m.get("buses") or prepared(ctx).get("buses") or (ctx.P or {}).get("buses") or {}


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12.0)


def midi_of_hz(f):
    return 69 + 12 * np.log2(f / 440.0)


def note_name(midi):
    m = int(round(midi))
    return f"{NAMES[m % 12]}{m // 12 - 1}"


# ====================================================================== notes, with or without an arrangement
def groups(ctx, tracks):
    """[(name, notes)] of the tracks: the whole arrangement when there is one, else each pattern alone."""
    if ctx.sections():
        return [("track", ctx.notes("written", tracks))]
    out = []
    for pn, pat in ((ctx.P or {}).get("patterns") or {}).items():
        if any(t in pat for t in tracks):
            out.append((pn, ctx.pattern_notes(pn, tracks)))
    return out


def onsets(ns):
    return np.array(sorted(n["pos16"] for n in ns))


def near(x, arr, tol=TOL):
    return len(arr) and np.min(np.abs(arr - x)) <= tol


# ====================================================================== solo renders of one sound
def _quiet(fn):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn()


def solo(ctx, t, part, bars=1, bpm=None):
    """Render track `t` alone playing `part` (a pattern string) for `bars` bars: (2, n) float, or None."""
    def f():
        import studio as ST
        P = ctx.P or {}
        tr = copy.deepcopy((P.get("tracks") or {}).get(t))
        if not tr:
            return None
        for k in ("sidechain", "bus", "sends", "send_reverb", "send_delay", "rumble", "duck"):
            tr.pop(k, None)
        Q = {"title": "solo", "bpm": bpm or P.get("bpm", 120), "seed": P.get("seed", 1), "genre": P.get("genre"),
             "tracks": {t: tr}, "patterns": {"p": {"bars": bars, t: part}},
             "arrangement": [{"name": "s", "bars": bars, "play": ["p"]}], "mix": {}, "master": {}}
        if P.get("key"):
            Q["key"] = P["key"]
        out = {}
        try:
            _quiet(lambda: ST.render(Q, stem_hook=lambda n, st: out.__setitem__(n, np.array(st, dtype=np.float64))))
        except Exception:
            return None
        return out.get(t)
    return ctx._once(("el_solo", t, part, bars, bpm), f)


def drum_hit(ctx, t):
    x = solo(ctx, t, "x" + "." * 15)
    return None if x is None else x.mean(0)


def tone(ctx, t, midi, beats=1):
    x = solo(ctx, t, f"0:{note_name(midi)}:{int(beats * 4)}")
    return x


def lowpass(x, f, order=4, kind="low"):
    from scipy import signal
    sos = signal.butter(order, f, kind, fs=SR, output="sos")
    return signal.sosfilt(sos, x)


def bandpass(x, lo, hi):
    from scipy import signal
    sos = signal.butter(4, [lo, hi], "band", fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=-1)


def fundamental(x, lo=25.0, hi=130.0, t0=0.03, t1=0.25):
    """The strongest frequency in [lo, hi] Hz of a hit's body (from t0 to t1 s), by a zero-padded FFT."""
    seg = np.asarray(x, float)[int(t0 * SR):int(t1 * SR)]
    if len(seg) < 256 or not np.any(seg):
        return None
    n = 1 << 18
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n))
    f = np.fft.rfftfreq(n, 1 / SR)
    m = (f >= lo) & (f <= hi)
    return float(f[m][np.argmax(X[m])])


def env_db_frames(x, hop=0.005):
    h = max(1, int(hop * SR))
    n = len(x) // h
    e = np.sqrt(np.mean(np.asarray(x[:n * h], float).reshape(n, h) ** 2, 1)) if n else np.zeros(0)
    return 20 * np.log10(e + 1e-12), hop


def fall_time(x, below_hz=150.0, drop_db=20.0):
    """Seconds from the low band's peak to the first point drop_db under it (None if it never falls that far)."""
    lo = lowpass(np.asarray(x, float), below_hz)
    e, hop = env_db_frames(lo)
    if not len(e):
        return None
    i = int(np.argmax(e))
    under = np.nonzero(e[i:] <= e[i] - drop_db)[0]
    return float(under[0] * hop + i * hop) if len(under) else None


def band_peak_hz(x, lo, hi, below=1000.0):
    """The centre of the strongest third-octave band below `below` Hz of a hit."""
    import clarity as CL
    seg = np.asarray(x, float)[:int(0.25 * SR)]
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
    f = np.fft.rfftfreq(len(seg), 1 / SR)
    best, bc = None, None
    for c in CL.THIRD:
        if c > below or c < 40:
            continue
        m = (f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))
        pw = X[m].sum()
        if best is None or pw > best:
            best, bc = pw, c
    return float(bc) if bc else None


def centroid_travel(x, t0=0.0, t1=None, lo=40.0):
    """Octaves between the lowest and highest spectral centroid (20 ms frames, 3-frame median) of a note."""
    x = np.asarray(x, float)
    x = x[int(t0 * SR):int(t1 * SR) if t1 else None]
    h = int(0.02 * SR)
    n = len(x) // h
    if n < 4:
        return None
    f = np.fft.rfftfreq(h * 2, 1 / SR)
    cs = []
    for i in range(n - 1):
        X = np.abs(np.fft.rfft(x[i * h:i * h + 2 * h] * np.hanning(2 * h)))
        m = f >= lo
        if X[m].sum() <= 1e-9:
            continue
        cs.append(float((X[m] * f[m]).sum() / X[m].sum()))
    if len(cs) < 3:
        return None
    cs = np.array([np.median(cs[max(0, i - 1):i + 2]) for i in range(len(cs))])
    return float(np.log2(cs.max() / cs.min()))


def harmonic_profile(x, f0, upto=10):
    """dB of harmonics 2..upto against the fundamental, from a sustained note."""
    seg = np.asarray(x, float)
    seg = seg[int(0.05 * SR):]
    if len(seg) < 2048:
        return None
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
    f = np.fft.rfftfreq(len(seg), 1 / SR)

    def at(fr):
        m = (f > fr * 0.97) & (f < fr * 1.03)
        return X[m].max() if m.any() else 0.0
    p1 = at(f0)
    if p1 <= 0:
        return None
    return {k: float(20 * np.log10(at(k * f0) / p1 + 1e-12)) for k in range(2, upto + 1) if k * f0 < SR / 2}


def side_under_mid(st):
    st = np.asarray(st, float)
    m, s = (st[0] + st[1]) / 2, (st[0] - st[1]) / 2
    return float(10 * np.log10((m ** 2).mean() + 1e-20) - 10 * np.log10((s ** 2).mean() + 1e-20))


# ====================================================================== render windows (needs a session render)
def win_stems(ctx, t0, t1):
    """{stem: (2, n)} of the render's project between t0 and t1 s (a window render, stems before the buses)."""
    def f():
        import json
        import studio as ST
        P = json.load(open(ctx.render["project"]))
        pre = 2 * 4 * 60.0 / P["bpm"]
        off = max(0.0, t0 - pre)
        a0, a1 = int(round((t0 - off) * SR)), int(round((t1 - off) * SR))
        out = {}
        _quiet(lambda: ST.render(P, window=(t0, t1), stem_hook=lambda n, st: out.__setitem__(
            n, np.array(st[:, a0:a1], dtype=np.float64)), pre_roll=pre))
        return out
    return ctx._once(("el_win", round(t0, 3), round(t1, 3)), f)


def render_sections(ctx):
    return {s["name"]: s for s in (ctx.meta() or {}).get("sections", [])}


def loudest(blocks_, key):
    return max(blocks_, key=key) if blocks_ else None


def band_db(x, lo, hi):
    y = bandpass(np.asarray(x, float), lo, hi)
    return float(10 * np.log10(np.mean(y ** 2) + 1e-20))


def norm_tp(x, ceiling_db=-1.0):
    pk = float(np.max(np.abs(x))) or 1.0
    return x * (10 ** (ceiling_db / 20) / pk)


def short_term_max(x, win=3.0, hop=1.0):
    m = A.meter()
    best = None
    n = x.shape[-1]
    w = int(win * SR)
    for i in range(0, max(1, n - w + 1), int(hop * SR)):
        v = A.lufs(x[:, i:i + w], m)
        if v is not None and (best is None or v > best):
            best = v
    return best


def loudest_window(x, win=120.0, hop=10.0):
    """Integrated LUFS of the loudest `win`-second span (the whole file when shorter)."""
    m = A.meter()
    n = x.shape[-1]
    w = int(win * SR)
    if n <= w:
        return A.lufs(x, m), 0.0
    best, at = None, 0.0
    for i in range(0, n - w + 1, int(hop * SR)):
        v = A.lufs(x[:, i:i + w], m)
        if v is not None and (best is None or v > best):
            best, at = v, i / SR
    return best, at


# ====================================================================== groove
@check("groove.tempo_constant")
def tempo_constant(ctx, step, p):
    P = ctx.P or {}
    bpm = P.get("bpm")
    bad = [f"{a.get('name')}: {a['bpm']} bpm" for a in P.get("arrangement") or []
           if a.get("bpm") not in (None, bpm)]
    for ly in ("form", "groove", "performance"):
        if ctx.marks(ly).get("tempo_plan") or ctx.layer(ly).get("tempo_map"):
            bad.append(f"{ly} declares a tempo plan")
    if P.get("tempo_map"):
        bad.append("the project has a tempo map")
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"{bpm} bpm")


@check("groove.four_on_floor")
def four_on_floor(ctx, step, p):
    kt = kick_tracks(ctx)
    if not kt:
        return R(None, "a kick track", fail=True, note="no kick track")
    phrase = int(p.get("fill_bar_every", 8) or 0)
    bad, n_bars = [], 0
    for name, ns in groups(ctx, kt):
        on = onsets(ns)
        bars = sorted({int(np.floor(x / 16 + 1e-6)) for x in on})
        sec0 = {s["name"]: s["bar0"] - 1 for s in secs(ctx)}
        for b in bars:
            n_bars += 1
            miss = [q for q in (0, 4, 8, 12) if not near(b * 16 + q, on)]
            if not miss:
                continue
            if phrase and name == "track":
                s = ctx.section_of16(b * 16)
                rel = b - (sec0.get(s["name"], 0) if s else 0)
                if rel % phrase == phrase - 1:
                    continue
            bad.append(f"{name} bar {b + 1}: no kick on beat {', '.join(str(q // 4 + 1) for q in miss)}")
    if not n_bars:
        return skip("the kick plays no bar")
    return R(n_bars - len(bad), n_bars, fail=bool(bad), items=bad, note="bars with the kick on every beat")


@check("groove.kick_slot_clear")
def kick_slot_clear(ctx, step, p):
    kt = kick_tracks(ctx)
    roles = set(p.get("roles") or ["bass", "upper-bass"])
    bt = [t for t in pitched_bass(ctx) if ctx.role(t) in roles or ctx.canon_role(t) in roles]
    if not kt or not bt:
        return skip("needs a kick and a bass track")
    bad, tot, hit = [], 0, 0
    for name, ns in groups(ctx, kt + bt):
        on = onsets([n for n in ns if n["track"] in kt])
        if not len(on):
            continue
        for t in bt:
            tr = ptrack(ctx, t)
            sc = tr.get("sidechain") or {}
            ducked = sc.get("source") in kt and p.get("ducked_ok", True) and ctx.canon_role(t) == "sub"
            for n in ns:
                if n["track"] != t:
                    continue
                tot += 1
                if near(n["pos16"], on) and not ducked:
                    hit += 1
                    if len(bad) < 30:
                        bad.append(f"{name}: {t} at bar {n['bar'] + 1} 16th {n['pos16'] % 16 + 1:g}")
    if not tot:
        return skip("the bass plays no note with the kick playing")
    share = hit / tot
    return R(rnd(share, 3), p.get("max_share", 0.0), fail=share > p.get("max_share", 0.0), items=bad,
             note="share of bass onsets on a kick")


@check("groove.bass_roll_accent")
def bass_roll_accent(ctx, step, p):
    kt, bt = kick_tracks(ctx), pitched_bass(ctx)
    if not kt or not bt:
        return skip("needs a kick and a bass track")
    lo, hi = p.get("range", [0.7, 0.9])
    ratios, bad = [], []
    for name, ns in groups(ctx, kt + bt):
        k = onsets([n for n in ns if n["track"] in kt])
        bn = {round(n["pos16"] * 4) / 4: n for n in ns if n["track"] in bt and n["midi"] is not None}
        for x in k:
            q = [bn.get(round((x + i) * 4) / 4) for i in (1, 2, 3)]
            if any(v is None for v in q) or (x + 0) in bn:
                continue
            ref = (q[1]["vel"] + q[2]["vel"]) / 2
            if not ref:
                continue
            r = q[0]["vel"] / ref
            ratios.append(r)
            if not lo - 1e-6 <= r <= hi + 1e-6 and len(bad) < 20:
                bad.append(f"{name} bar {int(x // 16) + 1} beat {int(x % 16 // 4) + 1}: {r:.2f}")
    if not ratios:
        return skip("no K-B-B-B beat (a kick followed by three bass 16ths)")
    share = 1 - len([r for r in ratios if not lo - 1e-6 <= r <= hi + 1e-6]) / len(ratios)
    return R(rnd(float(np.median(ratios)), 2), [lo, hi], fail=share < p.get("share", 1.0), items=bad,
             note=f"{len(ratios)} K-B-B-B beats, {share:.0%} in range")


@check("groove.halftime_backbeat")
def halftime_backbeat(ctx, step, p):
    st = snare_tracks(ctx)
    if not st:
        return R(None, p.get("share", 0.85), fail=True, note="no snare or clap track")
    drops = [s for s in secs(ctx) if sec_type(ctx, s) == "drop" and fsec(ctx, s["name"], "halftime") is not False]
    if not secs(ctx):
        gs = groups(ctx, st)
    else:
        if not drops:
            return skip("no drop section")
        names = {s["name"] for s in drops}
        gs = [("drops", [n for n in ctx.notes("written", st) if n["sec"] in names])]
    good, tot, bad = 0, 0, []
    for name, ns in gs:
        on = onsets(ns)
        for b in sorted({int(x // 16) for x in on}) if name != "drops" else \
                [b for s in drops for b in range(s["bar0"] - 1, s["bar0"] - 1 + s["bars"])]:
            tot += 1
            ok = near(b * 16 + 8, on) and not near(b * 16 + 4, on) and not near(b * 16 + 12, on)
            good += ok
            if not ok and len(bad) < 20:
                bad.append(f"{name} bar {b + 1}")
    if not tot:
        return skip("no drop bars")
    share = good / tot
    return R(rnd(share, 3), p.get("share", 0.85), fail=share < p.get("share", 0.85), items=bad,
             note="bars with the snare on beat 3 only")


# ====================================================================== bass (dubstep riffs)
@check("bass.sub_follows_riff")
def sub_follows_riff(ctx, step, p):
    sb, mb = sub_tracks(ctx), midbass_tracks(ctx)
    if not sb or not mb:
        return skip("needs a sub and a mid-bass track")
    exempt = {s["name"] for s in secs(ctx) if fsec(ctx, s["name"], "sub_only")}
    good, tot, bad = 0, 0, []
    for name, ns in groups(ctx, sb + mb):
        ms = [n for n in ns if n["track"] in mb and n["midi"] is not None]
        for n in ns:
            if n["track"] not in sb or n["midi"] is None or n.get("sec") in exempt:
                continue
            tot += 1
            ok = any(abs(m["pos16"] - n["pos16"]) <= TOL and m["midi"] % 12 == n["midi"] % 12 for m in ms)
            good += ok
            if not ok and len(bad) < 20:
                bad.append(f"{name} bar {n['bar'] + 1} 16th {n['pos16'] % 16 + 1:g}")
    if not tot:
        return skip("the sub plays no note outside sub_only sections")
    share = good / tot
    return R(rnd(share, 3), p.get("share", 0.9), fail=share < p.get("share", 0.9), items=bad,
             note="sub onsets on a mid-bass onset of the same pitch class")


RATE_RE = re.compile(r"^r=(.+)$")


def declared_rates(ctx, t):
    out = set()
    for inst in insts(ctx, t):
        for key in ("mod", "lfo"):
            for m in inst.get(key) or []:
                if isinstance(m, dict) and m.get("rate") is not None:
                    out.add(str(m["rate"]))
        out |= {str(r) for r in inst.get("rates") or []}
    return out


@check("bass.rate_in_palette")
def rate_in_palette(ctx, step, p):
    mb = midbass_tracks(ctx)
    if not mb:
        return skip("no mid-bass track")
    tot, bad = 0, []
    for name, ns in groups(ctx, mb):
        for n in ns:
            for a in n.get("art") or []:
                m = RATE_RE.match(str(a))
                if not m:
                    continue
                tot += 1
                if m.group(1) not in declared_rates(ctx, n["track"]):
                    bad.append(f"{n['track']} bar {n['bar'] + 1}: r={m.group(1)} not in "
                               f"{sorted(declared_rates(ctx, n['track'])) or 'no declared rate'}")
    if not tot:
        return na("no riff note names a modulation rate (each plays its sound's own)")
    share = 1 - len(bad) / tot
    return R(rnd(share, 3), p.get("share", 1.0), fail=share < p.get("share", 1.0), items=bad[:20])


def sounding(ns, lo16, hi16):
    """Sorted, merged [a, b] spans (16ths) where the notes sound inside [lo16, hi16]."""
    sp = sorted((max(lo16, n["pos16"]), min(hi16, n["pos16"] + max(n["dur16"], 0.25))) for n in ns
                if n["pos16"] < hi16 and n["pos16"] + max(n["dur16"], 0.25) > lo16)
    out = []
    for a, b in sp:
        if out and a <= out[-1][1] + 1e-6:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def longest_rest(ns, lo16, hi16):
    sp = sounding(ns, lo16, hi16)
    edges = [lo16] + [x for ab in sp for x in ab] + [hi16]
    return max(edges[i + 1] - edges[i] for i in range(0, len(edges), 2))


@check("bass.riff_gaps")
def riff_gaps(ctx, step, p):
    p = ov(ctx, p)
    mb = midbass_tracks(ctx)
    if not mb:
        return skip("no mid-bass track")
    drops = [s for s in secs(ctx) if sec_type(ctx, s) == "drop"]
    if not drops:
        return skip("no drop section")
    ns = ctx.notes("written", mb)
    bad, halves = [], 0
    for s in drops:
        if strand(ctx) == "riddim" and fsec(ctx, s["name"], "loop") == "long":
            continue
        b0 = s["bar0"] - 1
        for h in range(0, s["bars"], 8):
            bars = range(b0 + h, b0 + min(h + 8, s["bars"]))
            ok = sum(longest_rest(ns, b * 16, b * 16 + 16) >= p.get("rest16", 2) - 1e-6 for b in bars)
            halves += 1
            if ok < p.get("min_bars", 4) * len(bars) / 8:
                bad.append(f"{s['name']} bars {b0 + h + 1}-{b0 + h + len(bars)}: {ok} of {len(bars)} bars rest")
    if not halves:
        return na("every drop is a declared long loop (riddim)")
    return R(halves - len(bad), halves, fail=bool(bad), items=bad, note="drop halves with enough resting bars")


# ====================================================================== brief
@check("brief.sub_root_range")
def sub_root_range(ctx, step, p):
    pr = brief(ctx).get("proposed") or {}
    k = pr.get("key") or brief(ctx).get("key_proposed") or (ctx.P or {}).get("key")
    pk = parse_key(k) if k else None
    if not pk:
        return skip("no proposed key")
    lo, hi = p.get("range_hz", [40, 60])
    tol = p.get("tol_hz", 2.0)
    f = [hz(24 + pk[0] + 12 * o) for o in (0, 1)]  # the tonic in octave 1 (C1 = midi 24) and 2
    ok = any(lo - tol <= x <= hi + tol for x in f)
    best = min(f, key=lambda x: abs(x - (lo + hi) / 2))
    return R(f"{NAMES[pk[0]]}1 {rnd(best, 1)} Hz", [lo, hi], fail=not ok,
             note="the tonic's lowest octave against the sub range")


def _proposed_bpm(ctx):
    b = brief(ctx)
    return b.get("tempo_proposed", (b.get("proposed") or {}).get("bpm"))


@check("brief.strand_detail")
def strand_detail_check(ctx, step, p):
    """`strand_detail` names schools the genre lists, each allowed in the brief's strand, and the proposed tempo
    lies in each detail's own range (a deviation entry for `strand_detail` waives the tempo; one for `tempo_proposed`
    only lets brief.in_genre_range pass a detail tempo outside the host strand's range)."""
    from .music import _range, _deviation
    det = strand_detail(ctx)
    if not det:
        return na("no strand_detail in the brief")
    table = p.get("details") or {}
    st = brief(ctx).get("strand")
    bpm = _proposed_bpm(ctx)
    tr = _range(bpm) if bpm is not None else None
    waived = _deviation(brief(ctx), "strand_detail")
    bad = []
    for d in det:
        if d not in table:
            bad.append(f"strand_detail {d!r} not one of {sorted(table)}")
            continue
        row = table[d] or {}
        hosts = row.get("strands")
        if hosts is not None and st not in hosts:
            bad.append(f"{d} belongs to the strand{'s' if len(hosts) > 1 else ''} {hosts}, not {st!r}")
        if row.get("tempo") and tr and not waived:
            lo, hi = _range(row["tempo"])
            if tr[0] < lo - 1e-9 or tr[1] > hi + 1e-9:
                bad.append(f"tempo {bpm} outside {d}'s {lo:g}-{hi:g}")
    return R({"strand": st, "strand_detail": det, "tempo": bpm}, {d: table.get(d) for d in det}, fail=bool(bad),
             items=bad)


@check("brief.cut_length")
def cut_length(ctx, step, p):
    """`cut` is one of the genre's cuts (absent: `extended`), and the proposed `length` lies in the cut's range."""
    from .music import _len_range, _deviation
    cuts = p.get("cuts") or {}
    c = cut(ctx)
    if c not in cuts:
        return R(c, sorted(cuts), fail=True, note=f"cut {c!r} not one of {sorted(cuts)}")
    ln = brief(ctx).get("length")
    if not ln:
        return R(c, cuts[c], note="no length proposed")
    lr, br = _len_range(cuts[c]), _len_range(ln) or _len_range([ln, ln])
    if not lr or not br:
        return skip(f"length {ln!r} or the cut's range {cuts[c]!r} not readable")
    out = (br[0] < lr[0] - 1e-6 or br[1] > lr[1] + 1e-6) and not _deviation(brief(ctx), "length")
    return R({"cut": c, "length": ln}, {c: cuts[c]}, fail=out,
             items=[f"length {ln} outside the {c} cut's {cuts[c]}"] if out else [])


# ====================================================================== palette: single sounds
def low_body(x, below_hz=130.0, min_db=-15.0):
    """True when a hit carries a low body: its energy under `below_hz` within `min_db` of its whole energy (a click
    or top layer, high-passed, sits far under; hand-tuned)."""
    x = np.asarray(x, float)
    tot = float(10 * np.log10(np.mean(x ** 2) + 1e-20))
    return band_db(x, 25.0, below_hz) - tot >= min_db


def kick_f0(ctx, t):
    x = drum_hit(ctx, t)
    return None if x is None or not low_body(x) else fundamental(x)


def key_roots(ctx, per_section):
    if per_section and secs(ctx):
        out = {}
        for s in secs(ctx):
            pk = parse_key(ctx.section_key(s["name"]) or "")
            if pk:
                out.setdefault(pk[0], pk)
        return list(out.values())
    pk = parse_key(ctx.section_key() or "")
    return [pk] if pk else []


@check("palette.kick_tuning", needs=("layers", "stems"))
def kick_tuning(ctx, step, p):
    """Each kick rendered alone: its body's fundamental within range_hz, on a note (within `cents`), its pitch class
    the key's root (or a chord tone with on: tone)."""
    p = ov(ctx, p)
    kt = kick_tracks(ctx)
    if not kt:
        return R(None, p.get("range_hz"), fail=True, note="no kick track")
    lo, hi = p.get("range_hz", [45, 60])
    keys = key_roots(ctx, p.get("per_section", False))
    bad, vals = [], []
    f0s = {t: kick_f0(ctx, t) for t in kt}
    bodied = any(f is not None for f in f0s.values())
    for t in kt:
        f0 = f0s[t]
        if f0 is None:
            if bodied:
                vals.append(f"{t}: a top layer (no low body)")
            else:
                bad.append(f"{t}: no low body to measure")
            continue
        m = midi_of_hz(f0)
        vals.append(f"{t} {f0:.1f} Hz ({note_name(m)}{'' if abs(m - round(m)) < 0.35 else ' off-pitch'})")
        if not lo <= f0 <= hi:
            bad.append(f"{t}: {f0:.1f} Hz outside {lo}-{hi}")
        if abs(m - round(m)) > p.get("cents", 35) / 100:
            bad.append(f"{t}: {f0:.1f} Hz is between notes")
        pc = int(round(m)) % 12
        for pk in keys:
            ok = pc == pk[0] if p.get("on", "root") == "root" else pc in (pk[2] or [pk[0]])
            if not ok:
                bad.append(f"{t}: {NAMES[pc]} is not {'the root' if p.get('on', 'root') == 'root' else 'a tone'} "
                           f"of {NAMES[pk[0]]} {pk[1]}")
    note = None if keys else "no key declared: the pitch class is not checked"
    return R(vals, [lo, hi], fail=bool(bad), items=bad, note=note)


@check("palette.kick_length", needs=("layers", "stems"))
def kick_length(ctx, step, p):
    """Each kick rendered alone: the time for its band under below_hz to fall drop_db; fails over an 8th note at the
    tempo (top layers without a low body exempt)."""
    kt = kick_tracks(ctx)
    if not kt:
        return skip("no kick track")
    eighth = 60.0 / (ctx.bpm or 120) / 2
    bad, vals = [], []
    hits = {t: drum_hit(ctx, t) for t in kt}
    bodies = {t for t, x in hits.items() if x is not None and low_body(x)}
    for t in kt:
        x = hits[t]
        if x is None:
            continue
        if bodies and t not in bodies:
            vals.append(f"{t}: a top layer (no low body)")
            continue
        ft = fall_time(x, p.get("below_hz", 150), p.get("drop_db", 20))
        vals.append(f"{t} {rnd(ft or -1, 3)} s")
        if ft is None or ft > eighth:
            bad.append(f"{t}: the low band takes {'longer than the hit' if ft is None else f'{ft * 1000:.0f} ms'} "
                       f"to fall {p.get('drop_db', 20)} dB (an 8th is {eighth * 1000:.0f} ms)")
    if not vals:
        return skip("no kick sound to render")
    return R(vals, f"<= {eighth * 1000:.0f} ms", fail=bool(bad), items=bad)


@check("palette.snare_body", needs=("layers", "stems"))
def snare_body(ctx, step, p):
    """Each snare rendered alone: its strongest third-octave band under 1 kHz within range_hz."""
    st = snare_tracks(ctx, clap=False) or snare_tracks(ctx)
    if not st:
        return skip("no snare track")
    lo, hi = p.get("range_hz", [180, 250])
    bad, vals = [], []
    for t in st:
        x = drum_hit(ctx, t)
        if x is None:
            continue
        c = band_peak_hz(x, lo, hi)
        vals.append(f"{t} {c:g} Hz")
        if not lo <= c <= hi:
            bad.append(f"{t}: strongest band under 1 kHz at {c:g} Hz")
    if not vals:
        return skip("no snare sound to render")
    return R(vals, [lo, hi], fail=bool(bad), items=bad)


def typical_midi(ctx, t, default=36):
    ms = [n["midi"] for n in (ctx.notes("written", [t]) if ctx.sections() else
                              [m for _, ns in groups(ctx, [t]) for m in ns]) if n["midi"] is not None]
    return int(np.median(ms)) if ms else default


@check("clarity.sub_purity", needs=("layers", "stems"))
def sub_purity(ctx, step, p):
    """Each sub track rendered alone for two beats on its typical note: the harmonics above `above` (at most
    -harm_db against the fundamental) and the side under the mid (at least side_db)."""
    sb = sub_tracks(ctx)
    if not sb:
        return skip("no sub track")
    bad, vals = [], []
    for t in sb:
        m = typical_midi(ctx, t, 33)
        st = tone(ctx, t, m, beats=2)
        if st is None:
            continue
        hp = harmonic_profile(st.mean(0), hz(m), p.get("upto", 10)) or {}
        above = {k: v for k, v in hp.items() if k > p.get("above", 3)}
        worst = max(above.values()) if above else -120.0
        sm = side_under_mid(st)
        vals.append(f"{t}: harmonics above the {p.get('above', 3)}rd {worst:.1f} dB, side {-sm:.1f} dB")
        if worst > -p.get("harm_db", 30):
            k = max(above, key=above.get)
            bad.append(f"{t}: harmonic {k} at {worst:.1f} dB")
        if sm < p.get("side_db", 30):
            bad.append(f"{t}: side only {sm:.1f} dB under the mid")
    if not vals:
        return skip("no sub sound to render")
    return R(vals, {"harm_db": -p.get("harm_db", 30), "side_db": -p.get("side_db", 30)}, fail=bool(bad), items=bad)


@check("palette.timbre_motion", needs=("layers", "stems"))
def timbre_motion(ctx, step, p):
    """Each synthesized mid-bass rendered alone for a beat on its typical note: the spectral centroid's travel in
    octaves; fails under min_oct."""
    mb = [t for t in midbass_tracks(ctx) if ctx.inst_type(t) not in ("sampler",)]
    if not mb:
        return skip("no synthesized mid-bass track")
    bad, vals = [], []
    for t in mb:
        m = typical_midi(ctx, t, 41)
        st = tone(ctx, t, m, beats=1)
        if st is None:
            continue
        beat = 60.0 / (ctx.bpm or 140)
        tr = centroid_travel(st.mean(0), 0.01, beat * 0.95)
        if tr is None:
            continue
        vals.append(f"{t} {tr:.2f} oct")
        if tr < p.get("min_oct", 0.4):
            bad.append(f"{t}: centroid moves {tr:.2f} octave over a beat")
    if not vals:
        return skip("no mid-bass sound to render")
    return R(vals, p.get("min_oct", 0.4), fail=bool(bad), items=bad, soft=False)


SYNC_RE = re.compile(r"^\d+(\.\d+)?/\d+[td]?$|^\d+(\.\d+)?\s*bars?$")


@check("palette.mod_synced")
def mod_synced(ctx, step, p):
    mb = midbass_tracks(ctx)
    if not mb:
        return skip("no mid-bass track")
    bad, n = [], 0
    for t in mb:
        for inst in insts(ctx, t):
            for key in ("mod", "lfo"):
                for i, m in enumerate(inst.get(key) or []):
                    if not isinstance(m, dict) or (m.get("type") == "env" and not m.get("loop")):
                        continue
                    if m.get("roughness") or m.get("purpose") == "roughness":
                        continue
                    n += 1
                    r = m.get("rate")
                    if not (isinstance(r, str) and SYNC_RE.match(r.strip())):
                        bad.append(f"{t} {key}.{i}: rate {r!r} is not a note value")
                    if m.get("retrig") is False or m.get("phase") == "grid":
                        bad.append(f"{t} {key}.{i}: not retriggered per note")
    if not n:
        return na("no LFO or looping envelope on a mid-bass sound")
    return R(n - len(bad), n, fail=bool(bad), items=bad, note="synced, retriggered modulators")


MOTION_KEYS = ("drift", "lfo", "mod", "vibrato", "vib_delay", "pwm", "pw_mod", "pos_mod", "env2", "wavetable_mod",
               "motion")


@check("palette.motion_declared")
def motion_declared(ctx, step, p):
    roles = set(p.get("roles") or ["lead", "pad"])
    ts = [t for t in ctx.tracks if ctx.role(t) in roles or ctx.canon_role(t) in roles]
    if not ts:
        return skip(f"no {'/'.join(sorted(roles))} track")
    bad = []
    for t in ts:
        found = [k for inst in insts(ctx, t) for k in MOTION_KEYS if inst.get(k) not in (None, 0, 0.0, [], {}, False)]
        if not found:
            bad.append(f"{t}: no moving parameter ({', '.join(MOTION_KEYS[:6])}...)")
    return R(len(ts) - len(bad), len(ts), fail=bool(bad), items=bad, note="tracks with a declared motion")


def _hpf_hz(tr):
    out = []
    for f in tr.get("fx") or []:
        if isinstance(f, dict) and f.get("type") in ("hpf", "highpass"):
            out.append(f.get("hz") or f.get("freq") or 0)
    eq = tr.get("eq")
    if isinstance(eq, dict):
        out += [eq.get(k) for k in ("hpf", "hp") if eq.get(k)]
    return max(out) if out else 0


@check("palette.sub_sources")
def sub_sources(ctx, step, p):
    """Sub sources sounding together: sub/808 tracks and rumble returns (per bar); a cap on sub tracks; the bass's
    high-pass."""
    sb = sub_tracks(ctx)
    rum = rumble_returns(ctx)
    bad = []
    if p.get("max_tracks") is not None and len(sb) > p["max_tracks"]:
        bad.append(f"{len(sb)} sub tracks ({', '.join(sb)}); at most {p['max_tracks']}")
    if p.get("bass_hpf_max") is not None:
        for t in pitched_bass(ctx):
            h = _hpf_hz(ptrack(ctx, t))
            if h and h > p["bass_hpf_max"]:
                bad.append(f"{t}: high-passed at {h} Hz (the bass carries the sub)")
    worst = 0
    if p.get("max_sources") is not None:
        keys = {k: v.get("key") for k, v in rum.items()}
        src = sb + [k for k in keys.values() if k]
        for name, ns in groups(ctx, src):
            per = {}
            for n in ns:
                b = int(n["pos16"] // 16)
                for t in [n["track"]] if n["track"] in sb else []:
                    per.setdefault(b, set()).add(t)
                for r, k in keys.items():
                    if n["track"] == k:
                        per.setdefault(b, set()).add(f"({r})")
            for b, s in sorted(per.items()):
                worst = max(worst, len(s))
                if len(s) > p["max_sources"] and len(bad) < 20:
                    bad.append(f"{name} bar {b + 1}: {', '.join(sorted(s))}")
    return R(worst if p.get("max_sources") is not None else len(sb),
             p.get("max_sources", p.get("max_tracks")), fail=bool(bad), items=bad,
             note=f"sub tracks {sb or 'none'}; rumbles {list(rum) or 'none'}")


@check("palette.rumble_shape", needs=("layers", "stems"))
def rumble_shape(ctx, step, p):
    """Each rumble return: its kick duck at least min_duck_db and mono (error), its low-pass and high-pass within
    lpf_hz and hpf_hz, and, from a one-bar render of kick and rumble, its level half-way through the beat
    under_kick_db under the kick (warn)."""
    rum = rumble_returns(ctx)
    if not rum:
        return na("no rumble")
    import techno as TE
    bad, soft_bad, vals = [], [], []
    for r, cfg in rum.items():
        q = dict(TE.RUMBLE, **cfg)
        if "lpf" not in cfg and cfg.get("tone") in TE.RUMBLE_LPF:
            q["lpf"] = TE.RUMBLE_LPF[cfg["tone"]]
        lo, hi = p.get("lpf_hz", [90, 800])
        if not lo <= float(q["lpf"]) <= hi:
            soft_bad.append(f"{r}: low-pass {q['lpf']} Hz outside {lo}-{hi}")
        lo, hi = p.get("hpf_hz", [20, 30])
        if not lo <= float(q["hpf"]) <= hi:
            soft_bad.append(f"{r}: high-pass {q['hpf']} Hz outside {lo}-{hi}")
        if float(q["duck_db"]) < p.get("min_duck_db", 12):
            bad.append(f"{r}: ducks {q['duck_db']} dB on the kick (at least {p.get('min_duck_db', 12)})")
        wide = [f.get("type") for f in cfg.get("fx") or [] if isinstance(f, dict) and
                f.get("type") in ("width", "stereo", "chorus", "haas", "widen", "ensemble")]
        if wide or cfg.get("width") not in (None, 0):
            bad.append(f"{r}: not mono ({', '.join(wide) or 'width'})")
        vals.append(f"{r}: lpf {q['lpf']:g} hpf {q['hpf']:g} duck {q['duck_db']:g} dB")
        # the level half-way through the beat, against the kick, from a one-bar render of kick and rumble
        if p.get("measure", True) and cfg.get("key") in ctx.tracks:
            mid = rumble_mid_beat(ctx, cfg["key"], r)
            if mid is not None:
                vals.append(f"{r}: {mid:.1f} dB under the kick at mid-beat")
                lo, hi = p.get("under_kick_db", [5, 10])
                if not lo <= mid <= hi:
                    soft_bad.append(f"{r}: {mid:.1f} dB under the kick half-way through the beat (window {lo}-{hi})")
    return R(vals, {k: p.get(k) for k in ("lpf_hz", "hpf_hz", "min_duck_db", "under_kick_db")}, fail=bool(bad),
             soft=bool(soft_bad), items=bad + soft_bad)


def rumble_mid_beat(ctx, k, r):
    """dB the rumble's 30-150 Hz level half-way through the beat lies under the kick's level over its first half
    beat (a one-bar render of the kick and its rumble; the measure of fitrumble.py, docs/MANUAL.md "The rumble")."""
    def f():
        import studio as ST
        P = ctx.P or {}
        tr = copy.deepcopy(P["tracks"][k])
        for x in ("sidechain", "bus", "send_reverb", "send_delay"):
            tr.pop(x, None)
        cfg = rumble_returns(ctx)[r]
        if not tr.get("rumble"):
            tr["sends"] = {r: 1.0}
        Q = {"title": "rumble", "bpm": P.get("bpm", 130), "seed": P.get("seed", 1), "tracks": {k: tr},
             "patterns": {"p": {"bars": 2, k: "x...x...x...x..." * 2}},
             "arrangement": [{"name": "s", "bars": 2, "play": ["p"]}],
             "mix": {"returns": {r: cfg}} if not tr.get("rumble") else {}, "master": {}}
        out = {}
        try:
            _quiet(lambda: ST.render(Q, stem_hook=lambda n, st: out.__setitem__(n, np.array(st, dtype=np.float64))))
        except Exception:
            return None
        if k not in out or f"({r})" not in out:
            return None
        beat = 60.0 / Q["bpm"]
        kk, rr = bandpass(out[k].mean(0), 30, 150), bandpass(out[f"({r})"].mean(0), 30, 150)
        d = []
        for i in range(4, 8):  # the second bar: the rumble's tail has built up
            a = int(i * beat * SR)
            kl = np.sqrt(np.mean(kk[a:a + int(beat / 2 * SR)] ** 2)) + 1e-12
            m0, m1 = a + int(0.45 * beat * SR), a + int(0.55 * beat * SR)
            rl = np.sqrt(np.mean(rr[m0:m1] ** 2)) + 1e-12
            d.append(20 * np.log10(kl / rl))
        return float(np.median(d))
    return ctx._once(("el_rumble", k, r), f)


@check("palette.bass_decay", needs=("layers", "stems"))
def bass_decay(ctx, step, p):
    """Each bass note has fallen `min_db` by the next kick's onset (K-B-B-B: the third 16th note's tail at the
    next beat), measured on the bass rendered alone playing its first bar."""
    bt = pitched_bass(ctx)
    if not bt:
        return skip("no bass track")
    bad, vals = [], []
    for t in bt:
        m = typical_midi(ctx, t, 33)
        nm = note_name(m)
        part = " ".join(f"{q}:{nm}:1" for q in range(16) if q % 4)  # the rolling bass: three 16ths a beat
        st = solo(ctx, t, part)
        if st is None:
            continue
        x = st.mean(0)
        e, hop = env_db_frames(x, 0.002)
        six = 60.0 / (ctx.bpm or 145) / 4
        downs = []
        for beat in range(1, 4):
            k = int(beat * 4 * six / hop)
            pk = e[max(0, k - int(4 * six / hop)):k].max() if k > 0 else None
            if pk is None:
                continue
            downs.append(float(pk - e[min(k, len(e) - 1)]))
        if not downs:
            continue
        d = min(downs)
        vals.append(f"{t} {d:.1f} dB")
        if d < p.get("min_db", 20):
            bad.append(f"{t}: only {d:.1f} dB down at the kick's onset")
    if not vals:
        return skip("no bass sound to render")
    return R(vals, p.get("min_db", 20), fail=bool(bad), items=bad)


# ====================================================================== melody
def melody_patterns(ctx):
    pats = (ctx.layer("melody").get("patterns") or {})
    return {k: v for k, v in pats.items() if isinstance(v, dict)}


def is_theme(ctx, pn):
    th = ctx.marks("melody").get("theme")
    return pn == th or (isinstance(th, list) and pn in th) or "theme" in pn.lower()


@check("melody.hook_length")
def hook_length(ctx, step, p):
    pats = melody_patterns(ctx)
    hook = ctx.marks("melody").get("hook")
    if hook and hook in pats:
        pats = {hook: pats[hook]}
    if not pats:
        return R(None, p.get("motif_bars"), fail=True, note="no melody pattern")
    lo, hi = p.get("motif_bars", [1, 8])
    th = p.get("theme_bars")
    bad, vals = [], []
    for pn, pat in pats.items():
        b = float(pat.get("bars", 1))
        vals.append(f"{pn} {b:g}")
        if th and is_theme(ctx, pn):
            if b not in [float(x) for x in th]:
                bad.append(f"{pn}: a theme of {b:g} bars (allowed {th})")
        elif not lo <= b <= hi:
            bad.append(f"{pn}: {b:g} bars (a hook cell is {lo}-{hi})")
    return R(vals, {"motif": [lo, hi], "theme": th}, fail=bool(bad), items=bad)


@check("melody.theme_length")
def theme_length(ctx, step, p):
    pats = melody_patterns(ctx)
    th = [pn for pn in pats if is_theme(ctx, pn)] or list(pats)[:1]
    if not th:
        return R(None, p.get("bars"), fail=True, note="no theme pattern")
    allowed = [float(x) for x in p.get("bars", [8, 16])]
    loops = []
    for c in ctx.charts():
        try:
            n = ctx.chart_len16(c) / 16
        except Exception:
            n = None
        if n:
            loops.append(n)
    bad, vals = [], []
    for pn in th:
        b = float(pats[pn].get("bars", 1))
        vals.append(f"{pn} {b:g} bars")
        if b not in allowed:
            bad.append(f"{pn}: {b:g} bars (allowed {allowed})")
        if loops and not any(L and abs(b / L - round(b / L)) < 1e-6 and b >= L for L in loops):
            bad.append(f"{pn}: {b:g} bars is not a whole number of chord loops ({sorted(set(loops))})")
    return R(vals, allowed, fail=bool(bad), items=bad, note=None if loops else "no chart to fit")


@check("melody.hook_ref")
def hook_ref(ctx, step, p):
    ml = ctx.layer("melody")
    ref = ml.get("hook_ref") or ctx.marks("melody").get("hook_ref")
    if ref:
        gp = ctx.layer("groove").get("patterns") or {}
        in_groove = any(ref in pat for pat in gp.values() if isinstance(pat, dict))
        if ref in ctx.tracks and (in_groove or not gp):
            return R(ref, "a groove track", note="the hook is the riff")
        return R(ref, "a groove track", fail=True, note=f"hook_ref '{ref}' names no groove track")
    hook = ctx.marks("melody").get("hook") or ctx.marks("melody").get("theme")
    if hook and (hook in melody_patterns(ctx) or hook in ctx.tracks):
        return R(hook, "a hook", note="a theme marked as the hook")
    return R(None, "hook_ref or a theme marked as the hook", fail=True,
             note="the melody layer names no hook (hook_ref: <groove track>, or marks.hook: <pattern>)")


# ====================================================================== form
@check("form.dj_ends")
def dj_ends(ctx, step, p):
    p = ov(ctx, p)
    ss = secs(ctx)
    if not ss:
        return skip("no arrangement")
    bad = []
    if p.get("dj", True) is False:
        mx = p.get("intro_max_bars", 8)
        if ss[0]["bars"] > mx:
            bad.append(f"intro {ss[0]['name']}: {ss[0]['bars']} bars (at most {mx} in this cut)")
        return R(ss[0]["bars"], mx, fail=bool(bad), items=bad, note="no DJ ends in this cut")
    lo, hi = p.get("bars", [16, 32])
    win = int(p.get("window_bars", 16))
    allowed = set(p.get("roles") or ["kick", "sub", "hats", "perc"])
    later = set(p.get("intro_second_half_roles") or [])
    tb = total_bars(ctx)
    ends = [("intro", ss[0], 0, min(win, tb)), ("outro", ss[-1], max(0, tb - win), tb)]
    if len(ss) == 1:
        bad.append("a single section has no DJ ends")
    for which, s, b0, b1 in ends:
        if not lo <= s["bars"] <= hi:
            bad.append(f"{which} {s['name']}: {s['bars']} bars (allowed {lo}-{hi})")
        for n in ctx.notes("written"):
            if not b0 <= n["bar"] < b1:
                continue
            r, cr = ctx.role(n["track"]), ctx.canon_role(n["track"])
            ok = r in allowed or cr in allowed
            if not ok and which == "intro" and (r in later or cr in later) and n["bar"] >= b0 + (b1 - b0) // 2:
                ok = True
            if not ok:
                msg = f"{which}: {n['track']} ({r}) sounds in bars {b0 + 1}-{b1}"
                if msg not in bad:
                    bad.append(msg)
    return R([ss[0]["bars"], ss[-1]["bars"]], {"bars": [lo, hi], "roles": sorted(allowed)}, fail=bool(bad),
             items=bad)


def kick_bars(ctx):
    return {n["bar"] for n in ctx.notes("written", kick_tracks(ctx))}


def track_bars(ctx, tracks):
    return {n["bar"] for n in ctx.notes("written", tracks)}


@check("form.kick_presence")
def kick_presence(ctx, step, p):
    p = ov(ctx, p)
    if not secs(ctx):
        return skip("no arrangement")
    kb = kick_bars(ctx)
    if not kb:
        return R(None, "the kick", fail=True, note="the kick never plays")
    tb = total_bars(ctx)
    mx = p.get("breakdown_max_bars", 32)
    stop = p.get("stop_max_bars", 1)
    bad = []
    for b in blocks(ctx, "breakdown"):
        if b["bars"] > mx:
            bad.append(f"breakdown {b['name']}: {b['bars']} bars (at most {mx})")
    brk = {x for b in blocks(ctx, "breakdown") for x in range(b["bar0"] - 1, b["bar0"] - 1 + b["bars"])}
    run = []
    for x in list(range(min(kb), max(kb) + 1)) + [None]:
        if x is not None and x not in kb and x not in brk:
            run.append(x)
            continue
        if len(run) > stop:
            bad.append(f"bars {run[0] + 1}-{run[-1] + 1}: no kick outside a breakdown ({len(run)} bars)")
        run = []
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"{tb - len(kb)} bars without the kick")


def _silent_in(ctx, blk, tracks):
    bars = set(range(blk["bar0"] - 1, blk["bar0"] - 1 + blk["bars"]))
    return not (track_bars(ctx, tracks) & bars)


@check("form.break_routine")
def break_routine(ctx, step, p):
    p = ov(ctx, p)
    if p.get("exempt") or set(strand_detail(ctx)) & set(p.get("exempt_detail") or []):
        return na("exempt for this strand")
    if not secs(ctx):
        return skip("no arrangement")
    tb = total_bars(ctx)
    bad = []
    brks, drops = blocks(ctx, "breakdown"), blocks(ctx, "drop")
    silent = kick_tracks(ctx) + (pitched_bass(ctx) if "bass" in (p.get("silent") or ["kick"]) else [])
    lo, hi = p.get("breakdown_bars", [16, 64])
    if p.get("drops"):
        dlo, dhi = p["drops"]
        if not dlo <= len(drops) <= dhi:
            bad.append(f"{len(drops)} drops (allowed {dlo}-{dhi})")
    if not brks:
        bad.append("no section typed breakdown")
        return R(0, 1, fail=True, items=bad)
    big = max(brks, key=lambda b: b["bars"])
    if not lo <= big["bars"] <= hi:
        bad.append(f"breakdown {big['name']}: {big['bars']} bars (allowed {lo}-{hi})")
    if not _silent_in(ctx, big, silent):
        bad.append(f"breakdown {big['name']}: the {'kick and bass' if len(silent) > len(kick_tracks(ctx)) else 'kick'}"
                   " still play")
    if p.get("position"):
        a, b = p["position"]
        mid = (big["bar0"] - 1) / tb if tb else 0
        if not a <= mid <= b:
            bad.append(f"breakdown {big['name']} starts at {mid:.0%} of the track (allowed {a:.0%}-{b:.0%})")
    if p.get("other_breaks_max") is not None:
        for b in brks:
            if b is not big and b["bars"] > p["other_breaks_max"]:
                bad.append(f"break {b['name']}: {b['bars']} bars (other breaks at most {p['other_breaks_max']})")
    if p.get("build_bars") or p.get("drop_min_bars"):
        ss = secs(ctx)
        names = [s["name"] for s in ss]
        for b in brks:
            last = names.index(b["secs"][-1])
            nxt = ss[last + 1:]
            build = [s for s in nxt[:1] if sec_type(ctx, s) == "build"]
            if p.get("build_bars"):
                blo, bhi = p["build_bars"]
                if not build:
                    bad.append(f"breakdown {b['name']}: no build follows")
                elif not blo <= build[0]["bars"] <= bhi:
                    bad.append(f"build {build[0]['name']}: {build[0]['bars']} bars (allowed {blo}-{bhi})")
            dpos = nxt[len(build):]
            drop = next((d for d in drops if dpos and d["name"] == dpos[0]["name"]), None)
            if p.get("drop_min_bars") and b is big:
                if not drop:
                    bad.append(f"breakdown {b['name']}: no drop follows its build")
                elif drop["bars"] < p["drop_min_bars"]:
                    bad.append(f"drop {drop['name']}: {drop['bars']} bars (at least {p['drop_min_bars']})")
    return R({"breakdown": big["bars"], "drops": len(drops)}, {k: v for k, v in p.items() if k != "silent"},
             fail=bool(bad), items=bad)


@check("form.radio_shape")
def radio_shape(ctx, step, p):
    if cut(ctx) != "radio":
        return na("not a radio cut")
    if not secs(ctx):
        return skip("no arrangement")
    drops, brks = blocks(ctx, "drop"), blocks(ctx, "breakdown")
    bad = []
    lo, hi = p.get("first_drop_s", [40, 65])
    if not drops:
        bad.append("no drop")
    else:
        t = drops[0]["start"]
        if not lo <= t <= hi:
            bad.append(f"the first drop starts at {t:.0f} s (allowed {lo}-{hi})")
    if len(drops) != p.get("drops", 2):
        bad.append(f"{len(drops)} drops (a radio cut has {p.get('drops', 2)})")
    if len(brks) != p.get("breakdowns", 1):
        bad.append(f"{len(brks)} breakdowns (a radio cut has {p.get('breakdowns', 1)})")
    return R({"first_drop_s": rnd(drops[0]["start"], 1) if drops else None, "drops": len(drops),
              "breakdowns": len(brks)}, {"first_drop_s": [lo, hi]}, fail=bool(bad), items=bad)


@check("form.drops")
def drops_form(ctx, step, p):
    if not secs(ctx):
        return skip("no arrangement")
    drops = [s for s in secs(ctx) if sec_type(ctx, s) == "drop"]
    # dubstep: each drop section is a drop (drop 1, drop 2 are often adjacent sections named apart)
    merged = blocks(ctx, "drop") if p.get("merge_adjacent") else [dict(s, secs=[s["name"]]) for s in drops]
    bad, soft_bad = [], []
    if len(merged) < p.get("min", 2):
        bad.append(f"{len(merged)} drops (at least {p.get('min', 2)})")
    lo, hi = p.get("bars", [16, 32])
    for d in merged:
        if not lo <= d["bars"] <= hi or d["bars"] % p.get("half", 8):
            bad.append(f"drop {d['name']}: {d['bars']} bars (allowed {lo}-{hi} in {p.get('half', 8)}-bar halves)")
    if merged:
        a, b = p.get("first_bar", [17, 49])
        if not a <= merged[0]["bar0"] <= b:
            soft_bad.append(f"the first drop starts at bar {merged[0]['bar0']} (aim {a}-{b})")
    return R({"drops": len(merged), "first_bar": merged[0]["bar0"] if merged else None},
             {"min": p.get("min", 2), "bars": [lo, hi], "first_bar": p.get("first_bar", [17, 49])},
             fail=bool(bad), soft=bool(soft_bad), items=bad + soft_bad)


def bar_sig(ns, b, tracks):
    return tuple(sorted((n["track"], round(n["pos16"] - b * 16, 2), n["midi"]) for n in ns
                        if n["bar"] == b and n["track"] in tracks))


@check("form.second_drop_differs")
def second_drop_differs(ctx, step, p):
    drops = [s for s in secs(ctx) if sec_type(ctx, s) == "drop"]
    if len(drops) < 2:
        return skip("fewer than two drops")
    d1, d2 = drops[0], drops[1]
    rel = [t for t in ctx.tracks if ctx.is_drum(t) or ctx.canon_role(t) in ("upper-bass", "bass", "sub", "808")]
    ns = ctx.notes("written", rel)
    used1 = {n["track"] for n in ns if n["sec"] == d1["name"]}
    used2 = {n["track"] for n in ns if n["sec"] == d2["name"]}
    new = sorted(used2 - used1)
    if new:
        return R(f"new in drop 2: {', '.join(new)}", p.get("max_same", 0.5), note="a voice or kit drop 1 lacks")
    n = min(d1["bars"], d2["bars"])
    same = sum(bar_sig(ns, d1["bar0"] - 1 + i, rel) == bar_sig(ns, d2["bar0"] - 1 + i, rel) for i in range(n))
    share = same / n if n else 1.0
    return R(rnd(share, 3), p.get("max_same", 0.5), fail=share > p.get("max_same", 0.5),
             note=f"bars of {d2['name']} equal to {d1['name']}'s")


# ====================================================================== detail / events
def gap_beats_before(ctx, drop, tracks):
    """Beats of silence of `tracks` right before the drop (the written notes, plus the previous section's declared
    exit cut)."""
    d16 = (drop["bar0"] - 1) * 16
    ns = [n for n in ctx.notes("written", tracks) if n["pos16"] < d16 - 1e-6]
    end = max((n["pos16"] + max(n["dur16"], 4.0 if n["midi"] is None else n["dur16"]) for n in ns), default=None)
    gap = 0.0 if end is None else max(0.0, (d16 - end) / 4)
    ss = secs(ctx)
    i = next((k for k, s in enumerate(ss) if s["name"] == drop["name"]), 0)
    if i > 0:
        ex = fsec(ctx, ss[i - 1]["name"], "exit") or {}
        c = ex.get("cut") if isinstance(ex, dict) else None
        if isinstance(c, dict):
            gap = max(gap, float(c.get("beats", 0)))
    return gap


def drop_freezes(ctx):
    """[(where, beats)] of the freezes and stops inside the drops: spans where every written track rests, or the
    kick misses whole beats, inside a drop block; a drop section's declared `freeze` (beats) and its exit cut. A
    silence that runs into the next drop (the cliff before it, detail R1) is not a freeze."""
    ss = secs(ctx)
    out = []
    kt = kick_tracks(ctx)
    allns = [dict(n, dur16=max(n["dur16"], 1.0)) for n in ctx.notes("written")]
    knots = sorted({round(n["pos16"], 3) for n in ctx.notes("written", kt)})
    for blk in blocks(ctx, "drop"):
        lo16, hi16 = (blk["bar0"] - 1) * 16, (blk["bar0"] - 1 + blk["bars"]) * 16
        i = next((k for k, s in enumerate(ss) if s["name"] == blk["secs"][-1]), None)
        nxt_drop = i is not None and i + 1 < len(ss) and sec_type(ctx, ss[i + 1]) == "drop"
        sp = sounding(allns, lo16, hi16)
        edges = [lo16] + [x for ab in sp for x in ab] + [hi16]
        for a, b in zip(edges[0::2], edges[1::2]):
            if b - a >= 4 - 1e-6 and a > lo16 + 1e-6 and not (b >= hi16 - 1e-6 and nxt_drop):
                out.append((f"{blk['name']} bar {int(a // 16) + 1}: all tracks rest", (b - a) / 4))
        if kt:
            ks = [k for k in knots if lo16 - 1e-6 <= k < hi16]
            for a, b in zip(ks, ks[1:] + [hi16 if not nxt_drop else None]):
                if b is None:
                    continue
                miss = (b - a) / 4 - 1
                if miss >= 1 - 1e-6 and (b - a) >= 8 - 1e-6:
                    out.append((f"{blk['name']} bar {int(a // 16) + 1}: kick stop", miss))
        for name in blk["secs"]:
            fz = fsec(ctx, name, "freeze")
            if isinstance(fz, (int, float)) and not isinstance(fz, bool):
                out.append((f"{name}: declared freeze", float(fz)))
            ex = fsec(ctx, name, "exit") or {}
            c = ex.get("cut") if isinstance(ex, dict) else None
            k = next((j for j, s in enumerate(ss) if s["name"] == name), None)
            into_drop = k is not None and k + 1 < len(ss) and sec_type(ctx, ss[k + 1]) == "drop"
            if isinstance(c, dict) and not into_drop and c.get("beats"):
                out.append((f"{name}: exit cut", float(c["beats"])))
    return out


@check("detail.build_gap")
def build_gap(ctx, step, p):
    if not secs(ctx):
        return skip("no arrangement")
    kt = kick_tracks(ctx)
    lo, hi = p.get("beats", [1, 8])
    ss = secs(ctx)
    bad, vals = [], []
    fmax = p.get("freeze_max_beats")
    if fmax:
        for where, beats in drop_freezes(ctx):
            vals.append(f"{where} {beats:g}")
            if beats > fmax + 1e-6:
                bad.append(f"{where}: {beats:g} beats (a freeze inside a drop lasts at most {fmax:g})")
    for i, s in enumerate(ss):
        if i == 0 or sec_type(ctx, s) != "drop" or sec_type(ctx, ss[i - 1]) not in ("build", "breakdown"):
            continue
        if fsec(ctx, s["name"], "widening"):
            vals.append(f"{s['name']}: widening")
            continue
        g = gap_beats_before(ctx, s, kt)
        vals.append(f"{s['name']} {g:g}")
        if not lo <= g <= hi:
            bad.append(f"before {s['name']}: a gap of {g:g} beats (allowed {lo}-{hi})")
    if not vals:
        return skip("no drop after a build")
    thr = {"beats": [lo, hi], "freeze_max_beats": fmax} if fmax else [lo, hi]
    return R(vals, thr, fail=bool(bad), items=bad,
             note="beats without the kick before each drop" + ("; freezes and stops inside the drops" if fmax else ""))


@check("detail.predrop_gap", needs=("render",))
def predrop_gap(ctx, step, p):
    """Per drop after another section, on the premaster's 30-120 Hz band: the drop's first bar over the beat before
    it; fails under min_db (cut-ins exempt)."""
    n = A.need(ctx)
    if n:
        return n
    x = A.audio(ctx, "premaster")
    rs = render_sections(ctx)
    bad, vals = [], []
    ss = secs(ctx)
    for i, s in enumerate(ss):
        if i == 0 or sec_type(ctx, s) != "drop" or s["name"] not in rs:
            continue
        if fsec(ctx, s["name"], "cut_in"):
            vals.append(f"{s['name']}: cut-in")
            continue
        t = rs[s["name"]]["start"]
        beat = 60.0 / (ctx.bpm or 140)
        pre = x[:, max(0, int((t - beat) * SR)):int(t * SR)].mean(0)
        post = x[:, int(t * SR):int((t + 4 * beat) * SR)].mean(0)
        d = band_db(post, *p.get("band_hz", [30, 120])) - band_db(pre, *p.get("band_hz", [30, 120]))
        vals.append(f"{s['name']} {d:.1f} dB")
        if d < p.get("min_db", 12):
            bad.append(f"before {s['name']}: the low end only {d:.1f} dB under the drop's first bar")
    if not vals:
        return skip("no drop after another section")
    return R(vals, p.get("min_db", 12), fail=bool(bad), items=bad)


@check("detail.drop_impact", needs=("render",))
def drop_impact(ctx, step, p):
    """Per drop, on the premaster's 50-500 Hz band (band_hz): the first beat's level against the whole drop's mean;
    fails where it is more than tol_db under."""
    n = A.need(ctx)
    if n:
        return n
    x = A.audio(ctx, "premaster")
    rs = render_sections(ctx)
    bad, vals = [], []
    beat = 60.0 / (ctx.bpm or 140)
    for s in secs(ctx):
        if sec_type(ctx, s) != "drop" or s["name"] not in rs:
            continue
        a, b = rs[s["name"]]["start"], rs[s["name"]]["end"]
        mono = x[:, int(a * SR):int(b * SR)].mean(0)
        y = bandpass(mono, *p.get("band_hz", [50, 500]))
        first = 10 * np.log10(np.mean(y[:int(beat * SR)] ** 2) + 1e-20)
        mean = 10 * np.log10(np.mean(y ** 2) + 1e-20)
        d = float(first - mean)
        vals.append(f"{s['name']} {d:+.1f} dB")
        if d < -p.get("tol_db", 0.0):
            bad.append(f"{s['name']}: the first beat {d:+.1f} dB against the drop's mean")
    if not vals:
        return skip("no drop in the render")
    return R(vals, 0.0, fail=bool(bad), items=bad)


def auto_changes(ctx, sec, owners):
    """[(owner, param, a, b)] of the section's automation of the owners (ramps [a, b] or single values)."""
    arr = next((a for a in (ctx.P or {}).get("arrangement") or [] if a.get("name") == sec), {})
    out = []
    for owner, au in (arr.get("auto") or {}).items():
        base = owner.split(".")[0]
        if base not in owners and owner not in owners:
            continue
        if not isinstance(au, dict):
            continue
        flat = {}
        for k, v in au.items():
            if k in ("inst", "fx") and isinstance(v, dict):
                for kk, vv in v.items():
                    if isinstance(vv, dict):
                        flat.update({f"{k}.{kk}.{k3}": v3 for k3, v3 in vv.items()})
                    else:
                        flat[f"{k}.{kk}"] = vv
            else:
                flat[k] = v
        for k, v in flat.items():
            if isinstance(v, list) and len(v) >= 2 and all(isinstance(x, (int, float)) for x in v[:2]):
                out.append((owner, k, float(v[0]), float(v[1])))
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                out.append((owner, k, float(v), float(v)))
    return out


FILTER_KEYS = ("cutoff", "lpf", "hpf", "lp", "hp", "freq", "hz", "tone")


def moved(param, a, b, p):
    if any(param.endswith(k) for k in FILTER_KEYS):
        return a > 0 and b > 0 and abs(np.log2(b / a)) >= p.get("cutoff_oct", 0.5)
    return abs(b - a) >= p.get("rel", 0.1) * max(abs(a), abs(b), 1e-9)


@check("detail.long_loop_motion")
def long_loop_motion(ctx, step, p):
    longs = [s for s in secs(ctx) if sec_type(ctx, s) == "drop" and fsec(ctx, s["name"], "loop") == "long"]
    if not longs:
        return na("no drop declared a long loop")
    owners = set(midbass_tracks(ctx) + sub_tracks(ctx) + pitched_bass(ctx))
    bad = []
    for s in longs:
        ch = [c for c in auto_changes(ctx, s["name"], owners) if moved(c[1], c[2], c[3], p)]
        if not ch:
            bad.append(f"{s['name']}: no bass parameter automated across the drop")
    return R(len(longs) - len(bad), len(longs), fail=bool(bad), items=bad)


@check("events.full_stops")
def full_stops(ctx, step, p):
    if not secs(ctx):
        return skip("no arrangement")
    ns = ctx.notes("written")
    tb = total_bars(ctx) * 16
    sp = sounding([dict(n, dur16=max(n["dur16"], 1.0)) for n in ns], 0, tb)
    first = sp[0][0] if sp else 0
    stops = []
    for (a0, a1), (b0, b1) in zip(sp, sp[1:]):
        if a1 >= first and b0 - a1 >= p.get("min_beats", 1) * 4 - 1e-6:
            stops.append(f"bar {int(a1 // 16) + 1}: {(b0 - a1) / 4:g} beats")
    for s in secs(ctx):
        ex = fsec(ctx, s["name"], "exit") or {}
        c = ex.get("cut") if isinstance(ex, dict) else None
        if isinstance(c, dict) and c.get("tracks") == "all" and float(c.get("beats", 0)) >= p.get("min_beats", 1):
            stops.append(f"{s['name']} exit cut: {c.get('beats')} beats")
    return R(len(stops), p.get("max", 3), fail=len(stops) > p.get("max", 3), items=stops)


@check("events.no_freeze", needs=("render", "listen"), prefetch=("ride",))
def no_freeze(ctx, step, p):
    """listen --ride's event map: the count of freezes or kick stops; fails under min."""
    n = A.need(ctx)
    if n:
        return n
    rd, r = A.ride(ctx)
    if not rd or "events" not in rd:
        return A.listen_failed(r, "events")
    fz = int(rd["events"].get("freezes") or 0)
    return R(fz, p.get("min", 1), fail=fz < p.get("min", 1), note="freezes or kick stops heard")


# ====================================================================== parts
def layer_tracks(ctx, ly):
    out = set()
    for pat in (ctx.layer(ly).get("patterns") or {}).values():
        if isinstance(pat, dict):
            out |= {k for k in pat if k in ctx.tracks}
    return out


@check("parts.drop_clearance", needs=("render", "stems"))
def drop_clearance(ctx, step, p):
    """In the first drops, from per-stem third-octave bands: each parts-layer stem's level at band_hz under the mid-
    bass stems'; fails under min_db."""
    p = ov(ctx, p)
    n = A.need(ctx)
    if n:
        return n
    pt = layer_tracks(ctx, "parts") - set(midbass_tracks(ctx)) - set(kick_tracks(ctx)) - set(sub_tracks(ctx))
    mb = midbass_tracks(ctx)
    drops = [s for s in secs(ctx) if sec_type(ctx, s) == "drop"]
    if not pt or not mb or not drops:
        return skip("needs parts, a mid-bass and a drop")
    TH = A.third()
    lo, hi = p.get("band_hz", [100, 1000])
    m = (TH >= lo) & (TH <= hi)
    bad, worst = [], None
    drops = drops[:p.get("max_drops", 2)]
    # several drops: one render of these stems, cut at the sections; a single one: its window
    each = SS.section_bands(ctx, set(pt) | set(mb)) if len(drops) > 1 else {}
    for s in drops:
        bands = each[s["name"]] if s["name"] in each else A.stem_bands(ctx, s["name"])["bands"]
        ref = sum(bands.get(t, np.zeros(len(TH)))[m].sum() for t in mb)
        if ref <= 0:
            continue
        for t in pt:
            b = bands.get(t)
            if b is None or b[m].sum() <= 0:
                continue
            d = float(10 * np.log10(ref / b[m].sum()))
            worst = d if worst is None else min(worst, d)
            if d < p.get("min_db", 12):
                bad.append(f"{s['name']}: {t} {d:.1f} dB under the mid-bass at {lo}-{hi} Hz")
    if worst is None:
        return na("no part sounds in the drops' mid-bass band")
    return R(rnd(worst, 1), p.get("min_db", 12), fail=bool(bad), items=bad)


# ====================================================================== performance
@check("performance.grid_locked")
def grid_locked(ctx, step, p):
    lim = p.get("max_ms") or {"*": 1.0}
    bad, worst = [], {}
    for pe, ref, t in ctx.matched():
        r = ctx.canon_role(t)
        m = lim.get(r, lim.get(ctx.role(t), lim.get("*")))
        if m is None:
            continue
        d = abs(pe["t"] - ref["t"]) * 1000
        worst[t] = max(worst.get(t, 0.0), d)
    for t, d in sorted(worst.items()):
        r = ctx.canon_role(t)
        m = lim.get(r, lim.get(ctx.role(t), lim.get("*")))
        if d > m + 1e-6:
            bad.append(f"{t} ({ctx.role(t)}): {d:.1f} ms off the grid (at most {m:g})")
    if not worst:
        return skip("no performed events to compare")
    return R({t: rnd(d, 1) for t, d in worst.items()}, lim, fail=bool(bad), items=bad)


@check("performance.ride_coverage")
def ride_coverage(ctx, step, p):
    if not secs(ctx):
        return skip("no arrangement")
    types = set(p.get("sections") or ["main", "drive", "drop"])
    owners = set(ctx.lead_tracks()) | set(sub_tracks(ctx)) | {f"return:{r}" for r in rumble_returns(ctx)}
    owners |= set(p.get("owners") or [])
    blk = int(p.get("block_bars", 16))
    bad, nblk = [], 0
    prev = {}
    for s in secs(ctx):
        ch = auto_changes(ctx, s["name"], owners)
        cover = set()
        for owner, k, a, b in ch:
            key = (owner, k)
            if a != b and moved(k, a, b, p):
                cover |= set(range(s["bar0"] - 1, s["bar0"] - 1 + s["bars"]))
            elif key in prev and moved(k, prev[key], a, p):
                cover.add(s["bar0"] - 1)
            prev[key] = b
        s["_cover"] = cover
    for b in blocks_of(ctx, types):
        for i in range(0, b["bars"], blk):
            bars = set(range(b["bar0"] - 1 + i, b["bar0"] - 1 + min(i + blk, b["bars"])))
            if len(bars) < blk / 2:
                continue
            nblk += 1
            cov = set().union(*[s.get("_cover", set()) for s in secs(ctx)])
            if not bars & cov:
                bad.append(f"bars {min(bars) + 1}-{max(bars) + 1}: nothing ridden")
    if not nblk:
        return skip("no main section of 8 bars or more")
    return R(nblk - len(bad), nblk, fail=bool(bad), items=bad, note=f"{blk}-bar blocks with a ridden parameter")


def blocks_of(ctx, types):
    return blocks(ctx, types)


@check("performance.statement_contrast")
def statement_contrast(ctx, step, p):
    brks = [s for s in secs(ctx) if sec_type(ctx, s) == "breakdown"]
    drops = [s for s in secs(ctx) if sec_type(ctx, s) == "drop"]
    lt = ctx.lead_tracks()
    if not brks or not drops or not lt:
        return skip("needs a breakdown, a drop and a lead")
    ns = ctx.notes("written", lt)

    def stats(sec):
        x = [n for n in ns if n["sec"] == sec and n["midi"] is not None]
        if not x:
            return None
        cut_ = [c for c in auto_changes(ctx, sec, set(lt)) if any(c[1].endswith(k) for k in ("cutoff", "lpf"))]
        gain = [c for c in auto_changes(ctx, sec, set(lt)) if c[1] == "gain_db"]
        return {"oct": float(np.median([n["midi"] for n in x])), "tracks": len({n["track"] for n in x}),
                "gate": float(np.median([n["dur16"] for n in x])), "vel": float(np.mean([n["vel"] or 0 for n in x])),
                "cut": cut_[0][3] if cut_ else None, "gain": gain[0][3] if gain else 0.0}
    a = next((stats(s["name"]) for s in brks if stats(s["name"])), None)
    b = next((stats(s["name"]) for s in drops if stats(s["name"])), None)
    if not a or not b:
        return skip("the lead does not state the theme in both a breakdown and a drop")
    diff = []
    if abs(a["oct"] - b["oct"]) >= p.get("octave", 11):
        diff.append("octave")
    if a["cut"] and b["cut"] and abs(np.log2(b["cut"] / a["cut"])) >= p.get("cutoff_oct", 0.5):
        diff.append("cutoff")
    lev = abs(a["gain"] - b["gain"]) + abs(20 * np.log10(max(a["vel"], 1e-3) / max(b["vel"], 1e-3)))
    if lev >= p.get("level_db", 3):
        diff.append("level")
    if a["tracks"] != b["tracks"]:
        diff.append("layers")
    if max(a["gate"], b["gate"]) / max(min(a["gate"], b["gate"]), 1e-6) >= p.get("gate_ratio", 1.5):
        diff.append("gate")
    return R(diff, p.get("min", 2), fail=len(diff) < p.get("min", 2),
             note="what differs between the breakdown and drop statements")


# ====================================================================== mix
def track_or_bus_fx(ctx, tracks):
    out = []
    for t in tracks:
        tr = ptrack(ctx, t)
        out += fx_types(tr)
        b = tr.get("bus")
        if b and b in buses(ctx):
            out += [f.get("type") for f in buses(ctx)[b].get("fx") or [] if isinstance(f, dict)]
    return out


def role_stems(ctx, roles):
    return [t for t in ctx.tracks if ctx.role(t) in roles or ctx.canon_role(t) in roles]


@check("mix.foundation_leads", needs=("render",))
def foundation_leads(ctx, step, p):
    """Per main section, from the render's stem envelopes: the leader roles' stems louder than every other stem, and
    the first leader under_mix_db under the mix sum."""
    n = A.need(ctx)
    if n:
        return n
    leaders = p.get("leaders") or [["kick"]]
    types = set(p.get("sections") or ["main", "drive", "drop"])
    meta = ctx.meta()
    hop = meta.get("rms_hop", 0.05)
    st = meta.get("stems_rms") or {}
    bad, vals = [], []
    for s in meta.get("sections", []):
        if sec_type(ctx, s["name"]) not in types:
            continue
        lv = {}
        for t in st:
            e, _ = A.stem_env(ctx, [t])
            if e is not None:
                lv[t] = A.env_db(e, hop, s["start"], s["end"])
        groups_ = []
        for g in leaders:
            ts = role_stems(ctx, g if isinstance(g, list) else [g])
            if ts:
                groups_.append((g, max(ts, key=lambda t: lv.get(t, -200))))
        others = sorted((v, t) for t, v in lv.items() if t not in {x for _, x in groups_})
        top = others[-1] if others else (-200, None)
        for g, t in groups_:
            if lv.get(t, -200) < top[0]:
                bad.append(f"{s['name']}: {top[1]} ({top[0]:.1f} dB) louder than {t} ({lv.get(t, -200):.1f})")
        if p.get("under_mix_db") and groups_:
            tot = 10 * np.log10(sum(10 ** (v / 10) for v in lv.values()) + 1e-20)
            k = lv.get(groups_[0][1], -200)
            d = tot - k
            lo, hi = p["under_mix_db"]
            vals.append(f"{s['name']}: {groups_[0][1]} {d:.1f} dB under the mix")
            if not lo <= d <= hi:
                bad.append(f"{s['name']}: {groups_[0][1]} {d:.1f} dB under the mix (window {lo}-{hi})")
    if not vals and not bad:
        vals = ["leads"]
    return R(vals, {"leaders": leaders, "under_mix_db": p.get("under_mix_db")}, fail=bool(bad), items=bad)


@check("mix.sidechain_present")
def sidechain_present(ctx, step, p):
    kt = set(kick_tracks(ctx))
    roles = set(p.get("roles") or ["bass", "pad", "keys"])
    need_t = [t for t in ctx.tracks if (ctx.role(t) in roles or ctx.canon_role(t) in roles) and t not in kt
              and ctx.canon_role(t) not in (p.get("bass_band_only") and ["bass", "sub", "upper-bass"] or [])]
    if "chords" in roles:
        need_t += [t for t in ctx.chord_tracks() if t not in need_t]
    bad = []

    def keyed(t):
        tr = ptrack(ctx, t)
        sc = tr.get("sidechain") or {}
        if sc.get("source") in kt:
            return sc
        b = tr.get("bus")
        bs = (buses(ctx).get(b) or {}).get("sidechain") or {}
        if bs.get("source") in kt:
            return bs
        for f in tr.get("fx") or []:
            if isinstance(f, dict) and (f.get("key") in kt or f.get("source") in kt):
                return f
        return None
    for t in need_t:
        if not keyed(t):
            bad.append(f"{t} ({ctx.role(t)}): not ducked by the kick")
    if p.get("returns"):
        for r, cfg in (((prepared(ctx).get("mix") or {}).get("returns")) or {}).items():
            if not isinstance(cfg, dict) or cfg.get("type") == "rumble":
                continue
            d = cfg.get("duck") or cfg.get("sidechain") or {}
            src = d.get("key") or d.get("source") if isinstance(d, dict) else d
            if src not in kt:
                bad.append(f"return {r}: not ducked by the kick")
    if p.get("bass_band_only"):
        for t in pitched_bass(ctx):
            sc = keyed(t)
            if sc and not any(k in sc for k in ("band", "below_hz", "bands", "low_hz")):
                bad.append(f"{t}: full-band sidechain on the bass (none, or the sub band only)")
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"checked {', '.join(need_t) or 'no track'}")


@check("mix.clap_level", needs=("render",))
def clap_level(ctx, step, p):
    """In the loudest section by kick level, from a window render of its first 8 bars: the clap's peak under the
    kick's (error above it, warn outside under_db)."""
    n = A.need(ctx)
    if n:
        return n
    kt, ct = kick_tracks(ctx), snare_tracks(ctx)
    if not kt or not ct:
        return skip("needs a kick and a clap or snare")
    rs = list(render_sections(ctx).values())
    lv = {s["name"]: A.env_db(*A.stem_env(ctx, kt)[::1], s["start"], s["end"]) if A.stem_env(ctx, kt)[0] is not None
          else -200 for s in rs}
    s = max(rs, key=lambda x: lv.get(x["name"], -200))
    st = win_stems(ctx, s["start"], min(s["end"], s["start"] + 8 * 4 * 60.0 / (ctx.bpm or 138)))
    kp = max((np.max(np.abs(st[t])) for t in kt if t in st), default=0)
    cp = max((np.max(np.abs(st[t])) for t in ct if t in st), default=0)
    if kp <= 0 or cp <= 0:
        return skip(f"kick or clap silent in {s['name']}")
    d = float(20 * np.log10(kp / cp))
    lo, hi = p.get("under_db", [6, 10])
    return R(rnd(d, 1), [lo, hi], fail=d < 0, soft=not lo <= d <= hi,
             note=f"{s['name']}: the clap's peak under the kick's")


@check("mix.drive_in_mix", needs=("render",))
def drive_in_mix(ctx, step, p):
    """A clip or saturation stage on the kick or its bus, and the premaster matched to the strand's integrated
    level: its loudest window_s window within max_lu of the aim."""
    p = ov(ctx, p)
    kt = kick_tracks(ctx)
    fx = set(track_or_bus_fx(ctx, kt))
    bad = []
    if not fx & CLIP_FX:
        bad.append(f"no clip or saturation on the kick or its bus ({', '.join(sorted(f for f in fx if f)) or 'no fx'})")
    n = A.need(ctx)
    if n:
        return dict(n, items=bad)
    aim = p.get("aim")
    if aim is None:
        return R(None, None, fail=bool(bad), items=bad, note="no loud-section aim for this strand")
    x = A.audio(ctx, "premaster")
    m = A.meter()
    integ = A.lufs(x, m)
    if integ is None:
        return skip("the premaster is silent")
    gain = 10 ** ((p.get("integrated", -11.0) - integ) / 20)  # matched to the strand's integrated master level
    v, at = loudest_window(x * gain, p.get("window_s", 120), 5.0)
    if v is None:
        return skip("the premaster is too short")
    d = aim - v
    if d > p.get("max_lu", 3):
        bad.append(f"the loudest {p.get('window_s', 120)} s ({v:.1f} LUFS at an integrated {p.get('integrated', -11.0)})"
                   f" is {d:.1f} LU under the aim {aim}")
    return R(rnd(v, 1), {"aim": aim, "max_lu": p.get("max_lu", 3)}, fail=bool(bad), items=bad,
             note=f"loudest {p.get('window_s', 120)} s from {at:.0f} s, level matched to {p.get('integrated', -11.0)} LUFS"
                  " integrated")


@check("mix.premaster_density", needs=("render",))
def premaster_density(ctx, step, p):
    """A clip or saturation stage on the drums and on the bass, and the loudest drop's short-term maximum with the
    premaster at -1 dBTP; fails under min_lufs."""
    drums = [t for t in ctx.tracks if ctx.is_drum(t)]
    bass = pitched_bass(ctx)
    bad = []
    for name, ts in (("drums", drums), ("bass", bass)):
        if ts and not set(track_or_bus_fx(ctx, ts)) & CLIP_FX:
            bad.append(f"no clip or saturation on the {name} (tracks or bus)")
    n = A.need(ctx)
    if n:
        return dict(n, items=bad)
    x = norm_tp(A.audio(ctx, "premaster"), -1.0)
    rs = render_sections(ctx)
    drops = [rs[s["name"]] for s in secs(ctx) if sec_type(ctx, s) == "drop" and s["name"] in rs] or list(rs.values())
    best = None
    for s in drops:
        v = short_term_max(x[:, int(s["start"] * SR):int(s["end"] * SR)])
        if v is not None and (best is None or v > best):
            best = v
    if best is None:
        return skip("no drop to measure")
    if best < p.get("min_lufs", -10):
        bad.append(f"the loudest drop's short-term loudness {best:.1f} LUFS at -1 dBTP")
    return R(rnd(best, 1), p.get("min_lufs", -10), fail=bool(bad), items=bad)


@check("mix.sub_duck")
def sub_duck(ctx, step, p):
    sb = sub_tracks(ctx)
    if not sb:
        return skip("no sub track")
    bpm = ctx.bpm or 140
    lo, hi = [x * 140.0 / bpm for x in p.get("recovery_ms", [200, 400])]
    bad = []
    for t in sb:
        tr = ptrack(ctx, t)
        sc = tr.get("sidechain") or {}
        ns = ctx.notes("written", [t])
        for name, srcs in (("kick", kick_tracks(ctx)), ("snare", snare_tracks(ctx))):
            if not srcs:
                continue
            if sc.get("source") in srcs:
                depth = float(sc.get("depth", 0.6))
                rel = float(sc.get("release_ms", 140))
                ddb = -20 * np.log10(max(1 - depth, 1e-6))
                rec = rel * np.log(depth / (1 - 10 ** (-1 / 20))) if depth > 0.11 else 0.0
                if ddb < p.get("min_db", 6):
                    bad.append(f"{t}: ducks {ddb:.1f} dB on the {name}")
                if not lo <= rec <= hi:
                    bad.append(f"{t}: recovers in {rec:.0f} ms after the {name} (allowed {lo:.0f}-{hi:.0f})")
                continue
            hits = onsets([n for n in ctx.notes("written", srcs)
                           if not secs(ctx) or sec_type(ctx, n["sec"]) == "drop"])
            over = sum(1 for x in hits if any(n["pos16"] - 1e-6 < x < n["pos16"] + n["dur16"] - TOL for n in ns))
            if over:
                bad.append(f"{t}: sounds through {over} {name} hits, with no sidechain from the {name}")
    return R(len(bad), 0, fail=bool(bad), items=bad, note="ducked or chopped around kick and snare")


@check("mix.width_by_band", needs=("render",))
def width_by_band(ctx, step, p):
    """Side under mid of the premaster low-passed at below_hz; fails under min_db."""
    n = A.need(ctx)
    if n:
        return n
    x = A.audio(ctx, "premaster")
    lo = lowpass(np.asarray(x, float), p.get("below_hz", 150), kind="low")
    d = side_under_mid(lo)
    return R(rnd(d, 1), p.get("min_db", 20), fail=d < p.get("min_db", 20),
             note=f"side under mid below {p.get('below_hz', 150)} Hz")


# ====================================================================== master
def _loud(ctx, p):
    p = ov(ctx, p)
    if p.get("enforce") is False:
        return None, p, na(f"not enforced for the strand {strand(ctx)}")
    n = A.need(ctx)
    if n:
        return None, p, n
    x = A.audio(ctx, "master")
    if x is None:
        return None, p, R(None, p.get("band"), fail=True, note="no master render (run the master first)")
    v, at = loudest_window(x, p.get("window_s", 120))
    if v is None:
        return None, p, skip("the master is too short or silent")
    return (v, at), p, None


def _loud_result(v, at, p, above_error):
    lo, hi = p.get("band", [-9.5, -8.0])
    ceiling = p.get("ceiling")
    fail = (above_error and v > hi) or (ceiling is not None and v > ceiling)
    soft = not lo <= v <= hi
    return R(rnd(v, 1), {"band": [lo, hi], "ceiling": ceiling}, fail=fail, soft=soft and not fail,
             note=f"loudest {p.get('window_s', 120)} s from {at:.0f} s")


@check("master.loud_section", needs=("render", "master"))
def loud_section(ctx, step, p):
    """Integrated loudness of the master's loudest window_s window against the strand's band (warn, or error above
    it with above_error)."""
    va, p, r = _loud(ctx, p)
    return r if r else _loud_result(va[0], va[1], p, p.get("above_error", False))
