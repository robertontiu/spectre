#!/usr/bin/env python3
"""Token usage, time and list-price cost of one sub-agent run, read from its Claude Code transcript (JSONL).

V2 sections 7.5 and 10 want every step, review and retro part in the scorecard with its tokens and cost. An agent
cannot see its own usage, so the orchestrator reads it from the run's transcript (the agent's output file):

    python3 tools/agent_usage.py <transcript.jsonl>
        prints the flags for step-end, review, retro-end and retro-check:
        --tokens-in N --tokens-out N --cost USD
    python3 tools/agent_usage.py <transcript.jsonl> --json
        the full record (calls, input, output, cache reads and writes, minutes, models, cost)
    python3 tools/agent_usage.py <transcript.jsonl> --fill NNN-name retro|retro_check|<unit>
        writes the usage into the session's latest scorecard entry for that step that has none (for the retro parts,
        whose agents run retro-end / retro-check themselves)

tokens-in counts every input token: uncached input, cache reads and cache writes. Prices are list prices per million
tokens, from the claude-api reference (2026-12-01): cache reads and writes priced as that reference gives them
(5-minute writes 1.25x input, 1-hour writes 2x input). A subscription bills usage against its limits instead.
"""
import json
import os
import sys
from datetime import datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "engine"))

PRICE = {  # input, output, cache read (USD per MTok)
    "opus": (4.0, 20.0, 0.20),
    "sonnet": (2.0, 10.0, 0.10),
    "fable": (8.0, 40.0, 0.20),
    "haiku": (0.10, 0.50, 0.01),
}


def family(model):
    return next((k for k in PRICE if k in (model or "")), None)


def parse(path):
    """The usage of one transcript. Streamed chunks repeat one message id: the last one counts."""
    seen, t0, t1 = {}, None, None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            ts = e.get("timestamp")
            if ts:
                t = datetime.fromisoformat(ts.replace("Z", "+00:00"))
                t0 = t if t0 is None or t < t0 else t0
                t1 = t if t1 is None or t > t1 else t1
            m = e.get("message") or {}
            if e.get("type") == "assistant" and m.get("usage"):
                seen[m.get("id") or e.get("uuid")] = (m.get("model"), m["usage"])
    tot = {"in": 0, "out": 0, "cache_read": 0, "cache_write_5m": 0, "cache_write_1h": 0}
    cost, models = 0.0, set()
    for model, u in seen.values():
        models.add(model)
        cc = u.get("cache_creation") or {}
        d = {"in": u.get("input_tokens", 0), "out": u.get("output_tokens", 0),
             "cache_read": u.get("cache_read_input_tokens", 0),
             "cache_write_5m": cc.get("ephemeral_5m_input_tokens", 0) if cc else u.get("cache_creation_input_tokens", 0),
             "cache_write_1h": cc.get("ephemeral_1h_input_tokens", 0)}
        for k in tot:
            tot[k] += d[k]
        f = family(model)
        if f:
            pi, po, pr = PRICE[f]
            cost += (d["in"] * pi + d["out"] * po + d["cache_read"] * pr + d["cache_write_5m"] * pi * 1.25
                     + d["cache_write_1h"] * pi * 2) / 1e6
    return {"models": sorted(x for x in models if x), "calls": len(seen), **tot,
            "tokens_in": tot["in"] + tot["cache_read"] + tot["cache_write_5m"] + tot["cache_write_1h"],
            "tokens_out": tot["out"], "cost_usd": round(cost, 3),
            "start": t0.isoformat() if t0 else None, "end": t1.isoformat() if t1 else None,
            "minutes": round((t1 - t0).total_seconds() / 60, 1) if t0 and t1 else None}


def fill(session, step, r):
    from v2 import scorecard as SC
    from v2 import session as SS
    P = SS.paths(os.path.join(REPO, "sessions", session))
    S = SC.load(P["scorecard"])
    hit = [e for e in S["entries"] if step in (e.get("step"), e.get("unit")) and e.get("tokens_in") is None
           and e.get("result") != "begun" and e.get("step") != "apply"]
    if not hit:
        sys.exit(f"no scorecard entry for {step} without usage in {session}")
    hit[-1].update(tokens_in=r["tokens_in"], tokens_out=r["tokens_out"], cost_usd=r["cost_usd"])
    SC.save(P["scorecard"], S)
    print(f"{session}: {step} usage recorded ({r['tokens_in']} in, {r['tokens_out']} out, ${r['cost_usd']})")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    r = parse(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(r, indent=1))
    elif "--fill" in sys.argv:
        i = sys.argv.index("--fill")
        fill(sys.argv[i + 1], sys.argv[i + 2], r)
    else:
        print(f"--tokens-in {r['tokens_in']} --tokens-out {r['tokens_out']} --cost {r['cost_usd']}")
