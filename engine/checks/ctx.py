"""The lazy context a check reads (engine/checks/registry.py): the session's layers, the merged project, the notes
as written and as performed, the chord timeline, the current render and its cached listen runs, the master report,
the ledger and the scorecard. Everything is computed on first use and cached for the run.

Three schedules of the merged project (studio.performed, the same code the render runs):
  perf      as the render performs it (swing, push, humanizing, velocity jitter, the tempo map)
  nominal   the declared feel without the random hand: swing and push kept, humanizing and jitter off, legato 1
            (groove.microtiming_range: performed minus declared position)
  written   the page: no swing, push, humanizing or jitter, legato 1, no tempo map; `pos16` = time / sixteenth
            (every note-level check on the written layers)
`performance` and the timing checks compare `perf` with `nominal` event by event (the same draws in the same order:
the events of one track match by index; a count mismatch falls back to the nearest onset).
"""
import copy
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import threading

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.dirname(HERE)
REPO = os.path.dirname(ENGINE)
if ENGINE not in sys.path:
    sys.path.insert(0, ENGINE)

from v2 import layers as LY  # noqa: E402

from . import config as CF  # noqa: E402

PERF_KEYS = ("push_ms", "humanize_ms", "humanize", "vel_jitter", "legato")
NOTE_RE = re.compile(r"^[A-Ga-g][#b]?-?\d$")
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
MODES = {"major": [0, 2, 4, 5, 7, 9, 11], "ionian": [0, 2, 4, 5, 7, 9, 11], "minor": [0, 2, 3, 5, 7, 8, 10],
         "aeolian": [0, 2, 3, 5, 7, 8, 10], "dorian": [0, 2, 3, 5, 7, 9, 10], "phrygian": [0, 1, 3, 5, 7, 8, 10],
         "lydian": [0, 2, 4, 6, 7, 9, 11], "mixolydian": [0, 2, 4, 5, 7, 9, 10], "locrian": [0, 1, 3, 5, 6, 8, 10],
         "harmonic_minor": [0, 2, 3, 5, 7, 8, 11], "melodic_minor": [0, 2, 3, 5, 7, 9, 11],
         "phrygian_dominant": [0, 1, 4, 5, 7, 8, 10], "hijaz": [0, 1, 4, 5, 7, 8, 10],
         "lydian_dominant": [0, 2, 4, 6, 7, 9, 10], "acoustic": [0, 2, 4, 6, 7, 9, 10],
         "dorian_sharp4": [0, 2, 3, 6, 7, 9, 10], "ukrainian_dorian": [0, 2, 3, 6, 7, 9, 10],
         "double_harmonic": [0, 1, 4, 5, 7, 8, 11], "pentatonic": [0, 2, 4, 7, 9], "minor_pentatonic": [0, 3, 5, 7, 10],
         "blues": [0, 3, 5, 6, 7, 10]}


def pc_of(name):
    """A pitch class from a note or key name (C, F#, Bb, Eb4)."""
    m = re.match(r"^([A-Ga-g])([#b]?)", str(name).strip())
    if not m:
        return None
    return (PC[m.group(1).upper()] + (1 if m.group(2) == "#" else -1 if m.group(2) == "b" else 0)) % 12


def parse_key(k):
    """'Bb major', 'D dorian', 'A minor', 'Am' -> (tonic pc, mode name, scale pcs) or None."""
    if not k or not isinstance(k, str):
        return None
    s = k.strip().replace("-", " ")
    parts = s.split()
    t = pc_of(parts[0])
    if t is None:
        return None
    mode = "_".join(parts[1:]).lower() if len(parts) > 1 else ("minor" if parts[0].endswith("m") else "major")
    mode = {"maj": "major", "min": "minor", "m": "minor"}.get(mode, mode)
    sc = MODES.get(mode)
    if sc is None:
        return (t, mode, None)
    return (t, mode, sorted((t + i) % 12 for i in sc))


# What a check read, for the result cache (engine/checks/cache.py, 030 retro G10). While run_one runs a check,
# Ctx.deps is a dict and every input the check touches is noted in it: "P" (the merged project), "layers" (a set of
# layer names read raw, or "*" for all of them), "render" (the render's files), "renders" (the renders folder's
# listing), "state", "ledger", "scorecard", "wf", "unit", "steps", "listen" (the listen runs read: their clarity
# method is stamped on the result) and "nocache" (the holistic snapshot: a result that depends on the open step's
# snapshot is never stored). A cached result is reused only where every input it noted is unchanged. Derived values
# are cached per Ctx (`_once`, keyed by name or (name, arg)); a name not listed in ONCE_DEPS counts as reading all
# the layers raw and the merged project, so a new derived value is safe by default. A Ctx a check makes for itself
# (a variant of the layers) notes its reads in the asking check's deps (ACTIVE).
ONCE_DEPS = {"state": ("state",), "ledger": ("ledger",), "sc": ("scorecard",), "wf": ("wf",), "role_aliases": (),
             "snap_layers": ("nocache",), "merge": ("P",), "sched": ("P",), "notes": ("P",), "pnotes": ("P",),
             "matched": ("P",), "roles": ("P", ("layer", "palette")), "render": ("P", "render", "renders"),
             "meta": ("render",), "eg": (("layer", "mix"), ("layer", "master")),
             "gcfg": (("layer", "mix"), ("layer", "master")), "parts_notes": ("P", ("layer", "parts")),
             "audio": ("render",), "ear_rows": ("render",), "phone": ("render",), "stem_bands": ("P", "render"), "el_win": ("P", "render"),
             "el_solo": ("P", "render"), "el_rumble": ("P", "render"), "bus_gr": ("P", "render"),
             "track_gr": ("P", "render"),
             "bus_gr_stems": ("P", "render"), "wet_measure": ("P", "render")}
ACTIVE = []           # the deps dicts of the checks running now (innermost last)


class Ctx:
    def __init__(self, sdir, unit=None, steps=None, layers=None, genre=None, wf=None):
        self.sdir = os.path.abspath(sdir) if sdir else None
        self.deps = None
        self.last_deps = None
        self._unit = unit
        self._steps = list(steps or [])
        self._layers = layers
        self._genre = genre
        self._wf = wf
        self.c = {}

    # ---------------------------------------------------------------- what a check read
    def dep(self, kind, val=None):
        d = self.deps if self.deps is not None else (ACTIVE[-1] if ACTIVE else None)
        if d is None or d is False:         # False: reading for the cache itself, noted nowhere
            return
        if kind == "*":
            d.setdefault("layers", set()).add("*")
        elif kind == "layer":
            d.setdefault("layers", set()).add(val)
        elif kind == "listen":
            d.setdefault("listen", set()).add(val)
        else:
            d[kind] = True

    @property
    def unit(self):
        self.dep("unit")
        return self._unit

    @unit.setter
    def unit(self, v):
        self._unit = v

    @property
    def steps(self):
        self.dep("steps")
        return self._steps

    @steps.setter
    def steps(self, v):
        self._steps = list(v or [])

    # ---------------------------------------------------------------- session
    def _once(self, key, fn):
        for k in ONCE_DEPS.get(key if isinstance(key, str) else key[0], ("*", "P")):
            if isinstance(k, tuple):
                self.dep(*k)
            else:
                self.dep(k)
        if key not in self.c:
            saved, self.deps = self.deps, False     # its own reads are what ONCE_DEPS names: not noted again
            try:
                self.c[key] = fn()
            finally:
                self.deps = saved
        return self.c[key]

    def _all_layers(self):
        if self._layers is None:
            self._layers = LY.read_layers(os.path.join(self.sdir, "project")) if self.sdir else {}
        return self._layers

    @property
    def layers(self):
        self.dep("*")
        return self._all_layers()

    def layer(self, ly):
        self.dep("layer", ly)
        return self._all_layers().get(ly) or {}

    def marks(self, ly):
        return self.layer(ly).get("marks") or {}

    @property
    def state(self):
        def f():
            p = os.path.join(self.sdir or "", "v2.json")
            return json.load(open(p)) if os.path.exists(p) else {}
        return self._once("state", f)

    @property
    def genre(self):
        return self._genre or self.state.get("genre") or self.layer("brief").get("genre")

    @property
    def strand(self):
        """brief.strand (or brief.proposed.strand): selects the genre checks.json `strands` block."""
        b = self.layer("brief")
        return b.get("strand") or (b.get("proposed") or {}).get("strand")

    @property
    def wf(self):
        def f():
            if self._wf is not None:
                return self._wf
            from v2 import workflow as W
            try:
                return W.load(self.genre) if self.genre else None
            except Exception:
                return None
        return self._once("wf", f)

    @property
    def engine_genre(self):
        return self._once("eg", lambda: CF.engine_genre(self.genre, self.layers))

    @property
    def genre_cfg(self):
        def f():
            import master as MA
            return MA.load_genres().get(self.engine_genre) if self.engine_genre else None
        return self._once("gcfg", f)

    @property
    def ledger(self):
        def f():
            p = os.path.join(self.sdir or "", "ledger.json")
            return json.load(open(p)) if os.path.exists(p) else {"blocks": []}
        return self._once("ledger", f)

    @property
    def scorecard(self):
        def f():
            p = os.path.join(self.sdir or "", "scorecard.json")
            return json.load(open(p)) if os.path.exists(p) else {"entries": []}
        return self._once("sc", f)

    def ledger_text(self):
        return json.dumps(self.ledger.get("blocks", []))

    # ---------------------------------------------------------------- merged project
    def _merge(self):
        from v2 import workflow as W
        wf = self.wf
        try:
            P, notes = LY.merge(self.layers, tempo_layer=W.tempo_layer(wf) if wf else None,
                                bass=wf["bass"] if wf else None)
            return P, notes, None
        except Exception as e:
            return None, [], f"{type(e).__name__}: {e}"

    @property
    def P(self):
        return self._once("merge", self._merge)[0]

    @property
    def merge_error(self):
        return self._once("merge", self._merge)[2]

    @property
    def tracks(self):
        return (self.P or {}).get("tracks") or (self.layer("palette").get("tracks") or {})

    @property
    def bpm(self):
        P = self.P or {}
        return P.get("bpm") or (self.layer("brief").get("proposed") or {}).get("bpm") or 120

    @property
    def six(self):
        return 60.0 / self.bpm / 4

    def inst_type(self, t):
        tr = self.tracks.get(t) or {}
        inst = tr.get("inst") or ((tr.get("layers") or [{}])[0].get("inst")) or {}
        return inst.get("type", "")

    def role(self, t):
        def f():
            import clarity as CL
            import studio as ST
            out = {}
            for n, tr in self.tracks.items():
                try:
                    out[n] = CL.role_of(n, tr, set(ST.DRUM_TYPES))[0]
                except Exception:
                    out[n] = tr.get("role") or "other"
            return out
        return self._once("roles", f).get(t, "other")

    def canon_role(self, t):
        """The track's role in the shared vocabulary: an alias (`comp`, `ride`, `voice`: engine/eqmaps.json
        `_role_aliases`) reads as its role; `role(t)` keeps the declared name."""
        def f():
            import clarity as CL
            return CL.role_vocabulary()[1]
        r = self.role(t)
        return self._once("role_aliases", f).get(r, r)

    def is_drum(self, t):
        import studio as ST
        return self.inst_type(t) in ST.DRUM_TYPES

    def tracks_with(self, roles):
        roles = set(roles)
        return [t for t in self.tracks if self.role(t) in roles or self.canon_role(t) in roles]

    def lead_tracks(self):
        L = self.tracks_with(LY.LEAD_ROLES)
        if L:
            return L
        mel = set()
        for p in (self.layer("melody").get("patterns") or {}).values():
            mel |= {k for k in p if k not in LY.PATTERN_META and not k.startswith("_")}
        return [t for t in self.tracks if t in mel]

    def bass_tracks(self):
        return [t for t in self.tracks if self.canon_role(t) in LY.BASS_ROLES or
                (not self.tracks[t].get("role") and self.inst_type(t) in LY.BASS_TYPES)]

    def chord_tracks(self):
        """Tracks that play chord parts (comp, keys, guitar, pad...)."""
        out = []
        for p in (self.P or {}).get("patterns", {}).values():
            for t, part in p.items():
                if isinstance(part, dict) and "chords" in part and t not in out:
                    out.append(t)
        for t in self.tracks:
            if self.canon_role(t) in ("keys", "pad", "guitar", "support") and t not in out:
                out.append(t)
        return [t for t in out if t not in self.bass_tracks()]

    def pending_plays(self, section):
        """Patterns form's section plays that no layer defines yet (dropped from the merged arrangement)."""
        for s in self.layer("form").get("arrangement") or []:
            if s.get("name") == section:
                return [p for p in s.get("play") or [] if self.pattern_layer(p) is None]
        return []

    def unwritten_band(self):
        """The units that still have to write the band (v2/workflow.py unwritten_band); [] without a workflow."""
        from v2 import session as SS, workflow as W
        wf = self.wf
        if not wf:
            return []
        ly = {k: self.layer(k) for k in W.BAND_STEPS}
        if not W.unwritten_band(wf, ly):        # written: the state is not read, so the result does not depend on it
            return []
        st = self.state
        return W.unwritten_band(wf, ly, SS.passed_units(st) if st.get("steps_run") else ())

    def track_layers(self, section):
        """{track: {layers}}: which layers wrote what each track plays in a section of the merged arrangement."""
        out = {}
        for s in (self.P or {}).get("arrangement") or []:
            if s.get("name") != section:
                continue
            for pn in s.get("play") or []:
                for t in ((self.P or {}).get("patterns") or {}).get(pn) or {}:
                    if t != "bars":
                        out.setdefault(t, set()).add(self.pattern_layer(pn))
        return out

    def pattern_layer(self, pname):
        for ly in LY.PATTERN_LAYERS:
            if pname in (self.layer(ly).get("patterns") or {}):
                return ly
        return None

    # ---------------------------------------------------------------- schedules
    def _variant(self, P, kind):
        Q = copy.deepcopy(P)
        if kind == "perf":
            return Q
        for tr in Q.get("tracks", {}).values():
            for k in ("humanize", "vel_jitter", "humanize_ms"):
                tr.pop(k, None)
            tr["humanize_ms"] = 0
            tr["vel_jitter"] = 0.0
            tr["legato"] = 1.0
            if kind == "written":
                for k in ("swing", "swing8", "push_ms"):
                    tr.pop(k, None)
        if kind == "written":
            Q["swing"] = 0.5
            for s in Q.get("arrangement", []):
                s.pop("bpm", None)
        return Q

    def schedule(self, kind="written", P=None):
        """{events, holds, sections, total, bpm, six} for a variant of the merged project (or of P)."""
        key = ("sched", kind) if P is None else None

        def f():
            import studio as ST
            Q = self._variant(P if P is not None else self.P, kind)
            if not Q or not Q.get("arrangement"):
                return None
            import io
            import contextlib
            with contextlib.redirect_stdout(io.StringIO()):
                Q2, hand, (ev, holds, secs, total) = ST.performed(Q)
            return {"events": ev, "holds": holds, "sections": secs, "total": total, "bpm": Q2["bpm"],
                    "six": 60.0 / Q2["bpm"] / 4, "P": Q2}
        if key is None:
            return f()
        return self._once(key, f)

    def sections(self):
        s = self.schedule("written")
        return s["sections"] if s else []

    def section_of16(self, pos16):
        for s in self.sections():
            if (s["bar0"] - 1) * 16 <= pos16 + 1e-6 < (s["bar0"] - 1 + s["bars"]) * 16:
                return s
        return None

    def notes(self, kind="written", tracks=None):
        """[{t, pos16, dur16, midi, vel, track, sec, bar, art, glide, i}] of pitched events, by onset; drums as
        midi None. pos16 is exact only for the written schedule (no tempo map)."""
        def f():
            s = self.schedule(kind)
            if not s:
                return []
            out = []
            for tn, evs in s["events"].items():
                for i, e in enumerate(evs):
                    p16 = e["t"] / s["six"]
                    out.append({"t": e["t"], "pos16": p16, "dur16": e.get("dur", 0) / s["six"],
                                "midi": e.get("midi"), "vel": e.get("vel"), "track": tn, "art": e.get("art"),
                                "glide": e.get("glide"), "i": i, "bar": int(np.floor(p16 / 16 + 1e-6))})
            out.sort(key=lambda n: (n["t"], n["midi"] or 0))
            secs = s["sections"]
            for n in out:
                n["sec"] = next((x["name"] for x in secs if x["start"] - 1e-6 <= n["t"] < x["end"] - 1e-6),
                                secs[-1]["name"] if secs else None)
            return out
        allv = self._once(("notes", kind), f)
        if tracks is None:
            return allv
        tracks = set(tracks)
        return [n for n in allv if n["track"] in tracks]

    def pattern_notes(self, pname, tracks=None):
        """The written notes of one pattern played alone (for steps before Form: melody, harmony)."""
        def f():
            P = self.P
            if not P or pname not in P.get("patterns", {}):
                return []
            Q = copy.deepcopy(P)
            bars = int(np.ceil(Q["patterns"][pname].get("bars", 1)))
            Q["arrangement"] = [{"name": pname, "bars": bars, "play": [pname]}]
            s = self.schedule("written", P=Q)
            if not s:
                return []
            out = []
            for tn, evs in s["events"].items():
                for i, e in enumerate(evs):
                    p16 = e["t"] / s["six"]
                    out.append({"t": e["t"], "pos16": p16, "dur16": e.get("dur", 0) / s["six"], "midi": e.get("midi"),
                                "vel": e.get("vel"), "track": tn, "art": e.get("art"), "glide": e.get("glide"),
                                "i": i, "bar": int(np.floor(p16 / 16 + 1e-6)), "sec": pname})
            out.sort(key=lambda n: (n["t"], n["midi"] or 0))
            return out
        allv = self._once(("pnotes", pname), f)
        return allv if tracks is None else [n for n in allv if n["track"] in set(tracks)]

    def matched(self, tracks=None, ref="nominal"):
        """[(performed event, reference event, track)] for timing and velocity comparisons."""
        def f():
            a, b = self.schedule("perf"), self.schedule(ref)
            if not a or not b:
                return []
            out = []
            for tn in a["events"]:
                pa, pb = a["events"][tn], b["events"].get(tn, [])
                if not pa or not pb:
                    continue
                if len(pa) == len(pb):
                    out += [(x, y, tn) for x, y in zip(pa, pb)]
                else:
                    tb = np.array([y["t"] for y in pb])
                    for x in pa:
                        out.append((x, pb[int(np.argmin(np.abs(tb - x["t"])))], tn))
            return out
        allv = self._once(("matched", ref), f)
        return allv if tracks is None else [m for m in allv if m[2] in set(tracks)]

    # ---------------------------------------------------------------- harmony
    def charts(self):
        return self.layer("harmony").get("charts") or {}

    def chart_tokens(self, name):
        """[(start16, len16, sym, index)] of a chart (rests skipped, index counts every token)."""
        out, pos = [], 0.0
        for i, tok in enumerate(str(self.charts().get(name, "")).split()):
            sym, ln = (tok.rsplit(":", 1) + ["16"])[:2] if ":" in tok else (tok, "16")
            try:
                ln = float(ln)
            except ValueError:
                ln = 16.0
            if sym not in ("-", "N.C."):
                out.append((pos, ln, sym, i))
            pos += ln
        return out

    def chart_len16(self, name):
        tot = 0.0
        for tok in str(self.charts().get(name, "")).split():
            try:
                tot += float(tok.rsplit(":", 1)[1]) if ":" in tok else 16.0
            except ValueError:
                tot += 16.0
        return tot

    def _raw_pattern(self, pname):
        ly = self.pattern_layer(pname)
        return (self.layer(ly).get("patterns") or {}).get(pname) if ly else None

    def chord_timeline(self):
        """[{s, e, sym, root, ivs, bass, chart, i, sec}] over the arrangement (16ths from the top), from the first
        chord part each section plays (charts referenced with @name keep their chart and index; inline chord
        strings have chart None). Sections with no chord part fall back to form.marks.sections[name].chart, or its
        `charts`, a list played one after the other. A chart split over consecutive sections goes on where the section
        before left it when the rest of it holds the whole section (036: a 4-bar ending over a 2-bar turn and a 2-bar
        held chord); a section longer than that rest starts the chart again. `chart_bar` (from 1) says where a section
        starts its chart."""
        def f():
            from hand import parse_chord
            secs = self.sections()
            arr = {a["name"]: a for a in (self.P or {}).get("arrangement", [])}
            fm = self.marks("form").get("sections") or {}
            out = []
            cover = {}   # chorus n -> letters covered so far (a chorus split into named parts)
            left = None  # (the charts the section before was marked with, the 16th it left them at)
            for s in secs:
                a0 = (s["bar0"] - 1) * 16.0
                end = a0 + s["bars"] * 16.0
                src = None
                for pn in (arr.get(s["name"]) or {}).get("play", []):
                    raw = self._raw_pattern(pn) or {}
                    for t, part in raw.items():
                        if isinstance(part, dict) and "chords" in part:
                            src = (raw.get("bars", 1), part["chords"])
                            break
                    if src:
                        break
                before, left, off = left, None, 0.0
                chs = self.marked_charts(s["name"]) if not src else []
                if chs:
                    ln = sum(self.chart_len16(ch) for ch in chs)
                    src = (ln / 16.0, " ".join("@" + ch for ch in chs))
                    cb = fm[s["name"]].get("chart_bar")
                    if isinstance(cb, (int, float)):
                        off = (cb - 1) * 16.0 % max(ln, 1e-6)
                    elif before and before[0] == chs and before[1] + s["bars"] * 16.0 <= ln + 1e-6:
                        off = before[1]
                    left = (chs, (off + s["bars"] * 16.0) % max(ln, 1e-6))
                if not src:
                    src = self._chorus_src(s, fm, cover)
                if not src and s["name"] in self.charts():   # a section named like a chart (intro, tag) that it fits
                    ln = self.chart_len16(s["name"])
                    if ln and abs((s["bars"] * 16.0 / ln) % 1) < 1e-6:
                        src = (ln / 16.0, "@" + s["name"])
                if not src:
                    continue
                bars, chords = src
                toks = []
                for tok in str(chords).split():
                    if tok.startswith("@"):
                        nm = tok[1:]
                        pos = 0.0
                        for j, t2 in enumerate(str(self.charts().get(nm, "")).split()):
                            sym, ln = (t2.rsplit(":", 1)) if ":" in t2 else (t2, "16")
                            toks.append((sym, float(ln), nm, j))
                    else:
                        sym, ln = tok.rsplit(":", 1) if ":" in tok else (tok, "16")
                        toks.append((sym, float(ln), None, None))
                plen = max(sum(t[1] for t in toks), 1e-6)
                rep0 = a0 - off
                while rep0 < end - 1e-6:
                    pos = rep0
                    for sym, ln, nm, j in toks:
                        if pos >= end - 1e-6:
                            break
                        if sym not in ("-", "N.C.") and pos + ln > a0 + 1e-6:
                            try:
                                r, ivs, bpc = parse_chord(sym)
                            except Exception:
                                r, ivs, bpc = None, [], None
                            out.append({"s": max(pos, a0), "e": min(pos + ln, end), "sym": sym, "root": r,
                                        "ivs": list(ivs),
                                        "bass": bpc, "chart": nm, "i": j, "sec": s["name"]})
                        pos += ln
                    rep0 += max(bars * 16.0, plen)
            return out
        return self._once("ctl", f)

    def marked_charts(self, sec):
        """The harmony charts form.marks.sections[sec] names: its `chart`, else its `charts` when all of them exist."""
        m = (self.marks("form").get("sections") or {}).get(sec) or {}
        if m.get("chart") in self.charts():
            return [m["chart"]]
        chs = m.get("charts")
        ok = isinstance(chs, list) and chs and all(isinstance(c, str) and c in self.charts() for c in chs)
        return list(chs) if ok else []

    def _chorus_src(self, s, fm, cover):
        """A section mapped only by its chorus letters (form.marks.sections[name].chorus {n, covers}) plays the charts
        of harmony.marks.chorus_form for those letters: "AABA" all four, a split chorus's "B" the chart at its place."""
        cf = self.marks("harmony").get("chorus_form")
        sec = fm.get(s["name"]) or {}
        c = sec.get("chorus")
        if not isinstance(cf, dict) or not isinstance(c, dict) or not c.get("covers"):
            return None
        letters, charts, cov = str(cf.get("form") or ""), list(cf.get("charts") or []), str(c["covers"])
        if len(charts) != len(letters) or any(ch not in self.charts() for ch in charts):
            return None
        done = cover.get(c.get("n"), "")
        if letters[len(done):len(done) + len(cov)] == cov:
            at = len(done)
        elif letters.endswith(cov):
            at = len(letters) - len(cov)
        elif letters.startswith(cov):
            at = 0
        else:
            return None
        cover[c.get("n")] = letters[:at + len(cov)]
        use = charts[at:at + len(cov)]
        return (sum(self.chart_len16(ch) for ch in use) / 16.0, " ".join("@" + ch for ch in use))

    def chart_timeline(self, name):
        """The chord timeline of one chart from 0 (for checks before Form)."""
        from hand import parse_chord
        out = []
        for s, ln, sym, i in self.chart_tokens(name):
            try:
                r, ivs, bpc = parse_chord(sym)
            except Exception:
                r, ivs, bpc = None, [], None
            out.append({"s": s, "e": s + ln, "sym": sym, "root": r, "ivs": list(ivs), "bass": bpc, "chart": name,
                        "i": i, "sec": name})
        return out

    @staticmethod
    def chord_at(tl, pos16):
        for c in tl:
            if c["s"] - 1e-6 <= pos16 < c["e"] - 1e-6:
                return c
        return None

    def drone_pcs(self, sec=None):
        """Pitch classes a section's declared drone allows (form.marks.sections[sec].drone: a key/mode string, a
        note, or True for the section's key): the mode's scale."""
        fm = (self.marks("form").get("sections") or {}).get(sec) or {}
        d = fm.get("drone")
        if not d:
            return None
        k = d if isinstance(d, str) else self.section_key(sec)
        pk = parse_key(k)
        if pk and pk[2]:
            return set(pk[2])
        p = pc_of(k) if isinstance(k, str) else None
        return {p} if p is not None else None

    def section_key(self, sec=None):
        hs = (self.marks("harmony").get("sections") or {})
        fm = (self.marks("form").get("sections") or {}).get(sec) or {}
        ch = fm.get("chart")
        if ch and (hs.get(ch) or {}).get("key"):
            d = hs[ch]
            return f"{d['key']} {d.get('mode', '')}".strip()
        return (self.P or {}).get("key") or (self.layer("brief").get("proposed") or {}).get("key")

    def declared_mode(self):
        """(tonic, mode, scale pcs) of the melody's declared mode (melody.marks.mode), else the key."""
        m = self.marks("melody").get("mode")
        if isinstance(m, dict):
            sc = m.get("scale")
            t = pc_of(m.get("centre") or m.get("center") or m.get("tonic") or "")
            if isinstance(sc, list) and t is not None:
                pcs = sorted({(t + int(x)) % 12 for x in sc} | {(t + int(x)) % 12 for x in m.get("mobile", [])})
                return (t, "declared", pcs)
            k = f"{m.get('centre') or m.get('tonic') or ''} {sc or ''}".strip()
            pk = parse_key(k)
            if pk and pk[2]:
                mob = {(pk[0] + int(x)) % 12 for x in m.get("mobile", [])}
                return (pk[0], pk[1], sorted(set(pk[2]) | mob))
        if isinstance(m, str):
            pk = parse_key(m)
            if pk and pk[2]:
                return pk
        pk = parse_key(self.section_key())
        return pk if pk and pk[2] else None

    # ---------------------------------------------------------------- lines
    def lead_lines(self, tracks=None, kind="written"):
        """[{name, notes, tl}]: the lead's notes per section (with the arrangement) or per melody pattern (before
        Form, aligned to a chart by melody.marks.on {pattern: chart}); tl is the chord timeline (or None)."""
        tracks = tracks or self.lead_tracks()
        if self.sections():
            ns = [n for n in self.notes(kind, tracks) if n["midi"] is not None]
            tl = self.chord_timeline()
            out = []
            for s in self.sections():
                sn = [n for n in ns if n["sec"] == s["name"]]
                if sn:
                    out.append({"name": s["name"], "notes": sn, "tl": tl, "bar0": s["bar0"], "bars": s["bars"]})
            return out
        out = []
        on = self.marks("melody").get("on") or {}
        for pn, p in (self.layer("melody").get("patterns") or {}).items():
            if not any(t in p for t in tracks):
                continue
            ns = [n for n in self.pattern_notes(pn, tracks) if n["midi"] is not None]
            tl = self.chart_timeline(on[pn]) if on.get(pn) in self.charts() else None
            out.append({"name": pn, "notes": ns, "tl": tl, "bar0": 1, "bars": int(np.ceil(p.get("bars", 1)))})
        return out

    # ---------------------------------------------------------------- renders
    def renders_dir(self):
        self.dep("renders")
        return os.path.join(self.sdir or "", "renders")

    @property
    def render(self):
        """The newest renders/vNNN whose project file equals the merged layers (patterns, arrangement, bpm, and the
        tracks' keys as a subset): {ver, wav, premaster, meta, project, master_report} or None."""
        return self._once("render", lambda: next(
            (r for r in self.matching_renders() if os.path.exists(r["wav"]) and os.path.exists(r["meta"])), None))

    def matching_renders(self):
        """Every render of these layers, newest first, as `render` gives them, whether or not its WAV is still there."""
        P = self.P
        if P and self.sdir:
            for pj in sorted(glob.glob(os.path.join(self.renders_dir(), "v[0-9][0-9][0-9].project.json")),
                             reverse=True):
                try:
                    R = json.load(open(pj))
                except Exception:
                    continue
                if not _same_project(P, R):
                    continue
                ver = os.path.basename(pj).split(".")[0]
                d = os.path.dirname(pj)
                r = {"ver": ver, "wav": os.path.join(d, ver + ".wav"), "premaster": os.path.join(d, ver + ".premaster.wav"),
                     "meta": os.path.join(d, ver + ".meta.json"), "project": pj}
                mr = os.path.join(d, ver + ".master.report.json")
                r["master_report"] = mr if os.path.exists(mr) else None
                yield r

    def master_report(self):
        r = self.render
        if r and r.get("master_report"):
            return json.load(open(r["master_report"]))
        return None

    def meta(self):
        r = self.render
        return self._once("meta", lambda: json.load(open(r["meta"]))) if r else None

    def listen_job(self, mode, wav=None, extra=()):
        """(tag, out dir, command, identity) of one `studio.py listen --<mode>` on the current render, or None without
        one. The folder is named by the render's number, so the identity (render_identity: its files' sizes and
        modification times) is stamped in the run's done.json and checked on read: a run measured on another render
        under the same number (one deleted and rendered again) is a miss, never reused."""
        r = self.render
        if not r:
            return None
        wav = wav or r["wav"]
        st = self.listen_strand() if mode in ("clarity", "phone") else None
        if st:   # the strand's target curve (033 G3); in the tag too, so a run on the genre's own target is not reused
            extra = tuple(extra) + ("--strand", st)
        ex = "".join(x.strip("-") for x in extra)
        if len(ex) > 80:   # a long argument (a track list): the folder takes its digest
            import hashlib
            ex = hashlib.sha1(ex.encode()).hexdigest()[:16]
        tag = mode + ("_" + os.path.basename(wav).split(".", 1)[1].replace(".", "_") if wav != r["wav"] else "") + ex
        out = os.path.join(self.sdir, ".v2", "checks", r["ver"], tag)
        args = [sys.executable, os.path.join(ENGINE, "studio.py"), "listen", "--wav", wav]
        args += [f"--{m}" for m in mode.split("+")] + list(extra)
        if self.engine_genre and mode in ("clarity", "phone"):
            args += ["--genre", self.engine_genre]
        return tag, out, args, render_identity(r, wav)

    def listen_strand(self):
        """The strand whose target the ears compare with (listen --clarity, --phone): master.release's (or, before
        the master step, mix.marks.release's; null there is the genre's own row), else brief.strand, when the engine genre's master has it (as music.release_settings picks it for the master's
        checks), else None."""
        if not self.engine_genre:
            return None
        import master as MA
        from .music import release_choice
        g, st, _rel = release_choice(self)
        if g != self.engine_genre:
            return None
        return st if st and st in MA.strands(self.engine_genre) else None

    def listen(self, mode, wav=None, extra=()):
        """Run one `studio.py listen --<mode>` on the current render (cached in .v2/checks/<ver>/<mode>/, valid only
        for the render it measured: listen_job) and return its JSON outputs keyed by file ({"ride": ..., "seams": ...,
        "coherence": ..., "clarity": ...}) and "_stdout"."""
        job = self.listen_job(mode, wav, extra)
        if job is None:
            return None
        tag, out, args, ident = job
        self.dep("listen", tag)
        key = ("listen", tag)
        if key in self.c:
            return self.c[key]
        run_listen(out, args, ident=ident)
        done = os.path.join(out, "done.json")
        d = json.load(open(done))
        res = {"_stdout": d["stdout"], "_rc": d["rc"], "_stderr": d["stderr"], "_dir": out}
        if d["rc"] == 0 and d.get("render") == ident:
            for fn in ("ride.json", "seams.json", "coherence.json", "clarity.json", "intonation.json"):
                jp = os.path.join(out, fn)
                if os.path.exists(jp):
                    res[fn.split(".")[0]] = json.load(open(jp))
        elif d["rc"] == 0:      # another render's run (the render was replaced while it listened): read nothing
            res["_rc"], res["_stderr"] = -1, "the render changed while it was measured: run the checks again"
        self.c[key] = res
        return res


def _stat(p):
    try:
        st = os.stat(p)
        return [st.st_size, st.st_mtime_ns]
    except OSError:
        return None


def render_identity(r, wav=None):
    """What a render's derived outputs (listen runs, trial masters) are valid for: its number and the size and
    modification time (ns) of its wav, premaster, meta and project files, plus the listened file's when it is another
    one. A render deleted and rendered again under the same number has new files, so another identity; an untouched
    render keeps its identity, so its outputs stay hits. The check result cache values a render the same way
    (cache.py _value "render")."""
    ident = [r["ver"]] + [_stat(r[k]) for k in ("wav", "premaster", "meta", "project")]
    if wav and wav != r["wav"]:
        ident.append([os.path.basename(wav), _stat(wav)])
    return ident


def listen_current(out, ident):
    """Whether the listen run in `out` is a good one (rc 0) measured on the render with this identity."""
    try:
        with open(os.path.join(out, "done.json")) as f:
            d = json.load(f)
    except (OSError, ValueError):
        return False
    return d.get("rc") == 0 and d.get("render") == ident


# A listen or trial master a unit run started ahead (engine/checks/__init__.py `prefetch`) and a check asking for the
# same output meet here: the check waits for the run in flight instead of starting a second one, then reads its files.
_INFLIGHT, _INFLIGHT_LOCK = {}, threading.Lock()


def disk_once(path, fn):
    """fn() (which writes `path`) run by one caller at a time per path: a caller that finds a run in flight waits for
    it to end; fn itself checks whether `path` is already there."""
    with _INFLIGHT_LOCK:
        ev = _INFLIGHT.get(path)
        owner = ev is None
        if owner:
            ev = _INFLIGHT[path] = threading.Event()
    if not owner:
        ev.wait()
        return
    try:
        fn()
    finally:
        with _INFLIGHT_LOCK:
            _INFLIGHT.pop(path, None)
        ev.set()


def run_listen(out, args, started=None, ident=None):
    """The listen run behind Ctx.listen: done.json in `out` (its exit code, output and the identity of the render it
    measured), unless a good one for this render is there. A run stamped with another identity (the version was
    deleted and rendered again) is a miss: the folder is emptied, so none of its files survive, and the listen runs
    again. With `ident` None any good run is accepted. `started` (optional) is called once the listen process runs
    (or at once when there is nothing to run)."""
    done = os.path.join(out, "done.json")

    def go():
        if os.path.exists(done) and _cached_rc(done) == 0 and (ident is None or listen_current(out, ident)):
            return                                    # a failed run is retried: a crash, or an engine fix since
        if os.path.isdir(out):                        # another render's (or a failed run's) outputs
            shutil.rmtree(out, ignore_errors=True)
        os.makedirs(out, exist_ok=True)
        if os.environ.get("SPECTRE_CHECKS_NO_WAIT") != "1":
            subprocess.run(["bash", os.path.join(REPO, "tools", "remix", "waitfree.sh"), "render"],
                           check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        p = subprocess.Popen(args, env=dict(os.environ, BEAT_DIR=out, MPLBACKEND="Agg"), cwd=out,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if started:
            started()
        so, se = p.communicate()
        rec = {"rc": p.returncode, "stdout": so[-20000:], "stderr": se[-4000:]}
        if ident is not None:
            rec["render"] = ident
        tmp = f"{done}.{os.getpid()}.tmp"
        with open(tmp, "w") as f:
            json.dump(rec, f)
        os.replace(tmp, done)
    try:
        disk_once(done, go)
    finally:
        if started:
            started()


def _cached_rc(done):
    try:
        return json.load(open(done)).get("rc")
    except (OSError, ValueError):
        return None


MIX_KEYS = {k for k, ly in LY.TRACK.items() if ly == "mix"} - {"mute"}   # mute: the merge sets it on a guide too


def _same_project(P, R):
    if P.get("bpm") != R.get("bpm") or P.get("patterns") != R.get("patterns"):
        return False
    if [{k: v for k, v in a.items()} for a in P.get("arrangement", [])] != R.get("arrangement"):
        return False
    for t, tr in P.get("tracks", {}).items():
        rt = R.get("tracks", {}).get(t)
        if rt is None:
            return False
        for k, v in tr.items():
            if k in rt and rt[k] != v:
                return False
            if k not in rt and k in MIX_KEYS and v:     # a render from before the mix set this key is another mix
                return False
    return True
