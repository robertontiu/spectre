"""Where a track's production time goes: a timing log per session and the report built from it.

Every heavy operation appends one line to `<session>/.v2/times.jsonl` (never versioned; the session folder is not in
git): {"at", "kind", "secs", "unit", "pass", ...}. The unit and pass are the step open at the time (v2.json
`current`), or none between steps.

  kind      written by                                    extra keys
  render    engine/studio.py (direct or via tools/v2.py)  args
  listen    engine/studio.py                              args
  master    engine/studio.py                              args
  wait      tools/v2.py, waiting for a slot (waitfree.sh) slot
  cmd       tools/v2.py check / step-end / unit-checks /  cmd
            own-check (the whole command, checks included)
  check     engine/checks run_one / run_cached            id, cached
  try       tools/v2.py try (the whole iteration; its      n, render
            render, listen and checks ("cmd" try-checks)
            are logged apart, so a report counts tries
            without adding their time twice)

  log(sdir, kind, secs, **kw)   append one line; never raises (timing must not break a step)
  session_of(path)              the v2 session folder that holds `path` (it or a parent has v2.json), else None
  load(sdir)                    the log's entries
  report(sdir, pas=None)        per step run: its wall time (step-begin to the end of step-end), the step-end
                                share, the time in renders, listens, masters, check runs and waits, and the rest
                                (the agent thinking and its own scripts); the gaps between steps (reviews, the
                                orchestrator); the slowest checks. `tools/v2.py times <session>` prints it.
"""
import datetime
import json
import os
import time

LOG = os.path.join(".v2", "times.jsonl")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _t(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()


def session_of(path):
    if not path:
        return None
    p = os.path.abspath(path)
    if os.path.isfile(p):
        p = os.path.dirname(p)
    for _ in range(4):
        if os.path.isfile(os.path.join(p, "v2.json")):
            return p
        up = os.path.dirname(p)
        if up == p:
            break
        p = up
    return None


def log(sdir, kind, secs, **kw):
    try:
        if not sdir or not os.path.isfile(os.path.join(sdir, "v2.json")):
            return
        unit = pas = None
        try:
            with open(os.path.join(sdir, "v2.json")) as f:
                cur = json.load(f).get("current") or {}
            unit, pas = cur.get("unit"), cur.get("pass", 1 if cur else None)
        except (OSError, ValueError):
            pass
        rec = {"at": _now(), "kind": kind, "secs": round(float(secs), 2), "unit": unit, "pass": pas}
        rec.update({k: v for k, v in kw.items() if v is not None})
        p = os.path.join(sdir, LOG)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a") as f:
            f.write(json.dumps(rec) + "\n")
    except Exception:  # timing never breaks the work it measures
        pass


class timed:
    """with timed(sdir, kind, **kw): ...  logs the block's wall time (also when it raises)."""

    def __init__(self, sdir, kind, **kw):
        self.sdir, self.kind, self.kw = sdir, kind, kw

    def __enter__(self):
        self.t0 = time.monotonic()
        return self

    def __exit__(self, *exc):
        log(self.sdir, self.kind, time.monotonic() - self.t0, **self.kw)
        return False


def load(sdir):
    p = os.path.join(sdir, LOG)
    out = []
    if os.path.exists(p):
        with open(p) as f:
            for line in f:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    return out


def _in(e, a, b):
    t = _t(e["at"])  # an entry is written when its operation ends
    return a < t <= b + 1


def report(sdir, pas=None):
    with open(os.path.join(sdir, "v2.json")) as f:
        st = json.load(f)
    E = load(sdir)
    runs = [r for r in st.get("steps_run", []) if r.get("began") and r.get("ended") and not r.get("port")]
    if pas is not None:
        runs = [r for r in runs if r.get("pass", 1) == pas]
    rows, prev_end = [], None
    for r in runs:
        a, b = _t(r["began"]), _t(r["ended"])
        mine = [e for e in E if e["kind"] != "check" and _in(e, a, b)]
        k = {}
        for e in mine:
            if e["kind"] == "try":   # a try's parts (render, listen, its checks) are logged on their own
                continue
            key = e["kind"] if e["kind"] != "cmd" else ("step-end" if e.get("cmd") == "step-end" else "checks")
            k[key] = k.get(key, 0.0) + e["secs"]
        n = {}
        for e in mine:
            n[e["kind"]] = n.get(e["kind"], 0) + 1
        end = k.get("step-end", (b - _t(r["end_began"])) if r.get("end_began") else 0.0)
        k["step-end"] = end
        tools = sum(k.values())
        rows.append({"unit": r["unit"], "pass": r.get("pass", 1), "attempt": r.get("attempt"),
                     "result": r.get("result"), "began": r["began"], "wall": b - a, "times": k, "counts": n,
                     "rest": max(0.0, (b - a) - tools), "gap_before": (a - prev_end) if prev_end else None})
        prev_end = b
    checks = {}
    first = _t(runs[0]["began"]) if runs else 0
    last = _t(runs[-1]["ended"]) if runs else 0
    for e in E:
        if e["kind"] == "check" and not e.get("cached") and (not runs or first <= _t(e["at"]) <= last + 1):
            c = checks.setdefault(e["id"], [0, 0.0])
            c[0] += 1
            c[1] += e["secs"]
    hits = sum(1 for e in E if e["kind"] == "check" and e.get("cached") and (not runs or first <= _t(e["at"]) <= last + 1))
    slow = sorted(({"id": i, "runs": c[0], "secs": round(c[1], 1)} for i, c in checks.items()),
                  key=lambda x: -x["secs"])
    total = (last - first) if runs else 0
    return {"rows": rows, "slow_checks": slow[:15], "cache_hits": hits, "wall": total,
            "logged": bool(E)}


def fmt(rep):
    m = lambda s: f"{s / 60:6.1f}"
    out = []
    if not rep["logged"]:
        out.append("no timing log yet (.v2/times.jsonl): it fills as the session renders and checks; wall times "
                   "below come from v2.json only")
    out.append(f"{'unit':<12} {'pass':>4} {'wall':>6} {'render':>6} {'listen':>6} {'master':>6} {'checks':>6} "
               f"{'wait':>6} {'stepend':>7} {'rest':>6} {'gap':>6}  (minutes; rest = the agent thinking and its "
               "own scripts; gap = before the step: review, orchestrator)")
    for r in rep["rows"]:
        t = r["times"]
        out.append(f"{r['unit']:<12} {r['pass']:>4} {m(r['wall'])} {m(t.get('render', 0))} {m(t.get('listen', 0))} "
                   f"{m(t.get('master', 0))} {m(t.get('checks', 0))} {m(t.get('wait', 0))} {m(t.get('step-end', 0)):>7} "
                   f"{m(r['rest'])} {m(r['gap_before']) if r['gap_before'] is not None else '     -'}")
    tot = lambda k: sum(r["times"].get(k, 0) for r in rep["rows"])
    out.append(f"{'total':<12} {'':>4} {m(sum(r['wall'] for r in rep['rows']))} {m(tot('render'))} {m(tot('listen'))} "
               f"{m(tot('master'))} {m(tot('checks'))} {m(tot('wait'))} {m(tot('step-end')):>7} "
               f"{m(sum(r['rest'] for r in rep['rows']))} {m(sum(r['gap_before'] or 0 for r in rep['rows']))}")
    out.append(f"first step-begin to last step-end: {rep['wall'] / 60:.1f} min")
    tries = [f"{r['unit']} {r['counts']['try']}" for r in rep["rows"] if r["counts"].get("try")]
    if tries:
        out.append("tries per step (tools/v2.py try): " + ", ".join(tries))
    if rep["slow_checks"]:
        out.append(f"slowest checks (measured, not cached; {rep['cache_hits']} results came from the cache):")
        for c in rep["slow_checks"]:
            out.append(f"  {c['id']:<34} {c['runs']:>3} runs {c['secs'] / 60:6.1f} min")
    return "\n".join(out)
