"""Meters on a render: the measurements step agents wrote by hand as scripts, as `listen` flags (2026-12-02; read from
the step agents' transcripts of 030 pass 2, docs/v2/speed-plan.md suggestion 4). Each reads the render's files only
(its WAV, premaster and meta; no render), measures the way the checks do, prints a table and writes meters.json.

  --levels [--per-bar] [--tracks A,B] [--lead A,B]   per section (or per bar): BS.1770 gated loudness (LUFS) of every
        track, bus and return as it reaches the mix, from the meta's K-weighted envelopes (`k_rms`), and the lead
        against the rest of the mix as `mix.lead_level` measures it (checks/audio.py k_power and gated_lufs: the
        lead tracks; everything else that reaches the mix, a bus that carries the lead with the lead's power taken
        out, the returns in the rest). The lead is `--lead`, else the session's lead tracks (Ctx.lead_tracks), else
        the render project's tracks with a lead role.
  --peak-bars [N]   the N bars (default 10) where the premaster (a premaster, master or solo render given as --wav:
        that file) peaks highest: bar, beat, dBFS, section; the bars come from the meta (its tempo map if any).
  --contour --against vNNN   each section's integrated loudness against the whole track, on this render's premaster
        and on vNNN's, and the difference: what `mix.section_contour` reads (checks/audio.py _contour).
  --ring-at HZ[,HZ]   at each frequency, per section and over the track: the share of the sounding frames where it
        stands RING_PROM dB over the third-octave median, its median prominence, its excess over the rest of its band
        and its A-weighted level against the mix: the quantities of `listen --ring` (tension.run_ring: the same
        grid, 48 bins per octave at 22.05 kHz, nfft 16384, on the premaster as ring.tone reads it), at the bin
        nearest each frequency, whether or not the ring ear lists it. With --tracks A,B: on the sum of those tracks'
        stems instead (a full render of the render's project through the render cache), as `listen --ring --tracks`.

--section NAME[,NAME] or --bars a-b limits the spans of --levels and --ring-at. Kept per render: in a session, the
result is stored in .v2/checks/memo/meters/ under the files it read (size and modification time), the arguments and
this code's version, and read back on the next run (SPECTRE_CHECK_CACHE=0 measures again).
"""
import hashlib
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FLAGS = ("levels", "peak_bars", "contour", "ring_at")
MEMO_KEEP = 32
LEAD_ROLES = ("lead", "vocal", "vox", "voice")
KIND = {"buses": "bus", "returns": "return"}


def add_args(l):
    """The listen flags (studio.py's listen parser calls this)."""
    l.add_argument("--levels", action="store_true",
                   help="per section: gated loudness (LUFS) of every track, bus and return, and the lead against the "
                   "rest as mix.lead_level measures it (--per-bar, --tracks, --lead; engine/meters.py)")
    l.add_argument("--per-bar", dest="per_bar", action="store_true", help="with --levels: per bar, not per section")
    l.add_argument("--lead", help="with --levels: the lead tracks, comma-separated (default: the session's)")
    l.add_argument("--peak-bars", dest="peak_bars", nargs="?", const=10, type=int, metavar="N",
                   help="the N bars where the premaster peaks highest: bar, beat, dBFS (engine/meters.py)")
    l.add_argument("--contour", action="store_true",
                   help="with --against vNNN: each section's loudness against the track, here and on vNNN, as "
                   "mix.section_contour reads it (engine/meters.py)")
    l.add_argument("--against", help="with --contour: the other render (vNNN, or a path to its premaster)")
    l.add_argument("--ring-at", dest="ring_at", metavar="HZ[,HZ]",
                   help="the ring measure of listen --ring at these frequencies, per section; with --tracks: on the "
                   "sum of those tracks' stems, as --ring --tracks (engine/meters.py)")


def wanted(a):
    return any(getattr(a, k, None) for k in FLAGS)


# ------------------------------------------------------------------ spans


def bar_edges(meta):
    """Bar start times (s) over the render, from its tempo map (grid16) where it has one, else from the tempo."""
    dur = meta["duration"]
    if meta.get("grid16"):
        g = meta["grid16"]
        e = [g[i] for i in range(0, len(g), 16)]
        if e[-1] < dur:
            e.append(dur)
        return np.asarray(e, float)
    bar = 4 * 60.0 / meta["bpm"]
    return np.append(np.arange(0, dur, bar), dur) if dur % bar else np.arange(0, dur + 1e-9, bar)


def spans(a, meta, per_bar=False):
    """[(label, t0, t1)]: the sections (or, per bar, the bars), limited by --section / --bars."""
    secs = meta["sections"]
    edges = bar_edges(meta)
    t0, t1 = 0.0, meta["duration"]
    if getattr(a, "bars", None):
        b0, b1 = [int(v) for v in a.bars.split("-")]
        t0, t1 = edges[min(b0 - 1, len(edges) - 1)], edges[min(b1, len(edges) - 1)]
    want = set(a.section.split(",")) if getattr(a, "section", None) and a.section != "all" else None
    if want:
        miss = want - {s["name"] for s in secs}
        if miss:
            raise SystemExit(f"no section {sorted(miss)}. Have: {[s['name'] for s in secs]}")
    if per_bar:
        out = []
        for i in range(len(edges) - 1):
            a0, a1 = float(edges[i]), float(edges[i + 1])
            sec = next((s["name"] for s in secs if s["start"] - 1e-6 <= a0 < s["end"] - 1e-6), "")
            if a1 > t0 + 1e-6 and a0 < t1 - 1e-6 and (want is None or sec in want):
                out.append((f"{i + 1}", a0, a1))
        return out
    return [(s["name"], s["start"], s["end"]) for s in secs
            if (want is None or s["name"] in want) and s["end"] > t0 + 1e-6 and s["start"] < t1 - 1e-6]


def premaster_of(latest):
    """The file the meters read: a render's premaster (what the checks and the ring ear measure) where `latest` is
    the render's vNNN.wav and the premaster is there, else `latest` itself (a premaster, a master, a solo render)."""
    if latest.endswith((".premaster.wav", ".master.wav")):
        return latest
    pre = latest[:-4] + ".premaster.wav"
    return pre if latest.endswith(".wav") and os.path.exists(pre) else latest


def section_at(meta, t):
    return next((s["name"] for s in meta["sections"] if s["start"] - 1e-6 <= t < s["end"]), "")


# ------------------------------------------------------------------ the meters


class _Shim:
    """What checks.audio.k_power reads of a check context: the render's meta and project."""

    def __init__(self, meta, P):
        self._m, self.P = meta, P

    def meta(self):
        return self._m


def lead_of(a, latest, P):
    if getattr(a, "lead", None):
        return [t for t in a.lead.split(",") if t], "--lead"
    sdir = os.path.dirname(os.path.dirname(os.path.abspath(latest)))
    if os.path.isdir(os.path.join(sdir, "project")):
        try:
            from checks.ctx import Ctx
            lt = list(Ctx(sdir).lead_tracks())
            if lt:
                return lt, "the session's lead tracks"
        except Exception:
            pass
    return [t for t, tr in (P.get("tracks") or {}).items() if tr.get("role") in LEAD_ROLES], "the tracks' roles"


def levels(a, latest, meta, P):
    from checks.audio import gated_lufs, k_power
    kr = meta.get("k_rms")
    if not kr:
        raise SystemExit("--levels needs the render's K-weighted envelopes (k_rms): a render made since 2026-12-01")
    hop = meta.get("rms_hop", 0.05)
    keep = None
    if getattr(a, "tracks", None):
        keep = {t.strip("()") for t in a.tracks.split(",")}
    rows = []
    for kind in ("tracks", "buses", "returns"):
        for n, v in (kr.get(kind) or {}).items():
            if keep is None or n.strip("()") in keep:
                rows.append((kind, n, np.asarray(v, float) ** 2))
    sp = spans(a, meta, getattr(a, "per_bar", False))
    lead, how = lead_of(a, latest, P)
    kp = k_power(_Shim(meta, P), lead) if lead else None
    r1 = lambda v: None if v is None else round(v, 1)  # noqa: E731
    table = {f"{KIND[kind]} {n}" if kind != "tracks" else n: {lb: r1(gated_lufs(z, hop, t0, t1)) for lb, t0, t1 in sp}
             for kind, n, z in rows}
    lr = None
    if kp is not None and kp[0] is not None:
        lr = {}
        for lb, t0, t1 in sp:
            x, y = gated_lufs(kp[0], kp[2], t0, t1), gated_lufs(kp[1], kp[2], t0, t1)
            lr[lb] = dict(lead=r1(x), rest=r1(y), diff=r1(x - y) if x is not None and y is not None else None)
    return dict(spans=[[lb, round(t0, 2), round(t1, 2)] for lb, t0, t1 in sp], per_bar=bool(getattr(a, "per_bar", 0)),
                lufs=table, lead=lead, lead_from=how, lead_vs_rest=lr)


def peak_bars(a, latest, meta, n):
    import soundfile as sf
    path = premaster_of(latest)
    x, sr = sf.read(path, always_2d=True, dtype="float32")
    p = np.abs(x).max(1)
    edges = bar_edges(meta)
    out = []
    for i in range(len(edges) - 1):
        i0, i1 = int(round(edges[i] * sr)), min(int(round(edges[i + 1] * sr)), len(p))
        if i1 <= i0:
            continue
        j = i0 + int(np.argmax(p[i0:i1]))
        if p[j] <= 0:
            continue
        t = j / sr
        out.append(dict(bar=i + 1, beat=round((t - edges[i]) / (edges[i + 1] - edges[i]) * 4 + 1, 2),
                        t=round(t, 3), dbfs=round(float(20 * np.log10(p[j])), 2), section=section_at(meta, t)))
    out.sort(key=lambda r: -r["dbfs"])
    return dict(file=os.path.basename(path), bars=out[:n], peak_dbfs=out[0]["dbfs"] if out else None)


def _other(latest, ref):
    if os.path.exists(ref):
        return ref
    d = os.path.dirname(latest)
    for c in (f"{ref}.premaster.wav", f"{ref}.wav"):
        if os.path.exists(os.path.join(d, c)):
            return os.path.join(d, c)
    raise SystemExit(f"--against {ref}: no {ref}.premaster.wav in {d}")


def contour(a, latest, meta):
    import seams as SM
    from checks.audio import _contour
    if not getattr(a, "against", None):
        raise SystemExit("--contour needs --against vNNN (the render to compare with)")
    here = premaster_of(latest)
    other = _other(latest, a.against)
    sp = [(s["name"], s["start"], s["end"]) for s in meta["sections"]]
    x, y = _contour(SM.load_audio(here), sp), _contour(SM.load_audio(other), sp)
    rows = [dict(section=n, here=round(x[n], 2) if n in x else None, other=round(y[n], 2) if n in y else None,
                 diff=round(x[n] - y[n], 2) if n in x and n in y else None) for n, _, _ in sp]
    return dict(file=os.path.basename(here), against=os.path.basename(other), sections=rows)


def ring_at(a, latest, meta):
    """tension.run_ring's grid and quantities, read at given frequencies, per span (see the module docstring)."""
    import librosa
    import soundfile as sf
    import tension as TN
    from scipy.ndimage import median_filter
    hzs = [float(v) for v in str(a.ring_at).split(",") if v.strip()]
    path = premaster_of(latest)
    tracks = [t.strip() for t in (getattr(a, "tracks", None) or "").split(",") if t.strip()]
    if tracks:  # as listen --ring --tracks: the sum of these tracks' stems (tension.stem_sum; retro 031 G10)
        proj = latest.replace(".wav", ".project.json")
        if not os.path.exists(proj):
            raise SystemExit(f"--ring-at --tracks: no {os.path.basename(proj)} beside the render to render stems from")
        with open(proj) as f:
            mono = TN.stem_sum(json.load(f), tracks)
    else:
        y, sr = sf.read(path, always_2d=True, dtype="float32")
        if sr != 44100:
            y = librosa.resample(y.T, orig_sr=sr, target_sr=44100).T
        mono = librosa.resample(y.T.mean(0).astype(np.float32), orig_sr=44100, target_sr=TN.FSR)
    nfft, hop = 16384, 8192
    Sx = np.abs(librosa.stft(mono, n_fft=nfft, hop_length=hop)) ** 2
    fr = librosa.fft_frequencies(sr=TN.FSR, n_fft=nfft)
    lf = 40 * 2 ** (np.arange(0, np.log2(10000 / 40) * 48) / 48)
    edges = np.searchsorted(fr, 40 * 2 ** ((np.arange(len(lf) + 1) - 0.5) / 48))
    L = np.zeros((len(lf), Sx.shape[1]))
    for k in range(len(lf)):
        e0, e1 = edges[k], max(edges[k + 1], edges[k] + 1)
        L[k] = Sx[e0:e1].max(0)
    LdB = 10 * np.log10(L + 1e-12)
    prom = LdB - median_filter(LdB, size=(17, 1), mode="nearest")
    frame_lvl = 10 * np.log10(Sx.sum(0) + 1e-12)
    sounding = frame_lvl > frame_lvl.max() - 30

    def aw(f):
        f2 = f ** 2
        ra = (12194 ** 2 * f2 ** 2) / ((f2 + 20.6 ** 2) * np.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) *
                                       (f2 + 12194 ** 2))
        return 20 * np.log10(ra) + 2.0
    wA = 10 ** (aw(np.maximum(fr, 10))[:, None] / 10)
    tfr = np.arange(Sx.shape[1]) * hop / TN.FSR

    def at(k, m):
        if m.sum() < 1:
            return None
        tone = L[k][m]
        band = L[max(k - 8, 0):k + 9][:, m].sum(0)
        mixA = 10 * np.log10((Sx[:, m] * wA).sum(0) + 1e-12)
        toneA = 10 * np.log10(tone + 1e-12) + aw(lf[k])
        return dict(share=round(float((prom[k, m] >= TN.RING_PROM).mean()), 2),
                    prominence_db=round(float(np.median(prom[k, m])), 1),
                    excess_db=round(float(10 * np.log10(np.median(tone) + 1e-12) -
                                          10 * np.log10(np.median(band - tone) + 1e-12)), 1),
                    rel_mix_dba=round(float(np.median(toneA - mixA)), 1), frames=int(m.sum()))
    sp = spans(a, meta)
    out = []
    for hz in hzs:
        k = int(np.argmin(np.abs(np.log2(lf / hz))))
        row = dict(hz=hz, bin_hz=round(float(lf[k]), 1), note=librosa.hz_to_note(hz), track=at(k, sounding),
                   sections={lb: at(k, sounding & (tfr >= t0) & (tfr < t1)) for lb, t0, t1 in sp})
        out.append(row)
    res = dict(file=os.path.basename(path), ring_prom_db=TN.RING_PROM, rows=out)
    if tracks:
        res["tracks"] = tracks
    return res


# ------------------------------------------------------------------ report


def _fmt(v, w=6):
    return f"{v:>{w}.1f}" if isinstance(v, (int, float)) else f"{'-':>{w}}"


def report(res):
    if "levels" in res:
        L = res["levels"]
        labels = [s[0] for s in L["spans"]]
        print(f"LEVELS (BS.1770 gated LUFS per {'bar' if L['per_bar'] else 'section'}, from the meta's k_rms)")
        names = list(L["lufs"])
        if L["per_bar"]:       # bars down, signals across
            print(f"{'bar':>5} " + " ".join(f"{n[:9]:>9}" for n in names))
            for lb in labels:
                print(f"{lb:>5} " + " ".join(_fmt(L['lufs'][n][lb], 9) for n in names))
        else:
            print(f"{'':16}" + " ".join(f"{lb[:8]:>8}" for lb in labels))
            for n in names:
                print(f"{n[:16]:16}" + " ".join(_fmt(L['lufs'][n][lb], 8) for lb in labels))
        if L["lead_vs_rest"]:
            print(f"\nlead against the rest (as mix.lead_level; lead = {','.join(L['lead'])}, {L['lead_from']}):")
            for lb in labels:
                d = L["lead_vs_rest"][lb]
                print(f"  {lb:10} lead {_fmt(d['lead'])}  rest {_fmt(d['rest'])}  lead-rest "
                      + (f"{d['diff']:+.1f}" if d["diff"] is not None else "-"))
        elif L["lead"]:
            print(f"\n(no lead envelope for {','.join(L['lead'])} in this render's meta)")
    if "peak_bars" in res:
        R = res["peak_bars"]
        print(f"\nPEAK BARS ({R['file']}: the {len(R['bars'])} highest, sample peak dBFS)")
        for r in R["bars"]:
            print(f"  bar {r['bar']:>4} beat {r['beat']:>5.2f}  {r['dbfs']:+7.2f} dBFS  {r['section']}")
    if "contour" in res:
        C = res["contour"]
        print(f"\nCONTOUR (each section's LUFS against the whole track; {C['file']} minus {C['against']})")
        for r in C["sections"]:
            print(f"  {r['section']:12} {_fmt(r['here'])} {_fmt(r['other'])}  "
                  + (f"{r['diff']:+.2f} LU" if r["diff"] is not None else "-"))
    if "ring_at" in res:
        G = res["ring_at"]
        print(f"\nRING AT ({G['file']}: share of sounding frames >= {G['ring_prom_db']} dB over the third-octave "
              "median, median prominence, excess over its band, A-weighted level against the mix)"
              + (f"\n  heard: the stems of {', '.join(G['tracks'])} only, summed" if G.get("tracks") else ""))
        for r in G["rows"]:
            t = r["track"] or {}
            print(f"  {r['hz']:g} Hz ({r['note']}, bin {r['bin_hz']} Hz): track share {t.get('share')}, prominence "
                  f"{t.get('prominence_db')} dB, excess {t.get('excess_db')} dB, {t.get('rel_mix_dba')} dBA vs mix")
            for lb, d in r["sections"].items():
                if d:
                    print(f"    {lb:12} share {d['share']:.2f}  prom {d['prominence_db']:+5.1f}  excess "
                          f"{d['excess_db']:+5.1f}  {d['rel_mix_dba']:+6.1f} dBA")


# ------------------------------------------------------------------ the command and its memo


def _stat(p):
    try:
        st = os.stat(p)
        return [os.path.basename(p), st.st_size, st.st_mtime_ns]
    except OSError:
        return None


def version():
    h = hashlib.sha256()
    for f in ("meters.py", "tension.py", "seams.py", os.path.join("checks", "audio.py"), os.path.join("checks", "ctx.py")):
        with open(os.path.join(HERE, f), "rb") as fh:
            h.update(hashlib.sha256(fh.read()).digest())
    return h.hexdigest()[:16]


def _memo_path(a, latest):
    if os.environ.get("SPECTRE_CHECK_CACHE", "1") == "0":
        return None
    sdir = os.path.dirname(os.path.dirname(os.path.abspath(latest)))
    if not os.path.isdir(os.path.join(sdir, ".v2")):
        return None
    files = [latest] + [latest.replace(".wav", x) for x in (".premaster.wav", ".meta.json", ".project.json")]
    if getattr(a, "contour", False) and getattr(a, "against", None):
        try:
            files.append(_other(latest, a.against))
        except SystemExit:
            pass
    if getattr(a, "levels", False) and not getattr(a, "lead", None) and os.path.isdir(os.path.join(sdir, "project")):
        pd = os.path.join(sdir, "project")      # the session's lead tracks come from its layers
        files += [os.path.join(pd, f) for f in sorted(os.listdir(pd)) if f.endswith(".json")]
    args = {k: getattr(a, k, None) for k in FLAGS + ("per_bar", "tracks", "lead", "against", "section", "bars")}
    key = json.dumps([[_stat(f) for f in files], args, version()], sort_keys=True, default=str)
    return os.path.join(sdir, ".v2", "checks", "memo", "meters", hashlib.sha256(key.encode()).hexdigest()[:24] + ".json")


def measure(a, latest, meta):
    proj = latest.replace(".wav", ".project.json")
    P = json.load(open(proj)) if os.path.exists(proj) else {}
    res = {}
    if getattr(a, "levels", False):
        res["levels"] = levels(a, latest, meta, P)
    if getattr(a, "peak_bars", None):
        res["peak_bars"] = peak_bars(a, latest, meta, a.peak_bars)
    if getattr(a, "contour", False):
        res["contour"] = contour(a, latest, meta)
    if getattr(a, "ring_at", None):
        res["ring_at"] = ring_at(a, latest, meta)
    return json.loads(json.dumps(res))


def run(a, renders, latest, meta):
    t = time.time()
    memo = _memo_path(a, latest)
    res = None
    if memo:
        try:
            with open(memo) as f:
                res = json.load(f)["v"]
            os.utime(memo)
        except (OSError, ValueError, KeyError):
            res = None
    hit = res is not None
    if not hit:
        res = measure(a, latest, meta)
        if memo:
            try:
                d = os.path.dirname(memo)
                os.makedirs(d, exist_ok=True)
                tmp = f"{memo}.{os.getpid()}.tmp"
                with open(tmp, "w") as f:
                    json.dump({"v": res}, f)
                os.replace(tmp, memo)
                old = sorted((os.path.getmtime(os.path.join(d, x)), x) for x in os.listdir(d) if x.endswith(".json"))
                for _, x in old[:-MEMO_KEEP]:
                    os.remove(os.path.join(d, x))
            except Exception as ex:
                print(f"meters memo not stored: {type(ex).__name__}: {ex}", file=sys.stderr)
    print(f"METERS: {os.path.basename(latest)}" + ("  (read back: measured before on this render)" if hit else ""))
    report(res)
    with open(os.path.join(os.environ.get("BEAT_DIR", os.getcwd()), "meters.json"), "w") as f:
        json.dump(dict(render=os.path.basename(latest), **res), f, indent=1)
    print(f"\nwrote meters.json  ({time.time() - t:.1f} s)")
    return res
