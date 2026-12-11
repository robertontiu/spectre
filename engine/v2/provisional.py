"""The provisional arrangement (031 retro G4): before Form, a session has no arrangement, so its merged project plays
nothing, `tools/v2.py try` renders 0 s and every note-level check of Song, Palette, Groove and Parts skips ("no notes
yet", "no chord timeline", "no arrangement"). 031's agents built scratch sessions by hand to hear themselves.

While the form layer has no arrangement, `try` and `step-end` give the checks (and `try` the render) a provisional
form layer instead. It is merged, rendered and checked like Form's own, and NEVER written to project/form.json:
the layers on disk stay as they are; only the merged project (and so the render's project file) carries it.

Where it comes from, first match:
  1. `--arrangement FILE` (try or step-end): a JSON list of sections [{"name", "bars", "play": [patterns],
     "chart"?}], or a form-layer-shaped object {"arrangement": [...], "marks": {...}}. "chart" names the harmony
     chart a section plays (moved into marks.sections[name].chart, where the chord timeline reads it). `try` keeps
     the file for the open step's run (.v2/provisional/<unit>.json), so its step-end uses the same one.
  2. the file a `try --arrangement` of this same run kept.
  3. harmony.marks.form_sketch (or melody's: [{"form", "bars", "name"?, "chart"?}] or [[form, bars]]) plus the
     pattern-per-section maps the steps write in their own layer's marks: `marks.sketch_play` {section: [patterns]}
     (in melody, groove, parts, ...; every layer's map is joined, in layer order). A sketch section is named by its
     "name", else by its form, numbered from its second appearance (verse, chorus, verse2, chorus2, ...); its chart
     is its "chart", else the chart named like its form, else the first chart whose harmony.marks.sections entry has
     that form. Built only when at least one layer has a sketch_play map.

Patterns a section names that no layer defines are left out (noted). With Form's arrangement present nothing here
applies, and an --arrangement is refused.

Audition patterns (retro 032 G1): a step that runs before any note-writing step (Palette in game_loop: B, P, Song)
has no pattern to play, so its audio checks skipped ("no notes yet") and its agent built a scratch project by hand.
While NO layer defines a pattern, the --arrangement file may carry its own: {"arrangement": [...], "patterns":
{name: {"bars": n, "<track>": "<notes>"}}}. They are written to no layer: the provisional form keeps them under
`_audition` (a comment key the merge ignores), and `apply` lends them to the merged layers only (a pattern playing a
bass track to performance, whose solos may play the bass; any other to melody), so the render and the step's checks
hear them, and step-end checks the same audition the run's try kept. Refused once any layer has written a pattern:
the layers' own notes are the audition from then on.

  form_empty(layers)                       True while the form layer has no arrangement
  from_file(path) / from_marks(layers)     a provisional form layer (or None from marks) and notes
  resolve(sdir, cur, layers, path=None, keep=False)
                                           {"form", "source", "notes"} or None
  apply(layers, form)                      the layers with the provisional form in place (a copy)
  project_file(sdir, layers, wf)           merges them and writes .v2/provisional/project.json (what `try` renders)
  keep_with_try(sdir, unit, n, r)          a copy beside try n's layers (provisional-form.json)
  line(r)                                  the one-line readout
"""
import copy
import json
import os

from . import layers as LY

MARK = "sketch_play"


class ProvisionalError(LY.LayerError):
    """A provisional arrangement that cannot be used (reported like a layer error)."""


def form_empty(layers):
    return not (layers.get("form") or {}).get("arrangement")


def _dir(sdir):
    return os.path.join(sdir, ".v2", "provisional")


AUDITION = "_audition"


def _audition(pats, src):
    """The audition patterns of a file, checked for shape (their tracks are checked against palette by the merge)."""
    if not isinstance(pats, dict) or not pats:
        raise ProvisionalError(f"{src}: \"patterns\" is an object {{name: {{\"bars\": n, \"<track>\": notes}}}}")
    for n, pat in pats.items():
        if not isinstance(pat, dict) or not any(k not in LY.PATTERN_META and not k.startswith("_") for k in pat):
            raise ProvisionalError(f"{src}: audition pattern '{n}' must be an object with at least one track")
    return copy.deepcopy(pats)


def _normal(doc, src):
    """A form layer from a file's content: a section list or a form-layer object; "chart" keys move to marks; a
    file's audition "patterns" go under AUDITION."""
    if isinstance(doc, list):
        doc = {"arrangement": doc}
    aud = _audition(doc["patterns"], src) if isinstance(doc, dict) and "patterns" in doc else None
    if not isinstance(doc, dict) or not isinstance(doc.get("arrangement"), list) or not doc["arrangement"]:
        raise ProvisionalError(f"{src}: a provisional arrangement is a list of sections [{{name, bars, play}}] "
                               "or {\"arrangement\": [...]}")
    form = {"arrangement": [], "marks": copy.deepcopy(doc.get("marks") or {})}
    secs = form["marks"].setdefault("sections", {})
    for i, s in enumerate(doc["arrangement"]):
        if not isinstance(s, dict):
            raise ProvisionalError(f"{src}: section {i} must be an object")
        s = dict(s)
        ch = s.pop("chart", None)
        if isinstance(s.get("play"), str):
            s["play"] = s["play"].split()
        if ch:
            secs.setdefault(str(s.get("name")), {}).setdefault("chart", ch)
        form["arrangement"].append(s)
    errs = LY.validate_layer("form", form)
    if errs:
        raise ProvisionalError(f"{src}: " + "; ".join(errs))
    if aud:
        form[AUDITION] = aud
    return form


def from_file(path):
    try:
        with open(path) as f:
            doc = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        raise ProvisionalError(f"--arrangement {path}: {e}")
    return _normal(doc, path)


def _sketch(layers):
    for ly in ("harmony", "melody"):
        s = ((layers.get(ly) or {}).get("marks") or {}).get("form_sketch")
        if s:
            out = []
            for x in s:
                if isinstance(x, dict):
                    out.append(x)
                elif isinstance(x, (list, tuple)) and len(x) >= 2:
                    out.append({"form": x[0], "bars": x[1]})
            return out
    return None


def _chart_for(form, layers):
    h = layers.get("harmony") or {}
    charts = h.get("charts") or {}
    if form in charts:
        return form
    hs = (h.get("marks") or {}).get("sections") or {}
    return next((c for c in charts if isinstance(hs.get(c), dict) and hs[c].get("form") == form), None)


def sketch_names(layers):
    """[(name, form, bars, chart)] of harmony.marks.form_sketch, named as the sketch_play maps address them."""
    out, seen = [], {}
    for x in _sketch(layers) or []:
        f = str(x.get("form") or x.get("name") or "section")
        seen[f] = seen.get(f, 0) + 1
        nm = str(x.get("name") or (f if seen[f] == 1 else f"{f}{seen[f]}"))
        out.append((nm, f, x.get("bars"), x.get("chart") or _chart_for(f, layers)))
    return out


def defined_patterns(layers):
    return {p for ly in LY.PATTERN_LAYERS for p in ((layers.get(ly) or {}).get("patterns") or {})}


def from_marks(layers):
    """(form layer or None, notes): the sketch's sections, each playing what every layer's marks.sketch_play maps to
    it."""
    maps = [(ly, (layers.get(ly) or {}).get("marks", {}).get(MARK)) for ly in LY.LAYERS]
    maps = [(ly, m) for ly, m in maps if isinstance(m, dict) and m]
    if not maps:
        return None, []
    sk = sketch_names(layers)
    if not sk:
        raise ProvisionalError(f"marks.{MARK} is written ({', '.join(ly for ly, _ in maps)}) but there is no "
                               "harmony.marks.form_sketch to lay it on: Song writes the sketch, or pass "
                               "--arrangement FILE")
    names = {n for n, _, _, _ in sk}
    notes = []
    for ly, m in maps:
        bad = sorted(k for k in m if k not in names and not k.startswith("_"))
        if bad:
            notes.append(f"{ly}.marks.{MARK}: {', '.join(bad)} not a sketch section ({', '.join(n for n, *_ in sk)})")
    form = {"arrangement": [], "marks": {"sections": {}}}
    for nm, f, bars, ch in sk:
        play = []
        for ly, m in maps:
            v = m.get(nm) or []
            for p in ([v] if isinstance(v, str) else list(v)):
                if p not in play:
                    play.append(p)
        form["arrangement"].append({"name": nm, "bars": bars, "play": play})
        if ch:
            form["marks"]["sections"][nm] = {"chart": ch}
    return form, notes


def _drop_undefined(form, layers, notes):
    have = defined_patterns(layers)
    for s in form["arrangement"]:
        gone = [p for p in s.get("play") or [] if p not in have]
        if gone:
            s["play"] = [p for p in s["play"] if p in have]
            notes.append(f"section {s.get('name')}: {', '.join(gone)} left out (no layer defines it)")
    return form


def _kept(sdir, unit):
    return os.path.join(_dir(sdir), f"{unit}.json")


def resolve(sdir, cur, layers, path=None, keep=False):
    """The provisional arrangement for the open step `cur` ({"unit", "began"}), or None (Form's arrangement exists,
    or nothing to build one from). keep: a given file is kept for this run's step-end."""
    if not form_empty(layers):
        if path:
            raise ProvisionalError("the form layer has an arrangement: a provisional one is only for the steps "
                                   "before Form")
        return None
    unit, run = (cur or {}).get("unit"), (cur or {}).get("began")
    notes = []
    if path:
        form, source = from_file(path), f"file {path}"
        if form.get(AUDITION) and defined_patterns(layers):
            raise ProvisionalError(f"--arrangement {path}: audition \"patterns\" are only for a session whose layers "
                                   "define none yet; play the layers' own patterns ("
                                   + ", ".join(sorted(defined_patterns(layers))[:8]) + ")")
        if keep and sdir and unit:
            os.makedirs(_dir(sdir), exist_ok=True)
            with open(_kept(sdir, unit), "w") as f:
                json.dump({"run": run, "source": path, "form": form}, f, indent=1)
    else:
        form, source = None, None
        kp = _kept(sdir, unit) if sdir and unit else None
        if kp and os.path.exists(kp):
            with open(kp) as f:
                k = json.load(f)
            if k.get("run") == run:
                form, source = k["form"], f"file {k.get('source')} (kept by this run's try)"
        if form is None:
            form, notes = from_marks(layers)
            source = f"harmony.marks.form_sketch + marks.{MARK}"
        if form is None:
            return None
    base = copy.deepcopy(layers.get("form") or {})
    marks = base.get("marks") or {}
    for nm, sec in (form.get("marks") or {}).get("sections", {}).items():   # Form's own marks, if any, stay
        marks.setdefault("sections", {}).setdefault(nm, {})
        for k, v in sec.items():
            marks["sections"][nm].setdefault(k, v)
    for k, v in (form.get("marks") or {}).items():
        if k != "sections":
            marks.setdefault(k, v)
    base.update(arrangement=copy.deepcopy(form["arrangement"]), marks=marks)
    aud = form.get(AUDITION) if not defined_patterns(layers) else None
    if aud:
        base[AUDITION] = copy.deepcopy(aud)
        notes.append(f"audition patterns {', '.join(aud)}: written to no layer, rendered and checked only")
    _drop_undefined(base, apply(layers, base), notes)
    return {"form": base, "source": source, "notes": notes}


def apply(layers, form):
    """The layers with the provisional form in place (a copy); its audition patterns, if any, lent to melody (or to
    performance when they play a bass track), in the copy only."""
    out = dict(layers)
    form = dict(form)
    aud = form.pop(AUDITION, None)
    out["form"] = form
    if aud:
        pal = (layers.get("palette") or {})
        bt = LY.bass_tracks(pal)
        for ly in ("melody", "performance"):
            out[ly] = copy.deepcopy(layers.get(ly) or {})
        for n, pat in aud.items():
            ly = "performance" if any(t in bt for t in pat) else "melody"
            out[ly].setdefault("patterns", {})[n] = copy.deepcopy(pat)
        for ly in ("melody", "performance"):
            if not out[ly]:
                del out[ly]
    return out


def project_file(sdir, layers, wf):
    """Merge the layers (the provisional form in place) and write the project studio.py renders; its path."""
    from . import workflow as W
    P, _ = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    os.makedirs(_dir(sdir), exist_ok=True)
    p = os.path.join(_dir(sdir), "project.json")
    tmp = p + f".{os.getpid()}.tmp"
    with open(tmp, "w") as f:
        json.dump(P, f, indent=1)
    os.replace(tmp, p)
    return p


def keep_with_try(sdir, unit, n, r):
    from . import loop as LP
    d = os.path.join(LP.tries_dir(sdir, unit), str(n))
    if os.path.isdir(d):
        with open(os.path.join(d, "provisional-form.json"), "w") as f:
            json.dump(dict(r["form"], _source=r["source"]), f, indent=1)


def line(r):
    arr = r["form"]["arrangement"]
    bars = sum(float(s.get("bars") or 0) for s in arr)
    out = (f"provisional arrangement ({r['source']}): {len(arr)} sections, {bars:g} bars; rendered and checked, "
           "not written to the form layer")
    return out + "".join(f"\n  note: {n}" for n in r["notes"])
