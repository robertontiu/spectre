"""The track ledger, ledger.json (docs/V2.md section 4): the handoff between steps.

Each step appends ONE block of a fixed shape:

  {"n": 3, "step": "harmony", "unit": "harmony", "model": "opus", "round": 1, "at": "2026-11-30T12:00:00Z",
   "decisions": ["one line each", ...],
   "locked":    [{"id": "L4", "text": "tempo 132, key Bb", "layer": "harmony", "path": "/bpm", "value": 132,
                  "priority": 0}, ...],
   "open":      ["items passed forward", ...],
   "render":    {"version": "v004", "readout": "the latest render and its readout, short"}}

- The size cap: about 300 tokens per block (V2 section 12), estimated as ceil(characters / 4) of the block's JSON
  without its bookkeeping (n, at) and without lock values (those are machine data, not prose).
- Locks accumulate: every later step sees, and must not undo, every earlier lock. A lock with `layer` and `path`
  (a JSON Pointer into that layer's file) is machine-checkable: its value is captured when the block is added (or
  given), and `check_locks` flags a layer set where the value changed. A lock without them is text for the reviewer.
- Changing a lock is only possible through a queued request (V2 section 7): step-end takes `allow` (lock ids the
  queue sanctioned) and records them. A later lock on the same layer and path supersedes an earlier one if its
  priority is at least as high; ruling locks carry the ruling's priority (V2 7.3: `priority` >= 1, `ruling` the
  ruling's id), so an ordinary step's lock (priority 0) never overrides a ruling.
- The ledger is append-only: step-end fails when an earlier block changed (and restores it).
- A reopening for a remix, remaster or new version (V2 7.4, engine/v2/remix.py) appends a block of the same shape
  with `released`: the lock ids of the reopened units, which stop being in force; the re-run units take their locks
  again in their own blocks. Ruling locks are never released this way.
- A re-run that has nothing new to add (`ledger replace` before its own block) appends a block with `replaces`: the
  number of the unit's latest block, whose fields it carries unless given, whose locks give way to its own (a lock on
  the same path keeps its id), and which packs no longer show.

  load(path) / save(path, L)
  new_block(...)          a block dict (locks get ids, values captured from the layers)
  check_block(b)          shape and cap problems ([] = fine)
  tokens(b)               the size estimate
  field_tokens(b)         the prose fields with their estimates, longest first (what a cap error lists)
  effective_locks(L)      the lock in force for each (layer, path), plus the text locks
  check_locks(L, layers, allow=())   violated machine locks
  show(L, last=None)      a readable rendering
"""
import copy
import datetime
import hashlib
import json
import math
import os

from . import library as LIB

CAP = LIB.lib()["ledger_cap_tokens"]
SHAPE = ("decisions", "locked", "open", "render")
LOCK_KEYS = ("id", "text", "layer", "path", "value", "priority", "ruling")


class LedgerError(ValueError):
    pass


def empty():
    return {"version": 1, "blocks": []}


def load(path):
    if not os.path.exists(path):
        return empty()
    with open(path) as f:
        L = json.load(f)
    if not isinstance(L, dict) or not isinstance(L.get("blocks"), list):
        raise LedgerError(f"{path}: a ledger is {{\"version\": 1, \"blocks\": [...]}}")
    return L


def save(path, L):
    from .atomic import write_json
    write_json(path, L, indent=1, ensure_ascii=False)


def block_hash(b):
    return hashlib.sha256(json.dumps(b, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _prose(b):
    out = {k: copy.deepcopy(b.get(k)) for k in ("step", "unit", "model", "round") + SHAPE}
    for lk in out.get("locked") or []:
        if isinstance(lk, dict):
            lk.pop("value", None)
    return out


def tokens(b):
    return math.ceil(len(json.dumps(_prose(b), ensure_ascii=False, separators=(",", ":"))) / 4)


def check_block(b, cap=CAP):
    """Problems with a block's shape or size ([] = fine): `ledger.block_shape`."""
    errs = []
    if not isinstance(b, dict):
        return ["a block is an object"]
    for k in SHAPE:
        if k not in b:
            errs.append(f"block is missing '{k}' (the shape is decisions, locked, open, render)")
    for k in ("decisions", "open"):
        if k in b and not (isinstance(b[k], list) and all(isinstance(x, str) for x in b[k])):
            errs.append(f"'{k}' is a list of one-line strings")
        elif k in b and any("\n" in x for x in b[k]):
            errs.append(f"'{k}': one line each")
    if "locked" in b:
        if not isinstance(b["locked"], list):
            errs.append("'locked' is a list of locks")
        else:
            for lk in b["locked"]:
                if not isinstance(lk, dict) or not isinstance(lk.get("text"), str) or not lk.get("id"):
                    errs.append(f"lock {lk!r} needs an id and a text")
                    continue
                for k in lk:
                    if k not in LOCK_KEYS:
                        errs.append(f"lock {lk['id']}: unknown key '{k}'")
                if ("layer" in lk) != ("path" in lk):
                    errs.append(f"lock {lk['id']}: a machine lock needs both layer and path")
                if "layer" in lk and lk["layer"] not in LIB.layers():
                    errs.append(f"lock {lk['id']}: unknown layer '{lk['layer']}'")
                if "path" in lk and not (isinstance(lk["path"], str) and (lk["path"] == "" or lk["path"].startswith("/"))):
                    errs.append(f"lock {lk['id']}: path is a JSON Pointer ('/bpm', '/patterns/head/sax')")
                if not isinstance(lk.get("priority", 0), int) or lk.get("priority", 0) < 0:
                    errs.append(f"lock {lk['id']}: priority is an integer >= 0")
                if lk.get("ruling") and lk.get("priority", 0) < 1:
                    errs.append(f"lock {lk['id']}: a ruling lock carries the ruling's priority (>= 1)")
    if "replaces" in b and not isinstance(b["replaces"], int):
        errs.append("'replaces' is the number of the block it replaces")
    if "released" in b and not (isinstance(b["released"], list) and all(isinstance(x, str) for x in b["released"])):
        errs.append("'released' is a list of lock ids")
    if "render" in b:
        r = b["render"]
        if not (isinstance(r, dict) and "version" in r and isinstance(r.get("readout"), str)):
            errs.append("'render' is {\"version\": \"vNNN\" or null, \"readout\": \"...\"}")
    n = tokens(b)
    if n > cap:
        longest = ", ".join(f"{where} ~{t}" for where, t, _ in field_tokens(b)[:4])
        errs.append(f"block is about {n} tokens, over the cap of {cap} by {n - cap}: cut it to what later steps "
                    f"need. Longest fields (tokens): {longest}. Every field also costs its JSON quoting, so cutting "
                    f"the longest lines by about {n - cap + 5} tokens in all fits it")
    return errs


def field_tokens(b):
    """The block's prose fields with their token estimates, longest first: [(where, tokens, text)], e.g.
    ("decisions[2]", 41, "..."). What a cap error lists, so one rewrite fixes the block."""
    out = []
    for k in ("decisions", "open"):
        for i, x in enumerate(b.get(k) or []):
            if isinstance(x, str):
                out.append((f"{k}[{i}]", math.ceil(len(json.dumps(x, ensure_ascii=False)) / 4), x))
    for i, lk in enumerate(b.get("locked") or []):
        if isinstance(lk, dict) and isinstance(lk.get("text"), str):
            where = lk.get("id") or f"locked[{i}]"
            out.append((f"lock {where}", math.ceil(len(json.dumps(lk["text"], ensure_ascii=False)) / 4), lk["text"]))
    r = b.get("render")
    if isinstance(r, dict) and isinstance(r.get("readout"), str):
        out.append(("readout", math.ceil(len(json.dumps(r["readout"], ensure_ascii=False)) / 4), r["readout"]))
    return sorted(out, key=lambda x: -x[1])


# ---------------------------------------------------------------- JSON Pointer

def _unescape(s):
    return s.replace("~1", "/").replace("~0", "~")


def pointer_get(doc, ptr):
    """The value at a JSON Pointer (RFC 6901); KeyError if absent."""
    if ptr == "":
        return doc
    cur = doc
    for raw in ptr.split("/")[1:]:
        k = _unescape(raw)
        if isinstance(cur, list):
            if not k.isdigit() or int(k) >= len(cur):
                raise KeyError(ptr)
            cur = cur[int(k)]
        elif isinstance(cur, dict):
            if k not in cur:
                raise KeyError(ptr)
            cur = cur[k]
        else:
            raise KeyError(ptr)
    return cur


# ---------------------------------------------------------------- blocks

def next_lock_id(L):
    n = 0
    for b in L["blocks"]:
        for lk in b.get("locked") or []:
            i = str(lk.get("id", ""))
            if i.startswith("L") and i[1:].isdigit():
                n = max(n, int(i[1:]))
    return n + 1


def parse_lock(spec):
    """'text' or 'text@layer:/json/pointer' (CLI form) -> a lock dict without id."""
    if "@" in spec:
        text, _, where = spec.rpartition("@")
        layer, sep, path = where.partition(":")
        if sep and layer in LIB.layers() and (path == "" or path.startswith("/")):
            return {"text": text.strip(), "layer": layer, "path": path}
    return {"text": spec.strip()}


def lock_specs(locked):
    """A block source's `locked` as lock dicts: a string is read as `--lock` reads it (parse_lock; 041: a block file
    with plain strings crashed), anything else that is not a dict with a text is refused by name."""
    if locked is not None and not isinstance(locked, list):
        raise LedgerError(f"'locked' is a list of locks (strings or objects), not {json.dumps(locked)[:80]}")
    out = []
    for i, lk in enumerate(locked or []):
        if isinstance(lk, str):
            lk = parse_lock(lk)
        if not isinstance(lk, dict) or not isinstance(lk.get("text"), str):
            raise LedgerError(f"locked[{i}]: {json.dumps(lk, ensure_ascii=False)[:80]} is not a lock: give "
                              "\"text@layer:/json/pointer\" or {\"text\", \"layer\", \"path\"}")
        out.append(lk)
    return out


def new_block(L, step, unit, model, round_, decisions, locked, open_items, render, layers=None, priority=0,
              ruling=None, released=None):
    """A block appended after the existing ones. `locked` is a list of lock dicts (text, optional layer/path/value);
    machine locks without a value capture it from `layers` (raises LedgerError when the path does not exist)."""
    nid = next_lock_id(L)
    locks = []
    for lk in locked:
        lk = dict(lk)
        lk["id"] = f"L{nid}"
        nid += 1
        if priority:
            lk["priority"] = priority
        if ruling:
            lk["ruling"] = ruling
        if "layer" in lk and "value" not in lk:
            try:
                lk["value"] = copy.deepcopy(pointer_get((layers or {}).get(lk["layer"], {}), lk["path"]))
            except KeyError:
                raise LedgerError(f"lock '{lk['text']}': {lk['layer']}{lk['path']} does not exist (yet)")
        locks.append(lk)
    b = {"n": len(L["blocks"]) + 1, "step": step, "unit": unit, "model": model, "round": round_,
         "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
         "decisions": list(decisions), "locked": locks, "open": list(open_items), "render": render}
    if released:
        b["released"] = list(released)
    return b


def append(L, block):
    errs = check_block(block)
    if errs:
        raise LedgerError("the block does not fit the ledger:\n  " + "\n  ".join(errs))
    L["blocks"].append(block)
    return block


# ---------------------------------------------------------------- locks

def released(L):
    """Lock ids a reopening released (blocks' `released`)."""
    return {x for b in L["blocks"] for x in b.get("released") or []}


def all_locks(L, include_released=False):
    """Every lock not released; the locks of a block a later block `replaces` give way to that block's."""
    rel = set() if include_released else released(L)
    gone = replaced(L)
    return [dict(lk, block=b.get("n"), step=b.get("step")) for b in L["blocks"] if b.get("n") not in gone
            for lk in b.get("locked") or [] if lk.get("id") not in rel]


# ---------------------------------------------------------------- a re-run replacing its unit's block (031 retro G23)

def replaced(L):
    """Block numbers a later block replaces (`replaces`)."""
    return {b["replaces"] for b in L["blocks"] if isinstance(b.get("replaces"), int)}


def latest_block(L, unit):
    """The unit's latest block (None when it has none)."""
    return next((b for b in reversed(L["blocks"]) if b.get("unit") == unit and b.get("step") != "resolver"), None)


def dropped_lines(old, new):
    """[(field, line)] of the decisions and open lines of the block `old` that the block replacing it does not hold
    (`ledger replace` prints them: 040 lost its 'Exposed:' line in a rewrite and failed a review round for it)."""
    return [(k, x) for k in ("decisions", "open") for x in old.get(k) or [] if x not in (new.get(k) or [])]


def carry_over(prev, src, given):
    """A replacing block's source: each field given here, the rest carried from the block it replaces (its locks as
    specs, their values captured again from the layers now). A render given without its version (`given` has no
    `version`) keeps the block's version."""
    out = dict(src)
    for k in SHAPE:
        if given.get(k):
            continue
        if k == "locked":
            out[k] = [{x: lk[x] for x in ("text", "layer", "path") if x in lk} for lk in prev.get("locked") or []]
        else:
            out[k] = copy.deepcopy(prev.get(k))
    r, was = out.get("render"), prev.get("render") or {}
    if given.get("render") and isinstance(r, dict) and r.get("version") is None and not given.get("version"):
        out["render"] = dict(r, version=was.get("version"))    # a readout alone keeps the render it reads (040)
    return out


def mark_replaces(b, prev):
    """Mark `b` as replacing `prev`; a lock on the same layer and path (a text lock: the same text) keeps its id, so a
    request or a ruling naming it still does."""
    b["replaces"] = prev["n"]
    return keep_lock_ids(b, prev)


def keep_lock_ids(b, prev):
    """The locks of `b` that `prev` also holds (mark_replaces) take their ids from it."""
    old = {(lk.get("layer"), lk.get("path"), None if "layer" in lk else lk.get("text")): lk["id"]
           for lk in prev.get("locked") or []}
    used = set()
    for lk in b.get("locked") or []:
        i = old.get((lk.get("layer"), lk.get("path"), None if "layer" in lk else lk.get("text")))
        if i and i not in used:
            lk["id"] = i
            used.add(i)
    return b


def effective_locks(L):
    """(machine, text): the machine lock in force per (layer, path), the highest priority winning and the latest
    winning ties; and every text lock."""
    machine, text = {}, []
    for lk in all_locks(L):
        if "layer" in lk:
            k = (lk["layer"], lk["path"])
            cur = machine.get(k)
            if cur is None or lk.get("priority", 0) >= cur.get("priority", 0):
                machine[k] = lk
        else:
            text.append(lk)
    return machine, text


def check_locks(L, layers, allow=()):
    """Violated machine locks: [{lock, now}] where the layer's value at the path differs from the lock (or the path is
    gone). Locks in `allow` (ids sanctioned by a queued request) are reported separately as allowed."""
    bad, allowed = [], []
    machine, _ = effective_locks(L)
    for (ly, path), lk in machine.items():
        try:
            now = pointer_get(layers.get(ly, {}), path)
            gone = False
        except KeyError:
            now, gone = None, True
        if gone or now != lk.get("value"):
            v = {"lock": lk, "now": "(gone)" if gone else now}
            (allowed if lk["id"] in allow else bad).append(v)
    return bad, allowed


def show(L, last=None):
    blocks = L["blocks"][-last:] if last else L["blocks"]
    out = []
    for b in blocks:
        out.append(f"#{b.get('n')} {b.get('step')} (unit {b.get('unit')}, {b.get('model')}, round {b.get('round')}, "
                   f"{b.get('at')}, ~{tokens(b)} tokens)")
        for d in b.get("decisions", []):
            out.append(f"  decision: {d}")
        for lk in b.get("locked", []):
            where = f" [{lk['layer']}{lk['path']} = {json.dumps(lk.get('value'))[:60]}]" if "layer" in lk else ""
            pr = f" priority {lk['priority']}" if lk.get("priority") else ""
            ru = f" ruling {lk['ruling']}" if lk.get("ruling") else ""
            out.append(f"  locked {lk['id']}: {lk['text']}{where}{pr}{ru}")
        for o in b.get("open", []):
            out.append(f"  open: {o}")
        if b.get("released"):
            out.append(f"  released: {', '.join(b['released'])}")
        if b.get("replaces"):
            out.append(f"  replaces: #{b['replaces']} (this unit's block before this run)")
        r = b.get("render") or {}
        out.append(f"  render: {r.get('version')}: {r.get('readout')}")
    machine, text = effective_locks(L)
    out.append(f"locks in force: {len(machine)} machine-checked, {len(text)} text")
    return "\n".join(out)
