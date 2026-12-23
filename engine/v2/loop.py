"""The step agent's iteration loop and the orchestrator's briefs (docs/v2/speed-plan.md "Fewer agent calls").

A try is one iteration of a step agent: render (whole, or some sections), the terse listen, the open step's checks
(the check cache makes the unchanged ones free hits), one compact readout. `tools/v2.py try` runs it; this module
keeps its record, so a step's state at any try can be rendered again later (to measure where the tries stopped
paying off: speed-plan "Turns drive everything else").

  <session>/.v2/tries/<unit>/<n>/            n counts on across the unit's runs and passes
      meta.json     {n, unit, pass, run (the step run's step-begin time), at, note, render, listen, results, base,
                     project (a digest of the whole project), reused (the render was not redone: nothing changed)}
      readout.txt   what `try` printed
      log.txt       the render's and listen's whole output
      layers/<layer>.json   the agent's own layers at this try (every layer for a unit that owns all)
  <session>/.v2/tries/<unit>/base-<run>/project/   the whole project at the run's first try (the other layers do not
                                                   change during a step: layer ownership)

  record_try(sdir, cur, note, render, listen_lines, results, log_text)   write try n+1, return its meta (with
                                    `readout`, the compact text, and `previous`, the run's previous try)
  readout(meta, prev)               the compact text: render id, listen lines, the checks that are not pass, and
                                    what moved against the previous try of the run
  list_tries(sdir, unit=None)       the tries' metas, oldest first
  project_digest(sdir)              a digest of the project's layer files (what a render reads of the session: no
                                    layer's marks, and of the master layer only its `master` key)
  unchanged_since(sdir, digest, sections)   the meta of the latest try that rendered, when it rendered this same
                                    project (same digest, same sections), else None: `try` then reuses its render
                                    unless --force
  older_master(sdir, ver)           a line when master.json was written after the version's master report, else None
  try_project(sdir, unit, n, out)   a whole project folder for try n (base + its layers): `studio.py render <out>`
                                    renders the step's state at that try
  latest_readout(sdir, unit=None)   (text, meta) of the latest try (the unit's, else any), or (None, None)
  parse_listen(text)                the lines of a render + terse listen output worth keeping

  brief(sdir, action=None)          the filled prompt template for what `next` says runs now (step, review,
                                    holistic, resolver, retro, retro check): {action, unit, model, template, text,
                                    begin, end, then}; None when the action has no agent (finish_step, done, ...)
"""
import datetime
import hashlib
import json
import os
import re
import shutil

from . import REPO
from . import library as LIB

LISTEN_KEEP = ("rendered ", "EAR:", "sections LUFS:", "WARN:", "changed since step-begin:")
RESULT_KEYS = ("id", "result", "value", "threshold", "severity", "message")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def tries_dir(sdir, unit=None):
    d = os.path.join(sdir, ".v2", "tries")
    return os.path.join(d, unit) if unit else d


def _own(cur):
    return LIB.layers() if cur["layers"] == "all" else list(cur["layers"])


def parse_listen(text):
    out = []
    for line in (text or "").splitlines():
        s = line.strip()
        if s.startswith(LISTEN_KEEP):
            if s.startswith("EAR:"):   # the header without the file name and the estimates the agent rarely needs
                s = re.sub(r"\s+key~.*$", "", s)
            out.append(s)
    return out


def render_id(text):
    m = None
    for m in re.finditer(r"rendered (v\d+)\.wav", text or ""):
        pass
    return m.group(1) if m else None


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _lufs(lines):
    """{'integrated': x, section: x} from the EAR and sections LUFS lines."""
    out = {}
    for s in lines:
        m = re.search(r"integrated (-?[\d.]+) LUFS", s)
        if m:
            out["integrated"] = float(m.group(1))
        if s.startswith("sections LUFS:"):
            for name, v in re.findall(r"(\S+) (-?\d+\.\d)", s[len("sections LUFS:"):]):
                out[name] = float(v)
    return out


def _fmt(v):
    if isinstance(v, float):
        return f"{v:.3g}" if abs(v) < 1000 else f"{v:.0f}"
    s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
    return s if len(s) <= 40 else s[:37] + "..."


def readout(meta, prev=None):
    L = [f"try {meta['n']} ({meta['unit']}{', pass ' + str(meta['pass']) if meta.get('pass') else ''}): render "
         f"{meta.get('render') or 'none'}" + (f" [sections {', '.join(meta['sections'])}]" if meta.get("sections") else "")
         + (f"; note: {meta['note']}" if meta.get("note") else "")]
    L += [x for x in meta.get("listen") or [] if not x.startswith("rendered ")]
    res = meta.get("results") or []
    bad = [r for r in res if r["result"] in ("fail", "warn", "error")]
    count = {}
    for r in res:
        count[r["result"]] = count.get(r["result"], 0) + 1
    if res:
        L.append("checks: " + ", ".join(f"{count[k]} {k}" for k in ("pass", "fail", "warn", "error", "skip", "off") if k in count))
    for r in bad:
        if r["result"] == "error":
            L.append(f"  {r.get('message') or r['id']}")
            continue
        L.append(f"  {r['result'].upper()} [{r.get('severity')}] {r.get('message') or r['id']}")
    wait = [r["id"] for r in res if r["result"] == "skip" and "not run yet: " in str(r.get("message") or "")]
    if wait:
        L.append("  not run yet, they need the master (tools/v2.py master): " + ", ".join(wait))
    if prev:
        moved = []
        pv = {r["id"]: r for r in prev.get("results") or []}
        for r in res:
            p = pv.get(r["id"])
            if not p:
                continue
            if p["result"] != r["result"]:
                moved.append(f"{r['id']} {p['result']}->{r['result']}")
            elif r.get("value") != p.get("value") and r.get("value") is not None:
                a, b = _num(p.get("value")), _num(r.get("value"))
                d = f" ({b - a:+.3g})" if a is not None and b is not None else ""
                moved.append(f"{r['id']} {_fmt(p.get('value'))}->{_fmt(r.get('value'))}{d}")
        la, lb = _lufs(prev.get("listen") or []), _lufs(meta.get("listen") or [])
        lm = [f"{k} {la[k]:.1f}->{lb[k]:.1f}" for k in lb if k in la and abs(lb[k] - la[k]) >= 0.3]
        if lm:
            moved.append("LUFS " + ", ".join(lm))
        L.append(f"vs try {prev['n']}: " + ("; ".join(moved) if moved else "no check result or level moved"))
    return "\n".join(L)


def list_tries(sdir, unit=None):
    root = tries_dir(sdir)
    if not os.path.isdir(root):
        return []
    out = []
    for u in sorted(os.listdir(root)) if not unit else [unit]:
        d = os.path.join(root, u)
        if not os.path.isdir(d):
            continue
        for n in os.listdir(d):
            mp = os.path.join(d, n, "meta.json")
            if n.isdigit() and os.path.exists(mp):
                with open(mp) as f:
                    out.append(json.load(f))
    return sorted(out, key=lambda m: (m.get("at") or "", m["unit"], m["n"]))


def project_digest(sdir):
    proj = os.path.join(sdir, "project")
    h = hashlib.sha256()
    for f in sorted(os.listdir(proj)) if os.path.isdir(proj) else []:
        if f.endswith(".json"):
            with open(os.path.join(proj, f), "rb") as fh:
                data = fh.read()
            try:
                d = json.loads(data)
                d.pop("marks", None)                       # never rendered (layers.py), in any layer
                if f == "master.json":                     # the merge reads only its `master` key (layers.py)
                    d = {k: v for k, v in d.items() if k == "master"}
                data = json.dumps(d).encode() if d else None   # in file order: the order of the tracks counts
            except (ValueError, AttributeError):
                pass
            if data is not None:
                h.update(f.encode() + b"\0" + data + b"\0")
    return h.hexdigest()[:16]


def unchanged_since(sdir, digest, sections=None):
    m = next((m for m in reversed(list_tries(sdir)) if m.get("render")), None)   # past the --no-render tries
    if m and m.get("project") == digest and list(m.get("sections") or []) == list(sections or []):
        return m
    return None


def older_master(sdir, ver):
    rep = os.path.join(sdir, "renders", f"{ver}.master.report.json")
    ly = os.path.join(sdir, "project", "master.json")
    if ver and os.path.exists(rep) and os.path.exists(ly) and os.path.getmtime(ly) > os.path.getmtime(rep):
        return (f"note: master.json is newer than {ver}'s master report: if a release setting changed, run "
                "tools/v2.py master again (the master checks above read the old one)")
    return None


def _next_n(sdir, unit):
    d = tries_dir(sdir, unit)
    ns = [int(n) for n in os.listdir(d) if n.isdigit()] if os.path.isdir(d) else []
    return max(ns, default=0) + 1


def _base_name(run):
    return "base-" + re.sub(r"[^0-9A-Za-z]", "", run or "unknown")


def record_try(sdir, cur, note=None, render=None, listen_lines=None, results=None, log_text="", sections=None,
               project=None, reused=False):
    unit = cur["unit"]
    run = cur.get("began")
    prev = next((m for m in reversed(list_tries(sdir, unit)) if m.get("run") == run), None)
    n = _next_n(sdir, unit)
    d = os.path.join(tries_dir(sdir, unit), str(n))
    os.makedirs(os.path.join(d, "layers"), exist_ok=True)
    proj = os.path.join(sdir, "project")
    base = _base_name(run)
    bdir = os.path.join(tries_dir(sdir, unit), base, "project")
    if not os.path.isdir(bdir):
        shutil.copytree(proj, bdir, ignore=shutil.ignore_patterns("*.tmp", "*.lock"))
    for ly in _own(cur):
        src = os.path.join(proj, f"{ly}.json")
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(d, "layers", f"{ly}.json"))
    meta = {"n": n, "unit": unit, "pass": cur.get("pass", 1), "run": run, "at": _now(), "note": note,
            "render": render, "sections": list(sections or []) or None, "listen": list(listen_lines or []),
            "results": [{k: r.get(k) for k in RESULT_KEYS} for r in results or []], "base": base,
            "project": project, "reused": bool(reused) or None}
    text = readout(meta, prev)
    with open(os.path.join(d, "meta.json"), "w") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False, default=str)
    with open(os.path.join(d, "readout.txt"), "w") as f:
        f.write(text + "\n")
    with open(os.path.join(d, "log.txt"), "w") as f:
        f.write(log_text or "")
    return dict(meta, readout=text, previous=prev["n"] if prev else None)


def try_project(sdir, unit, n, out):
    d = os.path.join(tries_dir(sdir, unit), str(n))
    mp = os.path.join(d, "meta.json")
    if not os.path.exists(mp):
        raise ValueError(f"no try {n} of '{unit}' (tools/v2.py tries <session> --unit {unit})")
    with open(mp) as f:
        meta = json.load(f)
    base = os.path.join(tries_dir(sdir, unit), meta["base"], "project")
    if os.path.exists(out) and os.listdir(out):
        raise ValueError(f"{out} exists and is not empty")
    shutil.copytree(base, out, dirs_exist_ok=True)
    for f in os.listdir(os.path.join(d, "layers")):
        shutil.copy2(os.path.join(d, "layers", f), os.path.join(out, f))
    return out


def latest_readout(sdir, unit=None):
    ms = list_tries(sdir, unit) if unit else []
    if not ms:
        ms = list_tries(sdir)
    if not ms:
        return None, None
    m = ms[-1]
    p = os.path.join(tries_dir(sdir, m["unit"]), str(m["n"]), "readout.txt")
    try:
        with open(p) as f:
            return f.read().strip(), m
    except OSError:
        return readout(m), m


# ---------------------------------------------------------------- briefs

TEMPLATES = {"step": "prompts/v2/step.md", "holistic": "prompts/v2/holistic.md", "review": "prompts/v2/reviewer.md",
             "resolve": "prompts/v2/resolver.md", "retro": "prompts/v2/retro.md",
             "retro_check": "prompts/v2/retro-check.md"}


def template_body(path):
    """The part of a template the agent gets: between the first `---` line (above it: notes for the orchestrator)
    and the end, the pack placeholder included."""
    with open(os.path.join(REPO, path)) as f:
        t = f.read()
    parts = re.split(r"\n---\n", t, maxsplit=1)
    return parts[1].lstrip("\n") if len(parts) == 2 else t


def fill(path, pack_md, fields):
    body = template_body(path)
    body = re.sub(r"\{PASTE:[^}]*\}", lambda _m: pack_md.rstrip("\n"), body, count=1)
    for k, v in fields.items():
        body = body.replace("{" + k + "}", str(v))
    return body


def brief(sdir, action=None):
    from . import packs as PK
    from . import queue as QU
    from . import session as SS
    from . import workflow as W
    nx = action or QU.next_action(sdir)
    act = nx["action"]
    st = SS.load_state(sdir)
    wf = SS.workflow_of(st)
    out = {"action": act, "unit": nx.get("unit"), "model": nx.get("model"), "begin": nx.get("begin"),
           "end": nx.get("end"), "then": nx.get("then"), "say": nx.get("say")}
    if act == "run_step":
        u = W.unit(wf, nx["unit"])
        if "holistic" in u["steps"]:
            p = PK.holistic_pack(sdir)
            md, tpl = PK.holistic_md(p, inline=True), TEMPLATES["holistic"]
        else:
            p = PK.step_pack(sdir, nx["unit"])
            md, tpl = PK.step_md(p, inline=True), TEMPLATES["step"]
        lys = "every layer" if u["layers"] == "all" else ", ".join(u["layers"])
        text = fill(tpl, md, {"UNIT": nx["unit"], "STEPS": " + ".join(u["steps"]), "GENRE": st["genre"],
                              "LAYERS": lys})
        out["model"] = out["model"] or p.get("model")
    elif act == "review":
        p = PK.review_pack(sdir, nx["unit"])
        tpl = TEMPLATES["review"]
        text = fill(tpl, PK.review_md(p, inline=True), {"ROUND": nx.get("round") or p["round"]})
    elif act == "resolve":
        p = PK.resolver_pack(sdir)
        tpl = TEMPLATES["resolve"]
        text = fill(tpl, PK.resolver_md(p, inline=True), {"INVOLVED": ", ".join(p["involved"])})
    elif act in ("retro", "retro_check"):
        from . import retro as RT
        if act == "retro":
            p = RT.retro_pack(sdir)
            md = RT.retro_md(p)
        else:
            p = RT.check_pack(sdir)
            md = RT.check_md(p)
        tpl = TEMPLATES[act]
        text = fill(tpl, md, {})
    else:
        return None
    out.update(template=tpl, text=text)
    return out


def brief_header(b):
    bits = [f"brief: {b['action']}" + (f" {b['unit']}" if b.get("unit") else ""), f"model: {b.get('model') or '-'}",
            f"template: {b['template']}"]
    lines = [" | ".join(bits)]
    for k in ("begin", "end", "then"):
        if b.get(k):
            lines.append(f"{k}: {b[k]}")
    lines.append("hand the sub-agent everything below the line")
    lines.append("=" * 72)
    return "\n".join(lines)

