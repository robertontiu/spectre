"""Per-step views (docs/V2.md 6.1): each view writes a compact numeric JSON (numbers lead) and a PNG beside it
(pictures support) into <session>/renders/views/<step>/<view>.{json,png}.

The view set of a step is engine/v2/steps.json `views`; a genre overrides it per step with `views` in
engine/genres/<genre>/checks.json ({"views": {"<step>": ["chord_chart", ...]}}). CLI: `tools/v2.py view S <step>`.

A view reads the merged layers (the written schedule) and, where it needs sound, the render of the current layers
(ctx.render): such views write their JSON with `"needs": "render"` and no PNG when there is none. `masking` runs
`studio.py listen --clarity` (it waits for a render slot, AGENTS.md rule 7).
"""
import json
import os

import numpy as np

from .ctx import Ctx
from . import config as CF

PCN = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
VIEWS = {}


def view(name, needs=("layers",)):
    def deco(fn):
        VIEWS[name] = (fn, tuple(needs))
        return fn
    return deco


def views_for(step, genre=None):
    G = CF.genre_config(genre) if genre else {}
    gv = (G.get("views") or {}).get(step)
    if gv is not None:
        return list(gv)
    from v2 import library as LIB
    try:
        return list(LIB.views_for(step))
    except Exception:
        return []


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def _r(x, n=2):
    return None if x is None else round(float(x), n)


def _no_render(ctx):
    return {"needs": "render", "note": "no render of the current layers (render first)"} if ctx.render is None \
        else None


def _sec_lines(ax, ctx, unit="bar"):
    for s in ctx.sections():
        x = (s["bar0"] - 1) if unit == "bar" else s["start"]
        ax.axvline(x, color="0.6", lw=0.6)
        ax.text(x, 1.0, s["name"], transform=ax.get_xaxis_transform(), fontsize=6, rotation=90, va="top")


def _pitched_tracks(ctx, tracks=None):
    return [t for t in (tracks or ctx.tracks) if not ctx.is_drum(t)]


# ---------------------------------------------------------------- harmony
@view("chord_chart")
def chord_chart(ctx, step):
    tl = ctx.chord_timeline() or []
    secs = []
    for s in ctx.sections():
        bars = []
        for b in range(s["bars"]):
            a0 = (s["bar0"] - 1 + b) * 16
            syms = [c["sym"] for c in tl if c["s"] < a0 + 16 - 1e-6 and c["e"] > a0 + 1e-6]
            bars.append(" ".join(dict.fromkeys(syms)) or "-")
        secs.append({"name": s["name"], "bars": bars})
    changes = [sum(len(b.split()) for b in s["bars"] if b != "-") / max(len(s["bars"]), 1) for s in secs]
    data = {"sections": secs, "changes_per_bar": {s["name"]: _r(c) for s, c in zip(secs, changes)},
            "distinct": len({c["sym"] for c in tl})}

    def png(path):
        plt = _plt()
        rows = sum((len(s["bars"]) + 7) // 8 for s in secs) + len(secs)
        fig, ax = plt.subplots(figsize=(11, 0.28 * rows + 0.6))
        ax.axis("off")
        y = 0
        for s in secs:
            ax.text(0, -y, s["name"], fontsize=8, weight="bold")
            y += 1
            for i in range(0, len(s["bars"]), 8):
                ax.text(0, -y, " | ".join(f"{x:<9}" for x in s["bars"][i:i + 8]), fontsize=7, family="monospace")
                y += 1
        ax.set_ylim(-y, 1)
        ax.set_xlim(0, 1)
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("chroma", needs=("render",))
def chroma(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    import librosa
    from . import audio as A
    x = A.audio(ctx, "premaster").mean(0)
    hop = 4096
    C = librosa.feature.chroma_stft(y=x[::2], sr=22050, hop_length=hop // 2)
    t = np.arange(C.shape[1]) * hop / 44100
    out = {}
    for n, a, b in A.section_spans(ctx):
        m = C[:, (t >= a) & (t < b)]
        if m.size:
            v = m.mean(1)
            out[n] = [PCN[i] for i in np.argsort(v)[::-1][:4]]
    try:
        import ear
        key = ear.key_estimate(x)
    except Exception:
        key = None
    data = {"key_estimate": key, "top_pitch_classes": out}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(11, 3))
        ax.imshow(C, aspect="auto", origin="lower", extent=[0, t[-1] if len(t) else 1, -0.5, 11.5], cmap="magma")
        ax.set_yticks(range(12), PCN, fontsize=6)
        _sec_lines(ax, ctx, "s")
        ax.set_xlabel("s")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


# ---------------------------------------------------------------- melody / performance
def _lead_notes(ctx, step):
    kind = "perf" if step == "performance" else "written"
    lt = ctx.lead_tracks() or _pitched_tracks(ctx)[:1]
    return [n for n in ctx.notes(kind, lt) if n.get("midi") is not None], lt


@view("piano_roll")
def piano_roll(ctx, step):
    ns, lt = _lead_notes(ctx, step)
    tl = ctx.chord_timeline() or []
    fit = 0
    for n in ns:
        c = ctx.chord_at(tl, n["pos16"]) if tl else None
        if c and (n["midi"] - c["root"]) % 12 in {0, *[i % 12 for i in c["ivs"]]}:
            fit += 1
    per = {}
    for n in ns:
        per.setdefault(n["sec"], 0)
        per[n["sec"]] += 1
    data = {"tracks": lt, "notes": len(ns), "chord_tone_share": _r(fit / len(ns), 3) if ns and tl else None,
            "notes_per_section": per}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(12, 3.5))
        for c in tl:
            ax.add_patch(plt.Rectangle((c["s"] / 16, 0), (c["e"] - c["s"]) / 16, 128, color="0.93", lw=0))
            if len(tl) <= 40:
                ax.text(c["s"] / 16, (max([n["midi"] for n in ns] or [72]) + 3), c["sym"], fontsize=5)
        for n in ns:
            ax.plot([n["pos16"] / 16, (n["pos16"] + n["dur16"]) / 16], [n["midi"]] * 2, lw=2.5,
                    color=(0.1, 0.3, 0.8, 0.3 + 0.7 * min(1, n["vel"] or 0.5)))
        lo = min([n["midi"] for n in ns] or [48]) - 2
        ax.set_ylim(lo, max([n["midi"] for n in ns] or [84]) + 5)
        _sec_lines(ax, ctx)
        ax.set_xlabel("bar")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("contour")
def contour(ctx, step):
    ns, lt = _lead_notes(ctx, step)
    per = {}
    for n in ns:
        per.setdefault(n["sec"], []).append(n)
    secs = {}
    for k, v in per.items():
        top = max(v, key=lambda n: n["midi"])
        secs[k] = {"low": min(n["midi"] for n in v), "high": top["midi"], "mean": _r(np.mean([n["midi"] for n in v]), 1),
                   "climax_bar": top["bar"] + 1}
    bars = {}
    for n in ns:
        bars.setdefault(n["bar"], []).append(n["midi"])
    data = {"tracks": lt, "sections": secs,
            "climax": max(secs.items(), key=lambda kv: kv[1]["high"])[0] if secs else None}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(12, 2.8))
        xs = sorted(bars)
        ax.plot([b + 1 for b in xs], [np.mean(bars[b]) for b in xs], color="tab:blue", lw=1)
        ax.fill_between([b + 1 for b in xs], [min(bars[b]) for b in xs], [max(bars[b]) for b in xs], alpha=0.2)
        _sec_lines(ax, ctx)
        ax.set_xlabel("bar")
        ax.set_ylabel("midi")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("range")
def range_view(ctx, step):
    kind = "perf" if step == "performance" else "written"
    out = {}
    for t in _pitched_tracks(ctx):
        m = [n["midi"] for n in ctx.notes(kind, [t]) if n.get("midi") is not None]
        if m:
            out[t] = {"low": int(min(m)), "high": int(max(m)), "span": int(max(m) - min(m)),
                      "p10": int(np.percentile(m, 10)), "p90": int(np.percentile(m, 90)),
                      "lead": t in ctx.lead_tracks()}
    data = {"tracks": out}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(7, 0.35 * len(out) + 1))
        for i, (t, v) in enumerate(out.items()):
            ax.plot([v["low"], v["high"]], [i, i], color="0.6", lw=2)
            ax.plot([v["p10"], v["p90"]], [i, i], color="tab:red" if v["lead"] else "tab:blue", lw=6)
        ax.set_yticks(range(len(out)), list(out), fontsize=7)
        ax.set_xlabel("midi (thin: range, thick: 10-90%)")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


# ---------------------------------------------------------------- groove
@view("onset_grid")
def onset_grid(ctx, step):
    drums = [t for t in ctx.tracks if ctx.is_drum(t)]
    ns = ctx.notes("written", drums)
    grid, vel = {}, {}
    nbars = max([n["bar"] for n in ns] or [0]) + 1
    for n in ns:
        k = int(round(n["pos16"])) % 16
        grid.setdefault(n["track"], [0] * 16)[k] += 1
        vel.setdefault(n["track"], []).append(n["vel"] or 0)
    data = {"bars": nbars, "hits_per_step": grid,
            "share_per_step": {t: [_r(c / nbars, 2) for c in g] for t, g in grid.items()},
            "velocity": {t: {"mean": _r(np.mean(v)), "levels": len({round(x, 1) for x in v})} for t, v in vel.items()}}

    def png(path):
        plt = _plt()
        M = np.array([[c / nbars for c in grid[t]] for t in grid]) if grid else np.zeros((1, 16))
        fig, ax = plt.subplots(figsize=(7, 0.35 * max(len(grid), 1) + 1))
        ax.imshow(M, aspect="auto", cmap="Greys", vmin=0, vmax=1)
        ax.set_yticks(range(len(grid)), list(grid), fontsize=7)
        ax.set_xticks(range(16), [str(i // 4 + 1) if i % 4 == 0 else "." for i in range(16)])
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("timing_deviation")
def timing_deviation(ctx, step):
    dev = {}
    for a, b, t in ctx.matched(None, "written"):
        dev.setdefault(t, []).append((a["t"] - b["t"]) * 1000)
    data = {"tracks": {t: {"mean_ms": _r(np.mean(v), 1), "sd_ms": _r(np.std(v), 1), "p95_abs_ms": _r(np.percentile(np.abs(v), 95), 1),
                           "n": len(v)} for t, v in dev.items() if v},
            "note": "performed onset minus the written grid (swing, push and humanizing included)"}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(7, 3))
        for t, v in dev.items():
            ax.hist(v, bins=40, histtype="step", label=t)
        ax.set_xlabel("ms from the grid")
        ax.legend(fontsize=6)
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


# ---------------------------------------------------------------- form
@view("energy_curve")
def energy_curve(ctx, step):
    from . import audio as A
    secs = ctx.sections()
    ns = ctx.notes("written")
    dens = {s["name"]: _r(sum(1 for n in ns if n["sec"] == s["name"]) / max(s["bars"], 1), 1) for s in secs}
    lu = A.section_lufs(ctx) if ctx.render is not None else None
    data = {"notes_per_bar": dens, "section_lufs": {k: _r(v, 1) for k, v in (lu or {}).items()} or None}
    if lu is None:
        data["note"] = "no render: note density only"

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(9, 2.8))
        names = [s["name"] for s in secs]
        ax.bar(range(len(names)), [dens[n] or 0 for n in names], color="0.8", label="notes per bar")
        ax.set_xticks(range(len(names)), names, rotation=45, fontsize=7)
        if lu:
            ax2 = ax.twinx()
            ax2.plot(range(len(names)), [lu.get(n) if lu.get(n) is not None else np.nan for n in names], "o-",
                     color="tab:red")
            ax2.set_ylabel("LUFS")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("instrument_map")
def instrument_map(ctx, step):
    secs = [s["name"] for s in ctx.sections()]
    ns = ctx.notes("written")
    m = {t: [sum(1 for n in ns if n["track"] == t and n["sec"] == s) for s in secs] for t in ctx.tracks}
    data = {"sections": secs, "playing": {t: [s for s, c in zip(secs, v) if c] for t, v in m.items()},
            "count_per_section": {s: sum(1 for t in m if m[t][i]) for i, s in enumerate(secs)}}

    def png(path):
        plt = _plt()
        M = np.array([[1 if c else 0 for c in m[t]] for t in m]) if m else np.zeros((1, 1))
        fig, ax = plt.subplots(figsize=(0.6 * len(secs) + 2, 0.3 * len(m) + 1))
        ax.imshow(M, aspect="auto", cmap="Blues", vmin=0, vmax=1.3)
        ax.set_yticks(range(len(m)), list(m), fontsize=7)
        ax.set_xticks(range(len(secs)), secs, rotation=45, fontsize=7)
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


# ---------------------------------------------------------------- mix
@view("spectrum_vs_target", needs=("render",))
def spectrum_vs_target(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    import master as MA
    from . import audio as A
    x = A.audio(ctx, "master" if step == "master" and A.audio(ctx, "master") is not None else "premaster")
    tb = MA.third_octave(x.mean(0).astype(np.float64))
    TH = MA.THIRD
    target = ((ctx.genre_cfg or {}).get("master") or {}).get("target")
    dev = None
    if target:
        dev = tb - MA.target_curve(TH, target)
        dev = dev - dev[np.argmin(np.abs(TH - 1000))]
    data = {"target": target, "bands_hz": [float(f) for f in TH],
            "deviation_db": [_r(v, 1) for v in dev] if dev is not None else None,
            "worst": ({"hz": float(TH[int(np.argmax(np.abs(dev)))]), "db": _r(dev[int(np.argmax(np.abs(dev)))], 1)}
                      if dev is not None else None)}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.semilogx(TH, dev if dev is not None else tb - tb[np.argmin(np.abs(TH - 1000))], "o-")
        ax.axhline(0, color="0.5", lw=0.6)
        ax.set_xlabel("Hz")
        ax.set_ylabel("dB vs target (1 kHz = 0)" if dev is not None else "dB (1 kHz = 0)")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("masking", needs=("render", "listen"))
def masking(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    from . import audio as A
    cl, _ = A.clarity(ctx)
    if not cl:
        return {"note": "listen --clarity failed"}, None
    rows = {}
    for sec in cl.get("sections") or []:
        rows[sec["section"]] = {st["name"]: {"masked": _r(st.get("masked"), 2), "masker": st.get("masker")}
                                for st in sec.get("stems") or [] if not st["name"].startswith("(")}
    data = {"masked_share": rows}

    def png(path):
        plt = _plt()
        secs = list(rows)
        stems = sorted({k for r in rows.values() for k in r})
        M = np.array([[(rows[s].get(t) or {}).get("masked") or 0 for s in secs] for t in stems]) if stems else \
            np.zeros((1, 1))
        fig, ax = plt.subplots(figsize=(0.6 * len(secs) + 2, 0.3 * len(stems) + 1))
        im = ax.imshow(M, aspect="auto", cmap="Reds", vmin=0, vmax=1)
        ax.set_yticks(range(len(stems)), stems, fontsize=7)
        ax.set_xticks(range(len(secs)), secs, rotation=45, fontsize=7)
        fig.colorbar(im)
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("intonation", needs=("render", "listen"))
def intonation(ctx, step):
    """Every pitched track's notes in cents off equal temperament, by YIN on its stem (`listen --intonation`,
    engine/intonation.py; retro 030 G14): per track the heard pitch, the attack and the settled part (median and
    10-90%), the notes whose median sits over a pitch JND, and the gaps between tracks on the same pitch class
    together. Report-only."""
    nr = _no_render(ctx)
    if nr:
        return nr, None
    r = ctx.listen("intonation")
    it = (r or {}).get("intonation")
    if not it:
        return {"note": "listen --intonation failed", "stderr": ((r or {}).get("_stderr") or "")[-400:]}, None
    jnd = it["reference"]["jnd_cents"]
    tracks = {}
    for n, t in it["tracks"].items():
        tracks[n] = {k: t.get(k) for k in ("notes_read", "chord_notes", "heard", "attack", "settled")}
        tracks[n]["notes_over_jnd"] = {k: v["heard"]["median"] for k, v in (t.get("by_note") or {}).items()
                                       if v.get("heard") and abs(v["heard"]["median"]) > jnd}
    data = {"render": it.get("render"), "reference": it["reference"], "tracks": tracks,
            "gaps": {k: {x: g[x] for x in ("n", "median_abs", "max_abs")} | {"worst": g["worst"][:3]}
                     for k, g in (it.get("gaps") or {}).items()}}

    def png(path):
        plt = _plt()
        names = [n for n in it["tracks"] if it["tracks"][n]["notes"]]
        if not names:
            return
        fig, ax = plt.subplots(figsize=(12, 0.45 * len(names) + 1.5))
        for i, n in enumerate(names):
            rows = it["tracks"][n]["notes"]
            h = [x["heard"] for x in rows if x["heard"] is not None]
            a = [x["attack"] for x in rows if x["attack"] is not None]
            ax.scatter(h, [i + 0.12] * len(h), s=8, color="C0", alpha=0.5, label="heard" if i == 0 else None)
            ax.scatter(a, [i - 0.12] * len(a), s=8, color="C3", alpha=0.5, label="attack (0-0.1 s)" if i == 0
                       else None)
        for x in (-jnd, jnd):
            ax.axvline(x, color="0.5", ls="--", lw=0.8)
        ax.axvline(0, color="0.2", lw=0.8)
        ax.set_yticks(range(len(names)), names, fontsize=7)
        ax.set_xlim(-40, 40)
        ax.set_xlabel(f"cents off equal temperament (A4 = 440); dashed: a pitch JND, +-{jnd}")
        ax.legend(fontsize=7, loc="upper right")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("stereo", needs=("render",))
def stereo(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    from . import audio as A
    x = A.audio(ctx, "premaster")
    secs = {}
    for n, a, b in A.section_spans(ctx):
        seg = x[:, int(a * 44100):int(b * 44100)]
        if seg.shape[1] > 44100:
            secs[n] = {"width_lu": _r(A.width_lu(seg), 1), "low_corr": _r(A._corr_low(seg, 120), 3)}
    data = {"width_lu": _r(A.width_lu(x), 1), "low_end_corr_120hz": _r(A._corr_low(x, 120), 3), "sections": secs,
            "note": "width = side minus mid loudness (LU); low_corr = L/R correlation below 120 Hz"}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(4, 4))
        n = min(x.shape[1], 44100 * 20)
        i = np.linspace(0, x.shape[1] - 1, n).astype(int)
        ax.plot((x[0, i] - x[1, i]) / 2, (x[0, i] + x[1, i]) / 2, ",", alpha=0.3)
        ax.set_xlabel("side")
        ax.set_ylabel("mid")
        ax.set_aspect("equal")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


# ---------------------------------------------------------------- master
def _master_or_pre(ctx):
    from . import audio as A
    m = A.audio(ctx, "master")
    return (m, "master") if m is not None else (A.audio(ctx, "premaster"), "premaster")


@view("loudness_over_time", needs=("render",))
def loudness_over_time(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    from . import audio as A
    x, which = _master_or_pre(ctx)
    m = A.meter()
    st = []
    for i in range(0, x.shape[1] - 3 * 44100 + 1, 44100):
        st.append(A.lufs(x[:, i:i + 3 * 44100], m))
    vals = [v for v in st if v is not None]
    data = {"audio": which, "integrated": _r(A.lufs(x, m), 1), "short_term_max": _r(max(vals), 1) if vals else None,
            "short_term_p10": _r(np.percentile(vals, 10), 1) if vals else None,
            "section_lufs": {k: _r(v, 1) for k, v in (A.section_lufs(ctx, which) or {}).items()}}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(11, 2.8))
        ax.plot(range(len(st)), [v if v is not None else np.nan for v in st])
        _sec_lines(ax, ctx, "s")
        ax.set_xlabel("s")
        ax.set_ylabel("short-term LUFS (3 s)")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("true_peak", needs=("render",))
def true_peak(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    from . import audio as A
    x, which = _master_or_pre(ctx)
    rep = ctx.master_report() or {}
    out = rep.get("out") or {}
    secs = {}
    for n, a, b in A.section_spans(ctx):
        seg = x[:, int(a * 44100):int(b * 44100)]
        if seg.size:
            secs[n] = _r(20 * np.log10(np.abs(seg).max() + 1e-12), 2)
    data = {"audio": which, "true_peak": out.get("true_peak"), "mp3_true_peak": out.get("mp3_true_peak"),
            "ceiling": (rep.get("settings") or {}).get("tp"), "sample_peak_per_section_dbfs": secs}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(11, 2.5))
        hop = 4410
        pk = [20 * np.log10(np.abs(x[:, i:i + hop]).max() + 1e-12) for i in range(0, x.shape[1], hop)]
        ax.plot(np.arange(len(pk)) * 0.1, pk, lw=0.7)
        if data["ceiling"] is not None:
            ax.axhline(data["ceiling"], color="tab:red", lw=0.6)
        _sec_lines(ax, ctx, "s")
        ax.set_ylabel("peak dBFS / 100 ms")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


@view("spectrogram", needs=("render",))
def spectrogram(ctx, step):
    nr = _no_render(ctx)
    if nr:
        return nr, None
    from . import audio as A
    x, which = _master_or_pre(ctx)
    mono = x.mean(0)
    nfft, hop = 4096, 2048
    from scipy import signal
    f, t, S = signal.stft(mono, 44100, nperseg=nfft, noverlap=nfft - hop)
    P = np.abs(S) ** 2
    bands = {"low <150": (0, 150), "mid 150-2k": (150, 2000), "high 2k-8k": (2000, 8000), "air >8k": (8000, 22050)}
    secs = {}
    for n, a, b in A.section_spans(ctx):
        m = (t >= a) & (t < b)
        if m.any():
            tot = P[:, m].sum() + 1e-20
            secs[n] = {k: _r(P[(f >= lo) & (f < hi)][:, m].sum() / tot, 3) for k, (lo, hi) in bands.items()}
    data = {"audio": which, "band_share_per_section": secs}

    def png(path):
        plt = _plt()
        fig, ax = plt.subplots(figsize=(11, 3.5))
        ax.pcolormesh(t, f, 10 * np.log10(P + 1e-12), shading="auto", cmap="magma", vmin=-120)
        ax.set_yscale("symlog", linthresh=200)
        ax.set_ylim(30, 20000)
        _sec_lines(ax, ctx, "s")
        ax.set_xlabel("s")
        fig.savefig(path, dpi=90, bbox_inches="tight")
        plt.close(fig)
    return data, png


# ---------------------------------------------------------------- runner
def run(sdir, step, names=None, genre=None, layers=None, out=None, png=True):
    """Write each view of the step; return {view: {"json": path, "png": path|None, "data": data}}."""
    ctx = Ctx(sdir, unit=step, steps=[step], layers=layers, genre=genre)
    names = list(names) if names else views_for(step, ctx.genre)
    out = out or os.path.join(sdir, "renders", "views", step)
    os.makedirs(out, exist_ok=True)
    res = {}
    for n in names:
        if n not in VIEWS:
            res[n] = {"data": {"note": "unknown view"}, "json": None, "png": None}
            continue
        fn, _ = VIEWS[n]
        try:
            data, draw = fn(ctx, step)
        except Exception as e:
            data, draw = {"error": f"{type(e).__name__}: {e}"}, None
        jp = os.path.join(out, f"{n}.json")
        with open(jp, "w") as fh:
            json.dump(data, fh, indent=1, default=str)
        pp = None
        if png and draw is not None:
            pp = os.path.join(out, f"{n}.png")
            try:
                draw(pp)
            except Exception as e:
                data["png_error"] = f"{type(e).__name__}: {e}"
                pp = None
        res[n] = {"data": data, "json": jp, "png": pp}
    return res
