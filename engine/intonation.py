"""Ears for intonation: `studio.py listen --intonation` (retro 030 G14). Every pitched track's stem, note by note,
read by YIN against equal temperament at A4 = 440 Hz, and the tracks that sound the same pitch class together read
against each other.

  python3 studio.py listen --intonation [--tracks a,b] [--section S | --bars 17-24]

The stems come from one full render of the render's project (the stem cache makes it cheap after a render), each
track's instrument output before its inserts (read_tracks, studio.render's dry_hook: the definition's processing preset,
the role EQ and the track's fx not yet applied; a stack's summed signal as it goes into the mix). A filter does not
move a pitch, but it moves YIN's reading where two voices overlap: an exactly in-tune synthetic bass line on track
030's eighths, each previous note's release (a 30 ms time constant) ringing under the next, read 1 of 494 notes more
than 3 cents off dry and 183 through the bass's static EQ inserts (low shelves and peaks that lift the fundamental,
notches on harmonics), where notes 1.5 s apart through the same EQ read none. Per note of a monophonic stretch (a
note another note of its own track overlaps by more than OVERLAP_S is a chord note: YIN reads one pitch, so it is
counted and left), from a YIN track (de Cheveigne & Kawahara, JASA 111, 2002; `yin` here, refined so it reads a
sine within 0.1 cent where librosa.yin reads 2-15 cents sharp; the frame 2.2 periods of the lowest pitch searched,
within 2 semitones of the written note). YIN reads the note's dominance band (`dominance_band`, the partials that set
the pitch heard; Moore, Glasberg & Peters, JASA 77, 1985): over the full band a stiff string's stretched upper
partials pull it sharp (a bright bass pluck +40 cents where its partials 1-6 read +5 to +14). Over the first ATTACK_S
a frame reads only when YIN's dip is under ONSET_APERIODIC, YIN's own threshold: a pick's noise reads no pitch, a
string's fast real glide does:
  attack    the median over the note's first ATTACK_S (the pluck's sharp start), and `attack_extreme`, the frame
            there furthest from the settled pitch (a written scoop's depth; a frame is 23 ms or more, so a scoop
            shorter than that reads shallower)
  settled   the median from SETTLE_S to the note's end (None for a shorter note)
  tail      the median over the note's last TAIL_S, read on notes longer than SETTLE_S + TAIL_S (None on shorter
            ones): where a plucked string has decayed and its pitch drifted furthest from its loud start
  heard     the energy-weighted mean over the whole note: the pitch a listener matches to a changing tone is its
            mean (Brown & Vaughn, JASA 100, 1996, on vibrato tones), weighted towards its stable, loud parts
            (Gockel, Moore & Carlyon, JASA 109, 2001); what the bank's plucked corrections aim at (G12); frames
            more than HEARD_MAX (half a semitone) off the written note are left out (a legato neighbour's tail)
Per track: the median and 10-90% spread of each. Between tracks: every pair of notes of the same pitch class (any
octave) that sound together for at least TOGETHER_S, the gap of their `heard` readings.

Report-only: no pass or fail. Two reference lines are printed beside the numbers, both from research
(docs/steps/SOURCES.md, "4d. Intonation"): the pitch difference limen, about 0.2% (3.5 cents) for tones of 0.5-2 kHz
(Wier, Jesteadt & Green, JASA 61, 1977; trained listeners reach it, Micheyl et al., Hear. Res. 219, 2006), and the
unison scatter listeners tolerate in a section, 14 cents standard deviation (preferred: none; Ternstrom, J. Voice 7,
1993). The note windows (ATTACK_S, SETTLE_S, TOGETHER_S) are hand-tuned [H].
"""
import json
import os
import time

import numpy as np

SR = 44100
ATTACK_S = 0.10     # [H] the attack window (the gap's "first 0.1 s")
SETTLE_S = 0.20     # [H] the settled part starts here (the gap's "after 0.2 s")
TAIL_S = 0.25       # [H] the tail: a note's last stretch before its written end (a decaying string's late pitch)
TOGETHER_S = 0.20   # [H] two notes sound together for at least this long to be compared
OVERLAP_S = 0.03    # [H] a note overlapped by another of its own track for longer is a chord note: not read
SEARCH_ST = 2.0     # semitones searched around the written note
APERIODIC = 0.3     # [H] a YIN dip over this (the aperiodic share of the frame) is no pitch (pYIN's thresholds
#                     run 0.01-1, YIN's own 0.1; 0.3 keeps a section's chorus of players, drops a bow's first scratch)
ONSET_APERIODIC = 0.1  # over a note's first ATTACK_S, YIN's own absolute threshold (de Cheveigne & Kawahara 2002) [R]:
#                     there the pick's or the bow's broadband transient overlaps the string, and a frame holding it
#                     reads the transient, not the string (Growlybass's fortissimo C3: its frames over the first 35 ms, the
#                     pick, have an aperiodic share of 0.2-0.3 and read +50 to +177 cents, the frames after it under
#                     0.1 and +45 falling to +8; the forte C3, c4_f_rr1, under 0.1 from 10 ms on)
HEARD_MAX = 50.0    # frames further from the written note than half a semitone are left out of `heard`
FLOOR_DB = 35.0     # [H] frames more than this under the note's loudest frame are not read (the tail, a rest)
JND_CENTS = 3.5     # the pitch difference limen, 0.2% (Wier, Jesteadt & Green 1977) [R]
SCATTER_CENTS = 14.0  # the unison scatter (sd) listeners tolerate (Ternstrom 1993) [R]
# The dominance band (2026-12-02): YIN reads the period of the whole waveform, and a stiff string's partials are
# stretched (f_n = n f sqrt(1 + B n^2)): on a bright pluck whose strongest partials lie high (Growlybass's fortissimo C3,
# h20-h24 within 0-10 dB of the top at +45 to +60 cents) it reads 15-45 cents sharp of every one of its lowest six
# partials (a synthetic string with B = 1.1e-4: +45.5 against +0.1 to +3.4). The pitch of a complex tone is set by its
# lowest partials: the dominant ones lie within the lowest six for F0 100-400 Hz (Moore, Glasberg & Peters, JASA 77,
# 1985). So YIN reads the signal low-passed between the 6th and 7th harmonic of the written note [R], at no less than
# BAND_FLOOR_HZ [H: the band Moore et al. found dominant at their lowest F0, 100 Hz, kept for lower notes, whose 6th
# harmonic lies under it]: the synthetic string then reads +1.3 to +1.6. Zero-phase (sosfiltfilt): no time shift.
BAND_HARMONIC = 6.5
BAND_FLOOR_HZ = 650.0
BAND_ORDER = 8      # [H] Butterworth order (48 dB per octave: the 6th harmonic 1.1 dB down, the 7th 6.3, the 9th 22.6)
PCN = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def hz(midi):
    return 440.0 * 2 ** ((float(midi) - 69) / 12)


def note_name(m):
    m = int(round(m))
    return f"{PCN[m % 12]}{m // 12 - 1}"


def frame_len(f_ref, sr=SR):
    """The YIN frame for a note: 2.2 periods of the lowest pitch searched, a power of two, at least 1024 samples
    (23 ms)."""
    lo = f_ref * 2 ** (-SEARCH_ST / 12)
    n = 1024
    while n < 2.2 * sr / lo:
        n *= 2
    return n


def yin(x, sr, fmin, fmax, fl, hop, thr=0.1, aperiodic=None):
    """f0 (Hz) per frame (frame i = x[i*hop : i*hop+fl]), NaN where no period is found: YIN (de Cheveigne &
    Kawahara 2002) steps 1-4 (the difference function over a window of fl - L samples, its cumulative mean
    normalisation, the absolute threshold `thr`, the dip's floor), then the period refined by a parabola through the
    raw difference function at its m-th dip (m periods fit in the L lags computed), so the interpolation error is
    divided by m. librosa.yin interpolates the normalised function at the first dip only: on a pure sine it reads
    +2.3 cents sharp at 440 Hz and +6 at 82 Hz with a 2048 frame, +14.7 at 165 Hz with 1024; this reads under 0.1
    cent on sines 41-3000 Hz and complex tones to 2 kHz (tools/test_intonation.py). A frame whose normalised dip
    stays over `aperiodic` (default APERIODIC; one value, or one per frame) has no clear period (a bow's first
    scratch, a pick's click): NaN."""
    aperiodic = APERIODIC if aperiodic is None else aperiodic
    x = np.asarray(x, dtype=np.float64)
    tmin, tmax = int(np.floor(sr / fmax)), int(np.ceil(sr / fmin)) + 1
    L = max(tmax, fl // 2 - 2)
    W = fl - L - 2
    n = (len(x) - fl) // hop + 1
    if n <= 0 or W <= tmax // 2:
        return np.zeros(max(n, 0))
    fr = x[np.arange(fl)[None, :] + hop * np.arange(n)[:, None]]
    N = 1 << int(np.ceil(np.log2(2 * fl)))
    r = np.fft.irfft(np.conj(np.fft.rfft(fr[:, :W], N)) * np.fft.rfft(fr, N), N)[:, :L + 2]
    c2 = np.cumsum(np.concatenate([np.zeros((n, 1)), fr ** 2], axis=1), axis=1)
    taus = np.arange(L + 2)
    d = c2[:, [W]] + (c2[:, taus + W] - c2[:, taus]) - 2 * r
    d[:, 0] = 0
    cm = d[:, 1:tmax + 2] * np.arange(1, tmax + 2) / np.maximum(np.cumsum(d[:, 1:tmax + 2], axis=1), 1e-30)
    cm = np.concatenate([np.ones((n, 1)), cm], axis=1)
    lo = max(tmin, 2)

    def par(row, k):
        y0, y1, y2 = row[k - 1], row[k], row[k + 1]
        den = y0 - 2 * y1 + y2
        return k + (0.5 * (y0 - y2) / den if den > 0 else 0.0)
    out = np.full(n, np.nan)
    ap = np.broadcast_to(np.asarray(aperiodic, dtype=np.float64), (n,)) if np.ndim(aperiodic) == 0 else \
        np.asarray(aperiodic, dtype=np.float64)[:n]
    for i in range(n):
        c = cm[i]
        below = np.nonzero(c[lo:tmax] < thr)[0]
        if len(below):
            t = lo + int(below[0])
            while t + 1 < tmax and c[t + 1] < c[t]:
                t += 1
        else:
            t = lo + int(np.argmin(c[lo:tmax]))
        if t <= lo or t >= tmax - 1 or c[t] > ap[i]:
            continue
        p = par(d[i], t)
        m = int(L // p)
        if m > 1:
            c0 = int(round(m * p))
            k = c0 - 2 + int(np.argmin(d[i, c0 - 2:min(c0 + 3, L + 1)]))
            if 1 <= k <= L:
                p = par(d[i], k) / m
        out[i] = sr / p
    return out


def dominance_band(x, sr, f_ref):
    """x low-passed (zero phase) to the partials that set its pitch: under max(BAND_HARMONIC f_ref, BAND_FLOOR_HZ)."""
    from scipy.signal import butter, sosfiltfilt
    fc = max(BAND_HARMONIC * f_ref, BAND_FLOOR_HZ)
    if fc >= 0.45 * sr or len(x) < 64:
        return x
    return sosfiltfilt(butter(BAND_ORDER, fc / (sr / 2), output="sos"), x)


def yin_track(x, sr, f_ref, fl=None, hop=None, band=True, onset=False):
    """(frame centres s, cents off f_ref, frame power) of a mono signal, searched within SEARCH_ST semitones of
    f_ref: a frame with no period inside the search is NaN. With `band` (the default) YIN reads the dominance band
    (dominance_band); the power is the whole signal's. With `onset` (x starts at a note's onset) a frame centred within
    ATTACK_S of the start reads only under ONSET_APERIODIC."""
    x = np.asarray(x, dtype=np.float64)
    fl = fl or frame_len(f_ref, sr)
    hop = hop or max(64, fl // 8)
    if len(x) < fl + hop:
        return np.zeros(0), np.zeros(0), np.zeros(0)
    lo, hi = f_ref * 2 ** (-SEARCH_ST / 12), f_ref * 2 ** (SEARCH_ST / 12)
    n = max((len(x) - fl) // hop + 1, 0)
    t = (np.arange(n) * hop + fl / 2) / sr
    ap = np.where(t <= ATTACK_S, ONSET_APERIODIC, APERIODIC) if onset else APERIODIC
    f0 = yin(dominance_band(x, sr, f_ref) if band else x, sr, lo, hi, fl, hop, aperiodic=ap)
    c2 = np.concatenate([[0.0], np.cumsum(x ** 2)])
    pw = (c2[np.arange(n) * hop + fl] - c2[np.arange(n) * hop]) / fl
    with np.errstate(invalid="ignore", divide="ignore"):
        c = 1200 * np.log2(f0 / f_ref)
    c[~np.isfinite(c) | (np.abs(c) > 100 * SEARCH_ST - 1)] = np.nan
    return t, c, pw


def read_note(x, sr, midi, dur, attack_s=ATTACK_S, settle_s=SETTLE_S):
    """One note's readings from its own stretch of a stem (x starts at the onset, `dur` s long): {attack, settled,
    tail, heard (cents), frames}; a value is None where no frame reads."""
    f_ref = hz(midi)
    fl = frame_len(f_ref, sr)
    seg = np.asarray(x[:int(round(dur * sr)) + fl // 2], dtype=np.float64)
    t, c, pw = yin_track(seg, sr, f_ref, fl, onset=True)
    out = {"attack": None, "attack_extreme": None, "settled": None, "tail": None, "heard": None, "frames": 0}
    if not len(t):
        return out
    ok = np.isfinite(c) & (pw > pw.max() * 10 ** (-FLOOR_DB / 10)) & (t <= dur)
    if not ok.any():
        return out
    out["frames"] = int(ok.sum())
    a = ok & (t <= attack_s)
    s = ok & (t >= settle_s)
    if s.sum() >= 2:
        out["settled"] = round(float(np.median(c[s])), 2)
    e = ok & (t >= dur - TAIL_S)
    if dur >= settle_s + TAIL_S and e.sum() >= 2:
        out["tail"] = round(float(np.median(c[e])), 2)
    h = ok & (np.abs(c) <= HEARD_MAX)  # a frame nearer another semitone is a neighbour's tail or a slide, not this pitch
    if h.any():
        out["heard"] = round(float(np.sum(c[h] * pw[h]) / np.sum(pw[h])), 2)
    if a.any():
        out["attack"] = round(float(np.median(c[a])), 2)
        ref = out["settled"] if out["settled"] is not None else out["heard"]
        ref = 0.0 if ref is None else ref   # a short scoop that never comes near its pitch: read from the written one
        ca = c[a]
        out["attack_extreme"] = round(float(ca[int(np.argmax(np.abs(ca - ref)))]), 2)  # a scoop's or a pluck's depth
    return out


def mono_notes(evs, overlap_s=OVERLAP_S):
    """The events of a track that no other event of it overlaps by more than overlap_s -> (indices, chord count)."""
    ev = sorted(((float(e["t"]), float(e["t"]) + float(e.get("dur") or 0), i) for i, e in enumerate(evs)
                 if e.get("midi") is not None))
    keep, chord = [], 0
    for k, (a, b, i) in enumerate(ev):
        over = any(min(b, b2) - max(a, a2) > overlap_s for j, (a2, b2, _) in enumerate(ev) if j != k
                   and a2 < b and b2 > a)
        if over:
            chord += 1
        else:
            keep.append(i)
    return keep, chord


def read_stem(st, sr, evs, t0=0.0, t1=None):
    """Every monophonic note of a stem (stereo or mono) between t0 and t1 s -> ([note rows], chord notes left)."""
    x = np.asarray(st, dtype=np.float64)
    if x.ndim == 2:
        x = x.mean(axis=0)
    keep, chord = mono_notes(evs)
    rows = []
    for i in keep:
        e = evs[i]
        t, d = float(e["t"]), float(e.get("dur") or 0)
        if t < t0 - 1e-6 or (t1 is not None and t >= t1) or d < 0.03:
            continue
        a = int(round(t * sr))
        r = read_note(x[a:], sr, e["midi"], d)
        r.update(t=round(t, 3), dur=round(d, 3), midi=int(round(e["midi"])), note=note_name(e["midi"]))
        rows.append(r)
    return rows, chord


def _stats(v):
    v = np.array([x for x in v if x is not None], dtype=float)
    if not len(v):
        return None
    return {"median": round(float(np.median(v)), 2), "p10": round(float(np.percentile(v, 10)), 2),
            "p90": round(float(np.percentile(v, 90)), 2), "n": int(len(v))}


def summarise(rows):
    return {k: _stats([r[k] for r in rows]) for k in ("attack", "settled", "tail", "heard")}


def by_note(rows):
    """Per written pitch: the median `heard` and `attack` and the count."""
    out = {}
    for r in rows:
        out.setdefault(r["note"], []).append(r)
    return {n: {k: _stats([r[k] for r in rs]) for k in ("heard", "attack", "settled", "tail")}
            for n, rs in sorted(out.items(), key=lambda kv: kv[1][0]["midi"])}


def cross_gaps(readings, together_s=TOGETHER_S, bar_of=None):
    """Pairs of tracks that sound the same pitch class together: {"a|b": {n, median_abs, worst: [...]}} of the gap
    a - b of their notes' `heard` readings."""
    names = sorted(readings)
    out = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            gaps = []
            for ra in readings[a]:
                if ra["heard"] is None:
                    continue
                for rb in readings[b]:
                    if rb["heard"] is None or (ra["midi"] - rb["midi"]) % 12:
                        continue
                    ov = min(ra["t"] + ra["dur"], rb["t"] + rb["dur"]) - max(ra["t"], rb["t"])
                    if ov >= together_s:
                        g = ra["heard"] - rb["heard"]
                        gaps.append({"t": max(ra["t"], rb["t"]), "a": ra["note"], "b": rb["note"], "gap": round(g, 2)}
                                    | ({"bar": bar_of(max(ra["t"], rb["t"]))} if bar_of else {}))
            if gaps:
                ab = np.abs([g["gap"] for g in gaps])
                out[f"{a}|{b}"] = {"n": len(gaps), "median_abs": round(float(np.median(ab)), 2),
                                   "max_abs": round(float(ab.max()), 2),
                                   "worst": sorted(gaps, key=lambda g: -abs(g["gap"]))[:5]}
    return out


def _pitched(ST, P):
    out = []
    for n, tr in ST._presets(P)["tracks"].items():
        inst = tr.get("inst") or {}
        if inst.get("type") in ST.DRUM_TYPES or tr.get("mute"):
            continue
        out.append(n)
    return out


def read_tracks(P, names, t0=0.0, t1=None, cache=None):
    """Render project P once and read the named tracks note by note -> ({track: rows}, {track: chord notes}). Each
    track is read from its instrument's output before its inserts (studio.render's dry_hook), a stack from its
    signal as it goes into the mix; the notes are the render's own performed events (studio._CTX)."""
    import studio as ST
    readings, chords, dry = {}, {}, {}

    def dry_hook(name, st):
        if name in names:
            dry[name] = np.array(st, dtype=np.float32)

    def hook(name, st):
        events = ST._CTX.get("events") or {}
        if name in names and events.get(name):
            readings[name], chords[name] = read_stem(dry.pop(name, st), SR, events[name], t0, t1)
    ST.render(P, stem_hook=hook, dry_hook=dry_hook, cache=cache, quiet=True, quick_master=False)
    return readings, chords


def run(a, renders, latest, meta):
    import studio as ST
    t_all = time.time()
    proj = latest.replace(".master.wav", ".wav").replace(".premaster.wav", ".wav").replace(".wav", ".project.json")
    if not os.path.exists(proj):
        raise SystemExit(f"--intonation needs the render's project file ({os.path.basename(proj)})")
    P = json.load(open(proj))
    sections = meta.get("sections") or []
    bpm = float(meta.get("bpm") or P.get("bpm") or 120)
    t0, t1, span = 0.0, None, "the whole track"
    if getattr(a, "section", None):
        s = next((s for s in sections if s["name"] == a.section), None)
        if not s:
            raise SystemExit(f"no section '{a.section}'. Have: {[s['name'] for s in sections]}")
        t0, t1, span = s["start"], s["end"], f"section {a.section}"
    elif getattr(a, "bars", None):
        b0, b1 = [int(v) for v in a.bars.split("-")]
        bar = 240.0 / bpm
        t0, t1 = (b0 - 1) * bar, b1 * bar
        if meta.get("grid16"):
            g = meta["grid16"]
            t0, t1 = g[min((b0 - 1) * 16, len(g) - 1)], g[min(b1 * 16, len(g) - 1)]
        span = f"bars {b0}-{b1}"
    grid = meta.get("grid16")

    def bar_of(t):
        if grid:
            return int(np.searchsorted(grid, t + 1e-6) - 1) // 16 + 1
        return int(t // (240.0 / bpm)) + 1
    want = set((getattr(a, "tracks", None) or "").split(",")) - {""}
    names = [n for n in _pitched(ST, P) if not want or n in want]
    import stemcache as SC
    cache = SC.StemCache() if SC.enabled_by_env() else None
    readings, chords = read_tracks(P, names, t0, t1, cache)
    if cache is not None:
        cache.evict()
    tracks = {}
    for n in names:
        rows = readings.get(n) or []
        tracks[n] = {"notes_read": sum(1 for r in rows if r["heard"] is not None), "chord_notes": chords.get(n, 0),
                     **summarise(rows), "by_note": by_note(rows),
                     "notes": [dict(r, bar=bar_of(r["t"])) for r in rows]}
    gaps = cross_gaps({n: readings.get(n) or [] for n in names}, bar_of=bar_of)
    out = {"render": os.path.basename(latest), "span": span, "reference": {
        "a4_hz": 440.0, "jnd_cents": JND_CENTS, "scatter_cents": SCATTER_CENTS,
        "windows_s": {"attack": ATTACK_S, "settle": SETTLE_S, "tail": TAIL_S, "together": TOGETHER_S}},
        "tracks": tracks, "gaps": gaps, "seconds": round(time.time() - t_all, 1)}
    report(out)
    with open(os.path.join(os.environ.get("BEAT_DIR", os.getcwd()), "intonation.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(f"wrote intonation.json  ({out['seconds']} s)")
    return out


def _fmt(s):
    return "-" if not s else f"{s['median']:+5.1f} [{s['p10']:+.1f}..{s['p90']:+.1f}]"


def report(out):
    print(f"INTONATION: {out['render']}  {out['span']}  cents off equal temperament (A4 = 440), by YIN; median "
          f"[10%..90%]. Reference lines (report-only): a pitch JND is about {JND_CENTS} cents, a section's tolerated "
          f"unison scatter {SCATTER_CENTS} cents sd.")
    print(f"{'track':10s} {'notes':>5s} {'chord':>5s}  {'heard (whole note)':22s} {'attack (0-0.1 s)':22s} "
          f"{'settled (0.2 s on)':22s} {'tail (last 0.25 s)':22s}")
    for n, r in out["tracks"].items():
        if not r["notes_read"] and not r["chord_notes"]:
            continue
        print(f"{n:10s} {r['notes_read']:5d} {r['chord_notes']:5d}  {_fmt(r['heard']):22s} {_fmt(r['attack']):22s} "
              f"{_fmt(r['settled']):22s} {_fmt(r['tail']):22s}")
        far = [f"{k} {v['heard']['median']:+.1f}" for k, v in r["by_note"].items()
               if v["heard"] and abs(v["heard"]["median"]) > JND_CENTS]
        if far:
            print(f"{'':10s} notes over {JND_CENTS} cents (median heard): " + ", ".join(far))
    if out["gaps"]:
        print("same pitch class together (gap a - b of the heard pitch):")
        for k, g in sorted(out["gaps"].items(), key=lambda kv: -kv[1]["median_abs"]):
            w = g["worst"][0]
            print(f"  {k:22s} {g['n']:4d} pairs  median |gap| {g['median_abs']:.1f}  worst {w['gap']:+.1f} "
                  f"({w['a']}/{w['b']}{', bar ' + str(w['bar']) if 'bar' in w else ''})")
