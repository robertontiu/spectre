"""The check registry: every check is a function registered under its id (`<family>.<name>`, docs/steps/README.md
"Checks"). A function takes (ctx, step, p) -- the lazy context of engine/checks/ctx.py, the step it runs for (a measure
named under several steps is implemented once, with the step as a parameter) and its resolved parameters -- and
returns a dict:

  value      the measured value (a number, a short dict or list)
  threshold  what it was held against (as the config states it)
  fail       True when the measure breaks the check's (error-level) bound
  soft       True when only a warn-level part of the check fails (checks the docs give "error and warn")
  items      the offending items (bars, notes, tracks, ...), short strings
  note       one line for the reader
  skip       a reason: the check does not apply here (nothing to measure); recorded as "skip"
  na         a reason: the rule passes by construction (no given tune, not vocal_ready, ...); recorded as "pass"

`needs` names what the check reads, so `tools/v2.py check` can say what a step must provide: "layers", "render"
(an audio render of the current layers), "premaster", "master" (a master report), "listen" (a cached listen run),
"stems" (per-stem features of a full render), "ledger", "scorecard".
"""

REGISTRY = {}


class Check:
    def __init__(self, cid, fn, needs, doc, prefetch=()):
        self.id, self.fn, self.needs, self.doc = cid, fn, tuple(needs), doc
        self.prefetch = tuple(prefetch)

    def __repr__(self):
        return f"<check {self.id}>"


def check(cid, needs=("layers",), prefetch=()):
    """`prefetch`: the subprocess runs the check reads (names in engine/checks/__init__.py PREFETCH: "clarity",
    "trial_master"), which a unit run starts ahead, beside the checks measured in process."""
    def deco(fn):
        if cid in REGISTRY:
            raise ValueError(f"check '{cid}' registered twice")
        REGISTRY[cid] = Check(cid, fn, needs, (fn.__doc__ or "").strip(), prefetch)
        return fn
    return deco


def get(cid):
    return REGISTRY.get(cid)


def ids():
    return sorted(REGISTRY)
