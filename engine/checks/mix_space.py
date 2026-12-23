"""Depth, shared space and clean distortion: three mix checks added after a listener's feedback on 029 ("frequencies
sound broken", "the instruments come from different spaces", "the drums compete with the lead guitar").
docs/steps/mix.md R27-R30, docs/steps/palette.md R19, docs/genres/pop_rock/mix.md R15-R17.

    mix.front_back   the lead against the drums, per section: BS.1770 gated loudness of the render's K-weighted
                     envelopes (the drums as their drum-only bus where there is one)
    mix.shared_space the reverb returns' relative loudness against the dry mix (De Man et al. 2017), and whether
                     one reverb is shared by most of the band and by the lead
    mix.aliasing     every nonlinear stage (the `drive` and `sat` fx, the guitar and bass amps' waveshapers) run on
                     its real input in a window render, as the engine runs it (oversampled since 2026-12,
                     engine/oversample.py) and again at a much higher reference factor; the difference is the folded
                     energy the engine still lets through, judged as an A-weighted noise-to-mask ratio (Kahles et al.
                     2019)
"""
import os
import subprocess

import numpy as np

from .registry import check
from .music import R, skip, na, rnd
from . import audio as A

SR = 44100
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DELAY_TYPES = {"delay", "pingpong", "echo", "slap", "throw"}
TIME_FX = {"chorus", "phaser", "delay", "reverb", "tremolo", "shimmer", "granular", "pitch", "width"}


# ---------------------------------------------------------------- routing helpers

def bus_members(P, bname):
    """The tracks that reach a bus, directly or through the buses that feed it."""
    buses = P.get("buses") or {}
    out, todo, seen = [], [bname], set()
    while todo:
        b = todo.pop()
        if b in seen:
            continue
        seen.add(b)
        out += [t for t, tr in (P.get("tracks") or {}).items() if (tr or {}).get("bus") == b]
        todo += [c for c, v in buses.items() if (v or {}).get("bus") == b]
    return out


def bus_chain(P, t):
    """The buses a track passes through, nearest first."""
    out, b, seen = [], ((P.get("tracks") or {}).get(t) or {}).get("bus"), set()
    while b and b not in seen and b in (P.get("buses") or {}):
        out.append(b)
        seen.add(b)
        b = ((P.get("buses") or {}).get(b) or {}).get("bus")
    return out


def _sends(d):
    d = d or {}
    out = {k: float(v or 0) for k, v in (d.get("sends") or {}).items()}
    if float(d.get("send_reverb") or 0) > 0:
        out["(reverb)"] = float(d["send_reverb"])
    return {k: v for k, v in out.items() if v > 0}


def bus_parents(P, b):
    """The buses a bus feeds, nearest first."""
    out, seen = [], {b}
    b = ((P.get("buses") or {}).get(b) or {}).get("bus")
    while b and b not in seen and b in (P.get("buses") or {}):
        out.append(b)
        seen.add(b)
        b = ((P.get("buses") or {}).get(b) or {}).get("bus")
    return out


def reaches(P, t):
    """{return: True} for every return a track feeds, by its own sends or a bus's on its way to the mix."""
    r = set(_sends((P.get("tracks") or {}).get(t)))
    for b in bus_chain(P, t):
        r |= set(_sends((P.get("buses") or {}).get(b)))
    return r


def reverb_returns(P):
    """The returns that are rooms or reverbs (a delay is not a space); the legacy `send_reverb` bus counts."""
    ret = ((P.get("mix") or {}).get("returns") or {})
    out = {n for n, c in ret.items() if str((c or {}).get("type", "reverb")) not in DELAY_TYPES}
    return out | {"(reverb)"}


def _sq(meta):
    kr = (meta or {}).get("k_rms") or {}
    return {k: {n: np.asarray(v, float) ** 2 for n, v in (kr.get(k) or {}).items()} for k in ("tracks", "buses", "returns")}


# ---------------------------------------------------------------- mix.front_back

def drum_power(ctx, P, sq, m):
    """The drums' K-weighted power: each drum-only bus that is not inside another drum-only bus, plus the drum
    tracks on no such bus. (powers, names)"""
    buses = P.get("buses") or {}
    allbus = [b for b in buses if bus_members(P, b) and all(ctx.is_drum(t) for t in bus_members(P, b))]
    top = [b for b in allbus if not any(x in allbus for x in bus_parents(P, b))]
    covered = {t for b in top for t in bus_members(P, b)}
    z, names = np.zeros(m), []
    for b in top:
        if b in sq["buses"]:
            z += sq["buses"][b][:m]
            names.append(f"bus {b}")
        else:
            covered -= set(bus_members(P, b))
    for t, v in sq["tracks"].items():
        if t not in covered and t in (P.get("tracks") or {}) and ctx.is_drum(t):
            z += v[:m]
            names.append(t)
    return z, names


@check("mix.front_back", needs=("render",))
def front_back(ctx, step, p):
    """min_lu: the lead's loudness over the drums' in every section the lead plays (a lead note starts in it; a tail
    ringing over from the section before does not count) (BS.1770 gated loudness of the
    render's K-weighted envelopes; the drums read as their drum-only bus where there is one, so the bus's
    compression and saturation count)."""
    lo = p.get("min_lu")
    if lo is None:
        return skip("needs a genre threshold (checks.json mix.front_back min_lu)")
    n = A.need(ctx)
    if n:
        return n
    meta = ctx.meta() or {}
    sq = _sq(meta)
    if not sq["tracks"]:
        return skip("this render's meta has no k_rms (a render made before 2026-12-01): render again")
    P = ctx.P or {}
    lead = [t for t in ctx.lead_tracks() if t in sq["tracks"]]
    if not lead:
        return skip("no lead track in the render's envelopes")
    allv = [v for d in sq.values() for v in d.values() if len(v)]
    m = min(len(v) for v in allv)
    le = sum(sq["tracks"][t][:m] for t in lead)
    dz, names = drum_power(ctx, P, sq, m)
    if not names:
        return na("no drums")
    hop = meta.get("rms_hop", 0.05)
    val, bad = {}, []
    # a section counts only where a lead note starts in it (mix.pop_rock.R15 "in every section it plays"): a lead's
    # tail ringing into a section it does not play is not the lead (030: bridge B read -30.6 LU from the verse
    # piano's tail). Without a performed schedule (no notes for the lead at all) the loudness gate alone decides.
    try:
        onsets = [n["t"] for n in ctx.notes("perf", lead) if n.get("midi") is not None]
    except Exception:
        onsets = []
    tacet = []
    for name, a, b in A.section_spans(ctx):
        if onsets and not any(a - 1e-6 <= t < b - 1e-6 for t in onsets):
            tacet.append(name)
            continue
        x = A.gated_lufs(le, hop, a, b)
        if x is None or x < -70:
            continue
        y = A.gated_lufs(dz, hop, a, b)
        if y is None:
            continue
        d = x - y
        val[name] = rnd(d, 1)
        if d < lo:
            bad.append(f"{name}: the lead {d:+.1f} LU over the drums (at least {lo:+g})")
    if not val:
        return skip("the lead and the drums never sound together")
    return R(val, {"min_lu": lo}, fail=bool(bad), items=bad,
             note=f"lead ({', '.join(lead)}) against the drums ({', '.join(names)}): K-weighted gated loudness per "
                  "section; the drums' own reverb is not counted"
                  + (f"; not judged where no lead note starts: {', '.join(tacet)}" if tacet else ""))


# ---------------------------------------------------------------- mix.shared_space

def rrl(dry, wet, hop):
    """Relative reverb loudness (De Man, McNally & Reiss 2017): the mean, over 400 ms momentary-loudness blocks
    (100 ms steps) where the dry signal passes the -70 LUFS gate, of the wet blocks' loudness minus the dry's."""
    w, st = max(int(round(0.4 / hop)), 1), max(int(round(0.1 / hop)), 1)
    out = []
    for k in range(0, max(len(dry) - w, 0) + 1, st):
        d, x = dry[k:k + w].mean(), wet[k:k + w].mean()
        ld = -0.691 + 10 * np.log10(d + 1e-30)
        if ld > -70:
            out.append(10 * np.log10(x + 1e-30) - 10 * np.log10(d + 1e-30))
    return float(np.mean(out)) if out else None


@check("mix.shared_space", needs=("render",))
def shared_space(ctx, step, p):
    """rrl_lu [lo, hi]: the reverb returns' relative loudness against the dry mix over the whole render.
    min_share: the share of the band's K-weighted power (the tracks that are not the lead and not in `exempt_roles`)
    that feeds the most shared reverb return. lead_in_common: the lead feeds that return too."""
    n = A.need(ctx)
    if n:
        return n
    meta = ctx.meta() or {}
    sq = _sq(meta)
    if not sq["tracks"]:
        return skip("this render's meta has no k_rms (a render made before 2026-12-01): render again")
    P = ctx.P or {}
    tracks, buses = P.get("tracks") or {}, P.get("buses") or {}
    allv = [v for d in sq.values() for v in d.values() if len(v)]
    m = min(len(v) for v in allv)
    hop = meta.get("rms_hop", 0.05)
    revs = reverb_returns(P)
    dry = sum((v[:m] for t, v in sq["tracks"].items() if not (tracks.get(t) or {}).get("bus")), np.zeros(m))
    dry = dry + sum((v[:m] for b, v in sq["buses"].items() if b in buses and not (buses.get(b) or {}).get("bus")),
                    np.zeros(m))
    wet_names = [r for r in sq["returns"] if r in revs or r.strip("()") in revs]
    wet = sum((sq["returns"][r][:m] for r in wet_names), np.zeros(m))
    bad, val, thr = [], {}, {}
    rng = p.get("rrl_lu")
    if rng is not None:
        thr["rrl_lu"] = rng
        x = rrl(dry, wet, hop) if wet_names else None
        val["rrl_lu"] = rnd(x, 1) if x is not None else None
        if x is None:
            bad.append("no reverb return sounds: every source is dry, so nothing shares a space")
        elif x < rng[0]:
            bad.append(f"the reverbs sit {x:.1f} LU under the dry mix (at least {rng[0]:g}): too little shared "
                       "ambience to hear one space")
        elif x >= rng[1]:
            bad.append(f"the reverbs sit {x:.1f} LU under the dry mix (under {rng[1]:g}): too reverberant")
    lead = [t for t in ctx.lead_tracks() if t in tracks]
    ex = set(p.get("exempt_roles") or [])
    band = [t for t in tracks if t not in lead and ctx.role(t) not in ex and ctx.canon_role(t) not in ex]
    pw = {t: float(sq["tracks"][t][:m].mean()) for t in band if t in sq["tracks"]}
    tot = sum(pw.values())
    if tot > 0 and (p.get("min_share") is not None or p.get("lead_in_common")):
        share = {r: sum(v for t, v in pw.items() if r in reaches(P, t)) / tot for r in revs}
        common = max(share, key=lambda r: (share[r], r)) if share else None
        val["common"] = common if common and share[common] > 0 else None
        val["band_share"] = rnd(share.get(common, 0.0), 2) if common else 0.0
        if p.get("min_share") is not None:
            thr["min_share"] = p["min_share"]
            if not common or share[common] < p["min_share"]:
                dry_t = sorted(t for t in pw if not (reaches(P, t) & revs))
                bad.append(f"no reverb carries {p['min_share']:.0%} of the band (best: {common} "
                           f"{share.get(common, 0):.0%}); dry: {', '.join(dry_t) or 'none'}")
        if p.get("lead_in_common") and lead and val["common"]:
            thr["lead_in_common"] = True
            if not any(val["common"] in reaches(P, t) for t in lead):
                own = sorted({r for t in lead for r in reaches(P, t)})
                bad.append(f"the lead does not feed the band's shared space ({val['common']}); its returns: "
                           f"{', '.join(own) or 'none'}")
    if not thr:
        return skip("no threshold set (rrl_lu, min_share, lead_in_common)")
    return R(val, thr, fail=bool(bad), items=bad,
             note=f"reverb returns: {', '.join(wet_names) or 'none'}; band power from the render's K-weighted "
                  f"envelopes (exempt roles: {', '.join(sorted(ex)) or 'none'})")


# ---------------------------------------------------------------- mix.aliasing

def _a_weight(f):
    f2 = np.maximum(f, 1.0) ** 2
    ra = 12194 ** 2 * f2 ** 2 / ((f2 + 20.6 ** 2) * np.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194 ** 2))
    return (ra / 0.7943) ** 2


def _bark(f):
    return 13 * np.arctan(0.00076 * f) + 3.5 * np.arctan((f / 7500.0) ** 2)


def _ath(f):
    k = np.maximum(f, 20) / 1000.0
    return 3.64 * k ** -0.8 - 6.5 * np.exp(-0.6 * (k - 3.3) ** 2) + 1e-3 * k ** 4


def nmr(ref, test, spl=75.0, frame=2048):
    """A-weighted noise-to-mask ratio (dB) of `test` against `ref` (noise = test - ref), after Brandenburg & Sporer
    and its A-weighted form (Lehtonen, Pekonen & Välimäki 2012; Kahles, Esqueda & Välimäki 2019): per frame, the
    noise power per Bark band over a masking threshold spread from the reference (Schroeder spreading, tone-masking-
    noise offset 14.5 + z dB, Johnston 1988), averaged over the bands, then over the frames that sound. Noise bins
    under the threshold in quiet are dropped, with the reference's loud frames (95th percentile) set to `spl` dB SPL
    (hand-tuned listening level). -> (mean dB, p90 dB) or None."""
    ref = np.asarray(ref, float)
    test = np.asarray(test, float)
    if ref.ndim == 2:
        ref, test = ref.mean(0), test.mean(0)
    n = min(len(ref), len(test)) // frame * frame
    if n < frame:
        return None
    w = np.hanning(frame)
    R_ = np.abs(np.fft.rfft(ref[:n].reshape(-1, frame) * w, axis=1)) ** 2
    N_ = np.abs(np.fft.rfft((test[:n] - ref[:n]).reshape(-1, frame) * w, axis=1)) ** 2
    f = np.fft.rfftfreq(frame, 1 / SR)
    tot = R_.sum(1)
    if tot.max() <= 0:
        return None
    loud = np.percentile(tot[tot > 0], 95)
    lvl = 10 * np.log10(N_ / loud + 1e-300) + spl
    N_ = np.where(lvl > _ath(f)[None, :], N_, 0.0)
    aw = _a_weight(f)[None, :]
    R_, N_ = R_ * aw, N_ * aw
    nb = 25
    bi = np.minimum(_bark(f).astype(int), nb - 1)
    M = np.zeros((nb, len(f)))
    M[bi, np.arange(len(f))] = 1.0
    H, Nn = R_ @ M.T, N_ @ M.T
    dz = np.arange(nb)[:, None] - np.arange(nb)[None, :]
    sf = 10 ** ((15.81 + 7.5 * (dz + 0.474) - 17.5 * np.sqrt(1 + (dz + 0.474) ** 2)) / 10)
    T = (H @ sf.T) * 10 ** (-(14.5 + np.arange(nb)) / 10)[None, :]
    T = np.maximum(T, 1e-30)
    act = tot > loud * 1e-4                     # frames within 40 dB of the loud ones
    if not act.any():
        return None
    fr = (Nn / T).mean(1)[act]
    return float(10 * np.log10(fr.mean() + 1e-30)), float(10 * np.log10(np.percentile(fr, 90) + 1e-30))


def _up(x, k):
    from scipy import signal
    return signal.resample_poly(np.asarray(x, np.float64), k, 1, axis=-1)


def _down(x, k, n):
    from scipy import signal
    return signal.resample_poly(x, 1, k, axis=-1)[..., :n].astype(np.float32)


def chain_pair(x, fx, bpm, nl, k, owner=None):
    """(as the engine runs it, reference) outputs of a fx chain with its time-varying fx left out. Every waveshaper
    in the engine runs through engine/oversample.py, so the reference is the same chain with the shapers at factor
    `k` (OS.oversampling); its filters stay at the engine rate in both, so the runs differ only by folded energy.
    `nl` is kept for the callers: the types that make a chain worth capturing."""
    import studio as ST
    import oversample as OS
    fx = [f for f in fx or [] if (f or {}).get("type") not in TIME_FX]
    a = ST.apply_fx(np.asarray(x, np.float32), fx, bpm, owner=owner)
    with OS.oversampling(k):
        b = ST.apply_fx(np.asarray(x, np.float32), fx, bpm, owner=owner)
    return a, b


def post_pair(fn, p, x, k, engine_k=None):
    """(as the engine runs it, reference) outputs of an instrument's whole-track amp (instruments.POST), its chorus
    off. The amps' waveshapers run through engine/oversample.py between filters at the engine rate; the reference
    runs them at factor `k`, so both runs share the same filters and differ only by the folded energy.
    `engine_k` forces the engine run's factor (1 = the engine before 2026-12, no oversampling; tests)."""
    import oversample as OS
    q = dict(p or {}, chorus=0)
    if engine_k is None:
        a = fn(q, np.asarray(x, np.float32))
    else:
        with OS.oversampling(engine_k):
            a = fn(q, np.asarray(x, np.float32))
    with OS.oversampling(k):
        b = fn(q, np.asarray(x, np.float32))
    return np.asarray(a, np.float32), np.asarray(b, np.float32)


def chain_tail(y, post, bpm, k, ref, owner=None):
    """The chain after its last nonlinear stage, run on that stage's output as chain_pair runs it: at the engine's
    factor for the engine run, at `k` for the reference. The drive and sat stages flush the pedalboard chain before
    them, so head then tail is the whole chain's own grouping: the same samples as one apply_fx of the whole."""
    import studio as ST
    import oversample as OS
    if not ref:
        return ST.apply_fx(y, post, bpm, owner=owner)
    with OS.oversampling(k):
        return ST.apply_fx(y, post, bpm, owner=owner)


STAGE_KEEP = 32          # stage results kept per session (each two float32 runs of the window: about 10-20 MB)


def stage_memo(ctx, key, x, nl, fx, run, tail):
    """(engine run, reference run) of one nonlinear stage, kept between runs per what the stage reads (G10, 030 pass
    2): its input's samples (the window render's capture, so its notes, instrument, the chain before it and the
    window), the chain up to and including its last `nl` stage, the tempo and the reference factor, and the engine's
    code version (cache.code_version). The linear chain after the last nonlinear stage is run again on every call
    (chain_tail: cheap, at the engine rate), so a trailing gain or EQ, a send, a fader or any other track's change
    reads the 32x runs back instead of measuring them again. The arrays are stored as they come (.npy), so a hit and
    a fresh run give the same samples. Off with SPECTRE_CHECK_CACHE=0 or without a session."""
    import hashlib
    from . import cache as CC
    fx = [f for f in fx or [] if (f or {}).get("type") not in TIME_FX]
    last = max([i for i, f in enumerate(fx) if (f or {}).get("type") in nl], default=len(fx) - 1)
    pre, post = fx[:last + 1], fx[last + 1:]
    x = np.asarray(x, np.float32)
    path = None
    if ctx.sdir and CC.enabled():
        h = hashlib.sha256(x.tobytes())
        h.update(repr((x.shape, str(x.dtype))).encode())
        d = os.path.join(ctx.sdir, ".v2", "checks", "memo", "aliasing_stage")
        path = os.path.join(d, CC._digest([CC.FORMAT, key, pre, h.hexdigest(), CC.code_version()]) + ".npz")
    ab = None
    if path and os.path.exists(path):
        try:
            with np.load(path) as z:
                ab = (z["a"], z["b"])
            os.utime(path)
        except (OSError, ValueError, KeyError):
            ab = None
    if ab is None:
        ab = run(x, pre)
        if path:
            try:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                tmp = f"{path}.{os.getpid()}.tmp.npz"
                np.savez(tmp, a=np.asarray(ab[0]), b=np.asarray(ab[1]))
                os.replace(tmp, path)
                d = os.path.dirname(path)
                old = sorted((os.path.getmtime(os.path.join(d, n)), n) for n in os.listdir(d) if n.endswith(".npz")
                             and ".tmp" not in n)
                for _, n in old[:-STAGE_KEEP]:
                    os.remove(os.path.join(d, n))
            except Exception as ex:               # the cache never breaks a check run
                import sys
                print(f"check cache: aliasing stage not stored: {type(ex).__name__}: {ex}", file=sys.stderr)
    a, b = ab
    if tail is not None:
        a, b = tail(a, post, False), tail(b, post, True)
    return a, b


STATEFUL_TYPES = {"kitride", "kitcrash", "handclap", "acguitar", "toba"}  # carry state to later tracks (_state_key)
SEND_KEYS = {"send_reverb", "send_delay", "sends", "reverb_predelay_ms"}  # read only for the returns


def _types(o, out=None):
    """Every "type" value in a nested definition."""
    out = set() if out is None else out
    if isinstance(o, dict):
        if isinstance(o.get("type"), str):
            out.add(o["type"])
        for v in o.values():
            _types(v, out)
    elif isinstance(o, (list, tuple)):
        for v in o:
            _types(v, out)
    return out


def _strings(o, out=None):
    """Every string (keys too) in a nested definition."""
    out = set() if out is None else out
    if isinstance(o, str):
        out.add(o)
    elif isinstance(o, dict):
        for k, v in o.items():
            out.add(k)
            _strings(v, out)
    elif isinstance(o, (list, tuple)):
        for v in o:
            _strings(v, out)
    return out


def _ns(o):
    """Times and values to 1e-9: a window shifted to start at 0 carries the absolute time's last bits (t - offset),
    which move when a section is added before it; no sample position or level the engine computes from them does."""
    if isinstance(o, float):
        return round(o, 9)
    if isinstance(o, dict):
        return {k: _ns(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return type(o)(_ns(v) for v in o)
    return o


def _role_chain(ST, P, tr):
    """The role EQ presets a track and its layers run: chains the definition does not spell out."""
    saved = ST._CTX.get("genre")
    ST._CTX["genre"] = P.get("genre")
    try:
        fx = A.ctx_quiet(lambda: list(ST._role_fx(tr)))
        for L in tr.get("layers") or []:
            if L.get("role"):
                fx += A.ctx_quiet(lambda: list(ST._role_fx(dict(L, eq=L.get("eq", "auto")), L["role"])))
    finally:
        ST._CTX["genre"] = saved
    return fx


def nl_inputs(ctx, nl, post_types, buses_only=False):
    """What the capture of mix.aliasing (capture_nl) reads, as a JSON value computed without rendering; None where it
    cannot be narrowed (the shared random stream or a sampler: every track's draws then depend on the others).
    The capture plays the loudest section with two bars of pre-roll; by studio.render and the stem cache's own
    invariant (a track's audio is a function of its own data and the carried state of studio._state_key), a
    nonlinear stage's input there is a function of:
      the window (its section, length, pre-roll), the tempo, seeds, genre, engine and the other song-wide keys;
      every track and bus reaching a bus whose fx hold a `nl` stage (it hears their whole output): the definition
      but the sends, the performed events and holds inside the window, the automation (entries the window never
      reaches kept only as present) and the section moves and exits that touch it inside the window;
      every other track holding a `nl` stage or a `post_types` amp anywhere in its chain (the definition's preset
      as studio.performed resolves it, the role EQ, its own and its layers' fx): the same but what acts after its
      chain (level_db, bus, choke, sidechain, section moves);
      the window events of every track these definitions name (a dyneq key, a choke or sidechain source: the only
      ways one track reads another outside a bus and a sampler); the windowed sections where a granular runs;
      the tracks whose instruments carry state to later ones (STATEFUL_TYPES) as their instrument stage reads
      them; the order of all of these in the project.
    Anything else (another track's notes, sound, level or sends, the returns, the mix bus, the master, the sections
    outside the window, where in the song the window sits) leaves the captured signals the same, bit for bit
    (tools/test_check_speed.py). `buses_only`: only the buses whose fx hold a `nl` type (no track's own chain):
    what the input of those buses reads (bus_gr keys the compressor buses' gain reduction on it, nl the
    compressor types)."""
    import json
    import clarity as CL
    import studio as ST
    import stemcache as SC
    import oversample as OS
    with open(ctx.render["project"]) as f:
        raw = json.load(f)
    if not ST.per_track_seeds(raw):
        return None
    meta = ctx.meta()
    lv = CL.section_levels(meta)
    sx = max(meta["sections"], key=lambda x: lv[x["name"]])
    t0, t1 = sx["start"], sx["end"]
    pre = 2 * 4 * 60.0 / raw["bpm"]
    a0, a1 = int(round((t0 - max(0.0, t0 - pre)) * SR)), int(round((t1 - max(0.0, t0 - pre)) * SR))
    ST.reset_render_state()
    P, _hand, (events, holds, sections, total) = A.ctx_quiet(lambda: ST.performed(raw))
    tracks, buses = P["tracks"], P.get("buses") or {}
    if any("sampler" in _types(tr) for tr in tracks.values()):
        return None
    ev, ho, se, tot, _off = _ns(ST._window(events, holds, sections, total, (t0, t1), pre))
    total_n = int((tot + 3.0) * SR)
    want = set(nl) | set(post_types)
    role = {n: _role_chain(ST, P, tr) for n, tr in tracks.items()}
    owner = set() if buses_only else {n for n, tr in tracks.items() if (_types(tr) | _types(role[n])) & want}
    fbus, member, todo = set(), set(), [b for b, B in buses.items() if _types((B or {}).get("fx")) & set(nl)]
    while todo:                                        # a nonlinear bus hears its members' whole output
        b = todo.pop()
        if b in fbus:
            continue
        fbus.add(b)
        member |= {n for n, tr in tracks.items() if tr.get("bus") == b}
        todo += [c for c, C in buses.items() if (C or {}).get("bus") == b]
    feed = owner | member
    after = SEND_KEYS | {"level_db", "bus", "choke_by", "sidechain"}  # read after a track's chain (studio.render)

    def own(n):
        return {k: v for k, v in tracks[n].items() if k not in (SEND_KEYS if n in member else after)}
    defs = [own(n) for n in sorted(feed)] + [role[n] for n in sorted(feed)] + \
           [{k: v for k, v in (buses[b] or {}).items() if k not in SEND_KEYS} for b in sorted(fbus)]
    refs = {s for s in _strings(defs) if s in tracks}  # dyneq keys, choke and sidechain sources: their events
    state = {n for n, tr in tracks.items() if _types(tr) & STATEFUL_TYPES} - feed
    auto = ST._auto_index(P, se)

    def out(e):                                        # an automation entry no note or sample of the window reaches
        return ["out", e[2]] if e[1] <= -1.0 or e[0] >= total_n / SR + 1.0 else list(e)

    def autos(n):
        return sorted([repr(k), [out(e) for e in v]] for k, v in auto.items()
                      if k[0] in ("inst", "fx") and (k[1] == n or str(k[1]).startswith(n + ".")))

    def moves(n):                                      # studio._section_moves in a window render
        m = []
        for sec, S in zip(P["arrangement"], se):
            a, b = int(S["start"] * SR), int(S["end"] * SR)
            if b <= 0 or a >= total_n:
                continue
            ex = sec.get("exit") or {}
            cut, xl, au = ex.get("cut"), ex.get("lpf"), (sec.get("auto") or {}).get(n)
            cut = cut if cut and (cut.get("tracks") in ("all", ["all"]) or n in cut.get("tracks", [])) else None
            xl = xl if xl and n in xl.get("tracks", []) else None
            if au or cut or xl:                        # a section that moves nothing of `n` does nothing to it
                m.append([a, b, S.get("beat_end"), au, cut, xl])
        return m

    def track(n):
        tr = tracks[n]
        if n in feed:
            d, mv = own(n), moves(n) if n in member else None
        else:                                          # a stateful instrument: what its instrument stage reads
            d, mv = {k: v for k, v in tr.items() if k not in ST._POST_KEYS or k == "mute"}, None
        return [n, n in member, d, ev.get(n), ho.get(n), autos(n), mv, SC.bank_signature(tr, P.get("genre"))]
    glob = {k: v for k, v in raw.items() if k not in ("title", "tracks", "patterns", "arrangement", "mix", "buses",
                                                       "master") and not k.startswith("_")}
    return {"window": [sx["name"], round(t1 - t0, 6), round(pre, 6), a0, a1, round(tot, 6), total_n],
            "global": glob, "os": OS.factor(),
            "tracks": [track(n) for n in tracks if n in feed or n in state],
            "bus_order": [b for b in ST._bus_order(buses) if b in fbus],
            "buses": [[b, {k: v for k, v in (buses[b] or {}).items() if k not in SEND_KEYS}, autos(b), moves(b)]
                      for b in sorted(fbus)],
            "refs": {n: ev.get(n) for n in sorted(refs)},
            "sections": se if "granular" in _types(defs) else None}


def gr_buses(P):
    """The buses whose compressors' gain reduction mix.bus_compression measures (genre_popscore.bus_gr): every bus
    whose own fx hold a compressor, or none when one of them feeds another bus. bus_gr runs those chains one fx at a
    time (split_comp), which may change their output's last bits; capture_nl measures them on the side and keeps the
    whole chain's audio, so a compressor bus fed by another one would read different input in the two renders: then
    the two keep their own renders."""
    from .genre_popscore import COMP_TYPES
    buses = P.get("buses") or {}
    gb = sorted(b for b, B in buses.items() if any((f or {}).get("type") in COMP_TYPES for f in (B or {}).get("fx")
                                                  or []))
    return [] if any((buses[b] or {}).get("bus") for b in gb) else gb


def split_comp(orig, st, fx_list, bpm, owner, a0, a1, out):
    """bus_gr's run of a compressor bus's chain: one fx at a time, each compressor's gain reduction over samples
    [a0, a1) of its input and output (genre_popscore.gr_db) appended to out[owner]. -> the chain's output"""
    from .genre_popscore import COMP_TYPES, gr_db
    for x in fx_list:
        y = orig(st, [x], bpm, owner=owner)
        if x.get("type") in COMP_TYPES:
            r = gr_db(st[:, a0:a1], y[:, a0:a1])
            if r:
                out.setdefault(owner, []).append(r)
        st = y
    return st


def shared_bus_gr(ctx, buses):
    """The gain reduction bus_gr measures, when this Ctx's mix.aliasing capture (capture_nl) of the same render
    measured it for exactly these buses: {section, gr} as bus_gr returns it, else None."""
    sh = (getattr(ctx, "c", None) or {}).get(("bus_gr_shared", (ctx.render or {}).get("project")))
    return sh["v"] if sh and sh["buses"] == sorted(set(buses)) else None


VOICE_NL = ("sax",)      # instruments whose own saturation capture_nl measures: the sax's growl (sax.py, OS.tanh_gain)


def capture_nl(ctx, nl, post_types, voice_k=32):
    """A window render of the loudest section with studio.apply_fx and the amps wrapped: the input of every chain
    holding a `nl` stage (by owner) and of every amp in `post_types` (by track). -> (P, a0, a1, chains, amps)
    The same render measures the compressor buses' gain reduction for mix.bus_compression (gr_buses, split_comp, as
    genre_popscore.bus_gr's own window render does) and keeps it on the Ctx (shared_bus_gr): one window render for
    both checks (031 retro G25). `amps` also holds each track whose voice saturates inside its own instrument
    (VOICE_NL: a growled sax, 041 G5), as (type, {}, its output, the track's fx, its output with the shapers at
    `voice_k`): the voice is played a second time from the same notes and seed, so the two differ only there."""
    import json
    import clarity as CL
    import studio as ST
    import instruments as I
    import oversample as OS
    import sax as SX
    P = json.load(open(ctx.render["project"]))
    meta = ctx.meta()
    lv = CL.section_levels(meta)
    sx = max(meta["sections"], key=lambda x: lv[x["name"]])
    t0, t1 = sx["start"], sx["end"]
    pre = 2 * 4 * 60.0 / P["bpm"]
    a0, a1 = int(round((t0 - max(0.0, t0 - pre)) * SR)), int(round((t1 - max(0.0, t0 - pre)) * SR))
    chains, amps, cur = {}, {}, {"t": None}
    o_fx, o_rt, o_post = ST.apply_fx, ST.render_track, dict(I.POST)
    gb, gro = gr_buses(P), {}
    from .genre_popscore import COMP_TYPES

    def fx_w(st, fx_list, bpm, owner=None):
        if owner and any((f or {}).get("type") in nl for f in fx_list or []):
            chains[owner] = (np.array(st, np.float32), [dict(f) for f in fx_list])
        if owner in gb and any((x or {}).get("type") in COMP_TYPES for x in fx_list or []):
            split_comp(o_fx, st, fx_list, bpm, owner, a0, a1, gro)   # measured on the side: this render's audio
        return o_fx(st, fx_list, bpm, owner=owner)                       # stays the whole chain's

    def rt_w(name, tr, *a, **kw):
        prev = dict(cur)
        cur["t"], cur["fx"] = name, list((tr or {}).get("fx") or [])
        try:
            return o_rt(name, tr, *a, **kw)
        finally:
            cur.update(prev)

    def post_w(typ):
        fn = o_post[typ]

        def w(p, x):
            amps[cur["t"] or typ] = (typ, dict(p or {}), np.array(x, np.float32), cur.get("fx") or [])
            return fn(p, x)
        return w
    o_sax, o_tg = SX.sax_line, OS.tanh_gain

    def sax_w(p, notes, total_n):
        hit = []

        def tg(*a, **kw):
            hit.append(1)
            return o_tg(*a, **kw)
        OS.tanh_gain = tg
        try:
            y = o_sax(p, notes, total_n)
        finally:
            OS.tanh_gain = o_tg
        if hit:                                                         # a note of the window growls
            with OS.oversampling(voice_k):
                ref = o_sax(p, notes, total_n)
            amps[cur["t"] or "sax"] = ("sax", {}, np.array(y, np.float32), cur.get("fx") or [],
                                       np.array(ref, np.float32))
        return y
    if os.environ.get("SPECTRE_CHECKS_NO_WAIT") != "1":                 # a render plus 8x stages: wait for a slot
        subprocess.run(["bash", os.path.join(REPO, "tools", "remix", "waitfree.sh"), "render"], check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ST.apply_fx, ST.render_track, SX.sax_line = fx_w, rt_w, sax_w
    for typ in post_types:
        if typ in o_post:
            I.POST[typ] = post_w(typ)
    try:
        A.ctx_quiet(lambda: ST.render(P, window=(t0, t1), pre_roll=pre))
    finally:
        ST.apply_fx, ST.render_track, SX.sax_line = o_fx, o_rt, o_sax
        I.POST.clear()
        I.POST.update(o_post)
    if gb and isinstance(getattr(ctx, "c", None), dict):
        ctx.c[("bus_gr_shared", ctx.render["project"])] = {
            "buses": gb, "v": {"section": sx["name"],
                               "gr": {b: (max(m for m, _ in v), max(x for _, x in v)) for b, v in gro.items()}}}
    return P, sx["name"], a0, a1, chains, amps


@check("mix.aliasing", needs=("render",))
def aliasing(ctx, step, p):
    """max_nmr_db: every nonlinear stage (`nl_types` fx in a track's or bus's chain; the amps of `post_types`; the
    sax's growl, VOICE_NL. Shapers inside other instruments, such as acid's or bass's, are not measured) on
    its own input in a window render of the loudest section, as the engine runs it (oversampled, engine/oversample.py)
    against the same stage with its shapers `oversample` times faster: the difference is the aliasing the engine still
    lets through, judged as an A-weighted noise-to-mask ratio."""
    n = A.need(ctx)
    if n:
        return n
    nl, posts, k = set(p.get("nl_types") or ["drive", "sat"]), p.get("post_types") or [], int(p.get("oversample", 32))
    lim = p.get("max_nmr_db", -10)

    def f():
        import instruments as I
        P, sec, a0, a1, chains, amps = capture_nl(ctx, nl, posts, **({"voice_k": k} if k != 32 else {}))
        out = {}
        for owner, (x, fx) in chains.items():
            a, b = stage_memo(ctx, ["chain", owner, P["bpm"], k], x, nl, fx,
                              lambda x_, pre: chain_pair(x_, pre, P["bpm"], nl, k, owner=owner),
                              lambda y, post, ref: chain_tail(y, post, P["bpm"], k, ref, owner))
            r = nmr(b[..., a0:a1], a[..., a0:a1], p.get("spl", 75))
            if r:
                out[owner] = r
        for t, (typ, q, x, tfx, *ref) in amps.items():
            a, b = (x, ref[0]) if ref else stage_memo(ctx, ["amp", t, typ, q, k], x, (), [],
                              lambda x_, _pre: post_pair(I.POST[typ], q, x_, k), None)
            a, b = (y if y.ndim == 2 else np.stack([y, y]) for y in (a, b))
            if not any((f_ or {}).get("type") in nl for f_ in tfx):     # the track's own linear chain after the amp
                import studio as ST
                lin = [f_ for f_ in tfx if (f_ or {}).get("type") not in TIME_FX]
                a, b = (ST.apply_fx(y.astype(np.float32), lin, P["bpm"], owner=t) for y in (a, b))
            r = nmr(b[..., a0:a1], a[..., a0:a1], p.get("spl", 75))
            if r:
                out[f"{t} ({typ} {'growl' if ref else 'amp'})"] = r
        return sec, out

    def g():  # the whole result per what the capture reads (nl_inputs; render_memo), each stage per its input
        from . import cache as CC   # (stage_memo)
        ins = nl_inputs(ctx, nl, [*posts, *VOICE_NL]) if CC.enabled() and ctx.sdir else None
        if ins is None:                                # not narrowed: the project file and the window
            s = A.window_section(ctx)
            ins = [CC.file_digest(ctx.render["project"]), s["start"], s["end"]]
        return CC.render_memo(ctx, "aliasing", [ins, sorted(nl), list(posts), k, p.get("spl", 75)], f)
    sec, out = ctx._once(("aliasing", tuple(sorted(nl)), tuple(posts), k, p.get("spl", 75)), g)
    if not out:
        return na("no nonlinear stage it measures (drive, sat, an amp, a sax's growl) sounds in the loudest section")
    val = {o: {"nmr_db": rnd(v[0], 1), "p90_db": rnd(v[1], 1)} for o, v in out.items()}
    bad = [f"{o}: aliasing {v[0]:+.1f} dB ANMR (p90 {v[1]:+.1f}; at most {lim:+g}): run the stage on a quieter or "
           "darker input, or ask engineering for a higher oversampling factor (engine/oversample.py)"
           for o, v in sorted(out.items()) if v[0] > lim]
    return R(val, {"max_nmr_db": lim}, fail=bool(bad), items=bad,
             note=f"{sec}, each stage on its real input, as the engine runs it against its shapers at {k}x; A-weighted "
                  "noise-to-mask ratio (-10 dB separates audible from inaudible aliasing: Kahles et al. 2019)")
