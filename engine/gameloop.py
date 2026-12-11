"""Game-music loops: one cycle of a track that loops sample-exactly, its layer stems for vertical layering, and the
seam measurement (docs/MANUAL.md "Game loops"; tools/game_loop.py is the command line).

How a loop is made (`export`):
  1. The arrangement is rendered twice in a row: `loop_project` writes the project's arrangement as [intro] + body +
     body, the second copy's sections renamed "<name>~2" (section names must be unique). The render's 3 s tail
     follows the second cycle. Every track renders once over the whole timeline, so cycle 2 starts with cycle 1's
     reverb, delay and release tails already ringing, as it will when the game wraps.
  2. The two-cycle premaster is mastered whole (engine/master.py, the session's release settings).
  3. Cycle 2 is cut on its bar lines: samples [S, S + L), S = round(T1 * SR) where T1 is cycle 2's first downbeat on
     the render's clock (the tempo map followed), L = round((T2 - T1) * SR) the loop's musical length in samples.
     Rounding policy: the loop length in samples is an integer, the game loops the buffer as it is (its period is L
     samples, so nothing drifts over repeats); within one cycle the error against the musical clock is at most half a
     sample (11 us at 44.1 kHz). A tempo whose bar is a whole number of samples (4/4: 10,584,000 / bpm is an integer,
     e.g. 90, 96, 98, 100, 105, 112, 120, 126 bpm) makes every bar line exact as well; loop.json says which.
  3b. The splice (`splice`): cycle 2 is not cycle 1 sample for sample (humanised timing and velocity, noise and
     other random draws run on through the timeline), so the waveform at the end of cycle 2 (sustains, tails) does
     not continue into the start of cycle 2 the way the end of cycle 1 did: the bare wrap clicks. The last
     SPLICE_S of the loop therefore cross-fade into the render's last SPLICE_S before cycle 2 (the end of cycle 1,
     which the render continued into sample S itself), so the wrap is the render's own continuous join. The fade is
     power-preserving for the measured correlation of the two ends. The intro's end gets the same splice. Stems get
     the mix's fade gains, so their sum stays the loop's.
  4. Layer stems: each layer (a set of tracks, or buses standing for their tracks) is rendered through the same
     two-cycle timeline with `studio.render(keep=...)`: the other tracks still render (the same random draws and
     duck keys) but stay out of the sends, buses and mix, so the layer carries its own share of every return. The
     master's static part reaches the stems: its clean-up (28 Hz high-pass, mono below `mono_below`) and one fixed
     EQ per third-octave band that maps the premaster's long-term spectrum onto the master's over the loop (the
     master's tonal EQ, translation and its average gain, including the average gain reduction). No compressor,
     clipper or limiter reacts on a stem (common stem practice: a stem played alone must not pump with what is not
     there). If the stems' sum would pass the master's true-peak ceiling, every stem is trimmed by the same amount
     (`stems.trim_db`). loop.json reports the stems' sum against the loop (`stems.sum_vs_loop`).

The seam measurement (`seam_report`) compares the wrap (last sample -> first sample) with every other bar line of the
loop, on the loop read cyclically: a click score (the second difference at the line in units of its local RMS),
the 400 ms K-weighted loudness step across the line, the 3 s short-term loudness centred on it, and the spectral flux
across it (rises: something starts; falls: something is cut off). Thresholds are hand-tuned (SEAM_DEFAULTS) and
overridable per genre through the check `master.loop_seam` (engine/checks/genre_loopseam.py).
"""
import copy
import json
import os
import subprocess

import numpy as np

SR = 44100
CYCLE_SUFFIX = "~2"
CTX_S = 3.5  # seconds of context read around each bar line (the 3 s short-term window plus the filters' settling)

# Seam thresholds, all hand-tuned [H] on the synthetic loops of tools/test_game_loop.py and the 031 test export:
#   click_abs   a seam click score always allowed (a Gaussian signal's second difference passes 6 RMS about once in
#               5e8 samples)
#   click_rel   ... or up to this multiple of the 95th percentile of the other bar lines' scores (music whose
#               downbeats carry sharp attacks scores high on every bar line)
#   step_lu     the 400 ms loudness step across the seam may leave the other bar lines' [min, max] by this much
#   st_lu       the same for the 3 s short-term loudness centred on the line
#   flux_db     the same for the spectral flux, rising and falling (dB, mean over 50 Hz-16 kHz)
#   min_lines   fewer other bar lines than this: only the absolute click bound is judged (no distribution)
SPLICE_S = 0.030  # hand-tuned [H]: the cross-fade before the wrap; long enough for a 40 Hz cycle to blend, short
#                   enough to stay inside the last beat's decay (a 16th is 125 ms at 120 bpm)
SEAM_DEFAULTS = {"click_abs": 6.0, "click_rel": 1.5, "step_lu": 1.0, "st_lu": 1.0, "flux_db": 1.0, "min_lines": 4}


class LoopError(ValueError):
    pass


# ---------------------------------------------------------------- the two-cycle project

def loop_project(P, loop_from=None):
    """(P2, info): P with its arrangement as intro + body + body (the second body renamed `<name>~2`). The body is
    the arrangement from section `loop_from` (default: the first) to the end; the sections before it are a one-shot
    intro. Refuses what cannot loop; info["warnings"] lists what may not loop cleanly."""
    arr = P.get("arrangement") or []
    if not arr:
        raise LoopError("the project has no arrangement")
    names = [s["name"] for s in arr]
    if any(n.endswith(CYCLE_SUFFIX) for n in names):
        raise LoopError(f"section names ending in {CYCLE_SUFFIX!r} are reserved for the loop's second cycle")
    k = 0
    if loop_from:
        if loop_from not in names:
            raise LoopError(f"--loop-from {loop_from!r}: no such section (the arrangement has {', '.join(names)})")
        k = names.index(loop_from)
    intro, body = arr[:k], arr[k:]
    warns = []
    last = body[-1]
    ex = last.get("exit") or {}
    for key in ("tapestop", "silence", "cut"):
        if ex.get(key):
            warns.append(f"the loop's last section {last['name']} has exit.{key}: it plays at every wrap")
    if any(s.get("bpm") for s in arr):
        def b_at(s, end):
            b = s.get("bpm") or P["bpm"]
            return float(b[-1] if end else b[0]) if isinstance(b, (list, tuple)) else float(b)
        if abs(b_at(body[-1], True) - b_at(body[0], False)) > 1e-6:
            warns.append(f"the tempo at the loop's end ({b_at(body[-1], True):g} bpm) differs from its start "
                         f"({b_at(body[0], False):g} bpm): the wrap jumps tempo")
    body_bars = sum(s["bars"] for s in body)
    for s in body:
        for pn in s.get("play") or []:
            pat = (P.get("patterns") or {}).get(pn) or {}
            if pat.get("free"):
                pb_ = float(pat.get("bars", 1))
                if abs((body_bars / pb_) - round(body_bars / pb_)) > 1e-6:
                    warns.append(f"free-running pattern {pn} ({pb_:g} bars) does not divide the loop's {body_bars} "
                                 "bars: its phase jumps at the wrap")
    P2 = copy.deepcopy(P)
    second = []
    for s in copy.deepcopy(body):
        s["name"] = s["name"] + CYCLE_SUFFIX
        second.append(s)
    P2["arrangement"] = copy.deepcopy(intro) + copy.deepcopy(body) + second
    info = dict(intro=[s["name"] for s in intro], body=[s["name"] for s in body], body_bars=body_bars,
                intro_bars=sum(s["bars"] for s in intro), k=k, n_body=len(body), warnings=warns)
    return P2, info


def cut_points(meta, info, bpm):
    """The loop's samples on the two-cycle render: (I, S, L, bar_starts, exact) with I the body's first downbeat
    (the end of the intro), S cycle 2's first downbeat, L the loop length (round of the musical length), bar_starts
    the loop's bar lines (samples from the loop's start) and exact the musical values in seconds."""
    secs = meta["sections"]
    k, nb = info["k"], info["n_body"]
    T0, T1, T2 = secs[k]["start"], secs[k + nb]["start"], secs[k + 2 * nb - 1]["end"]
    I, S, L = int(round(T0 * SR)), int(round(T1 * SR)), int(round((T2 - T1) * SR))
    bars = info["body_bars"]
    b0 = secs[k + nb]["bar0"] - 1  # cycle 2's first bar, counted from 0
    g16 = meta.get("grid16")
    if g16:
        bar_t = [g16[16 * (b0 + j)] for j in range(bars)]
    else:
        bar = 240.0 / bpm
        bar_t = [T1 + j * bar for j in range(bars)]
    bar_starts = [int(round((t - T1) * SR)) for t in bar_t]
    return I, S, L, bar_starts, dict(intro_s=T0, cycle2_s=T1, end_s=T2, length_s=T2 - T1,
                                     cycle1_length_s=T1 - T0)


# ---------------------------------------------------------------- rendering and the master

def render_premaster(P2, keep=None, cache=None):
    """The two-cycle project's premaster (float64, (2, n)) and the render's meta."""
    import studio as ST
    mix, meta = ST.render(P2, quiet=True, quick_master=False, cache=cache, keep=keep)
    pre = meta.pop("_premaster", mix)
    return np.asarray(pre, dtype=np.float64), meta


def master_settings(release, overrides=None):
    """(genre, settings, version) from a master.json `release` block and explicit overrides (None = not given)."""
    import master as M
    r = dict(release or {})
    r.update({k: v for k, v in (overrides or {}).items() if v is not None})
    if not r.get("genre") and not r.get("target"):
        raise LoopError("no master genre: give --genre (or project/master.json release.genre)")
    genre, s = M.resolve_settings(r.get("genre"), r.get("target"), bool(r.get("published")), r.get("strand"),
                                  lufs=r.get("lufs"), tp=r.get("tp"), eq=r.get("eq"), translate=r.get("translate"),
                                  mono_below=r.get("mono_below"), dynamics=r.get("dynamics"))
    version = 1 if r.get("legacy_master") else int(r.get("master_version") or M.MASTER_VERSION)
    return genre, s, version


def run_master(pre, genre, s, version):
    import master as M
    rep = {"_src": pre}
    y, rep = M.master(pre, s["lufs"], s["tp"], s["mono_below"], s["eq"], s["translate"], rep, s["target"], genre,
                      version, max_low_boost=s.get("max_low_boost_db"), dynamics=s.get("dynamics", "normal"),
                      no_boost_hz=s.get("no_boost_hz"))
    rep.pop("_src", None)
    return np.asarray(y, dtype=np.float64), rep


def master_cleanup(x, mono_below):
    """The master's linear stage 1 (master.master): the steep 28 Hz high-pass and the side high-passed at mono_below."""
    import master as M
    from scipy import signal
    sos = signal.butter(8, 28, "high", fs=SR, output="sos")
    x = signal.sosfiltfilt(sos, x, axis=1)
    Mi, Si = (x[0] + x[1]) / 2, (x[0] - x[1]) / 2
    Si = Si - M.lin_lowpass(Si, mono_below, 8193)
    return np.stack([Mi + Si, Mi - Si])


def band_power(x):
    """Absolute power per third-octave band (dB) of a stereo signal, both channels, ungated (Welch)."""
    import master as M
    from scipy import signal
    f, Pw = signal.welch(x, SR, nperseg=32768, axis=-1)
    Pw = Pw.sum(0) if Pw.ndim == 2 else Pw
    out = []
    for c in M.THIRD:
        m = (f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))
        out.append(10 * np.log10(Pw[m].sum() + 1e-20))
    return np.array(out)


def static_master_eq(pre_clean, y, S, L, runs=3):
    """The per-band gains (dB) that put the cleaned premaster's long-term spectrum over the loop onto the master's:
    the master's static tone and gain, refined `runs` times through the same FIR the stems get."""
    import master as M
    target = band_power(y[:, S:S + L])
    seg = slice(max(0, S - 16384), S + L + 16384)  # filter with context, measure on the loop
    off = S - seg.start
    G = target - band_power(pre_clean[:, S:S + L])
    for _ in range(runs):
        z = M.eq_filter(pre_clean[:, seg], G)[:, off:off + L]
        r = target - band_power(z)
        if np.abs(r).max() < 0.05:
            break
        G = G + r
    return G


def splice_gains(end, cont, n):
    """Fade gains (wa, wb), each (n,), that cross-fade `end` (the loop's last n samples) into `cont` (the n samples
    the render played before the loop's first sample): a raised-cosine ramp normalised to keep the power constant for
    the two ends' measured correlation (0 for unrelated ends, 1 for identical ones). Returns (wa, wb, correlation)."""
    a, b = end.mean(0), cont.mean(0)
    rho = float(np.dot(a, b) / (np.sqrt(np.dot(a, a) * np.dot(b, b)) + 1e-20))
    rho = min(max(rho, 0.0), 1.0)
    t = 0.5 - 0.5 * np.cos(np.pi * (np.arange(n) + 0.5) / n)
    wa, wb = 1 - t, t
    norm = np.sqrt(wa ** 2 + wb ** 2 + 2 * rho * wa * wb)
    return wa / norm, wb / norm, rho


def splice(x, S, L, wa, wb, start=None):
    """x[:, start or S : S + L] with its last len(wa) samples cross-faded into x[:, S - n:S]."""
    n = len(wa)
    a = S if start is None else start
    seg = np.array(x[:, a:S + L], dtype=np.float64, copy=True)
    seg[:, -n:] = wa * seg[:, -n:] + wb * x[:, S - n:S]
    return seg


# ---------------------------------------------------------------- measurements

def _k_filter(x):
    import pyloudnorm as pyln
    from scipy import signal
    meter = pyln.Meter(SR)
    out = np.array(x, dtype=np.float64, copy=True)
    for f in meter._filters.values():
        out = signal.lfilter(f.b, f.a, out, axis=-1)
    return out


def _lufs_of_ms(ms):
    return -0.691 + 10 * np.log10(max(float(ms), 1e-20))


def true_peak_db(x):
    import master as M
    return float(M.true_peak_db(np.asarray(x, dtype=np.float64)))


def loop_loudness(y):
    """Loudness of the loop as played on repeat: integrated (BS.1770, gated) over two cycles back to back, the true
    peak with the wrap included (4x), the short-term (3 s) range around the cycle."""
    import pyloudnorm as pyln
    L = y.shape[1]
    tile = np.concatenate([y, y], axis=1)
    meter = pyln.Meter(SR)
    lufs = float(meter.integrated_loudness(tile.T))
    pad = min(L, 8192)
    tp = true_peak_db(np.concatenate([y[:, -pad:], y, y[:, :pad]], axis=1))
    k = _k_filter(np.concatenate([y[:, -int(3 * SR):] if L > 3 * SR else y, y], axis=1))
    w = int(3 * SR)
    ms = (k ** 2).sum(0)
    c = np.cumsum(np.concatenate([[0.0], ms]))
    st = -0.691 + 10 * np.log10(np.maximum((c[w:] - c[:-w]) / w, 1e-20))[::int(0.1 * SR)] if len(ms) > w else np.array([lufs])
    return {"integrated_lufs": round(lufs, 2), "true_peak_dbtp": round(tp, 2),
            "short_term_max_lufs": round(float(st.max()), 2), "short_term_min_lufs": round(float(st.min()), 2),
            "sample_peak_dbfs": round(float(20 * np.log10(np.abs(y).max() + 1e-12)), 2)}


def _line_metrics(ext, kext, d2, p, flux_n=2048):
    """Metrics at position p of an extended signal (stereo ext, its K-weighted copy kext, its second difference d2)."""
    W, X = int(0.010 * SR), 3
    win = np.r_[p - W:p - X, p + X + 2:p + W]
    rms = np.sqrt(np.mean(d2[:, win] ** 2, axis=1)) + 1e-12
    click = float(np.max(np.abs(d2[:, p:p + 2]).max(axis=1) / rms))
    m4 = int(0.4 * SR)
    before = _lufs_of_ms((kext[:, p - m4:p] ** 2).sum(0).mean())
    after = _lufs_of_ms((kext[:, p:p + m4] ** 2).sum(0).mean())
    h3 = int(1.5 * SR)
    st = _lufs_of_ms((kext[:, p - h3:p + h3] ** 2).sum(0).mean())
    win_f = np.hanning(flux_n)
    mono = ext.mean(0)
    f = np.fft.rfftfreq(flux_n, 1 / SR)
    band = (f >= 50) & (f <= 16000)
    sb = 20 * np.log10(np.abs(np.fft.rfft(mono[p - flux_n:p] * win_f))[band] + 1e-9)
    sa = 20 * np.log10(np.abs(np.fft.rfft(mono[p:p + flux_n] * win_f))[band] + 1e-9)
    floor = max(sb.max(), sa.max()) - 80  # bins under the floor carry no audible change
    sb, sa = np.maximum(sb, floor), np.maximum(sa, floor)
    return {"click": click, "step_lu": after - before, "st_lufs": st,
            "flux_up_db": float(np.mean(np.maximum(sa - sb, 0))), "flux_down_db": float(np.mean(np.maximum(sb - sa, 0)))}


def _extended(y, C):
    """y read cyclically with C samples of context on each side: (ext, K-weighted ext, second difference)."""
    L = y.shape[1]
    reps = int(np.ceil(C / L)) if C > L else 1
    t = np.tile(y, (1, reps)) if reps > 1 else y
    ext = np.concatenate([t[:, -C:], y, t[:, :C]], axis=1)
    k = _k_filter(ext)
    d2 = np.zeros_like(ext)
    d2[:, 2:] = ext[:, 2:] - 2 * ext[:, 1:-1] + ext[:, :-2]
    return ext, k, d2


def line_metrics(y, positions):
    """{position: metrics} at each sample position of the loop y, read cyclically."""
    C = int(CTX_S * SR)
    ext, k, d2 = _extended(y, C)
    return {p: _line_metrics(ext, k, d2, C + p) for p in positions}


def judge(seam, others, params=None):
    """Hold one line's metrics against the distribution of the others: (ok, failures, bounds)."""
    q = dict(SEAM_DEFAULTS)
    q.update(params or {})
    fails, bounds = [], {}
    click_lim = q["click_abs"]
    enough = len(others) >= q["min_lines"]
    if enough:
        click_lim = max(click_lim, q["click_rel"] * float(np.percentile([o["click"] for o in others], 95)))
    bounds["click"] = round(float(click_lim), 2)
    if seam["click"] > click_lim:
        fails.append(f"click: score {seam['click']:.1f} over {click_lim:.1f}")
    if enough:
        for key, m in (("step_lu", q["step_lu"]), ("st_lufs", q["st_lu"])):
            vals = [o[key] for o in others if np.isfinite(o[key])]
            lo, hi = min(vals) - m, max(vals) + m
            bounds[key] = [round(float(lo), 2), round(float(hi), 2)]
            if np.isfinite(seam[key]) and not lo <= seam[key] <= hi:
                fails.append(f"{key}: {seam[key]:+.2f} outside the bar lines' [{lo:+.2f}, {hi:+.2f}]")
        for key in ("flux_up_db", "flux_down_db"):
            hi = max(o[key] for o in others) + q["flux_db"]
            bounds[key] = round(float(hi), 2)
            if seam[key] > hi:
                fails.append(f"{key}: {seam[key]:.2f} dB over the bar lines' {hi:.2f}"
                             + (" (something is cut off at the wrap)" if key == "flux_down_db" else ""))
    return not fails, fails, bounds


def seam_report(y, bar_starts, params=None, intro=None):
    """The wrap of loop y (2, L) against its other bar lines (samples). With `intro` (2, n), also the junction
    intro -> loop. Returns a dict: ok, failures, seam metrics, bounds, the other lines' ranges."""
    y = np.asarray(y, dtype=np.float64)
    L = y.shape[1]
    pos = sorted({int(p) % L for p in bar_starts} | {0})
    m = line_metrics(y, pos)
    seam = m[0]
    others = [m[p] for p in pos if p != 0]
    ok, fails, bounds = judge(seam, others, params)
    rnd = lambda d: {k: round(float(v), 3) for k, v in d.items()}  # noqa: E731
    out = {"ok": ok, "failures": fails, "seam": rnd(seam), "bounds": bounds, "bar_lines": len(others),
           "others": {k: [round(float(min(o[k] for o in others)), 3), round(float(max(o[k] for o in others)), 3)]
                      for k in seam} if others else {}}
    if intro is not None and intro.shape[1] > 0:
        C = int(CTX_S * SR)
        a = intro[:, -C:] if intro.shape[1] >= C else np.concatenate([np.zeros((2, C - intro.shape[1])), intro], 1)
        b = np.tile(y, (1, int(np.ceil(C / L)) + 1))[:, :C + 4096]
        ext = np.concatenate([a, b], axis=1)
        k = _k_filter(ext)
        d2 = np.zeros_like(ext)
        d2[:, 2:] = ext[:, 2:] - 2 * ext[:, 1:-1] + ext[:, :-2]
        j = _line_metrics(ext, k, d2, C)
        jok, jf, _ = judge(j, others, params)
        out["intro_junction"] = {"ok": jok, "failures": jf, "metrics": rnd(j)}
    return out


# ---------------------------------------------------------------- files

def write_wav(path, x, subtype="PCM_24"):
    import soundfile as sf
    sf.write(path, np.clip(np.asarray(x), -1, 1).T, SR, subtype=subtype)
    return path


def _decode(path, extra=()):
    r = subprocess.run(["ffmpeg", "-loglevel", "error"] + list(extra) + ["-i", path, "-f", "f32le", "-ac", "2",
                        "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).T.astype(np.float64)


def _lag(ref, dec, max_lag=4096):
    """The lag (samples) of dec against ref over 10 s from ref's first sound (positive: dec starts later).

    Starts at the first sound, not at 0: a stem silent at the loop's start (a melody entering in bar 17)
    has nothing to align there, and the correlation's argmax then lands on the search edge (032: -4096)."""
    m = ref.mean(0)
    on = np.flatnonzero(np.abs(m) > 1e-4)
    s = max(int(on[0]) - max_lag, 0) if on.size else 0
    n = min(ref.shape[1], dec.shape[1], s + 10 * SR) - s
    a, b = m[s:s + n], dec.mean(0)[s:s + n]
    N = 1 << int(np.ceil(np.log2(2 * n)))
    c = np.fft.irfft(np.fft.rfft(b, N) * np.conj(np.fft.rfft(a, N)), N)
    c = np.concatenate([c[-max_lag:], c[:max_lag + 1]])
    return int(np.argmax(c) - max_lag)


def verify_decoded(path, ref, extra=()):
    """Decode `path` as a player would and compare it with the loop: samples, lag, error level, true peak."""
    dec = _decode(path, extra)
    lag = _lag(ref, dec)
    n = min(ref.shape[1], dec.shape[1] - max(lag, 0))
    d = dec[:, max(lag, 0):max(lag, 0) + n] - ref[:, :n] if lag >= 0 else None
    err = (round(float(10 * np.log10(np.mean(d ** 2) / (np.mean(ref[:, :n] ** 2) + 1e-20) + 1e-20)), 1)
           if d is not None else None)
    return {"decoded_samples": int(dec.shape[1]), "lag_samples": lag,
            "exact_length": bool(dec.shape[1] == ref.shape[1] and lag == 0), "error_db": err,
            "true_peak_dbtp": round(true_peak_db(np.concatenate([dec[:, -4096:], dec, dec[:, :4096]], 1)), 2)}


def encode_ogg(wav, out, quality=8):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-c:a", "libvorbis", "-q:a", str(quality), out],
                   check=True)
    return out


def encode_m4a(wav, out, kbps=256):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-c:a", "aac", "-b:a", f"{kbps}k",
                    "-movflags", "+faststart", out], check=True)
    return out


def m4a_priming(path, ref):
    """The AAC encoder delay: the lag of the stream decoded without its edit list (what a player that ignores the
    MP4 edit list plays before the music)."""
    try:
        dec = _decode(path, ["-ignore_editlist", "1"])
    except subprocess.CalledProcessError:
        return None
    return {"priming_samples": _lag(ref, dec), "raw_decoded_samples": int(dec.shape[1])}


# ---------------------------------------------------------------- layers

def layer_tracks(P, layers):
    """{layer: [track, ...]} from a map {layer: [track or bus, ...]} (a bus stands for every track routed to it, through
    nested buses; "(fx)" is the transition fx). Tracks no layer names go to a layer "other". Raises on an unknown name
    or a track in two layers."""
    tracks = P["tracks"]
    buses = P.get("buses") or {}

    def under(bus):
        out = []
        for t, tr in tracks.items():
            b = tr.get("bus")
            seen = set()
            while b and b not in seen:
                if b == bus:
                    out.append(t)
                    break
                seen.add(b)
                b = (buses.get(b) or {}).get("bus")
        return out
    res, owner = {}, {}
    for lname, members in layers.items():
        got = []
        for m in members:
            if m == "(fx)" or m in tracks:
                got.append(m)
            elif m in buses:
                got += under(m)
            else:
                raise LoopError(f"layer {lname!r}: {m!r} is neither a track nor a bus")
        for t in got:
            if t in owner and owner[t] != lname:
                raise LoopError(f"track {t!r} is in two layers ({owner[t]}, {lname})")
            owner[t] = lname
        res[lname] = sorted(set(got), key=lambda t: (t != "(fx)", list(tracks).index(t) if t in tracks else -1))
    sounding = [t for t, tr in tracks.items() if not tr.get("mute")]
    rest = [t for t in sounding if t not in owner]
    if has_transitions(P) and "(fx)" not in owner:
        rest.append("(fx)")
    if rest:
        res.setdefault("other", [])
        res["other"] += rest
    return res


def has_transitions(P):
    keys = ("impact", "crash", "downlifter", "riser", "reverse", "rise")
    return any((s.get("enter") or {}).get(k) or (s.get("exit") or {}).get(k) for s in P["arrangement"] for k in keys)


def default_layers(P):
    """Without a map: one layer per top-level bus (its tracks), one per role (or track) for the tracks on no bus,
    and "fx" for the transition fx."""
    buses = P.get("buses") or {}
    out = {b: [b] for b, B in buses.items() if not (B or {}).get("bus")}
    for t, tr in P["tracks"].items():
        if tr.get("bus") or tr.get("mute"):
            continue
        out.setdefault(tr.get("role") or t, []).append(t)
    if has_transitions(P):
        out["fx"] = ["(fx)"]
    return out


def project_metre(layers):
    """A declared metre other than the engine's 4/4 bar in the session's layers (marks.metre), or None."""
    for ly in ("harmony", "melody", "groove", "form"):
        m = ((layers.get(ly) or {}).get("marks") or {}).get("metre")
        sig = m.get("sig") if isinstance(m, dict) else m
        if sig and str(sig).split()[0] not in ("4/4",):
            return f"{ly}.marks.metre {sig}"
    for sec, d in (((layers.get("form") or {}).get("marks") or {}).get("sections") or {}).items():
        m = (d or {}).get("metre") if isinstance(d, dict) else None
        if m and str(m.get("sig") if isinstance(m, dict) else m).split()[0] != "4/4":
            return f"form.marks.sections.{sec}.metre {m}"
    return None


# ---------------------------------------------------------------- the whole export

def export(P, out, release=None, overrides=None, layers=None, loop_from=None, stems=True, wait=None, cache=True,
           source=None, log=print):
    """Write the loop and its stems for project P into `out`; returns loop.json's dict. `release`: master.json's
    release block; `overrides`: explicit master settings; `layers`: {layer: [tracks or buses]} (None: default_layers;
    {} or stems=False: no stems); `wait(kind)` is called before each render ("render") and the master ("master")."""
    import stemcache as SCm
    os.makedirs(out, exist_ok=True)
    wait = wait or (lambda kind: None)
    genre, s, version = master_settings(release, overrides)
    P2, info = loop_project(P, loop_from)
    for w in info["warnings"]:
        log("WARN: " + w)
    C = SCm.StemCache() if cache and SCm.enabled_by_env() else None
    wait("render")
    log(f"rendering two cycles of {info['body_bars']} bars" + (f" after a {info['intro_bars']}-bar intro"
                                                                if info["intro"] else ""))
    pre, meta = render_premaster(P2, cache=C)
    I, S, L, bar_starts, exact = cut_points(meta, info, P["bpm"])
    if S + L > pre.shape[1]:
        raise LoopError("the render is shorter than two cycles")
    wait("master")
    log(f"mastering the two-cycle premaster ({pre.shape[1] / SR:.1f} s), genre {genre}")
    y, rep = run_master(pre, genre, s, version)
    n = min(int(round(SPLICE_S * SR)), S, L // 4)
    wa, wb, rho = splice_gains(y[:, S + L - n:S + L], y[:, S - n:S], n)
    loop = splice(y, S, L, wa, wb)
    intro = None
    if I > 0:  # the intro's last n samples fade into the same continuation, so intro -> loop joins as the render did
        ni = min(n, I)
        wi, wj, _ = splice_gains(y[:, I - ni:I], y[:, S - ni:S], ni)
        intro = np.array(y[:, :I], copy=True)
        intro[:, I - ni:] = wi * intro[:, I - ni:] + wj * y[:, S - ni:S]
    files = {"loop.wav": write_wav(os.path.join(out, "loop.wav"), loop)}
    if intro is not None:
        files["intro.wav"] = write_wav(os.path.join(out, "intro.wav"), intro)
    seam = seam_report(loop, bar_starts, intro=intro)
    loud = loop_loudness(loop)
    bpm = P["bpm"]
    bar_exact = 240.0 / bpm * SR
    const = not meta.get("grid16")
    J = {
        "format": "spectre-game-loop/1",
        "source": source or {},
        "sample_rate": SR,
        "length_samples": L,
        "length_seconds": round(L / SR, 6),
        "musical_length_seconds": round(exact["length_s"], 6),
        "rounding": {"policy": "length_samples = round(musical length x sample rate); the game loops the buffer of "
                               "length_samples, so repeats never drift; bar lines are rounded to the nearest sample",
                     "error_samples": round(exact["length_s"] * SR - L, 4)},
        "bpm": bpm,
        "tempo_constant": const,
        "beats_per_bar": 4,
        "bars": info["body_bars"],
        "bar_samples": int(round(bar_exact)) if const and abs(bar_exact - round(bar_exact)) < 1e-6 else None,
        "bar_samples_exact": round(bar_exact, 6) if const else None,
        "bar_starts": bar_starts,
        "sections": [{"name": sc["name"][:-len(CYCLE_SUFFIX)], "bar": sc["bar0"] - meta["sections"][info["k"] + info["n_body"]]["bar0"] + 1,
                      "bars": sc["bars"], "start_sample": int(round((sc["start"] - exact["cycle2_s"]) * SR))}
                     for sc in meta["sections"][info["k"] + info["n_body"]:]],
        "intro": ({"sections": info["intro"], "bars": info["intro_bars"], "length_samples": I,
                   "files": ["intro.wav", "intro.ogg"],
                   "note": "play intro once, then loop from sample 0: the junction is measured in seam.intro_junction"}
                  if intro is not None else None),
        "loudness": loud,
        "seam": seam,
        "splice": {"samples": n, "ms": round(n / SR * 1000, 2), "correlation": round(rho, 3),
                   "note": "the loop's last samples cross-fade into the render's samples just before cycle 2 (end of "
                           "cycle 1), so the wrap is the render's own continuous join; correlation of the two ends "
                           "(1: the cycles end identically)"},
        "master": {"genre": genre, "settings": rep.get("settings"), "strand": (release or {}).get("strand"),
                   "eq_db": rep.get("eq_db"), "limiter_max_gr_db": rep.get("limiter_max_gr_db"),
                   "glue": rep.get("glue"), "two_cycle_out": rep.get("out", {}).get("lufs"),
                   "note": "mastered over the whole two-cycle render, then cut"},
        "warnings": list(info["warnings"]),
    }
    if const and abs(bar_exact - round(bar_exact)) >= 1e-6:
        J["warnings"].append(f"a bar is {bar_exact:.4f} samples at {bpm:g} bpm: bar lines are rounded to the nearest "
                             "sample (a tempo where 10,584,000 / bpm is whole makes them exact)")
    # the formats
    for name, enc in (("loop.ogg", encode_ogg), ("loop.m4a", encode_m4a)):
        files[name] = enc(files["loop.wav"], os.path.join(out, name))
    if intro is not None:
        files["intro.ogg"] = encode_ogg(files["intro.wav"], os.path.join(out, "intro.ogg"))
    J["files"] = {"loop.wav": {"format": "WAV PCM 24-bit", "samples": L},
                  "loop.ogg": dict(verify_decoded(files["loop.ogg"], loop), format="Ogg Vorbis q8 (libvorbis)"),
                  "loop.m4a": dict(verify_decoded(files["loop.m4a"], loop), format="AAC-LC 256 kbps in MP4",
                                   **(m4a_priming(files["loop.m4a"], loop) or {}),
                                   note="AAC frames start with encoder priming (usually 1024 samples) that the MP4 "
                                        "edit list removes; a player that ignores the edit list plays it first and "
                                        "loops late: prefer the Ogg (or the WAV) for gapless looping")}
    if not J["files"]["loop.ogg"]["exact_length"]:
        J["warnings"].append("the decoded Ogg is not sample-exact against the WAV: "
                             f"{J['files']['loop.ogg']['decoded_samples']} samples, lag {J['files']['loop.ogg']['lag_samples']}")
    # the stems
    if stems and layers != {}:
        lmap = layer_tracks(P, layers if layers else default_layers(P))
        J["stems"] = export_stems(P2, pre, y, S, L, s, lmap, out, C, wait, log, loop, (wa, wb))
        sv = J["stems"]["sum_vs_loop"]
        if sv["untrimmed_residual_db"] > -12:  # hand-tuned [H]: the master's dynamics alone stayed near -18 dB
            J["warnings"].append(f"the stems' untrimmed sum is {sv['untrimmed_residual_db']} dB from the loop: the "
                                 "master's dynamics shape this mix strongly, the stems will sound less glued")
    else:
        J["stems"] = None
    if C is not None:
        C.evict()
    if not seam["ok"]:
        J["warnings"].append("seam: " + "; ".join(seam["failures"]))
    J["layers"] = sorted((J["stems"] or {}).get("layers", {}))
    tmp = os.path.join(out, ".loop.json.tmp")
    with open(tmp, "w") as f:
        json.dump(J, f, indent=1)
    os.replace(tmp, os.path.join(out, "loop.json"))
    return J


def export_stems(P2, pre_full, y, S, L, s, lmap, out, C, wait, log, loop, fades):
    """Render each layer through the two-cycle timeline, apply the master's static part, cut, write wav + ogg."""
    import master as M
    clean_full = master_cleanup(pre_full, s["mono_below"])
    G = static_master_eq(clean_full, y, S, L)
    seg = slice(max(0, S - 16384), S + L + 16384)
    off = S - seg.start
    stems, pre_sum = {}, np.zeros((2, L))
    for lname, members in lmap.items():
        wait("render")
        log(f"rendering layer {lname}: {', '.join(members)}")
        pre_l, _ = render_premaster(P2, keep=set(members), cache=C)
        pre_sum += pre_l[:, S:S + L]
        zf = M.eq_filter(master_cleanup(pre_l, s["mono_below"])[:, seg], G)
        stems[lname] = splice(zf, off, L, *fades)
        del pre_l
    total = sum(stems.values())
    tp_sum = true_peak_db(np.concatenate([total[:, -8192:], total, total[:, :8192]], 1))
    trim = min(0.0, s["tp"] - 0.1 - tp_sum)
    g = 10 ** (trim / 20)
    rep = {"policy": "each layer rendered alone through the two-cycle timeline (its own share of every return; the "
                     "other tracks still key the duckers), then the master's static part: its 28 Hz high-pass, mono "
                     "below mono_below, and one fixed per-band EQ mapping the premaster's long-term spectrum over the "
                     "loop onto the master's (tone, translation and average gain); no compressor, clipper or limiter "
                     "acts on a stem; every stem trimmed alike when their sum would pass the ceiling",
           "eq_db": {f"{int(f) if f >= 100 else f}": round(float(v), 2) for f, v in zip(M.THIRD, G)},
           "trim_db": round(trim, 2), "layers": {}}
    for lname, z in stems.items():
        z = z * g
        stems[lname] = z
        wav = write_wav(os.path.join(out, f"stem_{_safe(lname)}.wav"), z)
        ogg = encode_ogg(wav, os.path.join(out, f"stem_{_safe(lname)}.ogg"))
        rep["layers"][lname] = {"tracks": lmap[lname], "files": [os.path.basename(wav), os.path.basename(ogg)],
                                "loudness": loop_loudness(z) if np.any(z) else None,
                                "ogg": {k: v for k, v in verify_decoded(ogg, z).items()
                                        if k in ("decoded_samples", "lag_samples", "exact_length")} if np.any(z) else None}
    total = total * g
    res = total - loop
    lev = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-20)  # noqa: E731
    lin = pre_sum - pre_full[:, S:S + L]
    rep["sum_vs_loop"] = {
        "residual_db": round(float(lev(res) - lev(loop)), 1),
        "loudness_lu": round(loop_loudness(total)["integrated_lufs"] - loop_loudness(loop)["integrated_lufs"], 2),
        "sum_true_peak_dbtp": round(tp_sum + trim, 2),
        "untrimmed_band_dev_db_max": round(float(np.abs(band_power(total / g) - band_power(loop))[M.THIRD >= 40].max()), 2),
        "untrimmed_residual_db": round(float(lev(total / g - loop) - lev(loop)), 1),
        "untrimmed_loudness_lu": round(loop_loudness(total / g)["integrated_lufs"]
                                       - loop_loudness(loop)["integrated_lufs"], 2),
        "note": "the stems' sum against loop.wav: residual = level of (sum - loop) relative to the loop, loudness "
                "difference, the sum's true peak; the untrimmed figures leave out trim_db, so what remains is the "
                "master's dynamics (glue, clipper, limiter) that no stem carries. A game that sums the stems under "
                "its own peak limiter can add -trim_db to every stem to sit at the loop's loudness"}
    rep["render_linearity_db"] = round(float(lev(lin) - lev(pre_full[:, S:S + L])), 1)
    return rep


def _safe(name):
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
