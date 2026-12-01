"""Lead modes (docs/V2.md section 9 and the section 12 vocal-ready extras): instrument | vocal_ready | voice.

  instrument   (default) an instrument plays the lead; Performance performs it first.
  vocal_ready  no lead instrument at all. The melody layer is the GUIDE for a voice the user adds elsewhere:
                 - the lead-role track (palette role "lead"/"vocal") carries the guide; the merge MUTES it
                   (engine/v2/layers.py `merge`), so no lead sounds in the mix;
                 - `export_guide` writes exports/guide_melody.mid (the guide as MIDI, through tools/export_midi.py)
                   and exports/guide_melody_ref.wav (the guide on a simple instrument, a piano, as a reference stem);
                 - `export_stems` writes exports/stems/<track>.wav (the mix's stems, for the user's session);
                 - `vocal_window` measures the 300 Hz-3 kHz occupancy where the guide sounds (parts.vocal_window:
                   mean stems within 6 dB of the loudest per band and frame, at or below 1.5; warn);
                 - `fills_between_phrases` checks that the fills (groove's section fills, which play in a section's
                   last bars) fall between the guide's phrases, not under them, and lists the phrase gaps left
                   without one;
                 - `vocal_ready_check` (performance.vocal_ready): no lead track sounds, the guide MIDI exists and
                   holds the melody layer's notes.
  voice        experimental, opt-in only (the prompt asks for Spectre to sing words): the sung vocal usually REPLACES
               the instrument lead. The lead is a singer track (DiffSinger, engine/singer.py, docs/voice/) with
               `vox: "vocal"`; no other track carries the lead role (instruments may answer between phrases, without
               the lead role), unless the genre's workflow keeps its instrument lead beside the vocal
               (`voice_keeps_lead`, with its reason: joc). Its parts carry lyrics ({"notes": ..., "lyrics": ...}).
               The vocal docs plug in for Performance and Mix (packs.py).

  Voice as instrument vs sung vocals (owner decision, 2026-12-01). A singer track's palette field `vox`:
    "instrument"  a wordless voice used as an instrument: a choir pad, a sung drone, calls and shouts. Allowed in
                  every mode by default, like any instrument; never the lead role (a lead with words is a vocal).
                  Its parts still carry syllables as `lyrics` (vowels, the call's word).
    "vocal"       sung words, the singing voice (the default for a singer track without `vox`): only in voice mode.

  mode_of(layers)                       the normalised lead mode of a layer set
  vox_of(track)                         "instrument" | "vocal" for a singer track
  check(layers, keeps_lead=None)        (errors, warnings) of the lead mode against palette, melody, performance
  guide_project(layers, wf)             the project that plays only the guide (performance and detail left out)
  guide_notes(layers, wf)               [(t, dur, midi)] of the guide, and the sections
"""
import copy
import importlib.util
import json
import os
import sys

from . import ENGINE, REPO
from . import layers as LY
from . import library as LIB
from . import workflow as W

GUIDE_MID = "guide_melody.mid"
GUIDE_REF = "guide_melody_ref.wav"
REF_INST = {"type": "piano"}
VOCAL_BAND = (300.0, 3000.0)
WITHIN_DB = 6.0
OCCUPANCY_MAX = 1.5      # parts.general.R8, hand-tuned there
PHRASE_REST_BEATS = 1.0  # a rest of at least a beat ends a phrase (hand-tuned)
FILL_OVERLAP_MAX = 0.25  # a fill may overlap the guide for at most a quarter of its length (hand-tuned)


def _paths():
    if ENGINE not in sys.path:
        sys.path.insert(0, ENGINE)


def mode_of(layers):
    return LIB.lead_mode((layers.get("brief") or {}).get("lead_mode") or "instrument")


def lead_tracks(palette):
    return [t for t, tr in (palette.get("tracks") or {}).items() if tr.get("role") in LY.LEAD_ROLES]


def singer_tracks(palette):
    return [t for t, tr in (palette.get("tracks") or {}).items() if (tr.get("inst") or {}).get("type") == "singer"
            or tr.get("preset") in ("singer",)]


VOX = ("instrument", "vocal")


def vox_of(tr):
    """A singer track's use (V2 9): "instrument" (wordless: choir pad, drone, calls, shouts) or "vocal" (sung words,
    the default)."""
    return tr.get("vox") if tr.get("vox") in VOX else "vocal"


def check(layers, keeps_lead=None):
    """(errors, warnings) for the lead mode (V2 9). Runs once palette exists. `keeps_lead`: the genre workflow's
    reason to keep an instrument lead beside a sung vocal (workflow.voice_keeps_lead), or None."""
    mode = mode_of(layers)
    pal = layers.get("palette") or {}
    errs, warns = [], []
    if not pal.get("tracks"):
        return errs, warns
    if keeps_lead is None and mode == "voice":
        g = (layers.get("brief") or {}).get("genre")
        if g:
            try:
                from . import workflow as W
                keeps_lead = W.voice_keeps_lead(W.load(g))
            except Exception:  # no workflow for the genre (v1 genre names): the vocal replaces the lead
                keeps_lead = None
    leads = lead_tracks(pal)
    sing_all = singer_tracks(pal)
    for t, tr in (pal.get("tracks") or {}).items():
        if "vox" in tr and tr["vox"] not in VOX:
            errs.append(f"palette track '{t}': vox must be one of {list(VOX)}, not {tr['vox']!r}")
    vox_inst = [t for t in sing_all if vox_of(pal["tracks"][t]) == "instrument"]
    sing = [t for t in sing_all if t not in vox_inst]          # sung vocals
    for t in vox_inst:
        if pal["tracks"][t].get("role") in LY.LEAD_ROLES:
            errs.append(f"singer track '{t}' is a voice used as an instrument (vox instrument) but has the lead "
                        "role; a lead with words is a sung vocal (vox vocal, lead_mode voice)")
    if mode == "instrument":
        if sing:
            warns.append(f"lead mode instrument: sung vocal track(s) {sing}; sung words are used only when the prompt "
                         "asks for them (lead_mode voice, V2 9). A wordless voice (choir pad, drone, calls, shouts) "
                         "is an instrument: set vox \"instrument\"")
        if not leads:
            warns.append("lead mode instrument: no track has the role lead")
    elif mode == "vocal_ready":
        if sing:
            errs.append(f"vocal_ready: sung vocal track(s) {sing}; the user adds the voice elsewhere (a wordless "
                        "voice used as an instrument, vox instrument, may stay)")
        if len(leads) > 1:
            errs.append(f"vocal_ready: one guide track only (role lead), found {leads}")
        if not leads:
            warns.append("vocal_ready: no guide track yet (a palette track with role lead carries the guide melody; "
                         "it is muted in the mix and exported as exports/guide_melody.mid)")
        perf = layers.get("performance") or {}
        for t in leads:
            if any(t in (pat or {}) for pat in (perf.get("patterns") or {}).values()):
                errs.append(f"vocal_ready: performance writes patterns for the guide track '{t}' (no lead is "
                            "performed; the guide is the melody layer)")
            if t in (perf.get("tracks") or {}):
                warns.append(f"vocal_ready: performance settings on the guide track '{t}' change the guide MIDI")
    elif mode == "voice":
        if not sing:
            errs.append("voice: no sung vocal track (a palette track with inst.type singer, vox vocal and usually "
                        "role lead)")
        inst_leads = [t for t in leads if t not in sing]
        if inst_leads and not keeps_lead:
            errs.append(f"voice: the sung vocal replaces the instrument lead; {inst_leads} carry the lead role (an "
                        "instrument may answer between phrases without it; a genre that keeps its instrument lead "
                        "says so in workflow.json voice_keeps_lead)")
        elif inst_leads:
            warns.append(f"voice: {inst_leads} keep the lead role beside the vocal (the genre's reason: {keeps_lead})")
        for t in sing:
            if pal["tracks"][t].get("role") not in LY.LEAD_ROLES:
                warns.append(f"voice: singer track '{t}' has no lead role")
    if mode == "voice" or vox_inst:
        for ly in LY.PATTERN_LAYERS:
            for p, pat in ((layers.get(ly) or {}).get("patterns") or {}).items():
                for t in (sing if mode == "voice" else []) + vox_inst:
                    part = (pat or {}).get(t)
                    if part is not None and not (isinstance(part, dict) and part.get("lyrics")):
                        errs.append(f"{ly} pattern '{p}' gives the singer '{t}' notes without lyrics "
                                    "({\"notes\": ..., \"lyrics\": ...}; a wordless voice sings vowels or its call)")
    return errs, warns


# ---------------------------------------------------------------- the guide

def guide_project(layers, wf, ref_instrument=False):
    """The merged project that plays only the guide: performance and detail left out (the guide is the melody layer,
    unperformed), every track but the lead-role track(s) muted, the guide unmuted. ref_instrument: the guide is
    played on a plain piano (the reference stem)."""
    L = {k: copy.deepcopy(v) for k, v in layers.items() if k not in ("performance", "detail")}
    leads = lead_tracks(L.get("palette") or {})
    if not leads:
        raise ValueError("no guide track: palette has no track with role lead")
    P, _ = LY.merge(L, tempo_layer=W.tempo_layer(wf), bass=wf["bass"], guide=True)
    for t, tr in P["tracks"].items():
        tr["mute"] = t not in leads
        if t in leads and ref_instrument:
            for k in ("inst", "layers", "preset"):
                tr.pop(k, None)
            tr["inst"] = dict(REF_INST)
            for k in ("fx", "eq", "send_reverb", "send_delay", "sends", "sidechain", "bus"):
                tr.pop(k, None)
            tr["gain_db"] = 0
    for sec in P["arrangement"]:
        sec.pop("fill", None)
        if isinstance(sec.get("auto"), dict):
            for t in leads:
                sec["auto"].pop(t, None)
    P["master"] = {}
    return P, leads


def _export_midi():
    _paths()
    spec = importlib.util.spec_from_file_location("spectre_export_midi", os.path.join(REPO, "tools", "export_midi.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def guide_notes(layers, wf):
    """[(t, dur, midi)] of the guide as the engine schedules it, and the sections [{name, start, end, bars}]."""
    _paths()
    P, leads = guide_project(layers, wf)
    EM = _export_midi()
    _, sections, total, rows = EM.performance(P)
    notes = sorted((n[0], n[1], n[2]) for r in rows if r["name"] in leads and not r.get("skipped")
                   for n in r["notes"])
    return notes, sections, total


def export_guide(sdir, wf, ref_stem=True, out_dir=None):
    """exports/guide_melody.mid, and (ref_stem) exports/guide_melody_ref.wav. Returns a report dict. The WAV is a
    render: run tools/remix/waitfree.sh render first (tools/v2.py export-guide does)."""
    _paths()
    layers = LY.read_layers(os.path.join(sdir, "project"))
    if mode_of(layers) != "vocal_ready":
        raise ValueError(f"lead mode is {mode_of(layers)}: the guide is exported in vocal_ready mode")
    out = out_dir or os.path.join(sdir, "exports")
    os.makedirs(out, exist_ok=True)
    P, leads = guide_project(layers, wf)
    EM = _export_midi()
    data, rows, total = EM.build(P)
    mid = os.path.join(out, GUIDE_MID)
    with open(mid, "wb") as f:
        f.write(data)
    n = sum(r.get("count", len(r["notes"])) for r in rows if r["name"] in leads and not r.get("skipped"))
    rep = {"midi": mid, "guide_tracks": leads, "notes": n, "seconds": round(total, 2)}
    if ref_stem:
        import numpy as np
        import studio as ST
        Pr, _ = guide_project(layers, wf, ref_instrument=True)
        mix, meta = ST.render(Pr, quiet=True)
        x = np.asarray(mix, dtype=np.float32)
        peak = float(np.max(np.abs(x))) or 1.0
        x = x / peak * 0.5  # -6 dBFS peak: a reference, not a mix stem
        rep["ref_stem"] = _write_wav(os.path.join(out, GUIDE_REF), x)
    with open(os.path.join(out, "guide_melody.json"), "w") as f:
        json.dump(rep, f, indent=1)
    return rep


def _write_wav(path, x, sr=44100):
    import numpy as np
    import wave
    x = np.clip(np.asarray(x, dtype=np.float32), -1, 1)
    if x.ndim == 2 and x.shape[0] == 2:
        x = x.T
    pcm = (x * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(pcm.shape[1] if pcm.ndim == 2 else 1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return path


def _stems(P):
    import numpy as np
    import studio as ST
    st = {}

    def hook(name, sig):
        if name.startswith("("):
            return
        st[name] = np.array(sig, dtype=np.float32, copy=True)
    mix, meta = ST.render(P, quiet=True, stem_hook=hook)
    return st, mix, meta


def export_stems(sdir, wf, out_dir=None):
    """exports/stems/<track>.wav: every sounding track of the mix as it enters the mix bus (a render)."""
    _paths()
    layers = LY.read_layers(os.path.join(sdir, "project"))
    P, _ = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    st, _, _ = _stems(P)
    out = os.path.join(out_dir or os.path.join(sdir, "exports"), "stems")
    os.makedirs(out, exist_ok=True)
    return {t: _write_wav(os.path.join(out, f"{t}.wav"), x) for t, x in st.items()}


def vocal_window(sdir, wf, P=None):
    """parts.vocal_window: the mean, over the frames where the guide sounds and the third-octave bands of 300 Hz-3 kHz,
    of the number of stems within 6 dB of the loudest stem in that cell (cells where every stem is 60 dB under the
    track's loudest cell do not count). A render."""
    _paths()
    import numpy as np
    import clarity as CL
    layers = LY.read_layers(os.path.join(sdir, "project"))
    if P is None:
        P, _ = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    notes, sections, total = guide_notes(layers, wf)
    leads = lead_tracks(layers.get("palette") or {})
    st, _, _ = _stems(P)
    st = {t: x for t, x in st.items() if t not in leads}
    if not st:
        return {"id": "parts.vocal_window", "value": 0.0, "threshold": OCCUPANCY_MAX, "result": "pass",
                "note": "no accompanying stems"}
    bands = [i for i, f in enumerate(CL.THIRD) if VOCAL_BAND[0] * 0.89 <= f <= VOCAL_BAND[1] * 1.12]
    pw = {t: CL.band_power(np.mean(x, axis=0) if x.ndim == 2 else x)[bands] for t, x in st.items()}
    nf = min(v.shape[1] for v in pw.values())
    stack = np.stack([v[:, :nf] for v in pw.values()])  # (stems, bands, frames)
    db = 10 * np.log10(stack + 1e-20)
    hop = CL.HOP / CL.SR
    fr_t = (np.arange(nf) * hop) + CL.NFFT / CL.SR / 2
    on = np.zeros(nf, dtype=bool)
    for t, d, _ in notes:
        on |= (fr_t >= t) & (fr_t < t + d)
    if not on.any():
        return {"id": "parts.vocal_window", "value": None, "threshold": OCCUPANCY_MAX, "result": "skip",
                "note": "the guide has no notes"}
    top = db.max(axis=0)
    floor = db.max() - 60
    occ = ((db >= top[None] - WITHIN_DB) & (db > floor)).sum(axis=0).astype(float)
    cells = (top > floor)[:, on]
    val = float(occ[:, on][cells].mean()) if cells.any() else 0.0
    worst = sorted(((float(occ[:, on].mean(axis=0)[i]), i) for i in range(int(on.sum()))), reverse=True)[:3]
    return {"id": "parts.vocal_window", "value": round(val, 2), "threshold": OCCUPANCY_MAX,
            "result": "pass" if val <= OCCUPANCY_MAX else "warn",
            "items": [f"{fr_t[on][i]:.1f}s: {v:.1f} stems" for v, i in worst],
            "note": "mean stems within 6 dB of the loudest, 300 Hz-3 kHz, where the guide sounds"}


def phrases(notes, beat):
    """Guide notes -> phrases [(start, end)]: a rest of at least PHRASE_REST_BEATS beats ends a phrase."""
    out = []
    for t, d, _ in sorted(notes):
        if out and t - out[-1][1] < PHRASE_REST_BEATS * beat:
            out[-1][1] = max(out[-1][1], t + d)
        else:
            out.append([t, t + d])
    return [tuple(p) for p in out]


def fills_between_phrases(layers, wf):
    """The groove's section fills (a section's last `bars` bars of its fill pattern) against the guide's phrases.
    Returns {"result", "fills": [...], "under_phrases": [...], "gaps_without_fill": [...]} (no render)."""
    _paths()
    notes, sections, total = guide_notes(layers, wf)
    P, _ = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    bpm = float(P.get("bpm") or 120)
    beat = 60.0 / bpm
    ph = phrases(notes, beat)
    pats = P.get("patterns") or {}
    sec_by = {s["name"]: s for s in sections}
    fills, under = [], []
    for sec in P.get("arrangement") or []:
        f = sec.get("fill")
        if not (isinstance(f, dict) and f.get("pattern")) or sec["name"] not in sec_by:
            continue
        S = sec_by[sec["name"]]
        fb = (pats.get(f["pattern"]) or {}).get("bars", 1)
        bar = (S["end"] - S["start"]) / max(S["bars"], 1)
        a, b = S["end"] - fb * bar, S["end"]
        ov = sum(max(0.0, min(b, e) - max(a, s)) for s, e in ph)
        frac = ov / (b - a) if b > a else 0.0
        row = {"section": sec["name"], "pattern": f["pattern"], "from": round(a, 2), "to": round(b, 2),
               "overlap": round(frac, 2)}
        fills.append(row)
        if frac > FILL_OVERLAP_MAX:
            under.append(row)
    gaps = []
    for (s0, e0), (s1, e1) in zip(ph, ph[1:]):
        if s1 - e0 >= 4 * beat and not any(f["from"] < s1 and f["to"] > e0 for f in fills):
            gaps.append({"from": round(e0, 2), "to": round(s1, 2), "beats": round((s1 - e0) / beat, 1)})
    return {"id": "parts.fills_between_phrases", "result": "fail" if under else "pass", "fills": fills,
            "under_phrases": under, "gaps_without_fill": gaps, "phrases": len(ph),
            "threshold": FILL_OVERLAP_MAX,
            "note": "fills must fall between the guide's phrases (V2 12); gaps of a bar or more without a fill are "
                    "listed as room for one"}


def vocal_ready_check(sdir, wf):
    """performance.vocal_ready: no lead-role track sounds in the merged project, and exports/guide_melody.mid exists
    and holds the melody layer's guide notes (rebuilt and compared byte for byte). No render."""
    layers = LY.read_layers(os.path.join(sdir, "project"))
    if mode_of(layers) != "vocal_ready":
        return {"id": "performance.vocal_ready", "result": "pass", "na": "not vocal_ready"}
    items = []
    P, _ = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    for t in lead_tracks(layers.get("palette") or {}):
        if not P["tracks"].get(t, {}).get("mute"):
            items.append(f"lead track '{t}' sounds")
    mid = os.path.join(sdir, "exports", GUIDE_MID)
    if not os.path.exists(mid):
        items.append("exports/guide_melody.mid is missing (tools/v2.py export-guide)")
    else:
        Pg, _ = guide_project(layers, wf)
        data, _, _ = _export_midi().build(Pg)
        with open(mid, "rb") as f:
            if f.read() != data:
                items.append("exports/guide_melody.mid differs from the melody layer (export it again)")
    return {"id": "performance.vocal_ready", "result": "fail" if items else "pass", "items": items}
