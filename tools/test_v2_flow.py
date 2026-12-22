"""Tests for the v2 flow: merges, the queue, caps, the resolver, input packs, lead modes and remix passes (docs/V2.md
2.1, 7, 7.4, 9, 12).

    python3 -m pytest tools/test_v2_flow.py -q        (or: python3 tools/test_v2_flow.py)

Every test works in a temporary sessions root; nothing renders. The vocal_ready export test writes a MIDI file only.
"""
import copy
import json
import os
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

from v2 import library as L  # noqa: E402
from v2 import workflow as W  # noqa: E402

JAZZ = W.load("jazz_swing_combo")


def _wf(steps, merge=(), skip=(), bass="groove", loops=(), priority=(), light=(), either=()):
    """A synthetic workflow from a V2 2.2 row (with mix -> detail wherever Detail runs: 031 retro G22)."""
    loops = list(loops) + ([] if "detail" in skip else [{"from": "mix", "to": "detail"}])
    return {"genre": "t", "steps": ["brief"] + list(steps) + ["mix", "holistic", "master"],
            "merge": [{"id": k, "steps": v} for k, v in merge], "skip": list(skip), "light": list(light),
            "either_order": [list(p) for p in either], "loops_back": loops, "priority": [list(t) for t in priority],
            "bass": bass, "models": {"creative": "opus", "reviewer": "sonnet", "resolver": "opus"}}


# ---------------------------------------------------------------- merges (V2 2.1, 2.2)

ROWS = {
    "techno": _wf(["loop", "form", "dx"], [("loop", ["palette", "groove", "harmony"]), ("dx", ["detail", "performance"])],
                  skip=["melody", "parts"], light=["harmony"]),
    "trance": _wf(["song", "palette", "groove", "parts", "form", "detail", "performance"], [("song", ["harmony", "melody"])],
                  light=["performance"]),
    "psytrance": _wf(["loop", "pm", "form", "detail"], [("loop", ["palette", "groove"]), ("pm", ["palette", "melody"])],
                     skip=["harmony", "parts", "performance"],
                     loops=[{"from": "groove", "to": "loop", "mutual": True}]),
    "dubstep": _wf(["palette", "loop", "harmony", "form", "detail"], [("loop", ["groove", "melody"])],
                   skip=["parts", "performance"], light=["harmony"]),
    "hiphop": _wf(["loop", "groove", "form", "performance", "detail"], [("loop", ["palette", "harmony", "melody"])],
                  skip=["parts"], either=[("loop", "groove")]),
    "latin_pop": _wf(["gh", "melody", "form", "pa", "performance", "detail"],
                     [("gh", ["groove", "harmony"]), ("pa", ["palette", "parts"])], either=[("gh", "melody")]),
    "cinematic": _wf(["palette", "song", "form", "ag", "performance", "detail"],
                     [("song", ["harmony", "melody"]), ("ag", ["parts", "groove"])], bass="parts"),
    "joc": _wf(["melody", "harmony", "ga", "form", "performance"], [("ga", ["groove", "parts"])],
               skip=["detail", "palette"], bass="parts"),
}


def test_every_v2_row_validates():
    for name, wf in ROWS.items():
        assert W.validate(wf) == [], (name, W.validate(wf))


def test_jazz_workflow_still_valid():
    assert W.validate(JAZZ, folder="jazz_swing_combo") == []
    assert W.unit_ids(JAZZ)[0] == "brief" and W.steps_run_cap(JAZZ) == 22


def test_merged_unit_owns_every_member_layer():
    u = W.unit(ROWS["techno"], "dx")
    assert u["layers"] == ["performance", "detail"] or sorted(u["layers"]) == ["detail", "performance"]
    u = W.unit(ROWS["latin_pop"], "pa")
    assert sorted(u["layers"]) == ["palette", "parts"]


def test_step_in_two_merges_only():
    wf = ROWS["psytrance"]
    assert W.units_of(wf, "palette") == ["loop", "pm"] and W.unit_of(wf, "palette") == "loop"
    bad = _wf(["loop", "palette", "form", "detail"], [("loop", ["palette", "groove"])], skip=["harmony", "parts",
              "performance", "melody"])
    assert any("runs twice" in e for e in W.validate(bad))


def test_merge_rejections():
    assert L.check_merge("song", ["harmony", "groove"])               # Song is exact
    assert L.check_merge("loop", ["palette", "parts"])                # Loop: parts not allowed
    assert L.check_merge("loop", ["groove"])                          # one step is not a merge
    assert L.check_merge("big", ["palette", "groove", "melody", "harmony"])  # four steps
    assert L.check_merge("mx", ["mix", "detail"])                     # the fixed tail never merges
    assert L.check_merge("harmony", ["harmony", "melody"])            # a step id is not a merge id
    assert L.check_merge("Bad-Id", ["groove", "harmony"])
    assert L.check_merge("gg", ["groove", "groove"])
    assert L.check_merge("gh", ["groove", "harmony"]) == []
    assert L.check_merge("loop", ["groove", "melody"]) == []


def test_resolver_model_is_opus_or_fable():
    wf = copy.deepcopy(JAZZ)
    wf["models"]["resolver"] = "sonnet"
    assert any("resolver" in e for e in W.validate(wf))
    wf["models"]["resolver"] = "fable"
    assert W.validate(wf) == []


# ---------------------------------------------------------------- bass split by kind (folk-for-trap)

from v2 import layers as LY  # noqa: E402

SPLIT = {"default": "parts", "by_role": {"808": "groove", "sub": "groove"}}


def test_bass_split_validates_and_single_home_still_does():
    wf = copy.deepcopy(ROWS["joc"])
    wf["bass"] = SPLIT
    assert W.validate(wf) == []
    assert W.validate(ROWS["joc"]) == []
    for bad in ({"by_role": {"808": "groove"}}, {"default": "parts"}, {"default": "parts", "by_role": {"kick": "groove"}},
                {"default": "parts", "by_role": {"808": "detail"}}, {"default": "parts", "by_type": {"808": "groove"},
                                                                     "x": 1}):
        w2 = copy.deepcopy(wf)
        w2["bass"] = bad
        assert W.validate(w2), bad
    w2 = copy.deepcopy(ROWS["joc"])
    w2["skip"] = ["detail", "palette"]
    w2["bass"] = {"default": "parts", "by_role": {"808": "harmony"}}
    assert W.validate(w2) == []
    assert "groove" in W.describe(wf)


def _bass_layers(groove_parts, parts_parts):
    pal = {"tracks": {"k": {"inst": {"type": "kick"}, "role": "kick"},
                      "b808": {"inst": {"type": "808"}, "role": "808"},
                      "db": {"inst": {"type": "upright"}, "role": "bass"}}}
    return {"brief": {"genre": "t"}, "palette": pal, "harmony": {"bpm": 90, "key": "Am"},
            "groove": {"patterns": {"g": groove_parts}}, "parts": {"patterns": {"a": parts_parts}},
            "form": {"arrangement": [{"name": "A", "bars": 1, "play": ["g", "a"]}]}}


def test_bass_split_ownership():
    ok = _bass_layers({"k": "x...", "b808": "A1:4"}, {"db": "A2:4"})
    errs, _ = LY.validate(ok, tempo_layer="harmony", bass=SPLIT)
    assert errs == [], errs
    bad = _bass_layers({"k": "x...", "db": "A1:4"}, {"b808": "A2:4"})
    errs, _ = LY.validate(bad, tempo_layer="harmony", bass=SPLIT)
    assert len([e for e in errs if "plays the bass" in e]) == 2, errs
    errs, _ = LY.validate(ok, tempo_layer="harmony", bass="parts")   # single home: the 808 in groove is an error
    assert any("b808" in e for e in errs)
    assert LY.bass_home(SPLIT, {"role": "808", "inst": {"type": "808"}}) == "groove"
    assert LY.bass_home(SPLIT, {"role": "bass", "inst": {"type": "upright"}}) == "parts"
    assert LY.bass_home("groove", {"role": "bass"}) == "groove"


# ---------------------------------------------------------------- the queue, caps, resolver (V2 7)

from v2 import leadmode as LM  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import packs as PK  # noqa: E402
from v2 import queue as QU  # noqa: E402
from v2 import resolver as RS  # noqa: E402
from v2 import session as SS  # noqa: E402

JAZZ_LAYERS = {
    "palette": {"tracks": {"tp": {"inst": {"type": "piano"}, "role": "lead"},
                           "db": {"inst": {"type": "upright"}, "role": "bass"},
                           "dr": {"inst": {"type": "kick"}, "role": "kick"}}},
    "harmony": {"bpm": 120, "key": "C"},
    "melody": {"patterns": {"head": {"tp": "0:C5:2 4:D5:2 8:E5:2 12:G5:2"}}},
    "groove": {"patterns": {"ride": {"dr": "x..."}}},
    "parts": {"patterns": {"walk": {"db": "0:C2:16"}}},
    "form": {"arrangement": [{"name": "A", "bars": 4, "play": ["head", "ride", "walk"]}]},
}


from v2 import checkrun as CR  # noqa: E402

_REGISTRY = CR._registry_results


class _Sess:
    """A jazz_swing_combo session in a temporary root; the rulings log in the same folder.

    The check registry is stubbed (no registry checks: the synthetic layers would fail the real ones, a brief with no
    feeling, no render) unless `registry` is given: a function (sdir, unit, steps, layers) -> [result dicts], or
    "real" for the registry itself. The built-in checks (checkrun.builtin) always run."""

    def __init__(self, lead_mode="instrument", layers=JAZZ_LAYERS, genre="jazz_swing_combo", registry=None):
        self.tmp = tempfile.TemporaryDirectory()
        if registry == "real":
            CR._registry_results = _REGISTRY
        else:
            fn = registry or (lambda sdir, unit, steps, layers: [])
            CR._registry_results = lambda sdir, unit, steps, layers, **kw: ("stub", [CR._norm(r) for r in
                                                                               fn(sdir, unit, steps, layers)])
        os.environ["SPECTRE_RULINGS_LOG"] = os.path.join(self.tmp.name, "rulings.jsonl")
        self.sdir = SS.init("001-test", genre, lead_mode=lead_mode, root=self.tmp.name)
        self.wf = W.load(genre)
        for ly, d in layers.items():
            with open(os.path.join(self.sdir, "project", f"{ly}.json"), "w") as f:
                json.dump(d, f)

    def passes(self, *units, by=None):
        """Record passing runs (as step-end would) without running the agents."""
        st = SS.load_state(self.sdir)
        for u in units:
            ok = SS.passed_units(st)
            st["steps_run"].append({"unit": u, "result": "pass", "reopen": u in ok, "requested_by": by})
        SS.save_state(self.sdir, st)

    def through(self, last):
        order = W.unit_ids(self.wf)
        self.passes(*order[:order.index(last) + 1])
        self.reviewed()

    def reviewed(self):
        """Every pending review passed."""
        for u, rv in QU.sync(self.sdir)["review"].items():
            if rv.get("pending"):
                QU.record_review(self.sdir, u, "pass", model="sonnet")

    def Q(self):
        return QU.load(self.sdir)

    def retro_done(self):
        """This pass's retro: an empty report, applied to a log in the temporary root."""
        from v2 import retro as RT
        assert QU.next_action(self.sdir)["action"] == "retro"
        os.makedirs(os.path.join(self.tmp.name, "docs", "v2"), exist_ok=True)
        log = os.path.join(self.tmp.name, RT.LOG)
        if not os.path.exists(log):
            open(log, "w").write("# Retro log\n")
        RT.end(self.sdir, {"summary": "clean", "incidents": [], "proposals": []})
        assert QU.next_action(self.sdir)["action"] == "retro_apply"
        RT.apply(self.sdir, repo=self.tmp.name)

    def close(self):
        CR._registry_results = _REGISTRY
        os.environ.pop("SPECTRE_RULINGS_LOG", None)
        self.tmp.cleanup()


def _ruling(**kw):
    R = {"model": "opus", "winner": "melody", "decisions": ["the melody's line stands; harmony reharmonises bar 3"],
         "rules": ["melody.jazz_swing_combo.R2", "harmony.jazz_swing_combo.R4"],
         "path": [{"unit": "harmony", "do": "reharmonise bar 3 under the held E"}],
         "locks": [{"text": "tempo 120 (ruling)", "layer": "harmony", "path": "/bpm"}],
         "open": ["form still wants a shorter head"]}
    R.update(kw)
    return R


def test_request_queues_target_then_self():
    s = _Sess()
    try:
        s.through("form")
        r = QU.request(s.sdir, "form", "melody", "end the head on the tonic", "the out-chorus needs a cadence",
                       rules=["form.jazz_swing_combo.R1"])
        assert r["status"] == "queued"
        a, b = r["items"]
        assert (a["unit"], a["kind"], b["unit"], b["kind"], b["after"]) == ("melody", "request", "form", "self", [a["id"]])
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["unit"] == "melody" and "--requested-by form" in nx["begin"]
        r2 = QU.request(s.sdir, "groove", "harmony", "x", "y", requeue_self=False)
        assert len(r2["items"]) == 1
        sc = json.load(open(os.path.join(s.sdir, "scorecard.json")))
        assert sum(1 for e in sc["entries"] if e["kind"] == "reopen") == 2
    finally:
        s.close()


def test_a_handed_off_run_serving_an_item_leaves_no_duplicate():
    """Retro 033 G2: Song served an invalidation item (I6), filed a request to Performance and handed off (its self
    item I8 after the request). The next song run closed I6 and left I8 pending, so `next` asked for one more song
    run and Song's review was deferred to it. A passing run of the unit closes its `self` item too once the target
    has run, and the review is due."""
    s = _Sess()
    try:
        s.through("form")
        Q = s.Q()
        inv = QU._item(Q, "melody", "invalidation", "run9", "fix the failing check", "harmony changed")
        QU.save(s.sdir, Q)
        assert QU.mark_running(s.sdir, "melody")["id"] == inv["id"]
        r = QU.request(s.sdir, "melody", "harmony", "a chord under the held note", "the melody check fails")
        tgt, me = r["items"]
        st = SS.load_state(s.sdir)
        st["steps_run"].append({"unit": "melody", "result": "handed_off", "reopen": True, "requested_by": "invalidation"})
        SS.save_state(s.sdir, st)
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["unit"] == "harmony", nx
        s.passes("harmony", by="melody")
        s.reviewed()
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["unit"] == "melody", nx
        s.passes("melody", by="queue")
        Q = QU.sync(s.sdir)
        mine = {i["id"]: i["status"] for i in Q["items"] if i["unit"] == "melody"}
        assert mine == {inv["id"]: "done", me["id"]: "done"}, mine
        rv = Q["review"]["melody"]
        assert rv.get("pending") and not rv.get("deferred"), rv
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "review" and nx["unit"] == "melody", nx
    finally:
        s.close()


def test_a_self_item_waits_for_its_target():
    """The other half of G2: a run that files a request and passes in the same run keeps its `self` item (its target
    has not run), and its review waits for that continuation."""
    s = _Sess()
    try:
        s.through("form")
        r = QU.request(s.sdir, "form", "melody", "end the head on the tonic", "the out-chorus needs a cadence")
        me = r["items"][1]
        s.passes("form", by="queue")
        Q = QU.sync(s.sdir)
        assert next(i for i in Q["items"] if i["id"] == me["id"])["status"] == "pending"
        assert Q["review"]["form"].get("deferred")
    finally:
        s.close()


def test_three_agent_cycle_triggers_resolver_and_ruling_locks():
    s = _Sess()
    try:
        s.through("groove")
        assert QU.request(s.sdir, "melody", "harmony", "a", "b")["status"] == "queued"
        assert QU.request(s.sdir, "form", "melody", "c", "d")["status"] == "queued"
        r = QU.request(s.sdir, "harmony", "form", "e", "f")         # harmony -> form -> melody -> harmony
        assert r["status"] == "held" and r["resolver"]["trigger"] == "cycle"
        case = s.Q()["resolver"]
        assert sorted(case["involved"]) == ["form", "harmony", "melody"] and case["status"] == "pending"
        assert QU.next_action(s.sdir)["action"] == "resolve"
        # a step lock at priority 0 on the same path: the ruling's lock must outrank it
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        b = LG.new_block(L, "harmony", "harmony", "opus", 1, ["tempo"], [{"text": "tempo 120", "layer": "harmony",
                         "path": "/bpm"}], [], {"version": None, "readout": "-"}, layers={"harmony": {"bpm": 120}})
        LG.append(L, b)
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        bad = _ruling(path=[{"unit": "groove", "do": "x"}])
        try:
            RS.apply(s.sdir, bad)
            assert False, "an uninvolved unit on the path must be refused"
        except RS.ResolverError:
            pass
        try:
            RS.apply(s.sdir, _ruling(), model="sonnet")
            assert False, "the resolver runs on opus or fable"
        except RS.ResolverError:
            pass
        rec = RS.apply(s.sdir, _ruling())
        assert rec["priority"] == 1 and rec["trigger"] == "cycle"
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        last = L["blocks"][-1]
        assert last["unit"] == f"ruling:{rec['id']}" and all(lk["priority"] == 1 and lk["ruling"] == rec["id"]
                                                            for lk in last["locked"])
        m, _ = LG.effective_locks(L)
        assert m[("harmony", "/bpm")]["ruling"] == rec["id"]
        Q = s.Q()
        assert sorted(Q["barred"]) == ["form", "harmony", "melody"] and Q["resolver"] is None
        assert [i["unit"] for i in Q["items"] if i["kind"] == "ruling"] == ["harmony"]
        assert all(q["status"] != "held" for q in Q["requests"])
        assert any(o["source"] == "ruling" for o in Q["open_items"])
        # the involved units lose enqueue rights: the request becomes an open item
        r = QU.request(s.sdir, "melody", "harmony", "again", "still")
        assert r["status"] == "open_item" and s.Q()["open_items"][-1]["source"] == "refused"
        # the log and the scorecard
        log = RS.read_log()
        assert len(log) == 1 and log[0]["session"] == "001-test" and log[0]["rules"]
        sc = json.load(open(os.path.join(s.sdir, "scorecard.json")))
        assert any(e["kind"] == "ruling" and e.get("model") == "opus" for e in sc["entries"])
        assert QU.next_action(s.sdir)["unit"] == "harmony"
    finally:
        s.close()


def test_two_cycle_counts():
    s = _Sess()
    try:
        s.through("groove")
        QU.request(s.sdir, "melody", "harmony", "a", "b")
        assert QU.request(s.sdir, "harmony", "melody", "c", "d")["resolver"]["trigger"] == "cycle"
    finally:
        s.close()


def test_per_edge_cap_and_genre_tie_break():
    s = _Sess()
    try:
        s.through("parts")
        assert QU.request(s.sdir, "parts", "harmony", "a", "b")["status"] == "queued"
        r = QU.request(s.sdir, "parts", "harmony", "a2", "b2")
        assert r["status"] == "held" and r["resolver"]["trigger"] == "per_edge"
        assert sorted(s.Q()["resolver"]["involved"]) == ["harmony", "parts"]   # unranked: no tie-break
        assert "tie_break" not in r
    finally:
        s.close()
    s = _Sess()
    try:
        s.through("mix")
        QU.request(s.sdir, "mix", "melody", "louder head", "the head is buried")
        r = QU.request(s.sdir, "mix", "melody", "louder again", "still buried")
        # jazz priority: melody and performance, then mix: the tie-breaker decides for melody
        assert r["resolver"]["trigger"] == "per_edge" and r.get("tie_break")
        Q = s.Q()
        assert Q["resolver"] is None and "mix" in Q["barred"] and "melody" not in Q["barred"]
        assert Q["rulings"][-1]["by"] == "tie-break" and Q["rulings"][-1]["winner"] == "melody"
        assert Q["requests"][-1]["status"] == "declined"
        assert RS.read_log()[-1]["by"] == "tie-break"
        assert RS.tie_break(s.wf, ["melody", "performance"]) is None    # same tier: no decision
    finally:
        s.close()


def test_reopen_budget():
    s = _Sess()
    try:
        s.through("performance")
        for frm, to in (("groove", "harmony"), ("parts", "harmony"), ("performance", "harmony"),
                        ("form", "palette")):
            assert QU.request(s.sdir, frm, to, "s", "r")["status"] == "queued", (frm, to)
        r = QU.request(s.sdir, "parts", "palette", "s", "r")
        assert r["status"] == "held" and r["resolver"]["trigger"] == "budget"
        assert set(s.Q()["resolver"]["involved"]) == {"groove", "parts", "performance", "harmony", "form", "palette"}
    finally:
        s.close()


def test_hard_cap():
    s = _Sess()
    try:
        cap = W.steps_run_cap(s.wf)
        s.through("performance")                     # 8 runs; mix, holistic, master owed: room 22 - 8 - 3 = 11
        n = 0
        while True:
            frm, to = ("performance", "palette") if n % 2 else ("groove", "brief")
            r = QU.request(s.sdir, frm, to, f"s{n}", "r", requeue_self=False)
            n += 1
            if r["status"] == "open_item":
                break
            if r["status"] == "held":                # a cap fired: dismiss the case to keep filling
                Q = s.Q()
                Q["resolver"] = None
                for q in Q["requests"]:
                    if q["status"] == "held":
                        q["status"] = "queued"
                for i in Q["items"]:
                    if i["status"] == "held":
                        i["status"] = "pending"
                QU.save(s.sdir, Q)
        Q = s.Q()
        assert Q["open_items"][-1]["source"] == "hard_cap"
        assert len([i for i in Q["items"] if i["status"] == "pending"]) == cap - 8 - 3
        st = SS.load_state(s.sdir)                   # fill the runs to the cap: next drops what is left
        st["steps_run"] += [{"unit": "brief", "result": "fail"}] * (cap - len(st["steps_run"]))
        SS.save_state(s.sdir, st)
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "retro" and nx["terminal"]["not_run"] == ["mix"]   # the retro comes first
        s.retro_done()
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "hard_cap" and nx["not_run"] == ["mix"]
        assert all(i["status"] in ("dropped", "done") for i in s.Q()["items"])
        try:
            SS.step_begin(s.sdir, "mix")
            assert False, "step_begin must refuse past the hard cap"
        except SS.SessionError:
            pass
    finally:
        s.close()


def test_holistic_has_no_enqueue_rights():
    s = _Sess()
    try:
        s.through("holistic")
        r = QU.request(s.sdir, "holistic", "mix", "a", "b")
        assert r["status"] == "open_item" and s.Q()["open_items"][-1]["unit"] == "holistic"
    finally:
        s.close()


def test_review_rounds():
    s = _Sess()
    try:
        s.passes("brief")
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "review" and nx["unit"] == "brief" and nx["model"] == "sonnet"
        assert QU.record_review(s.sdir, "brief", "fail", ["brief.general.R1: no feeling"])["action"] == "retry"
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["kind"] == "review_fix"
        s.passes("brief", by="review")
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "review" and nx["round"] == 2      # the re-run step is reviewed again
        r = QU.record_review(s.sdir, "brief", "fail", ["brief.general.R1: still none"])
        assert r["action"] == "move_on" and r["open_items"]
        assert QU.next_action(s.sdir)["unit"] == "palette"
        sc = json.load(open(os.path.join(s.sdir, "scorecard.json")))
        assert [e["round"] for e in sc["entries"] if e["kind"] == "review"] == [1, 2]
        assert all(e["role"] == "reviewer" for e in sc["entries"] if e["kind"] == "review")
    finally:
        s.close()


def test_a_review_pass_drops_the_units_earlier_review_items():
    """Retro 032 G5: mix failed two review rounds (its item went to open_items), re-ran on a request, recorded the
    missing figure and passed review; the stale item still went on to the owner. A pass drops the unit's own
    source-'review' items and nobody else's."""
    s = _Sess()
    try:
        s.passes("brief")
        QU.record_review(s.sdir, "brief", "fail", ["brief.general.R1: no feeling"])
        s.passes("brief", by="review")
        assert QU.record_review(s.sdir, "brief", "fail", ["brief.general.R1: still none"])["action"] == "move_on"
        assert [o for o in s.Q()["open_items"] if o["unit"] == "brief" and o["source"] == "review"]
        s.passes("palette")
        s.reviewed()
        Q = QU.load(s.sdir)
        QU.add_open_item(Q, "palette", "palette.general.R1: another unit's item", "review", "round2")
        QU.add_open_item(Q, "brief", "a ruling on the brief", "ruling", "R1")
        QU.save(s.sdir, Q)
        r = QU.request(s.sdir, "palette", "brief", "name the feeling", "the cast has nothing to serve")
        assert r["status"] == "queued", r
        s.passes("brief", by="palette")
        r = QU.record_review(s.sdir, "brief", "pass")
        assert r["action"] == "pass" and r["dropped"] == 1
        left = s.Q()["open_items"]
        assert not [o for o in left if o["unit"] == "brief" and o["source"] == "review"], left
        assert any(o["unit"] == "palette" and o["source"] == "review" for o in left)
        assert any(o["unit"] == "brief" and o["source"] == "ruling" for o in left)
    finally:
        s.close()


def test_step_and_review_rounds_agree():
    """A step's round (step-begin, its pack) is the review round its run leads to, as the review pack numbers it
    (028: a Mix re-run requested by Master was "round 2" in its pack and "round 1 of 2" in its review). The unit's
    run count is kept apart, as `attempt`."""
    s = _Sess()
    try:
        s.passes("brief")
        s.reviewed()                                            # round 1 passed
        st = SS.load_state(s.sdir)
        st["steps_run"].append({"unit": "brief", "result": "fail", "reopen": True})   # a re-run whose checks failed
        SS.save_state(s.sdir, st)
        assert PK.step_pack(s.sdir, "brief")["round"] == 1
        r = SS.step_begin(s.sdir, "brief", requested_by="palette", reason="test")
        assert r["round"] == 1 and r["attempt"] == 3, r
        assert "Review round 1 of 2" in PK.step_md(PK.step_pack(s.sdir, "brief"))
        SS.step_end(s.sdir, abort=True)
        s.passes("brief", by="palette")
        assert QU.next_action(s.sdir)["round"] == 1 == PK.review_pack(s.sdir, "brief")["round"]
        QU.record_review(s.sdir, "brief", "fail", ["brief.general.R1: no feeling"])
        assert PK.step_pack(s.sdir, "brief")["round"] == 2
        r = SS.step_begin(s.sdir, "brief", requested_by="review", reason="fix")
        assert r["round"] == 2 and r["attempt"] == 4, r
    finally:
        s.close()


def test_smart_invalidation_queues_only_failing_units():
    s = _Sess()
    try:
        s.through("groove")
        # form locked the tempo it was built on
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        L["blocks"].append(LG.new_block(L, "form", "form", "opus", 1, ["the head runs 4 bars at 120"],
                                        [{"text": "tempo 120", "layer": "harmony", "path": "/bpm"}], [],
                                        {"version": None, "readout": "-"}, layers={"harmony": {"bpm": 120}}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        QU.request(s.sdir, "groove", "harmony", "slower", "the ride swings better at 110", lock="L1")
        h = json.load(open(os.path.join(s.sdir, "project", "harmony.json")))
        h["bpm"] = 110
        json.dump(h, open(os.path.join(s.sdir, "project", "harmony.json"), "w"))
        s.passes("harmony", by="groove")
        Q = QU.sync(s.sdir)
        inv = Q["invalidation"][-1]
        assert inv["after"] == "harmony" and inv["queued"] == ["form"], inv
        assert any(i["unit"] == "form" and i["kind"] == "invalidation" for i in Q["items"])
        assert not any(i["unit"] == "melody" and i["kind"] == "invalidation" for i in Q["items"])
    finally:
        s.close()


# ---------------------------------------------------------------- packs

def test_resolver_pack_has_only_involved_docs():
    s = _Sess()
    try:
        s.through("parts")
        QU.request(s.sdir, "parts", "harmony", "a", "b", rules=["parts.jazz_swing_combo.R3"])
        QU.request(s.sdir, "parts", "harmony", "a2", "b2", rules=["harmony.jazz_swing_combo.R4"])
        p = PK.resolver_pack(s.sdir)
        assert p["docs"] and p["involved"] == ["harmony", "parts"]
        others = {"brief", "palette", "melody", "form", "groove", "performance", "mix", "holistic", "master"}
        for d in p["docs"]:
            assert os.path.splitext(os.path.basename(d))[0] not in others, d
        assert any(d.endswith("steps/harmony.md") for d in p["docs"]) and any(d.endswith("steps/parts.md")
                                                                              for d in p["docs"])
        assert p["rules"] == ["harmony.jazz_swing_combo.R4", "parts.jazz_swing_combo.R3"]
        md = PK.resolver_md(p)
        assert "melody.md" not in md and "a2" in md
    finally:
        s.close()


def test_review_pack_has_no_reasoning():
    s = _Sess()
    try:
        s.through("harmony")
        with open(os.path.join(s.sdir, "journal.md"), "w") as f:
            f.write("I chose a ii-V because SECRET-REASONING\n")
        p = PK.review_pack(s.sdir, "harmony")
        txt = json.dumps(p) + PK.review_md(p)
        assert "SECRET-REASONING" not in txt and "journal" not in txt
        assert all("/review/" in d or "review" in os.path.basename(d) for d in p["docs"]), p["docs"]
        with open(os.path.join(s.sdir, PK.PROMPT_FILE), "w") as f:
            f.write("PROMPT-WORDS: a quiet tram ride")
        p = PK.review_pack(s.sdir, "harmony")
        assert "PROMPT-WORDS" in PK.review_md(p)   # goals cite the prompt as evidence (brief R3, R6)
    finally:
        s.close()


def test_review_packs_carry_statements_and_change_records():
    """028's review notes: the performance reviewer judged R8 without the sections' statements, and the holistic
    change records carried no layer. The performance pack lists each section's statement, lead and soloist; the
    holistic pack lists every change record with the layer it names and the file it sits in."""
    s = _Sess()
    try:
        s.through("mix")
        pj = os.path.join(s.sdir, "project")
        f = json.load(open(os.path.join(pj, "form.json")))
        f.setdefault("marks", {})["sections"] = {"head": {"statement": "plain", "lead": "lead"},
                                                 "solo": {"lead": "comp", "soloist": "piano"}}
        json.dump(f, open(os.path.join(pj, "form.json"), "w"))
        pp = os.path.join(pj, "performance.json")
        pf = json.load(open(pp)) if os.path.exists(pp) else {}
        pf.setdefault("marks", {})["paraphrase"] = ["out_head"]
        json.dump(pf, open(os.path.join(pj, "performance.json"), "w"))
        p = PK.review_pack(s.sdir, "performance")
        assert p["statements"]["sections"]["head"] == {"statement": "plain", "lead": "lead"}, p["statements"]
        md = PK.review_md(p)
        assert '- head: statement "plain", lead "lead"' in md and 'soloist "piano"' in md, md
        assert 'performance.marks.paraphrase: ["out_head"]' in md
        assert "change_records" not in p
        mp = os.path.join(pj, "mix.json")
        m = json.load(open(mp)) if os.path.exists(mp) else {}
        m.setdefault("marks", {})["changes"] = [{"layer": "mix", "item": "mix.lead_level", "what": "lead +1 dB",
                                                 "before": -3.1, "after": -2.1}]
        json.dump(m, open(os.path.join(pj, "mix.json"), "w"))
        p = PK.review_pack(s.sdir, "holistic")
        assert p["change_records"] == [{"layer": "mix", "in": "mix", "item": "mix.lead_level", "what": "lead +1 dB",
                                        "before": -3.1, "after": -2.1}], p["change_records"]
        assert '"layer": "mix", "in": "mix", "item": "mix.lead_level"' in PK.review_md(p)
    finally:
        s.close()


# ---------------------------------------------------------------- lead modes (V2 9)

def test_vocal_ready_guide_export():
    layers = copy.deepcopy(JAZZ_LAYERS)
    s = _Sess(lead_mode="vocal-ready", layers=layers)
    try:
        br = json.load(open(os.path.join(s.sdir, "project", "brief.json")))
        assert br["lead_mode"] == "vocal_ready"
        L = LY.read_layers(os.path.join(s.sdir, "project"))
        P, notes = LY.merge(L, tempo_layer="harmony", bass="parts")
        assert P["tracks"]["tp"]["mute"] and any("guide" in n for n in notes)
        Pg, _ = LY.merge(L, tempo_layer="harmony", bass="parts", guide=True)
        assert not Pg["tracks"]["tp"].get("mute")
        assert LM.vocal_ready_check(s.sdir, s.wf)["result"] == "fail"        # not exported yet
        rep = LM.export_guide(s.sdir, s.wf, ref_stem=False)
        assert os.path.basename(rep["midi"]) == "guide_melody.mid" and rep["notes"] == 16 and rep["guide_tracks"] == ["tp"]
        with open(rep["midi"], "rb") as f:
            assert f.read(4) == b"MThd"
        assert LM.vocal_ready_check(s.sdir, s.wf)["result"] == "pass"
        notes, _, _ = LM.guide_notes(L, s.wf)
        assert [n[2] for n in notes] == [72, 74, 76, 79] * 4      # one bar, four bars of form
        m = json.load(open(os.path.join(s.sdir, "project", "melody.json")))
        m["patterns"]["head"]["tp"] = "0:C5:16"
        json.dump(m, open(os.path.join(s.sdir, "project", "melody.json"), "w"))
        assert LM.vocal_ready_check(s.sdir, s.wf)["result"] == "fail"        # stale export
        # performance must not perform the guide
        L["performance"] = {"patterns": {"perf": {"tp": "0:C5:4"}}}
        errs, _ = LM.check(L)
        assert errs
    finally:
        s.close()


def test_no_voice_mode():
    """Owner decision 2026-12-01: Spectre makes instrumentals only. There is no voice lead mode; a wordless
    synthesised voice (vox2) is an instrument like any other and needs no lyrics."""
    L = copy.deepcopy(JAZZ_LAYERS)
    L["brief"] = {"lead_mode": "voice"}
    try:
        LM.check(L)
        raise AssertionError("voice is not a lead mode")
    except KeyError:
        pass
    L["brief"] = {}
    L["palette"]["tracks"]["hey"] = {"inst": {"type": "vox2"}, "role": "pad"}
    L["melody"]["patterns"]["head"]["hey"] = "0:C4:4"
    errs, warns = LM.check(L)
    assert errs == [] and not any("hey" in w for w in warns)


# ---------------------------------------------------------------- remix, remaster, new version (V2 7.4)

from v2 import remix as RM  # noqa: E402


def _lock(s, unit, text, layer, path, layers):
    P = os.path.join(s.sdir, "ledger.json")
    L = LG.load(P)
    L["blocks"].append(LG.new_block(L, unit, unit, "opus", 1, [text], [{"text": text, "layer": layer, "path": path}],
                                    [], {"version": "v001", "readout": "-"}, layers=layers))
    LG.save(P, L)
    return L["blocks"][-1]["locked"][0]["id"]


def test_reopen_refused_until_the_track_is_finished():
    s = _Sess()
    try:
        s.through("mix")
        try:
            RM.reopen(s.sdir, "mix", "brighter top")
            assert False, "an unfinished track is not reopened"
        except RM.RemixError as e:
            assert "not finished" in str(e)
    finally:
        s.close()


def test_reopen_moves_the_track_to_a_later_engine_on_the_owners_call():
    """030: the owner heard the old engine's mistuned samples; a pass can move the track to the engine that corrects
    them (brief.engine), recorded in the reopen block. Not on a remaster, and only to a version that exists."""
    s = _Sess()
    try:
        json.dump({"marks": {"master_gain": 0.8}}, open(os.path.join(s.sdir, "project", "mix.json"), "w"))
        bp = os.path.join(s.sdir, "project", "brief.json")
        b = json.load(open(bp))
        b.pop("engine", None)
        json.dump(b, open(bp, "w"))
        s.through("master")
        s.retro_done()
        for unit, eng, why in (("master", SS.ENGINE_VERSION, "remaster"), ("mix", SS.ENGINE_VERSION + 1, "versions")):
            try:
                RM.reopen(s.sdir, unit, "tuning", engine=eng)
                assert False, (unit, eng)
            except RM.RemixError as e:
                assert why in str(e), e
        r = RM.reopen(s.sdir, "mix", "the guitar sounds out of tune", engine=SS.ENGINE_VERSION)
        assert r["engine"] == {"from": 1, "to": SS.ENGINE_VERSION}
        assert json.load(open(bp))["engine"] == SS.ENGINE_VERSION
        blk = LG.load(os.path.join(s.sdir, "ledger.json"))["blocks"][-1]
        assert blk["unit"] == "pass:2" and LG.check_block(blk) == []
        assert any(f"brief.engine 1 -> {SS.ENGINE_VERSION}" in d for d in blk["decisions"]), blk
    finally:
        s.close()


def test_remix_pass_reopens_mix_and_runs_the_tail_again():
    s = _Sess()
    try:
        mix = {"marks": {"master_gain": 0.8}}   # a valid layer: the completion gate checks every unit (G1)
        json.dump(mix, open(os.path.join(s.sdir, "project", "mix.json"), "w"))
        hl = _lock(s, "harmony", "tempo 120", "harmony", "/bpm", {"harmony": {"bpm": 120}})
        ml = _lock(s, "mix", "bus gain", "mix", "/marks/master_gain", {"mix": mix})
        s.through("master")
        s.retro_done()
        assert QU.next_action(s.sdir)["action"] == "done"
        try:
            RM.reopen(s.sdir, "harmony", "new chords")
            assert False, "a composition unit needs --new-version"
        except RM.RemixError as e:
            assert "new version" in str(e)
        r = RM.reopen(s.sdir, "mix", "the top end is dull against the catalogue target", render="v009")
        assert (r["n"], r["kind"], r["units"], r["cap"]) == (2, "remix", ["mix", "holistic", "master"], 6)
        assert r["released"] == [ml]
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        assert L["blocks"][-1]["unit"] == "pass:2" and L["blocks"][-1]["released"] == [ml]
        assert LG.check_block(L["blocks"][-1]) == []
        m, _ = LG.effective_locks(L)
        assert m[("harmony", "/bpm")]["id"] == hl and ("mix", "/marks/master_gain") not in m
        bad, _ = LG.check_locks(L, {"harmony": {"bpm": 120}, "mix": {"marks": {"master_gain": 0.5}}})
        assert bad == []                                   # the mix may change; the tempo lock holds
        bad, _ = LG.check_locks(L, {"harmony": {"bpm": 110}, "mix": {"marks": {"master_gain": 0.5}}})
        assert [v["lock"]["id"] for v in bad] == [hl]
        Q = s.Q()
        assert Q["passes"][0]["pass"] == 1 and Q["items"] == [] and Q["review"] == {}
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["unit"] == "mix" and "pass 2" in nx["say"]
        p = PK.step_pack(s.sdir, "mix")
        assert p["why"]["kind"] == "remix" and p["why"]["pass"] == 2
        assert "pass 2" in PK.step_md(p)
        try:
            SS.step_begin(s.sdir, "harmony")
            assert False, "a unit outside the pass is frozen"
        except SS.SessionError as e:
            assert "frozen" in str(e)
        s.passes("mix")
        r2 = QU.request(s.sdir, "mix", "melody", "louder head", "buried")
        assert r2["status"] == "open_item" and s.Q()["open_items"][-1]["source"] == "frozen"
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "review" and nx["unit"] == "mix" and nx["round"] == 1   # reviewed again
        s.reviewed()
        assert QU.next_action(s.sdir)["unit"] == "holistic"    # the holistic pass runs again
        s.passes("holistic", "master")
        s.reviewed()
        s.retro_done()                                     # every pass gets its own retro
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "done" and nx["pass"] == 2 and "approval by ear" in nx["say"]
        st = SS.load_state(s.sdir)
        assert SS.runs_used(st) == 3 and SS.run_cap(st, s.wf) == 6
        sc = json.load(open(os.path.join(s.sdir, "scorecard.json")))
        assert any(e["kind"] == "reopen" and e.get("result") == "remix" and e.get("from") == "owner"
                   for e in sc["entries"])
        assert "pass 2" in SS.status(s.sdir)
    finally:
        s.close()


def test_remaster_and_new_version():
    s = _Sess()
    try:
        s.through("master")
        s.retro_done()
        r = RM.reopen(s.sdir, "master", "the owner hears it too loud", render="v009")
        assert (r["kind"], r["units"], r["cap"]) == ("remaster", ["master"], 2)
        assert QU.next_action(s.sdir)["unit"] == "master"
        s.passes("master")
        s.reviewed()
        s.retro_done()
        assert QU.next_action(s.sdir)["action"] == "done"
        r = RM.reopen(s.sdir, "harmony", "the owner asked for a darker bridge", new_version=True)
        assert r["n"] == 3 and r["kind"] == "new_version" and r["units"][0] == "harmony"
        assert r["units"][-1] == "master" and r["cap"] == 2 * len(r["units"])
        assert QU.next_action(s.sdir)["unit"] == "harmony"
        assert [p["n"] for p in RM.passes(s.sdir)] == [2, 3]
    finally:
        s.close()



def test_last_run_failing_its_checks_closes_capped():
    """029: a remaster's last master run (2 of 2) failed phone.top_end, which only the frozen holistic pass could fix;
    step-end kept the step open with no exit (no run left, nothing to hand off to). The last run under the hard cap
    closes as 'capped', its failures become an open item, and the pass ends so a remix pass can fix them."""
    state = {"fail": False}
    real = SS.run_checks

    def fake(sdir, unit, wf, layers, S, base, rep, audio=True):    # the registry needs a render: stubbed
        if state["fail"]:
            rep["failures"].append("phone.top_end: fail, tag 1 +7.1 dB")
        return {}

    def block(s):
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        b = LG.new_block(L, "master", "master", "opus", 1, ["remaster"], [], ["phone.top_end for holistic"],
                         {"version": "v009", "readout": "-"}, layers={})
        LG.append(L, b)
        LG.save(os.path.join(s.sdir, "ledger.json"), L)

    SS.run_checks = fake
    s = _Sess()
    try:
        s.through("master")
        s.retro_done()
        Q = s.Q()                                              # pass-1 leftovers (029: four stale ones)
        QU.add_open_item(Q, "master", "failing checks, no room to re-run (hard cap): no report for v031", "hard_cap")
        QU.add_open_item(Q, "master", "checks fail on the finished layers (x): no report for v050", "check")
        QU.add_open_item(Q, "master", "a reviewer's note", "review")
        QU.save(s.sdir, Q)
        RM.reopen(s.sdir, "master", "too loud", render="v009")
        state["fail"] = True
        SS.step_begin(s.sdir, "master")
        block(s)
        rep = SS.step_end(s.sdir)
        assert not rep["ok"] and not rep.get("capped") and SS.load_state(s.sdir)["current"]   # run 1: stays open
        SS.step_end(s.sdir, abort=True)
        SS.step_begin(s.sdir, "master")
        block(s)
        rep = SS.step_end(s.sdir)                 # run 2 of 2: no run left
        assert rep.get("capped") and not rep["ok"], rep
        st = SS.load_state(s.sdir)
        assert st["current"] is None and st["steps_run"][-1]["result"] == "capped"
        mine = [o["text"] for o in s.Q()["open_items"] if o["unit"] == "master"]
        assert len(mine) == 2 and "phone.top_end" in mine[1] and mine[0] == "a reviewer's note", mine   # G2
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "retro" and nx["terminal"]["action"] == "hard_cap", nx
        s.retro_done()
        r = RM.reopen(s.sdir, "holistic", "fix tag 1's top end")   # the fix's route is open
        assert r["kind"] == "remix" and r["units"] == ["holistic", "master"]
    finally:
        SS.run_checks = real
        s.close()


def test_check_open_items_clear_when_the_unit_passes_again():
    """029 retro G2: a unit's failing-check open items (invalidation, completion gate, capped step-end) outlived the
    runs that answered them; when the unit's checks run again and pass, none is left."""
    real = SS.run_checks
    SS.run_checks = lambda *a, **k: {}                         # the registry needs a render: stubbed, passing
    s = _Sess()
    try:
        s.through("master")
        s.retro_done()
        RM.reopen(s.sdir, "master", "too loud", render="v009")
        Q = s.Q()
        QU.add_open_item(Q, "master", "failing checks, no room to re-run (hard cap): no report for v031", "hard_cap")
        QU.add_open_item(Q, "mix", "failing checks, no room to re-run (hard cap): x", "hard_cap")
        QU.save(s.sdir, Q)
        SS.step_begin(s.sdir, "master")
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, "master", "master", "opus", 1, ["remaster"], [], [],
                                  {"version": "v009", "readout": "-"}, layers={}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        rep = SS.step_end(s.sdir)
        assert rep["ok"], rep["failures"]
        assert [o["unit"] for o in s.Q()["open_items"]] == ["mix"]   # master's is answered; mix's stays
    finally:
        SS.run_checks = real
        s.close()


def test_v2_state_goes_to_the_bucket_for_fetch():
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import upload_track as U
    for rel in ("v2.json", "ledger.json", "scorecard.json", "queue.json", "original_prompt.md", "project/mix.json"):
        assert U.object_name(rel) == "v2/" + rel, rel
    assert U.object_name("project.json") == "project.json" and U.object_name("build.py") == "tools/build.py"

if __name__ == "__main__":
    fails = 0
    for k, fn in list(globals().items()):
        if k.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"ok   {k}")
            except Exception as e:  # noqa: BLE001
                fails += 1
                import traceback
                traceback.print_exc()
                print(f"FAIL {k}: {e}")
    sys.exit(1 if fails else 0)


def test_groove_declares_feel_performance_overrides():
    """groove.md R1: Groove declares push_ms/humanize for the rhythm players; Performance may override per track."""
    from v2 import layers as LY
    assert not LY.validate_layer("groove", {"tracks": {"ride": {"swing8": 0.69, "push_ms": 0, "humanize": "none"}}})
    assert LY.validate_layer("groove", {"tracks": {"ride": {"gain_db": -3}}})   # mix's key stays mix's
    assert not LY.validate_layer("performance", {"tracks": {"ride": {"push_ms": 20}}})
    assert not LY.validate_layer("performance", {"tracks": {"guitar": {"swing8": 0.63}}})   # the lead's swing
    assert LY.validate_layer("performance", {"tracks": {"guitar": {"dyn": 0.5}}})           # groove's own key


def test_open_step_withdraws_its_own_request():
    """V2 7.1: a request the open step filed can be taken back before the target runs (pilot 028: an engine fix let
    Performance set the lead's swing8 itself)."""
    s = _Sess()
    try:
        s.through("parts")
        st = SS.load_state(s.sdir)
        st["current"] = {"unit": "performance"}
        SS.save_state(s.sdir, st)
        r = QU.request(s.sdir, "performance", "groove", "add swing8", "the lead's swing")
        assert r["status"] == "queued"
        with pytest.raises(QU.QueueError):
            QU.withdraw(s.sdir, "parts", r["request"]["id"], "x")        # not the open step
        with pytest.raises(QU.QueueError):
            QU.withdraw(s.sdir, "performance", r["request"]["id"], "")   # no reason
        QU.withdraw(s.sdir, "performance", r["request"]["id"], "engine fix: performance owns the lead's swing8")
        Q = s.Q()
        assert Q["requests"][0]["status"] == "withdrawn"
        assert all(i["status"] == "dropped" for i in Q["items"])
        with pytest.raises(QU.QueueError):
            QU.withdraw(s.sdir, "performance", r["request"]["id"], "again")
    finally:
        s.close()


def test_open_step_replaces_its_own_ledger_block():
    """The open step rewrites the block it added in this run (pilot 028: an open line went stale mid-step); earlier
    blocks stay untouchable and lock ids are kept."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("v2cli", os.path.join(ROOT, "tools", "v2.py"))
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    s = _Sess()
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        base = [s.sdir, "--decision", "d"]
        assert cli.main(["ledger", "replace"] + base) != 0             # nothing added yet
        cli.main(["ledger", "add"] + base + ["--lock", "text lock", "--open", "stale"])
        L = json.load(open(os.path.join(s.sdir, "ledger.json")))
        n, lid = len(L["blocks"]), L["blocks"][-1]["locked"][0]["id"]
        cli.main(["ledger", "replace"] + base + ["--lock", "text lock", "--open", ""])
        L = json.load(open(os.path.join(s.sdir, "ledger.json")))
        assert len(L["blocks"]) == n and L["blocks"][-1]["open"] == [] and L["blocks"][-1]["locked"][0]["id"] == lid
    finally:
        s.close()


def test_retro_gathers_incidents_checks_creativity_and_writes_rules():
    import shutil
    from v2 import retro as RT
    s = _Sess()
    try:
        s.through("parts")
        r = QU.request(s.sdir, "mix", "parts", "drop the pad an octave", "masks the lead",
                       rules=["mix.general.R2"])
        assert r["status"] == "queued"
        inc = RT.incidents(s.sdir)
        assert any(i["kind"] == "request" and i["to"] == "parts" for i in inc)
        p = RT.retro_pack(s.sdir)
        assert p["model"] == "fable" and p["check_model"] == "sonnet"
        assert "docs/steps/mix.md" in p["involved_docs"] and "docs/genres/jazz_swing_combo/parts.md" in p["involved_docs"]
        assert "Incidents in this pass" in RT.retro_md(p)
        rep = {"summary": "one avoidable loop-back",
               "incidents": [{"id": "I1", "unit": "mix", "what": "pad masked the lead", "cost": "1 re-run",
                              "cause": "missing_rule"}],
               "proposals": [
                   {"id": "P1", "incident": "I1", "action": "add", "scope": "general", "step": "parts", "tag": "guide",
                    "text": "Run clarity.masked_share on the parts render before handing on.", "why": "a re-run"},
                   {"id": "P2", "incident": "I1", "action": "add", "scope": "jazz_swing_combo", "step": "parts",
                    "tag": "judge", "text": "Name the comper's register in the ledger.", "why": "a re-run",
                    "goal": {"title": "The comper's register is named.", "evidence": "the ledger",
                             "fail_when": "no register is named"}},
                   {"id": "P3", "incident": "I1", "action": "amend", "scope": "general", "step": "mix",
                    "tag": "guide", "rule": "mix.general.R2", "text": "Name the masker when you queue it.",
                    "why": "a re-run"},
                   {"id": "P4", "incident": "I1", "action": "add", "scope": "general", "step": "parts", "tag": "guide",
                    "text": "Keep pads an octave under the lead.", "why": "taste"},
                   {"id": "P5", "incident": "I1", "action": "amend", "scope": "general", "step": "holistic",
                    "tag": "guide", "rule": "holistic.general.R10",
                    "text": "A warn left after the pass gets its own Open items line.", "why": "a review round"}],
               "engine_gaps": ["role_empty ignores a form soloist"]}
        bad = dict(rep, proposals=[dict(rep["proposals"][0], tag="tool", scope="pop_rock")])
        try:
            RT.end(s.sdir, bad)
            assert False, "a [tool] rule and a foreign genre are refused"
        except RT.RetroError as e:
            assert "tag must be" in str(e) and "scope must be" in str(e)
        # the retro waits for the track to be done: the queue still has work
        assert QU.next_action(s.sdir)["action"] == "run_step"
        RT.end(s.sdir, rep, tokens_in=1000, tokens_out=200, cost_usd=0.5)
        assert RT.state(s.sdir)["status"] == "proposed"
        cp = RT.check_pack(s.sdir)
        assert "would it forbid or steer" in RT.check_md(cp) and "docs/steps/parts.md" in cp["rule_room_in"]
        try:
            RT.verdict(s.sdir, keep=["P1", "P5"], drop=["P4: a voicing"])
            assert False, "every proposal needs a verdict"
        except RT.RetroError as e:
            assert "missing" in str(e)
        try:
            RT.verdict(s.sdir, keep=["P1", "P2", "P3", "P5"], drop=["P4"])
            assert False, "a drop needs a reason"
        except RT.RetroError as e:
            assert "say why" in str(e)
        RT.verdict(s.sdir, keep=["P1", "P2", "P3", "P5"], drop=["P4: prescribes a voicing"])
        repo = os.path.join(s.tmp.name, "repo")
        for rel in ("docs/steps/parts.md", "docs/steps/mix.md", "docs/genres/jazz_swing_combo/parts.md",
                    "docs/genres/jazz_swing_combo/review/parts.md", "docs/steps/holistic.md",
                    "docs/steps/review/holistic.md", "docs/v2/retros.md"):
            os.makedirs(os.path.dirname(os.path.join(repo, rel)), exist_ok=True)
            shutil.copy(os.path.join(ROOT, rel), os.path.join(repo, rel))
        n_gen = sum(1 for ln in open(os.path.join(ROOT, "docs/steps/parts.md")) if "**parts.general.R" in ln)
        applied = RT.apply(s.sdir, repo=repo)
        assert set(applied) == {"P1", "P2", "P3", "P5"}
        # amending a [tool] rule touches no goal; amending a [judge] rule extends its goal (no silent goal drift)
        assert "goal_doc" not in applied["P3"] and applied["P5"]["goal_doc"] == "docs/steps/review/holistic.md"
        hg = open(os.path.join(repo, "docs/steps/review/holistic.md")).read()
        assert "  - Also fail when (retro 001-test, P5): A warn left after the pass" in hg
        assert hg.index("Also fail when (retro 001-test, P5)") > hg.index("`holistic.general.R10`")
        assert applied["P1"]["rule"] == f"parts.general.R{n_gen + 1}"
        txt = open(os.path.join(repo, "docs/steps/parts.md")).read()
        assert f"- **parts.general.R{n_gen + 1}** [guide] Run clarity.masked_share" in txt
        assert txt.index(f"parts.general.R{n_gen + 1}**") < txt.index("## Rule room")   # inside the Rules section
        g = open(os.path.join(repo, "docs/genres/jazz_swing_combo/review/parts.md")).read()
        assert f"- `{applied['P2']['rule']}` **The comper's register is named.**" in g
        m = open(os.path.join(repo, "docs/steps/mix.md")).read()
        i = m.index("**mix.general.R2**")
        assert m.index("*Retro (001-test, P3):* Name the masker") < m.index("**mix.general.R3**") and \
            m.index("*Retro (001-test, P3):*") > i
        log = open(os.path.join(repo, "docs/v2/retros.md")).read()
        assert "## 001-test (jazz_swing_combo), pass 1" in log and "Dropped P4 (creativity check: prescribes" in log
        assert "Engine gap G1 (fixed in the retro, before delivery): role_empty" in log
        # the gaps are fixed before delivery: the retro stays open on them (owner, 2026-12-01)
        assert RT.state(s.sdir)["status"] == "fixing"
        assert QU.next_action(s.sdir)["action"] == "run_step"          # the track itself is not done yet here
        assert RT._pending(RT.state(s.sdir), "fixing", "001-test", None, None, "done")["action"] == "retro_fix"
        g2 = RT.add_gap(s.sdir, "mix.lead_level reads unweighted RMS")
        assert g2["id"] == "G2" and g2["by"] == "orchestrator"
        for kw in ({}, {"fixed": "abc123"}, {"fixed": "abc", "deferred": "ok"}):
            try:
                RT.close_gap(s.sdir, "G1", repo=repo, **kw)
                assert False, kw
            except RT.RetroError:
                pass
        RT.close_gap(s.sdir, "G1", fixed="abc123", test="test_x", repo=repo)
        assert RT.state(s.sdir)["status"] == "fixing"
        RT.close_gap(s.sdir, "G2", deferred="owner: leave it for now", repo=repo)
        assert RT.state(s.sdir)["status"] == "done"
        log = open(os.path.join(repo, "docs/v2/retros.md")).read()
        assert "  - G1 fixed in abc123 (test test_x): role_empty" in log
        assert "  - G2 deferred with the owner's consent: owner: leave it for now" in log
        sc = json.load(open(os.path.join(s.sdir, "scorecard.json")))
        assert [e["step"] for e in sc["entries"] if e["kind"] == "retro"] == ["retro", "retro_check", "apply",
                                                                             "fix", "fix"]
    finally:
        s.close()



def test_invalidation_skips_a_steps_own_diff_checks():
    """After Mix re-runs, the holistic pass's snapshot-diff checks would count Mix's change as its own (pilot 028)."""
    from v2 import checkrun as CR
    hol = next(s for s in L.lib()["steps"] if s["id"] == "holistic")["checks"]
    assert set(CR.OWN_DIFF) <= set(hol) and "holistic.locks_intact" not in CR.OWN_DIFF


def test_melody_before_palette_plays_a_stand_in():
    """Genres whose Song or Melody runs before Palette (pop_rock, latvian, ...): the melody's track is a stand-in
    with a warning until palette casts it; once palette exists, an uncast track is an error again."""
    lay = {"brief": {"proposed": {"bpm": 112, "key": "D minor"}},
           "harmony": {"bpm": 112, "key": "D minor", "charts": {"v": "Dm:16"}},
           "melody": {"patterns": {"m": {"bars": 1, "lead": {"notes": "D4:4 F4:4 E4:4 D4:4"}}}}}
    errs, warns = LY.validate(lay)
    assert not errs and any("stand-in" in w for w in warns)
    P, _ = LY.merge(lay)
    assert P["tracks"]["lead"]["inst"] == LY.STANDIN and P["tracks"]["lead"]["role"] == "lead"
    lay["palette"] = {"tracks": {"keys": {"inst": {"type": "piano"}}}}
    errs, _ = LY.validate(lay)
    assert any("palette does not define" in e for e in errs)


from v2 import scorecard as SCD  # noqa: E402


def test_retried_step_end_counts_the_agent_once():
    """The orchestrator passes the agent's running total; a failed step-end then a retry must not double it."""
    S = {"entries": []}
    SCD.add(S, kind="step", unit="parts", step="parts", role="creative", result="begun")
    first = SS._usage_delta(S, "parts", 1000, 50, 2.0)
    assert first == [1000, 50, 2.0]
    SCD.add(S, kind="step", unit="parts", step="parts", role="creative", result="fail",
            tokens_in=first[0], tokens_out=first[1], cost_usd=first[2])
    assert SS._usage_delta(S, "parts", 1000, 50, 2.0) == [0, 0, 0.0]
    assert SS._usage_delta(S, "parts", 1200, 60, 2.5) == [200, 10, 0.5]
    assert SS._usage_delta(S, "parts", None, None, None) == [None, None, None]
    SCD.add(S, kind="step", unit="parts", step="parts", role="creative", result="begun")  # a new run starts fresh
    assert SS._usage_delta(S, "parts", 900, 40, 1.0) == [900, 40, 1.0]


def test_lock_released_ignores_a_lock_the_unit_retook():
    """A unit re-run for a request relocks the same path; its superseded first lock is not 'released'."""
    from v2 import checkrun as CR
    s = _Sess()
    try:
        P = os.path.join(s.sdir, "ledger.json")
        layers = copy.deepcopy(JAZZ_LAYERS)
        L = LG.load(P)
        lk = [{"text": "sections", "layer": "form", "path": "/arrangement"}]
        LG.append(L, LG.new_block(L, "form", "form", "fable", 1, ["sections"], lk, [], {"version": None, "readout": "-"}, layers=layers))
        layers = copy.deepcopy(layers)
        layers["form"]["arrangement"][0]["play"].append("extra")
        LG.append(L, LG.new_block(L, "form", "form", "fable", 2, ["play entry added"], lk, [], {"version": None, "readout": "-"}, layers=layers))
        LG.save(P, L)
        res = {r["id"]: r for r in CR.builtin(s.sdir, "form", s.wf, layers)}
        assert res["v2.lock_released"]["result"] == "pass", res["v2.lock_released"]
        layers = copy.deepcopy(layers)
        layers["form"]["arrangement"][0]["bars"] = 8  # a change no block re-took is still caught
        res = {r["id"]: r for r in CR.builtin(s.sdir, "form", s.wf, layers)}
        assert res["v2.lock_released"]["result"] == "fail"
    finally:
        s.close()


def test_rerun_may_change_its_own_locks_when_it_retakes_them():
    """A unit re-run after its review failed changes a path it locked itself: allowed when its new block locks the
    path again at the new value; a path it did not relock, or another unit's lock, still fails."""
    from v2 import session as SS
    L = {"blocks": []}
    layers = copy.deepcopy(JAZZ_LAYERS)
    LG.append(L, LG.new_block(L, "form", "form", "fable", 1, ["sections"],
                              [{"text": "sections", "layer": "form", "path": "/arrangement"}], [],
                              {"version": None, "readout": "-"}, layers=layers))
    n_old = len(L["blocks"])
    layers = copy.deepcopy(layers)
    layers["form"]["arrangement"][0]["play"].append("extra")
    bad, _ = LG.check_locks({"blocks": L["blocks"][:n_old]}, layers)
    assert len(bad) == 1
    still, retaken = SS._own_locks_retaken(L, n_old, "form", bad)
    assert still == bad and retaken == []                     # not relocked yet
    LG.append(L, LG.new_block(L, "form", "form", "fable", 2, ["play entry added"],
                              [{"text": "sections", "layer": "form", "path": "/arrangement"}], [],
                              {"version": None, "readout": "-"}, layers=layers))
    still, retaken = SS._own_locks_retaken(L, n_old, "form", bad)
    assert still == [] and len(retaken) == 1
    still, retaken = SS._own_locks_retaken(L, n_old, "mix", bad)  # someone else's lock binds
    assert still == bad and retaken == []


def test_owner_request_runs_units_in_order_then_holistic():
    s = _Sess()
    try:
        s.through("holistic")
        try:
            QU.owner_request(s.sdir, ["master"], "x", "y")
            assert False, "a unit that has not run is refused"
        except QU.QueueError as e:
            assert "not run yet" in str(e)
        r = QU.owner_request(s.sdir, ["mix", "groove"], "add a throw delay; ride the lead into it",
                             "the reviewer was right: the throws were planned and never made")
        assert r["units"] == ["mix", "groove", "holistic"]           # the holistic pass sees the change
        Q = s.Q()
        its = [i for i in Q["items"] if i["kind"] == "owner"]
        assert [i["unit"] for i in its] == ["mix", "groove", "holistic"]
        assert its[1]["after"] == [its[0]["id"]] and its[2]["after"] == [its[1]["id"]]
        assert not QU.edges(Q) and Q["requests"] == []               # no reopen-graph edge
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["unit"] == "mix" and "--requested-by owner" in nx["begin"]
        s.passes("mix", by="owner")
        s.reviewed()
        assert QU.next_action(s.sdir)["unit"] == "groove"           # the chain, not the workflow order
        sc = json.load(open(os.path.join(s.sdir, "scorecard.json")))
        assert sum(1 for e in sc["entries"] if e["kind"] == "reopen" and e.get("from") == "owner") == 3
    finally:
        s.close()


# ---------------------------------------------------------------- G1 (029): earlier units re-checked; the completion gate

POP_LAYERS = {
    "brief": {"genre": "pop_rock"},
    "palette": {"tracks": {"gtr": {"inst": {"type": "piano"}, "role": "lead"},
                           "bs": {"inst": {"type": "upright"}, "role": "bass"},
                           "dr": {"inst": {"type": "kick"}, "role": "kick"}}},
    "harmony": {"bpm": 120, "key": "C"},
    "melody": {"patterns": {"hook": {"gtr": "0:C5:2 4:D5:2 8:E5:2 12:G5:2"}}},
    "groove": {"patterns": {"beat": {"dr": "x..."}}},
    "parts": {"patterns": {"line": {"bs": "0:C2:16"}}},
}


def _masked_once_arranged(sdir, unit, steps, layers):
    """Parts' clarity.masked_share as 029 read it: it skips without an arrangement, fails once one exists."""
    if "parts" not in steps:
        return []
    if not (layers.get("form") or {}).get("arrangement"):
        return [{"id": "clarity.masked_share", "result": "skip", "message": "no arrangement"}]
    return [{"id": "clarity.masked_share", "result": "fail", "message": "bass 0.62 masked (max 0.45)"},
            {"id": "parts.some_warn", "result": "fail", "severity": "warn", "message": "a warning never queues"}]


def test_form_pass_rechecks_earlier_units():
    """029: palette, groove and parts checks skipped at their step-ends ('no arrangement'); parts'
    clarity.masked_share then failed on every render and nothing queued Parts. After Form's step-end the earlier
    passed units run their checks and the failing one is queued."""
    s = _Sess(layers=POP_LAYERS, genre="pop_rock", registry=_masked_once_arranged)
    try:
        s.through("parts")
        assert not any(i["unit"] == "parts" for i in s.Q()["items"])        # no arrangement yet: skipped
        with open(os.path.join(s.sdir, "project", "form.json"), "w") as f:
            json.dump({"arrangement": [{"name": "verse", "bars": 4, "play": ["hook", "beat", "line"]}]}, f)
        s.passes("form")
        Q = QU.sync(s.sdir)
        it = [i for i in Q["items"] if i["unit"] == "parts" and i["status"] == "pending"]
        assert len(it) == 1 and it[0]["kind"] == "invalidation" and "clarity.masked_share" in it[0]["spec"], Q["items"]
        assert "parts.some_warn" not in it[0]["spec"]
        rec = Q["invalidation"][-1]
        assert rec["earlier"] and rec["after"] == "form" and "parts" in rec["queued"]
        assert not any(i["unit"] in ("song", "palette", "groove") for i in Q["items"]), Q["items"]
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "review" and nx["unit"] == "form"
    finally:
        s.close()


def test_track_is_not_complete_while_an_error_check_fails():
    """A track is never complete with an enabled error check of any unit failing unqueued: the completion gate
    queues the unit once; a failure that persists after that run becomes an open item, then the track ends."""
    state = {"fail": True}

    def reg(sdir, unit, steps, layers):
        if unit != "parts":
            return []
        return [{"id": "clarity.masked_share", "result": "fail" if state["fail"] else "pass", "message": "0.54"}]

    s = _Sess(registry=reg)
    try:
        s.through("master")
        nx = QU.next_action(s.sdir)
        assert nx["action"] == "run_step" and nx["unit"] == "parts" and nx["kind"] == "invalidation", nx
        assert "clarity.masked_share" in nx["spec"]
        s.passes("parts", by="invalidation")
        s.reviewed()
        nx = QU.next_action(s.sdir)                       # still failing: reported, not looped
        assert nx["action"] == "retro", nx
        assert any(o["unit"] == "parts" and o["source"] == "check" and "clarity.masked_share" in o["text"]
                   for o in s.Q()["open_items"])
    finally:
        s.close()
    state["fail"] = False
    s = _Sess(registry=reg)
    try:
        s.through("master")
        assert QU.next_action(s.sdir)["action"] == "retro"   # nothing fails: complete as before
    finally:
        s.close()


def test_review_pack_lists_the_steps_views():
    """029: views are written to <session>/renders/views/<step>/ (engine/checks/views.py) and every pack said
    'Views: none'. The mix review pack lists mix's views (masking: the clarity table), not form's."""
    s = _Sess()
    try:
        s.through("mix")
        for step, names in (("mix", ("masking.json", "masking.png", "stereo.json")), ("form", ("energy_curve.json",))):
            d = os.path.join(s.sdir, "renders", "views", step)
            os.makedirs(d, exist_ok=True)
            for n in names:
                open(os.path.join(d, n), "w").write("{}")
        p = PK.review_pack(s.sdir, "mix")
        assert any(v.endswith("renders/views/mix/masking.json") for v in p["views"]), p["views"]
        assert any(v.endswith("renders/views/mix/masking.png") for v in p["views"])
        assert not any("/form/" in v for v in p["views"])
        md = PK.review_md(p)
        assert "renders/views/mix/masking.json" in md and "- none" not in md.split("## Views")[1].split("\n\n")[1]
        assert any(v.endswith("renders/views/form/energy_curve.json") for v in PK.review_pack(s.sdir, "form")["views"])
    finally:
        s.close()


def test_review_pack_shows_a_long_layer_whole():
    from v2 import packs as PK
    big = {"tracks": {f"t{i}": {"_": "x" * 300, "inst": {"type": "piano"}} for i in range(100)}}   # ~40k indented
    t = "\n".join(PK._layer_text(big, "palette"))
    assert json.loads(t) == big                                     # compact, whole, no silent cut
    huge = {"x": "y" * (PK.LAYER_CHARS + 10)}
    assert "read the rest in the session's project/palette.json" in PK._layer_text(huge, "palette")[-1]


def test_review_pack_keeps_a_long_layer_on_readable_lines():
    """029: a parts layer packed as one 41,901-character line, which an agent's file reader cuts at 2,000
    characters. Compact layers now run one member per line and wrap long strings at spaces."""
    import re
    from v2 import packs as PK
    notes = " ".join(f"{i}:Bb2:2:0.86" for i in range(400))      # ~5k characters, a part's note list
    big = {"patterns": {f"p{i}": {"gtrL": notes, "gtrR": notes + "  x"} for i in range(4)}, "_": "y" * 300}   # under LAYER_CHARS
    t = "\n".join(PK._layer_text(big, "parts"))
    assert max(map(len, t.split("\n"))) <= PK.LINE_CHARS
    assert t.startswith(PK.WRAP_NOTE)
    body = t.split("\n", 1)[1]
    assert json.loads(re.sub(r" \\\n *", " ", body)) == big      # joined as the note says, it is the layer exactly
    one_line = {"tracks": {"a": {"_": "z " * 1200}}}                 # short overall, one line too long: wrapped too
    assert max(map(len, "\n".join(PK._layer_text(one_line, "palette")).split("\n"))) <= PK.LINE_CHARS


def test_holistic_may_move_a_lock_under_its_change_record():
    """docs/steps/holistic.md R4: the holistic pass moves a lock named in the item it closes, recorded in the layer's
    marks.changes with "lock"; step-end's lock gate allows that lock (and only for the holistic unit)."""
    from v2 import session as SS
    L = {"blocks": []}
    layers = copy.deepcopy(JAZZ_LAYERS)
    LG.append(L, LG.new_block(L, "form", "form", "fable", 1, ["sections"],
                              [{"text": "sections", "layer": "form", "path": "/arrangement"}], [],
                              {"version": None, "readout": "-"}, layers=layers))
    layers = copy.deepcopy(layers)
    layers["form"]["arrangement"][0]["play"].append("extra")
    lid = L["blocks"][0]["locked"][0]["id"]
    assert SS._holistic_record_locks(layers) == ()
    layers["form"].setdefault("marks", {})["changes"] = [{"layer": "form", "item": "x", "what": "y", "before": "a",
                                                          "after": "b", "lock": lid}]
    allow = SS._holistic_record_locks(layers)
    assert allow == (lid,)
    bad, ok = LG.check_locks(L, layers, allow=allow)
    assert bad == [] and len(ok) == 1


def test_failing_check_open_items_supersede_per_render():
    """029: after the hard cap every new premaster added another 'no room to re-run' item for master; the newest
    replaces the older one of the same unit and source, other items stay."""
    Q = {"open_items": []}
    QU.add_open_item(Q, "master", "keep me", "review")
    for v in ("v031", "v050", "v053"):
        QU.add_open_item(Q, "master", f"failing checks, no room to re-run (hard cap): no report for {v}", "hard_cap",
                         "run9", supersede="failing checks, no room to re-run")
    assert [i["text"] for i in Q["open_items"]] == ["keep me", "failing checks, no room to re-run (hard cap): no "
                                                    "report for v053"]


def test_state_changing_commands_wait_for_the_session_lock():
    """030: an agent's `review` and the orchestrator's `queue` ran at once and one save overwrote the other.
    tools/v2.py now holds the session's state lock per state-changing command, and state files are written atomically."""
    import subprocess
    import time
    s = _Sess()
    try:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cmd = [sys.executable, os.path.join(root, "tools", "v2.py"), "queue", s.sdir]
        with SS.state_lock(s.sdir):
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            time.sleep(3)
            assert p.poll() is None, "queue ran while another process held the session's state lock"
        out, err = p.communicate(timeout=60)
        assert p.returncode == 0, err.decode()
        # a read-only view does not wait on it
        with SS.state_lock(s.sdir):
            r = subprocess.run([sys.executable, os.path.join(root, "tools", "v2.py"), "status", s.sdir],
                               capture_output=True, timeout=60)
        assert r.returncode == 0, r.stderr.decode()
        assert not [f for f in os.listdir(s.sdir) if ".tmp" in f], "an atomic write left its temp file"
    finally:
        s.close()


# ---------------------------------------------------------------- the check result cache and versions (030 G10, G11)

POP_LAYERS = dict(copy.deepcopy(JAZZ_LAYERS), detail={"sections": {"A": {"auto": {"tp": {"gain_db": [[1, 2, -3]]}}}}})


def _fake_checks(CK):
    """Every check the pop_rock workflow runs before holistic, replaced by a cheap stand-in that reads what such a check
    reads: an audio check the render and the merged project, the others the merged project; mix.headroom's stand-in
    fails once the detail automation drops below -5 dB. Returns the saved registry and the ids."""
    from checks import config as CF
    from checks import registry as RG
    wf = W.load("pop_rock")
    steps = [s for u in W.units(wf) for s in u["steps"] if s not in ("holistic", "master")]
    ids = [c for c in CF.ids_for(steps, "pop_rock") if not c.startswith("holistic.")]

    def audio(ctx, step, p):
        if ctx.render is None:
            return {"skip": "no render"}
        return {"value": len(ctx.notes("written")), "threshold": 1}

    def plain(ctx, step, p):
        return {"value": len(ctx.notes("written")), "threshold": 0}

    def regress(ctx, step, p):
        g = min((v[2] for a in (ctx.P or {}).get("arrangement", []) for t in (a.get("auto") or {}).values()
                 for v in t.get("gain_db", [])), default=0)
        return {"value": g, "threshold": -5, "fail": g < -5}
    saved = dict(RG.REGISTRY)
    for cid in ids:
        c = RG.REGISTRY[cid]
        RG.REGISTRY[cid] = RG.Check(cid, audio if CK.AUDIO_NEEDS & set(c.needs) else plain, c.needs, "")
    RG.REGISTRY["mix.headroom"] = RG.Check("mix.headroom", regress, ("layers",), "")
    return saved, ids


def _fake_render(sdir, ver, layers, wf):
    P = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])[0]
    rd = os.path.join(sdir, "renders")
    os.makedirs(rd, exist_ok=True)
    with open(os.path.join(rd, f"{ver}.project.json"), "w") as f:
        json.dump(P, f)
    with open(os.path.join(rd, f"{ver}.meta.json"), "w") as f:
        json.dump({}, f)
    with open(os.path.join(rd, f"{ver}.wav"), "wb") as f:
        f.write(b"RIFF")


def _write_layer(sdir, ly, d):
    with open(os.path.join(sdir, "project", f"{ly}.json"), "w") as f:
        json.dump(d, f)


def test_holistic_reuses_mix_step_end_results_and_measures_a_change_once():
    """030 retro G10: holistic.no_regression re-ran every earlier step's checks on the snapshot and on the current
    layers (7 min 48 s at step-end, about 12 min for `check`). Through the result cache (engine/checks/cache.py) the
    before set reuses what Mix's step-end measured on the same layers and render, the after set measures only the
    checks whose inputs the pass changed, each once, and a second run measures nothing; the verdicts equal the
    uncached run's."""
    import checks as CK
    from checks import cache as CC
    from checks import config as CF
    from checks import registry as RG
    from checks import version as VE
    from checks.ctx import Ctx
    s = _Sess(layers=POP_LAYERS, genre="pop_rock")
    saved, ids = _fake_checks(CK)
    real_run_one = CK.run_one
    calls = []

    def counting(ctx, cid, step, audio=True):          # the counting stub in place of run_one
        calls.append((json.dumps(ctx._all_layers(), sort_keys=True), cid))
        return real_run_one(ctx, cid, step, audio=audio)
    try:
        wf = s.wf
        before = copy.deepcopy(POP_LAYERS)
        after = copy.deepcopy(POP_LAYERS)
        after["detail"]["sections"]["A"]["auto"]["tp"]["gain_db"] = [[1, 2, -6]]     # the pass's one-key change
        _fake_render(s.sdir, "v001", before, wf)
        _fake_render(s.sdir, "v002", after, wf)
        mix_steps = next(list(u["steps"]) for u in W.units(wf) if u["id"] == "mix")
        mixed = CK.run_unit(s.sdir, "mix", steps=mix_steps, wf=wf, genre="pop_rock")      # Mix's step-end
        steps = [x for u in W.units(wf) for x in u["steps"] if x not in ("holistic", "master")]

        def same(cid):     # judged with the same settings in the before set (a check also at Palette is judged there)
            a, b = CF.effective(cid, "mix", "pop_rock"), CF.effective(cid, CF.step_of(cid, steps, "pop_rock"), "pop_rock")
            return (a["severity"], a["params"]) == (b["severity"], b["params"])
        mix_ids = {r["id"] for r in mixed if r["result"] != "off" and same(r["id"])}
        key_b = json.dumps(Ctx(s.sdir)._all_layers(), sort_keys=True)
        s.through("mix")
        SS.step_begin(s.sdir, "holistic")
        _write_layer(s.sdir, "detail", after["detail"])

        def holistic():
            c = Ctx(s.sdir, unit="holistic", steps=["holistic"], genre="pop_rock", wf=wf)
            return real_run_one(c, "holistic.no_regression", "holistic")
        os.environ["SPECTRE_CHECK_CACHE"] = "0"
        try:
            plain = holistic()                                     # the uncached run, for the verdicts
        finally:
            os.environ.pop("SPECTRE_CHECK_CACHE")
        CK.run_one = counting
        first = holistic()
        n_first = list(calls)
        second = holistic()
        CK.run_one = real_run_one
        for k in ("result", "value", "items", "message"):
            assert first.get(k) == plain.get(k) == second.get(k), (k, plain.get(k), first.get(k), second.get(k))
        assert first["result"] == "fail" and "mix.headroom (mix): pass before, fail after" in first["items"]
        measured_before = {cid for lk, cid in n_first if lk == key_b}
        assert measured_before and mix_ids and not (measured_before & mix_ids), sorted(measured_before & mix_ids)   # Mix measured them
        for cid in [c for c in ids if CK.AUDIO_NEEDS & set(RG.REGISTRY[c].needs)]:
            per = [lk for lk, c in n_first if c == cid]
            assert len(per) == len(set(per)), (cid, len(per))      # once per set of layers at most
            if cid in mix_ids:
                assert len(per) <= 1, cid                          # Mix's checks: the after set only
        again = [cid for _, cid in calls[len(n_first):] if cid not in CC.NOCACHE and
                 CF.effective(cid, CF.step_of(cid, steps, "pop_rock"), "pop_rock")["severity"] != "off"]
        assert again == [], again                                  # the same layers again: nothing measured
    finally:
        CK.run_one = real_run_one
        RG.REGISTRY.clear()
        RG.REGISTRY.update(saved)
        VE._CODE.clear()
        s.close()


def test_check_cache_misses_when_an_input_changes():
    """A stored result is reused only when every input the check read is unchanged: the merged project, a raw layer,
    the render's files; SPECTRE_CHECK_CACHE=0 measures every time."""
    import checks as CK
    from checks import registry as RG
    from checks import version as VE
    from checks.ctx import Ctx
    s = _Sess(layers=POP_LAYERS, genre="pop_rock")
    saved = dict(RG.REGISTRY)
    n = {"P": 0, "layer": 0, "render": 0}

    def on_p(ctx, step, p):
        n["P"] += 1
        return {"value": len(ctx.P["arrangement"]), "threshold": 0}

    def on_layer(ctx, step, p):
        n["layer"] += 1
        return {"value": len(ctx.marks("detail")), "threshold": 0}

    def on_render(ctx, step, p):
        n["render"] += 1
        return {"value": ctx.render and ctx.render["ver"], "threshold": None}
    ids = ("mix.headroom", "mix.stage", "mix.width")
    try:
        for cid, fn, needs in zip(ids, (on_p, on_layer, on_render), (("layers",), ("layers",), ("render",))):
            RG.REGISTRY[cid] = RG.Check(cid, fn, needs, "")

        def run():
            c = Ctx(s.sdir, unit="mix", steps=["mix"], genre="pop_rock", wf=s.wf)
            return {cid: CK.run_cached(c, cid, "mix") for cid in ids}
        _fake_render(s.sdir, "v001", POP_LAYERS, s.wf)
        a = run()
        b = run()
        assert n == {"P": 1, "layer": 1, "render": 1} and all(b[k].get("cached") for k in b), (n, b)
        assert {k: v["message"] for k, v in a.items()} == {k: v["message"] for k, v in b.items()}
        _write_layer(s.sdir, "detail", dict(POP_LAYERS["detail"], marks={"note": "a mark only"}))  # same project
        run()
        assert n == {"P": 1, "layer": 2, "render": 1}, n
        os.utime(os.path.join(s.sdir, "renders", "v001.wav"), (1, 1))            # the render's file changed
        run()
        assert n == {"P": 1, "layer": 2, "render": 2}, n
        os.environ["SPECTRE_CHECK_CACHE"] = "0"
        try:
            run()
        finally:
            os.environ.pop("SPECTRE_CHECK_CACHE")
        assert n == {"P": 2, "layer": 3, "render": 3}, n
    finally:
        RG.REGISTRY.clear()
        RG.REGISTRY.update(saved)
        VE._CODE.clear()
        s.close()


def test_check_versions_name_what_changed_since_step_begin():
    """030 retro G11: a clarity method changed mid-Mix and three verdicts moved with nothing in the record. Every
    result carries `version` (code.settings) and, where it read clarity.json, `method`; step-begin stores the versions;
    `tools/v2.py check` prints the checks whose code changed since then, and step-end warns."""
    import subprocess
    import checks as CK
    import clarity as CL
    from checks import version as VE
    from checks.ctx import Ctx
    s = _Sess(layers=POP_LAYERS, genre="pop_rock")
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "song")
        st = VE.stored(s.sdir)
        assert st and st["versions"], "step-begin stored no check versions"
        ids = sorted(st["versions"])[:2]
        for cid in ids:                                  # their code changed since step-begin
            st["versions"][cid] = "00000000." + st["versions"][cid].split(".")[1]
        with open(os.path.join(s.sdir, ".v2", "snap", VE.FILE), "w") as f:
            json.dump(st, f)
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        r = subprocess.run([sys.executable, os.path.join(root, "tools", "v2.py"), "check", s.sdir, "song",
                            "--no-audio"], capture_output=True, text=True, timeout=300)
        line = [x for x in r.stdout.splitlines() if "changed since step-begin" in x]
        assert line and all(f"{cid} (code)" in line[0] for cid in ids), r.stdout[-2000:] + r.stderr[-2000:]
        res = CK.run_unit(s.sdir, "song", steps=W.unit(s.wf, "song")["steps"], wf=s.wf, genre="pop_rock",
                          audio=False)
        assert all(x.get("version") for x in res if x["result"] != "off" and CK.get(x["id"]))
        assert {x["id"] for x in res if x.get("changed_since_begin")} == set(ids)
        assert "changed since step-begin" in CK.changed_line(res)
        # clarity.json carries its method and version, and a check that read it carries the method
        stamp = CL.stamp(False)
        assert stamp == {"method": "window", "version": CL.version()} and CL.stamp(True)["method"] == "full"
        _fake_render(s.sdir, "v001", POP_LAYERS, s.wf)
        d = os.path.join(s.sdir, ".v2", "checks", "v001", "clarity")
        os.makedirs(d)
        with open(os.path.join(d, "clarity.json"), "w") as f:
            json.dump(dict(stamp, sections=[]), f)
        from checks.ctx import render_identity
        c = Ctx(s.sdir, genre="pop_rock", wf=s.wf)
        assert VE.method_of(c, ["clarity"]) is None          # no done.json: not known to be this render's run
        with open(os.path.join(d, "done.json"), "w") as f:   # the listen run's record, stamped with the render
            json.dump({"rc": 0, "stdout": "", "stderr": "", "render": render_identity(c.render)}, f)
        assert VE.method_of(Ctx(s.sdir, genre="pop_rock", wf=s.wf), ["clarity"]) == "window"
    finally:
        s.close()


def test_times_log_splits_a_steps_wall_time():
    """The timing log (engine/v2/times.py): the open step's renders, check runs, waits and step-end are logged with
    its unit, per-check times go to the log and the scorecard, and `report` splits the step's wall time into them,
    leaving the rest to the agent."""
    import time
    from v2 import times as TM
    s = _Sess(registry=lambda sdir, unit, steps, layers: [])
    try:
        first = W.unit_ids(s.wf)[0]
        SS.step_begin(s.sdir, first)
        st = SS.load_state(s.sdir)
        st["current"]["began"] = "2000-01-01T00:00:00Z"      # an hour-long step, ending now
        SS.save_state(s.sdir, st)
        TM.log(s.sdir, "render", 120.0, args="project")
        TM.log(s.sdir, "wait", 30.0, slot="render")
        TM.log(s.sdir, "cmd", 300.0, cmd="check")
        TM.log(s.sdir, "check", 250.0, id="mix.aliasing")
        TM.log(s.sdir, "check", 0.0, id="mix.aliasing", cached=True)
        with TM.timed(s.sdir, "listen"):
            time.sleep(0.05)
        e = TM.load(s.sdir)
        assert [x["kind"] for x in e] == ["render", "wait", "cmd", "check", "check", "listen"]
        assert all(x["unit"] == first and x["pass"] == 1 for x in e), e
        assert e[-1]["secs"] >= 0.05
        SS.step_end(s.sdir, abort=True)                    # an aborted run is timed as any other
        run = SS.load_state(s.sdir)["steps_run"][-1]
        assert run["end_began"] and run["ended"]
        rep = TM.report(s.sdir)
        row = rep["rows"][-1]
        t = row["times"]
        assert (t["render"], t["wait"], t["checks"]) == (120.0, 30.0, 300.0), t
        assert row["rest"] == pytest.approx(row["wall"] - sum(t.values()), abs=0.01)
        assert rep["slow_checks"][0] == {"id": "mix.aliasing", "runs": 1, "secs": 250.0}
        assert rep["cache_hits"] == 1
        assert "mix.aliasing" in TM.fmt(rep) and TM.session_of(os.path.join(s.sdir, "project")) == s.sdir
        TM.log(os.path.join(s.tmp.name, "nowhere"), "render", 1.0)   # outside a session: nothing, no error
    finally:
        s.close()


def test_a_measured_check_carries_its_time():
    from checks import run_one, run_cached
    from checks.ctx import Ctx
    s = _Sess()
    try:
        c = Ctx(s.sdir, layers={"brief": {"genre": "jazz_swing_combo"}}, genre="jazz_swing_combo")
        r = run_one(c, "brief.fields", "brief")
        assert isinstance(r["secs"], float) and r["secs"] >= 0
        from v2 import times as TM
        assert any(x["kind"] == "check" and x["id"] == "brief.fields" for x in TM.load(s.sdir))
        from v2 import scorecard as SC   # step-end records the time on the scorecard (030 pass 2 groove step-end
        S = {"entries": []}               # raised "unknown scorecard field 'secs'")
        SC.add(S, kind="check", unit="brief", step="brief", role="tool", id="brief.fields", result="pass",
               secs=r["secs"], cached=True)
        assert S["entries"][-1]["secs"] == r["secs"] and S["entries"][-1]["cached"] is True
    finally:
        s.close()


def test_invalidation_measures_only_the_checks_that_can_fail_a_unit():
    """030 pass 2: after every step the queue re-ran each passed unit's checks, Palette's warn-only audio checks
    (mix.aliasing, palette.lead_bite) included, about 3-12 minutes a step. Only an error check can fail a unit, so
    invalidation measures those alone; a normal check run still measures every check."""
    from checks import run_unit, config
    s = _Sess()
    try:
        lay = {"brief": {"genre": "jazz_swing_combo"}}
        full = run_unit(s.sdir, "brief", steps=["brief"], layers=lay, genre="jazz_swing_combo", audio=False)
        errs = run_unit(s.sdir, "brief", steps=["brief"], layers=lay, genre="jazz_swing_combo", audio=False,
                        errors_only=True)
        assert errs and {r["id"] for r in errs} < {r["id"] for r in full}
        assert all(r["severity"] == "error" for r in errs)
        assert {r["id"] for r in full if r["severity"] == "error"} == {r["id"] for r in errs}
    finally:
        s.close()


def test_check_failure_deferred_to_a_later_unit_that_runs_it():
    """031: palette's re-run (Form had given it the song) failed ring.tone on the lead's own held G4 and B4, a fix for
    Performance (vibrato) or Mix (level, a narrow cut); a request cannot reach a unit that has not run, the hard cap was
    far, so the step had no exit but --abort (losing its fix). step-end --defer <unit> closes it as deferred when every
    failure is a check the later, not yet run unit also runs; the failures become that unit's open item."""
    real = SS.run_checks

    def fake(sdir, unit, wf, layers, S, base, rep, audio=True):
        rep["failures"].append("ring.tone: fail, 2 against 0; 391.6 Hz G4")
        rep.setdefault("failed_checks", []).append("ring.tone")
        return {}

    def block(s, unit):
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, unit, unit, "fable", 1, ["x"], [], [], {"version": "v001", "readout": "-"},
                                  layers={}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)

    SS.run_checks = fake
    s = _Sess()
    try:
        s.through("melody")
        SS.step_begin(s.sdir, "form")
        block(s, "form")
        for bad, why in (("performance", "does not run at"), ("palette", "does not come after"),
                         ("nope", "not a unit")):
            rep = SS.step_end(s.sdir, defer=bad)
            assert not rep["ok"] and not rep.get("deferred") and SS.load_state(s.sdir)["current"], rep
            assert any(why in w for w in rep["warnings"]), rep["warnings"]
        rep = SS.step_end(s.sdir, defer="mix")
        assert rep.get("deferred") == "mix" and not rep["ok"], rep
        st = SS.load_state(s.sdir)
        assert st["current"] is None and st["steps_run"][-1]["result"] == "deferred"
        mine = [o for o in s.Q()["open_items"] if o["unit"] == "mix"]
        assert len(mine) == 1 and "ring.tone" in mine[0]["text"] and mine[0]["source"] == "form", mine
        # 033: the deferred step is done, so its review comes next, not the same step again
        nx = QU.next_action(s.sdir)
        assert (nx["action"], nx.get("unit")) == ("review", "form"), nx
        assert "form" in SS.passed_units(SS.load_state(s.sdir))
    finally:
        SS.run_checks = real
        s.close()


def test_a_deferred_item_is_dropped_once_the_receiving_unit_passes_its_checks():
    """Retro 033 G5: Form deferred events.highlight_drought to Mix; Mix ran it and passed (14 against 32), and the
    'deferred by form' open item was still in queue.json at delivery. The receiving unit's step-end drops it once
    every check it names passes there; a check that fails, warns or did not run keeps it."""
    real = SS.run_checks
    res = {"ring.tone": "fail"}

    def fake(sdir, unit, wf, layers, S, base, rep, audio=True):
        rep["check_results"] = dict(res)
        for cid, r in res.items():
            if r == "fail":
                rep["failures"].append(f"{cid}: fail, 2 against 0")
                rep.setdefault("failed_checks", []).append(cid)
        return {}

    def block(s, unit):
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, unit, unit, "fable", 1, ["x"], [], [], {"version": "v001", "readout": "-"},
                                  layers={}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)

    SS.run_checks = fake
    s = _Sess()
    try:
        s.through("melody")
        SS.step_begin(s.sdir, "form")
        block(s, "form")
        assert SS.step_end(s.sdir, defer="mix").get("deferred") == "mix"
        mine = [o for o in s.Q()["open_items"] if o["unit"] == "mix"]
        assert len(mine) == 1 and mine[0]["checks"] == ["ring.tone"], mine
        order = W.unit_ids(s.wf)
        s.reviewed()
        s.passes(*[u for u in order[order.index("form") + 1:order.index("mix")]])
        s.reviewed()
        SS.step_begin(s.sdir, "mix")
        block(s, "mix")
        res["ring.tone"] = "pass"
        rep = SS.step_end(s.sdir)
        assert rep["ok"], rep
        assert not [o for o in s.Q()["open_items"] if o["unit"] == "mix"], s.Q()["open_items"]
    finally:
        SS.run_checks = real
        s.close()
    # the rule itself, on an item written before the check ids were stored (033's queue.json)
    old = {"unit": "mix", "source": "form", "ref": "run3",
           "text": "deferred by form: its failing checks (events.highlight_drought, ring.tone) are this unit's to fix"}
    Q = {"open_items": [dict(old)]}
    assert QU.deferred_checks(old) == ["events.highlight_drought", "ring.tone"]
    assert QU.clear_deferred_items(Q, "mix", {"events.highlight_drought": "pass", "ring.tone": "warn"}) == 0
    assert QU.clear_deferred_items(Q, "detail", {"events.highlight_drought": "pass", "ring.tone": "pass"}) == 0
    assert QU.clear_deferred_items(Q, "mix", {"events.highlight_drought": "pass"}) == 0
    assert QU.clear_deferred_items(Q, "mix", {"events.highlight_drought": "pass", "ring.tone": "pass"}) == 1
    assert Q["open_items"] == []


def test_defer_refused_for_a_non_check_failure():
    """Only check failures defer: a step without its ledger block stays open whatever --defer says."""
    real = SS.run_checks
    SS.run_checks = lambda sdir, unit, wf, layers, S, base, rep, audio=True: {}
    s = _Sess()
    try:
        s.through("melody")
        SS.step_begin(s.sdir, "form")
        rep = SS.step_end(s.sdir, defer="mix")
        assert not rep["ok"] and not rep.get("deferred") and SS.load_state(s.sdir)["current"], rep
    finally:
        SS.run_checks = real
        s.close()


def _cli():
    import importlib.util
    spec = importlib.util.spec_from_file_location("v2cli_test", os.path.join(ROOT, "tools", "v2.py"))
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    return cli


def test_failing_step_end_names_the_unit_it_could_defer_to(capsys):
    """031 retro G3: --defer existed but nothing offered it. A step-end whose only failure is a check a later, not yet
    run unit also runs names that unit and the flag; one with a non-check failure does not."""
    cli = _cli()
    real = SS.run_checks

    def fake(sdir, unit, wf, layers, S, base, rep, audio=True):
        rep["failures"].append("ring.tone: fail, 2 against 0; 391.6 Hz G4")
        rep.setdefault("failed_checks", []).append("ring.tone")
        return {}

    SS.run_checks = fake
    s = _Sess()
    try:
        s.through("melody")
        SS.step_begin(s.sdir, "form")
        rep = SS.step_end(s.sdir)   # no ledger block: not deferrable
        assert not rep["ok"] and not rep.get("defer_to"), rep
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, "form", "form", "fable", 1, ["x"], [], [], {"version": "v001", "readout": "-"},
                                  layers={}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        capsys.readouterr()
        rc = cli.main(["step-end", s.sdir])
        out = capsys.readouterr().out
        assert rc == 1 and SS.load_state(s.sdir)["current"], out
        assert "step-end --defer groove" in out, out   # the nearest later unit that runs ring.tone
    finally:
        SS.run_checks = real
        s.close()


def test_review_out_writes_the_next_brief(capsys):
    """031 retro G12: review --out writes the brief that next --brief would, so no separate `next` follows a review."""
    cli = _cli()
    s = _Sess()
    try:
        s.passes("brief")
        out = os.path.join(s.tmp.name, "brief.md")
        ref = os.path.join(s.tmp.name, "ref.md")
        assert cli.main(["review", s.sdir, "brief", "--verdict", "pass", "--model", "sonnet", "--out", out]) == 0
        assert cli.main(["next", s.sdir, "--brief", "--out", ref]) == 0
        capsys.readouterr()
        txt = open(out).read()
        assert txt and txt == open(ref).read()
        assert "palette" in txt.lower()
    finally:
        s.close()


def test_request_with_two_locks_records_both(capsys):
    """031 retro G16: Form's change broke L17 (patterns) and L18 (the fills mark); request --lock repeats and the
    queued run may break both."""
    cli = _cli()
    s = _Sess()
    try:
        P = os.path.join(s.sdir, "ledger.json")
        L = LG.load(P)
        lk = [{"text": "tempo", "layer": "harmony", "path": "/bpm"}, {"text": "key", "layer": "harmony", "path": "/key"}]
        LG.append(L, LG.new_block(L, "harmony", "harmony", "fable", 1, ["x"], lk, [], {"version": None, "readout": "-"},
                                  layers=copy.deepcopy(JAZZ_LAYERS)))
        LG.save(P, L)
        ids = [x["id"] for x in LG.all_locks(LG.load(P))]
        assert len(ids) == 2
        s.through("form")
        assert cli.main(["request", s.sdir, "--from", "form", "--to", "harmony", "--spec", "s", "--reason", "r",
                         "--lock", ids[0], "--lock", ids[1]]) == 0
        capsys.readouterr()
        r = s.Q()["requests"][-1]
        assert r["locks"] == ids and all(i in r["lock"] for i in ids)
        assert next(i for i in s.Q()["items"] if i["unit"] == "harmony")["allow"] == ids
        nx = QU.next_action(s.sdir)
        assert nx["unit"] == "harmony" and f"--lock {ids[0]},{ids[1]}" in nx["begin"], nx
        SS.step_begin(s.sdir, "harmony")
        QU.mark_running(s.sdir, "harmony")
        assert QU.running_allow(s.sdir, "harmony") == ids
    finally:
        s.close()


def test_listen_phone_uses_the_session_genre(capsys):
    """031 retro G18: `listen --phone` in a pop_rock session compared with hiphop's curve while phone.top_end used the
    session's; v2.py listen now passes the session's engine genre (rock) unless --genre is given."""
    import argparse
    import numpy as np
    import ear
    cli = _cli()
    s = _Sess(genre="pop_rock")
    seen = []
    cli._wait = lambda kind, a: None
    cli._studio = lambda sdir, args: seen.append(args) or 0
    try:
        assert cli.main(["listen", s.sdir, "--phone"]) == 0
        assert cli.main(["listen", s.sdir, "--phone", "--genre", "trance"]) == 0
        assert cli.main(["listen", s.sdir, "--levels"]) == 0
        assert seen[0] == ["listen", "--phone", "--genre", "rock"], seen
        assert seen[1] == ["listen", "--phone", "--genre", "trance"] and seen[2] == ["listen", "--levels"], seen
        y = (np.random.default_rng(0).standard_normal((44100 * 4, 2)) * 0.05).astype(np.float32)
        meta = {"sections": [{"name": "A", "start": 0.0, "end": 4.0}], "bpm": 120}
        capsys.readouterr()
        ear.phone_listen(argparse.Namespace(genre=seen[0][3], section=None, bars=None), "v001.wav", meta, y)
        out = capsys.readouterr().out
        assert "rock_2015" in out and "genre rock" in out, out
    finally:
        s.close()


def test_mix_request_to_detail_is_a_loop_back_in_every_genre():
    """031 retro G22: Mix needed level rides (a chorus lift, a verse contour, a throw window) that are Detail's, and
    mix -> detail was not a pop_rock loop-back. Every genre that runs Detail now has it, and a workflow without it
    does not validate."""
    with_detail = [g for g in W.genres() if W.unit_of(W.load(g), "detail")]
    assert "pop_rock" in with_detail and len(with_detail) >= 10
    for g in with_detail:
        s = _Sess(genre=g)
        try:
            s.through("mix")
            r = QU.request(s.sdir, "mix", "detail", "lift chorus 3b by 1.5 dB", "mix.general.R9")
            assert r["status"] in ("queued", "held", "queued_by_tiebreak"), (g, r)
            assert not r.get("message"), (g, r["message"])   # not flagged off-loop
        finally:
            s.close()
    wf = copy.deepcopy(W.load("pop_rock"))
    wf["loops_back"] = [e for e in wf["loops_back"] if not (e["from"] == "mix" and e["to"] == "detail")]
    assert any("mix -> detail is missing" in e for e in W.validate(wf))


def test_rerun_ledger_replace_replaces_the_units_previous_block(capsys):
    """031 retro G23: Mix's round-2 run had nothing new, `ledger replace` was refused (no block in this run) and it
    added #18 repeating #17. A re-run's replace before its own block now adds the run's block as a replacement of the
    unit's latest one: the fields not given are carried, the locks keep their ids and do not count twice."""
    cli = _cli()
    s = _Sess()
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        assert cli.main(["ledger", "add", s.sdir, "--decision", "piano lead", "--lock", "the cast",
                         "--lock", "lead role@palette:/tracks/tp/role", "--open", "hat later",
                         "--render", "v001", "--readout", "ok"]) == 0
        assert SS.step_end(s.sdir, checks=False)["ok"]
        P = os.path.join(s.sdir, "ledger.json")
        prev = LG.load(P)["blocks"][-1]
        SS.step_begin(s.sdir, "palette", requested_by="review", reason="review fix")
        capsys.readouterr()
        assert cli.main(["ledger", "replace", s.sdir, "--render", "v002", "--readout", "unchanged"]) == 0
        assert f"replacing #{prev['n']}" in capsys.readouterr().out
        L = LG.load(P)
        b = L["blocks"][-1]
        assert len(L["blocks"]) == prev["n"] + 1 and b["replaces"] == prev["n"] and b["unit"] == "palette"
        assert b["decisions"] == prev["decisions"] and b["open"] == prev["open"]
        assert b["render"] == {"version": "v002", "readout": "unchanged"}
        assert [lk["id"] for lk in b["locked"]] == [lk["id"] for lk in prev["locked"]]
        ids = [lk["id"] for lk in LG.all_locks(L)]
        assert len(ids) == len(set(ids)) == 2
        assert [x["n"] for x in PK.current_blocks(L, SS.load_state(s.sdir)) if x["unit"] == "palette"] == [b["n"]]
        assert cli.main(["ledger", "replace", s.sdir, "--decision", "piano lead, kept"]) == 0   # now its own block
        L = LG.load(P)
        assert len(L["blocks"]) == prev["n"] + 1 and L["blocks"][-1]["decisions"] == ["piano lead, kept"]
        assert SS.step_end(s.sdir, checks=False)["ok"]
    finally:
        s.close()


def test_a_ride_on_a_missing_return_warns_and_the_mix_pack_names_it(capsys):
    """031 retro G21: Detail's throws into return `throw` (a send ride and a ride on the return itself) were left out
    of every render until Mix happened to build the return. validate (and so step-end) warns 'ride on missing return',
    the ride on the return included; Mix's pack lists the rides into returns and which returns are missing."""
    cli = _cli()
    layers = dict(copy.deepcopy(JAZZ_LAYERS), detail={"sections": {"A": {"auto": {
        "tp": {"sends": {"throw": [[1, 2, 0.5]]}}, "return:throw": {"gain_db": [0, 6]}}}}},
        mix={"mix": {"returns": {"room": {"type": "reverb"}}}})
    s = _Sess(layers=layers)
    try:
        assert cli.main(["validate", s.sdir]) == 0
        out = capsys.readouterr().out
        assert "auto.tp.sends.throw: ride on missing return 'throw'" in out
        assert "auto.return:throw: ride on missing return 'throw'" in out
        rides = PK.step_pack(s.sdir, "mix")["return_rides"]
        assert {(r["owner"], r["return"], r["built"]) for r in rides} == {("tp", "throw", False),
                                                                         ("return:throw", "throw", False)}
        md = PK.step_md(PK.step_pack(s.sdir, "mix"))
        assert "## Rides into returns" in md and "Missing returns: throw." in md
        assert "return_rides" not in PK.step_pack(s.sdir, "palette")
        s.through("parts")
        SS.step_begin(s.sdir, "performance")
        assert cli.main(["ledger", "add", s.sdir, "--decision", "as written"]) == 0
        r = SS.step_end(s.sdir, checks=False)      # a step before Mix: a warning
        assert r["ok"] and any("ride on missing return 'throw'" in w for w in r["warnings"])
        s.reviewed()
        SS.step_begin(s.sdir, "mix")
        r = SS.step_end(s.sdir, checks=False)      # Mix itself: an error (validate --complete)
        assert any("ride on missing return 'throw'" in f for f in r["failures"])
    finally:
        s.close()


def test_a_mark_on_a_section_form_renamed_warns_at_validate(capsys):
    """031 retro G14: Groove's fill and half-time marks and Parts' passing notes kept the sketch's places after Form
    renamed and reordered sections, and marked nothing without a word. Marks address a section and a bar in it;
    validate warns when one points outside the form."""
    cli = _cli()
    layers = copy.deepcopy(JAZZ_LAYERS)
    layers["groove"]["marks"] = {"fills": [{"sec": "A", "bar": 4}], "halftime_bars": ["A:2", 3]}
    layers["parts"]["marks"] = {"passing": [{"track": "db", "sec": "A", "bar": 1, "step": 4}]}
    s = _Sess(layers=layers)
    try:
        assert cli.main(["validate", s.sdir]) == 0
        assert "marks." not in capsys.readouterr().out          # every mark is inside the form
        p = os.path.join(s.sdir, "project", "form.json")
        form = json.load(open(p))
        form["arrangement"][0]["name"] = "head"                  # Form renames A
        json.dump(form, open(p, "w"))
        assert cli.main(["validate", s.sdir]) == 0
        out = capsys.readouterr().out
        for key in ("groove: marks.fills[0]", "groove: marks.halftime_bars[0]", "parts: marks.passing[0]"):
            assert f"{key} names section 'A', which is not a form section (head)" in out, key
        assert "halftime_bars[1]" not in out                     # global bar 3 of 4 is still inside the song
    finally:
        s.close()


def test_parts_review_pack_tables_every_parts_register_and_the_template_asks_for_every_instance():
    """031 retro G2: four parts.general.R10 pairs took three review rounds, the reviewer naming one or two each time.
    The parts review pack tables each part's lowest and highest note per section beside marks.functions and
    .doublings, so both same-function pairs here are in view; the reviewer template asks for every instance."""
    layers = copy.deepcopy(JAZZ_LAYERS)
    for t in ("pa", "pb", "pc", "pd"):
        layers["palette"]["tracks"][t] = {"inst": {"type": "piano"}, "role": "pad"}
    layers["parts"]["patterns"].update({"padsA": {"pa": "0:C4:16", "pb": "0:E4:16"},
                                        "padsB": {"pc": "0:G3:16", "pd": "0:B3:8 8:D4:8"}})
    layers["parts"]["marks"] = {"functions": {t: "pad" for t in ("pa", "pb", "pc", "pd")} | {"db": "foundation"},
                                "doublings": {}}
    layers["form"]["arrangement"] = [{"name": "A", "bars": 4, "play": ["head", "ride", "walk", "padsA"]},
                                     {"name": "B", "bars": 4, "play": ["ride", "walk", "padsB"]}]
    s = _Sess(layers=layers)
    try:
        p = PK.review_pack(s.sdir, "parts")
        rg = p["registers"]
        assert rg["sections"]["A"]["pa"] == ["C4", "C4"] and rg["sections"]["A"]["pb"] == ["E4", "E4"]
        assert rg["sections"]["B"]["pc"] == ["G3", "G3"] and rg["sections"]["B"]["pd"] == ["B3", "D4"]
        assert "pa" not in rg["sections"]["B"] and rg["sections"]["A"]["db"] == ["C2", "C2"]
        md = PK.review_md(p)
        assert "## Each part's register per section" in md
        assert "- A: db C2-C2, pa C4-C4, pb E4-E4" in md and "- B: db C2-C2, pc G3-G3, pd B3-D4" in md
        assert "- pa: pad" in md and "parts.marks.doublings:" in md
        assert "registers" not in PK.review_pack(s.sdir, "harmony")
    finally:
        s.close()
    with open(os.path.join(ROOT, "prompts", "v2", "reviewer.md")) as f:
        t = f.read()
    assert "Every instance in that goal's item" in t and "not only the first" in t
    assert "in one line" not in t.split("## Verdict")[1].split("## Output format")[0]


def test_holistic_review_pack_carries_the_diff_and_worklist_not_every_layer():
    """031 retro G24: the holistic review pack pasted every layer whole (~34.6k tokens) and had neither the layer diff
    (holistic.R9) nor the failed review items (R10). It now carries holistic's goals, the diff against the layers
    before the pass and the worklist from the scorecard, under 12k tokens however large the layers."""
    cli = _cli()
    layers = copy.deepcopy(JAZZ_LAYERS)
    layers["parts"]["marks"] = {"notes": "long text " * 4000}       # ~40k characters each: whole layers would not fit
    layers["melody"]["marks"] = {"notes": "long text " * 4000}
    s = _Sess(layers=layers)
    try:
        from v2 import scorecard as SC
        s.through("mix")
        sp = os.path.join(s.sdir, "scorecard.json")
        S = SC.load(sp)
        SC.add(S, kind="review", unit="parts", step="parts", round=1, result="fail", at="2026-01-01T00:00:00Z",
               items=["parts.general.R10: A, tp and db share a register"])
        SC.save(sp, S)
        SS.step_begin(s.sdir, "holistic")
        p = os.path.join(s.sdir, "project", "parts.json")
        parts = json.load(open(p))
        parts["patterns"]["walk"]["db"] = "0:C2:8 8:G2:8"
        parts["marks"]["changes"] = [{"layer": "parts", "item": "parts.general.R10", "what": "walk", "before": 1,
                                      "after": 2}]
        json.dump(parts, open(p, "w"))
        assert cli.main(["ledger", "add", s.sdir, "--decision", "bass walk split"]) == 0
        assert SS.step_end(s.sdir, checks=False)["ok"]
        pk = PK.review_pack(s.sdir, "holistic")
        md = PK.review_md(pk, inline=True)
        assert "## The layer diff of the pass" in md and pk["diff_from"] == os.path.join(".v2", "last", "project")
        assert "- `/patterns/walk/db`: 0:C2:16 -> 0:C2:8 8:G2:8" in md
        assert "### parts" in md and "### melody" not in md                  # only what changed
        assert "parts round 1: parts.general.R10: A, tp and db share a register" in md
        assert "long text long text" not in md and pk["output"] == {}       # layers by path only
        assert "docs/steps/review/holistic.md" in md and "docs/steps/review/parts.md" not in md
        assert len(md) // 4 < 12000, len(md) // 4
    finally:
        s.close()


def test_a_session_without_a_mix_layer_renders_role_eq_from_the_briefs_genre(capsys):
    """Retro 032 G11: before Mix ran, the merged project had no `genre` (it came from the mix layer only), so the
    flute's one-layer stack (`eq` "auto" by default) rendered without its role preset and studio warned. Until the
    mix layer exists, the merge takes the engine genre of the brief's v2 genre (checks.json `engine_genre`)."""
    import studio
    layers = {"brief": {"genre": "game_loop", "proposed": {"bpm": 92, "key": "D dorian"}},
              "palette": {"tracks": {"fl": {"layers": [{"inst": {"type": "piano"}, "role": "lead"}], "role": "lead"}}},
              "melody": {"bpm": 92, "key": "D", "patterns": {"m": {"bars": 1, "fl": "0:D5:4 4:F5:4"}}},
              "form": {"arrangement": [{"name": "a", "bars": 1, "play": ["m"]}]}}
    P, _ = LY.merge(layers)
    assert P.get("genre") == "game_loop"
    assert LY.merge(dict(layers, mix={"genre": "jazz"}))[0]["genre"] == "jazz"     # the mix layer's own still wins
    M, notes = LY.merge(dict(layers, mix={"tracks": {"fl": {"gain_db": -1}}}))   # a port of a genreless v1 project
    assert "genre" not in M and any("mix: no `genre`" in n for n in notes), notes
    assert LY.merge({k: v for k, v in layers.items() if k != "brief"})[0].get("genre") is None
    seen = []
    studio._WARNED.discard("eq-genre")
    orig = studio._role_fx
    studio._role_fx = lambda tr, role=None: seen.append(orig(tr, role)) or seen[-1]
    try:
        with tempfile.TemporaryDirectory() as tmp:
            studio.render(P, out_prefix=os.path.join(tmp, "g11"), quiet=True, quick_master=False)
    finally:
        studio._role_fx = orig
    err = capsys.readouterr().err
    assert "needs the project's \"genre\"" not in err, err
    assert seen and seen[0], seen          # the stack layer's lead preset from the game_loop EQ map


def test_validate_warns_when_no_render_matches_the_layers(capsys):
    """Retro 032 G2: palette's re-run edited its layer after its last try, and step-end then failed clarity.role_empty,
    ring.tone and phone.top_end with 'no render of the current layers'. validate (the step agent's last command) says
    so and names `try`."""
    cli = _cli()
    s = _Sess()
    try:
        pdir = os.path.join(s.sdir, "project")
        tempo, bass = cli._ctx(s.sdir)
        P, _ = LY.merge(LY.read_layers(pdir), tempo_layer=tempo, bass=bass)
        rd = os.path.join(s.sdir, "renders")
        os.makedirs(rd, exist_ok=True)
        json.dump(P, open(os.path.join(rd, "v001.project.json"), "w"))     # the try's render of these layers
        json.dump({"sections": []}, open(os.path.join(rd, "v001.meta.json"), "w"))
        open(os.path.join(rd, "v001.wav"), "wb").close()
        assert cli.main(["validate", s.sdir]) == 0
        assert "no render of the current layers" not in capsys.readouterr().out
        m = json.load(open(os.path.join(pdir, "melody.json")))                 # an edit after the try
        p = next(iter(m["patterns"]))
        tr = next(t for t in m["patterns"][p] if t not in ("bars", "free"))
        m["patterns"][p][tr] = "0:C5:4"
        json.dump(m, open(os.path.join(pdir, "melody.json"), "w"))
        assert cli.main(["validate", s.sdir]) == 0
        out = capsys.readouterr().out
        assert "warning: no render of the current layers (the newest, v001, is of earlier layers)" in out, out
        assert "tools/v2.py try 001-test" in out
    finally:
        s.close()
