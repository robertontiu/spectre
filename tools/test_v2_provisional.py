"""The provisional arrangement before Form (031 retro G4, engine/v2/provisional.py): `try` and `step-end` render and
check the layers on an arrangement built from harmony.marks.form_sketch plus the steps' marks.sketch_play maps, or
given with --arrangement FILE, without writing the form layer.

Run: python3 -m pytest -q tools/test_v2_provisional.py
"""
import copy
import importlib.util
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from test_v2_flow import _Sess  # noqa: E402
import checks as CK  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import provisional as PV  # noqa: E402
from v2 import session as SS  # noqa: E402

# a pop_rock song (Song, Palette, Groove and Parts written; no Form): verse C | G, chorus F | C, sketched as
# verse 2, chorus 2, verse 2; each step maps its patterns to the sketch's sections in its own marks
LAYERS = {
    "brief": {"genre": "pop_rock", "proposed": {"bpm": 120, "key": "C major"}},
    "palette": {"tracks": {"lead": {"inst": {"type": "piano"}, "role": "lead"},
                           "gtr": {"inst": {"type": "piano"}, "role": "keys"},
                           "bass": {"inst": {"type": "upright"}, "role": "bass"},
                           "kick": {"inst": {"type": "kick"}, "role": "kick"}}},
    "harmony": {"bpm": 120, "key": "C", "charts": {"verse": "C:16 G:16", "chorus": "F:16 C:16"},
                "marks": {"form_sketch": [{"form": "verse", "bars": 2}, {"form": "chorus", "bars": 2},
                                          {"form": "verse", "bars": 2}]}},
    "melody": {"patterns": {"mV": {"bars": 2, "lead": "0:E5:4 4:G5:4 8:E5:8 16:D5:8 24:B4:8"},
                            "mC": {"bars": 2, "lead": "0:A5:8 8:F5:8 16:E5:8 24:G5:8"}},
               "marks": {"sketch_play": {"verse": ["mV"], "chorus": "mC", "verse2": ["mV"]}}},
    "groove": {"patterns": {"kBeat": {"bars": 1, "kick": "x...x...x...x..."}},
               "marks": {"sketch_play": {"verse": ["kBeat"], "chorus": ["kBeat"], "verse2": ["kBeat"]}}},
    "parts": {"patterns": {"pV": {"bars": 2, "gtr": "0:C4:16 0:E4:16 0:G4:16 16:B3:16 16:D4:16 16:G4:16",
                                  "bass": "0:C2:8 8:C2:8 16:G2:8 24:G2:8"},
                           "pC": {"bars": 2, "gtr": "0:A3:16 0:C4:16 0:F4:16 16:C4:16 16:E4:16 16:G4:16",
                                  "bass": "0:F2:8 8:F2:8 16:C2:8 24:C2:8"}},
              "marks": {"sketch_play": {"verse": ["pV"], "chorus": ["pC"], "verse2": ["pV"]}}},
}


def _sess(layers=LAYERS):
    s = _Sess(layers=copy.deepcopy(layers), genre="pop_rock")
    s.through("groove")
    return s


def _cf(sdir, layers):
    res = CK.run_unit(sdir, "parts", steps=["parts"], layers=layers, ids=["parts.chart_fidelity"], audio=False,
                      genre="pop_rock")
    return res[0]


def test_provisional_arrangement_measures_chart_fidelity_and_fails_an_undeclared_pitch_class():
    """G4's test: with song, groove and parts layers and no form, parts.chart_fidelity skips on the layers as they are
    ('no chord timeline') and is measured on the provisional arrangement: 1.0 on the chart's tones, a fail when the
    guitar holds a C# over the C chord (a pitch class the chart does not declare)."""
    s = _sess()
    try:
        layers = LY.read_layers(os.path.join(s.sdir, "project"))
        assert PV.form_empty(layers)
        assert _cf(s.sdir, layers)["result"] == "skip"
        pv = PV.resolve(s.sdir, {"unit": "parts", "began": "x"}, layers)
        arr = pv["form"]["arrangement"]
        assert [(x["name"], x["bars"], x["play"]) for x in arr] == [
            ("verse", 2, ["mV", "kBeat", "pV"]), ("chorus", 2, ["mC", "kBeat", "pC"]),
            ("verse2", 2, ["mV", "kBeat", "pV"])]
        assert pv["form"]["marks"]["sections"]["verse2"] == {"chart": "verse"} and pv["notes"] == []
        r = _cf(s.sdir, PV.apply(layers, pv["form"]))
        assert r["result"] == "pass" and r["value"] == 1.0, r
        # the other note-level checks run on it too (they skipped before)
        ids = ["bass.follows_chart", "parts.bass_kick_lock", "parts.lead_clearance"]
        before = CK.run_unit(s.sdir, "parts", steps=["parts"], layers=layers, ids=ids, audio=False, genre="pop_rock")
        after = CK.run_unit(s.sdir, "parts", steps=["parts"], layers=PV.apply(layers, pv["form"]), ids=ids,
                            audio=False, genre="pop_rock")
        assert all(x["result"] == "skip" for x in before), before
        assert not any(x["result"] == "skip" for x in after), after
        # an undeclared pitch class: C# in the verse's C bar
        bad = copy.deepcopy(layers)
        bad["parts"]["patterns"]["pV"]["gtr"] = bad["parts"]["patterns"]["pV"]["gtr"].replace("0:E4:16", "0:C#4:16")
        pv2 = PV.resolve(s.sdir, {"unit": "parts", "began": "x"}, bad)
        r = _cf(s.sdir, PV.apply(bad, pv2["form"]))
        assert r["result"] == "fail" and r["value"] < 1.0, r
        # nothing was written to the form layer
        assert not os.path.exists(os.path.join(s.sdir, "project", "form.json")) or \
            PV.form_empty(LY.read_layers(os.path.join(s.sdir, "project")))
    finally:
        s.close()


def test_sources_and_refusals(tmp_path):
    """A file wins over the marks (its charts go to marks.sections); undefined patterns are left out with a note; a map
    without a sketch, a bad file, and an --arrangement once Form has an arrangement are refused; nothing at all
    to build from gives None."""
    layers = copy.deepcopy(LAYERS)
    f = tmp_path / "arr.json"
    f.write_text(json.dumps([{"name": "v1a", "bars": 2, "play": ["pV", "mV", "nope"], "chart": "verse"},
                             {"name": "ch", "bars": 2, "play": "pC mC"}]))
    pv = PV.resolve(None, None, layers, path=str(f))
    assert [x["name"] for x in pv["form"]["arrangement"]] == ["v1a", "ch"]
    assert pv["form"]["arrangement"][1]["play"] == ["pC", "mC"]
    assert pv["form"]["marks"]["sections"] == {"v1a": {"chart": "verse"}}
    assert pv["notes"] == ["section v1a: nope left out (no layer defines it)"]
    f.write_text(json.dumps([{"name": "a", "bars": 2, "fill": {}}]))
    for bad_layers, path, msg in ((layers, str(f), "belongs to groove"),
                                  (dict(layers, form={"arrangement": [{"name": "a", "bars": 1}]}), str(f),
                                   "only for the steps before Form"),
                                  (dict(layers, harmony={"charts": {}}), None, "no harmony.marks.form_sketch")):
        try:
            PV.resolve(None, None, bad_layers, path=path)
            assert False, msg
        except PV.ProvisionalError as e:
            assert msg in str(e), e
    plain = {k: {kk: vv for kk, vv in v.items() if kk != "marks"} for k, v in layers.items()}
    assert PV.resolve(None, None, plain) is None
    assert PV.resolve(None, None, dict(layers, form={"arrangement": [{"name": "a", "bars": 1}]})) is None


def _cli():
    spec = importlib.util.spec_from_file_location("v2cli_prov", os.path.join(ROOT, "tools", "v2.py"))
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    return cli


def test_try_renders_and_checks_the_provisional_arrangement_and_step_end_reuses_it(tmp_path, capsys):
    """`try` renders the merged project with the provisional arrangement (studio.py gets its project file), runs the
    checks on it, keeps it with the try and never writes form.json; `try --arrangement F` keeps F for this run's
    step-end, whose checks see the same arrangement."""
    cli = _cli()
    s = _sess()
    calls, seen = [], []
    real_studio, real_wait, real_run = cli._studio, cli._wait, SS.run_checks

    def fake_studio(sdir, args):
        calls.append(list(args))
        return 0

    def spy(sdir, unit, wf, layers, S, base, rep, audio=True):
        seen.append(copy.deepcopy((layers.get("form") or {}).get("arrangement")))
        return {}
    cli._studio, cli._wait, SS.run_checks = fake_studio, (lambda *a, **k: None), spy
    try:
        SS.step_begin(s.sdir, "parts")
        assert cli.main(["try", s.sdir, "--no-audio", "--no-wait"]) in (0, 1)
        out = capsys.readouterr().out
        assert "provisional arrangement (harmony.marks.form_sketch + marks.sketch_play): 3 sections, 6 bars" in out
        pf = os.path.join(s.sdir, ".v2", "provisional", "project.json")
        assert calls[0][:2] == ["render", pf] and calls[1][0] == "listen"
        P = json.load(open(pf))
        assert [x["name"] for x in P["arrangement"]] == ["verse", "chorus", "verse2"]
        assert P["arrangement"][0]["play"] == ["mV", "kBeat", "pV"]
        assert not os.path.exists(os.path.join(s.sdir, "project", "form.json"))
        assert os.path.exists(os.path.join(s.sdir, ".v2", "tries", "parts", "1", "provisional-form.json"))
        # a file for this run: kept, and the step-end checks run on it
        f = tmp_path / "arr.json"
        f.write_text(json.dumps([{"name": "verse1a", "bars": 2, "play": ["pV", "mV", "kBeat"], "chart": "verse"}]))
        assert cli.main(["try", s.sdir, "--no-render", "--no-audio", "--arrangement", str(f)]) in (0, 1)
        assert "provisional arrangement (file " in capsys.readouterr().out
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, "parts", "parts", "opus", 1, ["parts"], [], [], {"version": None, "readout": "-"},
                                  layers=LY.read_layers(os.path.join(s.sdir, "project"))))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        r = SS.step_end(s.sdir)
        assert seen and seen[-1] == [{"name": "verse1a", "bars": 2, "play": ["pV", "mV", "kBeat"]}], seen
        assert r["notes"][0].startswith("provisional arrangement (file ") and "kept by this run's try" in r["notes"][0]
        assert not os.path.exists(os.path.join(s.sdir, "project", "form.json"))
        # the next run of the unit does not inherit it: back to the marks
        cur = {"unit": "parts", "began": "another run"}
        assert PV.resolve(s.sdir, cur, LY.read_layers(os.path.join(s.sdir, "project")))["source"].startswith("harmony")
    finally:
        cli._studio, cli._wait, SS.run_checks = real_studio, real_wait, real_run
        s.close()


# retro 032 G1: game_loop runs Palette before any note-writing step (B, P, Song)
AUDITION_LAYERS = {
    "brief": {"genre": "game_loop", "feeling": "curious", "proposed": {"bpm": 92, "key": "D dorian"}},
    "palette": {"tracks": {"lead": {"inst": {"type": "piano"}, "role": "lead"},
                           "bass": {"inst": {"type": "upright"}, "role": "bass"},
                           "kick": {"inst": {"type": "kick"}, "role": "kick"}}}}
AUDITION = {"arrangement": [{"name": "loop", "bars": 4, "play": ["aud"]}],
            "patterns": {"aud": {"bars": 4, "lead": "0:D5:4 4:F5:4 8:A5:8 16:G5:4 24:E5:8 32:D5:16 48:C5:8 56:D5:8",
                                 "bass": "0:D2:16 16:A2:16 32:G2:16 48:D2:16", "kick": "x...x...x...x..." * 4}}}
AUDIO_IDS = ("phone.top_end", "ring.tone", "clarity.role_empty", "clarity.stack_overlap", "clarity.low_end_owner",
             "palette.lead_bite")


def test_audition_patterns_lend_notes_to_no_layer_and_are_refused_once_a_layer_has_notes(tmp_path):
    f = tmp_path / "aud.json"
    f.write_text(json.dumps(AUDITION))
    layers = copy.deepcopy(AUDITION_LAYERS)
    pv = PV.resolve(None, None, layers, path=str(f))
    assert pv["form"]["arrangement"][0]["play"] == ["aud"]          # kept, not dropped as undefined
    ck = PV.apply(layers, pv["form"])
    assert "aud" in ck["performance"]["patterns"]                   # it plays the bass: performance may
    assert "_audition" not in ck["form"] and "melody" not in layers and "performance" not in layers
    P, _ = LY.merge(ck, bass="parts")
    assert P["arrangement"][0]["play"] == ["aud"] and "aud" in P["patterns"]
    no_bass = copy.deepcopy(AUDITION)
    del no_bass["patterns"]["aud"]["bass"]
    f.write_text(json.dumps(no_bass))
    assert "aud" in PV.apply(layers, PV.resolve(None, None, layers, path=str(f))["form"])["melody"]["patterns"]
    with_notes = dict(layers, melody={"patterns": {"m": {"bars": 1, "lead": "0:D5:4"}}})
    try:
        PV.resolve(None, None, with_notes, path=str(f))
        assert False, "audition patterns accepted although a layer has notes"
    except PV.ProvisionalError as e:
        assert "define none yet" in str(e)


def test_palette_before_any_notes_is_heard_through_an_audition_file(tmp_path, capsys):
    """Retro 032 G1: try with an audition file runs Palette's audio checks (phone.top_end, ring.tone, clarity.*,
    palette.lead_bite) instead of skipping them for 'no notes yet', and the run's step-end uses the same audition."""
    cli = _cli()
    s = _Sess(layers=copy.deepcopy(AUDITION_LAYERS), genre="game_loop", registry="real")
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        f = tmp_path / "aud.json"
        f.write_text(json.dumps(AUDITION))
        cli.main(["try", s.sdir, "--arrangement", str(f)])          # waits for a render slot (waitfree.sh render)
        out = capsys.readouterr().out
        assert "audition patterns aud" in out, out
        meta = json.load(open(os.path.join(s.sdir, ".v2", "tries", "palette", "1", "meta.json")))
        res = {r["id"]: r for r in meta["results"]}
        for cid in AUDIO_IDS:
            assert res[cid]["result"] != "skip", (cid, res[cid])
        assert not os.path.exists(os.path.join(s.sdir, "project", "melody.json"))
        assert not os.path.exists(os.path.join(s.sdir, "project", "performance.json"))
        st = SS.load_state(s.sdir)
        pv = PV.resolve(s.sdir, st["current"], LY.read_layers(os.path.join(s.sdir, "project")))
        assert "kept by this run's try" in pv["source"]
        assert "aud" in PV.apply(LY.read_layers(os.path.join(s.sdir, "project")), pv["form"])["performance"]["patterns"]
    finally:
        s.close()
