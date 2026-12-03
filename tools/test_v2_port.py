"""Tests for porting a v1 track into v2 (docs/V2.md 7.6; engine/v2/port.py; tools/v2.py port).

    python3 -m pytest tools/test_v2_port.py -q

Every test ports a small v1 project from examples/ into a temporary sessions root; nothing renders or fetches.
"""
import json
import os
import shutil
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

from v2 import layers as LY  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import packs as PK  # noqa: E402
from v2 import port as PT  # noqa: E402
from v2 import queue as QU  # noqa: E402
from v2 import session as SS  # noqa: E402
from v2 import workflow as W  # noqa: E402

POPROCK = os.path.join(ROOT, "examples", "poprock-test.json")
JAZZ = os.path.join(ROOT, "examples", "jazz-test.json")
SOUND_KEYS = ("inst", "layers", "preset", "vox", "gain_db", "pan", "fx", "send_reverb", "send_delay")


REAL_CHECKS = ("test_the_port_passes_only_units_whose_checks_pass",
               "test_a_kept_units_regression_is_queued_on_the_unit_that_changed_it",
               "test_reopen_turns_a_kept_unit_failing_its_checks_into_a_fill_in_unit")


@pytest.fixture(autouse=True)
def passing_v1(request, monkeypatch):
    """The fixture v1 tracks fail some of the v2 checks (no brief fields, no form sketch): most tests here are about
    the port's locks and queue, so the port's own check run is stubbed to pass every unit (a v1 track whose checks
    pass). The tests in REAL_CHECKS run the real checks."""
    if request.node.name in REAL_CHECKS:
        return
    monkeypatch.setattr(PT, "_unit_checks", lambda sdir, wf, units: {
        u: {"failed": [], "registry": "test", "passed": []} for u in units})


@pytest.fixture
def root():
    d = tempfile.mkdtemp(prefix="v2port-")
    yield d
    shutil.rmtree(d, ignore_errors=True)


def _layers(sdir):
    return LY.read_layers(os.path.join(sdir, "project"))


def _ledger(sdir):
    return LG.load(os.path.join(sdir, "ledger.json"))


# ---------------------------------------------------------------- composition mode

def test_composition_locks_the_composition_and_starts_at_palette(root):
    r = PT.port(POPROCK, "101-comp", "composition", "pop_rock", reason="redo it in v2", root=root)
    sdir = r["session"]
    wf = W.load("pop_rock")
    sound = [u["id"] for u in W.units(wf) if u["layers"] == "all" or set(u["steps"]) & PT.SOUND_STEPS]
    assert r["ported"] == [u for u in W.unit_ids(wf) if u not in sound]
    assert "palette" not in r["ported"] and "song" in r["ported"] and "form" in r["ported"]
    st = SS.load_state(sdir)
    assert SS.passed_units(st) == r["ported"] and PT.port_frozen(st) == r["ported"]
    assert SS.runs_used(st) == 0                                   # the port's passes are not runs
    nx = QU.next_action(sdir)
    assert nx["action"] == "run_step" and nx["unit"] == "palette" and not nx["rerun"]
    assert "ported" in SS.status(sdir)
    lay = _layers(sdir)
    # no v1 instrument, and nothing of performance, detail, mix or master
    assert set(lay) <= {"brief", "palette", "harmony", "melody", "groove", "form", "parts"}
    for t, tr in lay["palette"]["tracks"].items():
        assert not any(k in tr for k in SOUND_KEYS), (t, tr)
        assert LY.uncast(tr)
    assert lay["palette"]["tracks"]["bass"] == {"role": "bass"}    # a role kept as the hint
    # the composition is kept as written
    v1 = json.load(open(POPROCK))
    assert lay["harmony"]["bpm"] == v1["bpm"] and "verse.parts" in lay["parts"]["patterns"]
    assert [s["name"] for s in lay["form"]["arrangement"]] == [s["name"] for s in v1["arrangement"]]
    # the port block
    assert lay["brief"]["seeds"] == "per-track"                   # each track its own random streams (render cache)
    from v2.session import ENGINE_VERSION
    assert lay["brief"]["engine"] == ENGINE_VERSION               # a port runs on the current engine (030 retro G9)
    pb = lay["brief"]["port"]
    assert pb["mode"] == "composition" and pb["locked"] == r["ported"] and pb["source"]["title"] == v1["title"]
    assert any("palette" in d for d in pb["dropped"]) and any(d.startswith("mix") for d in pb["dropped"])
    assert os.path.isfile(os.path.join(sdir, "port", "essence.md"))
    # the ledger: one port block, locking the port block's source and mode and each kept layer whole
    L = _ledger(sdir)
    assert len(L["blocks"]) == 1 and L["blocks"][0]["step"] == "port" and LG.check_block(L["blocks"][0]) == []
    places = {(lk["layer"], lk["path"]) for lk in L["blocks"][0]["locked"]}
    assert {("brief", "/port/source"), ("brief", "/port/mode"), ("harmony", ""), ("parts", ""), ("form", ""),
            ("groove", "")} <= places
    assert LG.check_locks(L, lay)[0] == []
    sc = json.load(open(os.path.join(sdir, "scorecard.json")))
    assert any(e["kind"] == "port" and e["result"] == "composition" for e in sc["entries"])
    # the layers merge: uncast tracks play a stand-in until palette casts them
    errs, warns = LY.validate(lay, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    assert errs == [] and any("no instrument yet" in w for w in warns)
    errs, _ = LY.validate(lay, tempo_layer=W.tempo_layer(wf), bass=wf["bass"], complete=True)
    assert any("no instrument yet" in e for e in errs)            # from mix on, every track must be cast
    proj, _ = LY.merge(lay, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
    assert proj["tracks"]["kick"]["inst"] == LY.STANDIN_HITS          # a drum plays a kit stand-in
    assert proj["tracks"]["bass"]["inst"] == LY.STANDIN



def test_a_roleless_vox_lands_in_melody_and_is_locked(root):
    """030 G2: the v1 lead line on a track named 'vox' with no role goes to the melody layer (not parts), the palette
    hint gives it the lead role, the port's ledger block locks the melody layer, and performance.melody_intact
    measures it instead of skipping 'no melody layer'."""
    v1 = json.load(open(POPROCK))
    assert "role" not in v1["tracks"]["vox"]
    r = PT.port(POPROCK, "105-vox", "composition", "pop_rock", root=root)
    sdir = r["session"]
    lay = _layers(sdir)
    mel = lay["melody"]["patterns"]
    assert {p for p, pat in mel.items() if "vox" in pat} == {f"{p}.melody" for p, pat in v1["patterns"].items()
                                                             if "vox" in pat}
    assert not any("vox" in pat for pat in lay["parts"]["patterns"].values())
    assert lay["palette"]["tracks"]["vox"] == {"role": "lead"}
    assert "melody" in {lk["layer"] for lk in _ledger(sdir)["blocks"][0]["locked"]}
    import checks  # noqa: F401  (registers the checks)
    from checks import registry as RG
    from checks.ctx import Ctx
    cast = {t: dict(tr, inst=v1["tracks"][t]["inst"]) for t, tr in lay["palette"]["tracks"].items()}   # Palette ran
    c = Ctx(sdir, unit="performance", steps=["performance"], layers=dict(lay, palette={"tracks": cast}))
    assert c.lead_tracks() == ["vox"]
    r = RG.get("performance.melody_intact").fn(c, "performance", {"share": 0.9, "given_share": 1.0})
    assert "skip" not in r and r["value"] == 1.0, r


def test_the_port_passes_only_units_whose_checks_pass(root):
    """030 G1: the port marked Brief and Song passed without running their checks (brief.fields, the form sketch and
    the chart keys were missing). Now every unit the port passes passes its checks on the ported layers; a unit that
    fails them keeps its layers, locked, but is a fill-in unit: not passed, run first in workflow order, its own port
    locks allowed on that run and taken again at step-end at the new value."""
    from v2 import checkrun as CR
    r = PT.port(POPROCK, "131-fill", "composition", "pop_rock", root=root)
    sdir, wf = r["session"], W.load("pop_rock")
    st = SS.load_state(sdir)
    assert r["fill"] and set(r["fill"]) == set(PT.fill_units(st))
    assert "brief.fields" in r["fill"]["brief"] and "song.forms_and_sketch" in r["fill"]["song"]
    assert r["ported"] and not set(r["ported"]) & set(r["fill"])
    for u in r["ported"]:                                                # a passed unit passes its checks
        assert CR.unit_checks(sdir, u, wf, audio=False)["failed"] == [], u
    for u, failed in r["fill"].items():
        assert set(CR.unit_checks(sdir, u, wf, audio=False)["failed"]) == set(failed)
    assert SS.passed_units(st) == r["ported"] and PT.port_frozen(st) == r["ported"]
    lay = _layers(sdir)
    assert lay["brief"]["port"]["locked"] == r["ported"] and lay["brief"]["port"]["fill"] == r["fill"]
    L = _ledger(sdir)
    whole = {lk["layer"]: lk["id"] for lk in L["blocks"][0]["locked"] if lk["path"] == ""}
    assert {"harmony", "melody", "form"} <= set(whole)                 # the kept material is still locked
    assert "fill-in" in SS.status(sdir)
    nx = QU.next_action(sdir)                                            # the first fill-in unit runs first
    assert nx["unit"] == "brief" and not nx["rerun"] and nx["allow"] == [] and "fills in" in nx["say"]
    md = PK.step_md(PK.step_pack(sdir, "brief"))
    assert "brief.fields" in md and "fill in only what those checks ask" in md
    SS.step_begin(sdir, "brief")
    lay["brief"]["feeling"] = "the morning after, lighter than it should be"
    LY.write_layers(os.path.join(sdir, "project"), {"brief": lay["brief"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "brief", "brief", "opus", 1, ["filled in the feeling"], [], [],
                              {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    assert SS.step_end(sdir, checks=False)["ok"]
    QU.record_review(sdir, "brief", "pass", model="sonnet")
    nx = QU.next_action(sdir)                                            # Song: its port locks allowed on this run
    assert nx["unit"] == "song" and sorted(nx["allow"]) == sorted([whole["harmony"], whole["melody"]])
    assert nx["end"].endswith("".join(f" --allow {a}" for a in nx["allow"]))
    SS.step_begin(sdir, "song")
    QU.mark_running(sdir, "song")
    allow = QU.running_allow(sdir, "song")
    assert sorted(allow) == sorted(nx["allow"])
    lay = _layers(sdir)
    lay["harmony"].setdefault("marks", {})["form_sketch"] = ["verse", "pre", "chorus", "end"]
    LY.write_layers(os.path.join(sdir, "project"), {"harmony": lay["harmony"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "song", "song", "opus", 1, ["sketched the form the v1 song had"], [], [],
                              {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    rep = SS.step_end(sdir, allow=allow, checks=False)
    assert rep["ok"], rep
    L = _ledger(sdir)
    new = [lk for lk in L["blocks"][-1]["locked"] if lk["layer"] == "harmony" and lk["path"] == ""]
    assert len(new) == 1 and new[0]["value"]["marks"]["form_sketch"][0] == "verse"   # retaken at the new value
    assert LG.check_locks(L, _layers(sdir))[0] == []
    st = SS.load_state(sdir)
    assert {"brief", "song"} <= set(SS.passed_units(st)) and PT.fill_allow(sdir, st, "song") == []


def _rests_v1(root):
    """POPROCK with a rest of a beat in the verse and the chorus lead: melody.phrase_rests passes on it."""
    P = json.load(open(POPROCK))
    P["patterns"]["verse"]["vox"] = P["patterns"]["verse"]["vox"].replace("40:F#4:6", "40:F#4:4")
    P["patterns"]["chorus"]["vox"] = P["patterns"]["chorus"]["vox"].replace(" 28:E5:4", "").replace("12:E5:4~",
                                                                                                    "12:E5:4")
    os.makedirs(os.path.join(root, "src"))
    src = os.path.join(root, "src", "project.json")
    with open(src, "w") as f:
        json.dump(P, f)
    return src


def test_a_kept_units_regression_is_queued_on_the_unit_that_changed_it(root, monkeypatch):
    """030 G3: melody.phrase_rests passed on the v1 lines; Parts filled the chorus rest on the lead and the check
    failed, filed as an open item on the frozen ported composition with nobody queued. The check that passed at the
    port is now blamed on the unit that changed the layers since: Parts gets an invalidation item, and no 'ported
    composition' open item names the check."""
    real = PT._unit_checks
    # the fixture's other Song checks (no form sketch, no section keys) are not what this test is about: Song is
    # passed by the port, with the real record of the checks that passed on the ported layers
    monkeypatch.setattr(PT, "_unit_checks", lambda s, wf, us: {u: dict(c, failed=[]) for u, c in
                                                               real(s, wf, us).items()})
    r = PT.port(_rests_v1(root), "132-blame", "composition", "pop_rock", root=os.path.join(root, "s"),
                rerun=["parts"])
    sdir, wf = r["session"], W.load("pop_rock")
    assert "song" in r["ported"] and "melody.phrase_rests" in PT.port_checks(SS.load_state(sdir), "song")
    _cast_palette(sdir)
    SS.step_begin(sdir, "parts")
    lay = _layers(sdir)
    lay["parts"]["patterns"]["chorus.parts"]["vox"] = "28:E5:4"      # the lead's chorus rest filled in
    LY.write_layers(os.path.join(sdir, "project"), {"parts": lay["parts"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "parts", "parts", "opus", 1, ["a pickup into the chorus' second half"], [], [],
                              {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    assert SS.step_end(sdir, checks=False)["ok"]
    st = SS.load_state(sdir)
    assert "parts" in PT.changed_layers(sdir, st)
    from v2 import checkrun as CR
    assert "melody.phrase_rests" in CR.unit_checks(sdir, "song", wf, invalidation=True)["failed"]
    for gate in (False, True):
        Q = QU.load(sdir)
        if gate:
            Q["items"] = [i for i in Q["items"] if i["unit"] != "parts"]
            QU.complete_gate(sdir, Q, st, wf)
        else:
            rec = QU.invalidate(sdir, Q, st, wf, "form", len(st["steps_run"]), earlier=True)
            assert rec["blamed"]["song"] == {"parts": ["melody.phrase_rests"]}
        items = [i for i in Q["items"] if i["unit"] == "parts" and i["kind"] == "invalidation"]
        assert items and "melody.phrase_rests" in items[0]["spec"] and "since parts changed" in items[0]["spec"]
        assert not any("melody.phrase_rests" in o["text"] for o in Q["open_items"] if o["unit"] == "song")
        assert not any("ported composition" in o["text"] and "phrase_rests" in o["text"] for o in Q["open_items"])


def test_composition_of_jazz_next_is_the_first_sound_unit(root):
    r = PT.port(JAZZ, "102-jazz", "composition", "jazz_swing_combo", root=root)
    wf = W.load("jazz_swing_combo")
    first = next(u for u in W.unit_ids(wf) if u not in r["ported"])
    assert set(W.unit(wf, first)["steps"]) & PT.SOUND_STEPS
    assert QU.next_action(r["session"])["unit"] == first
    pal = _layers(r["session"])["palette"]["tracks"]
    assert set(pal) == set(json.load(open(JAZZ))["tracks"]) and all(LY.uncast(t) for t in pal.values())


def test_a_ported_part_changes_through_a_request_and_its_lock_is_retaken(root):
    r = PT.port(POPROCK, "103-loop", "composition", "pop_rock", root=root)
    sdir = r["session"]
    # palette casts every track fresh
    SS.step_begin(sdir, "palette")
    lay = _layers(sdir)
    for t, tr in lay["palette"]["tracks"].items():
        tr["inst"] = {"type": "piano"}
    LY.write_layers(os.path.join(sdir, "project"), {"palette": lay["palette"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "palette", "palette", "opus", 1, ["cast"], [], [], {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    rep = SS.step_end(sdir, checks=False)
    assert rep["ok"], rep
    # a part does not fit its new instrument: palette asks parts, naming the port lock
    plock = next(lk["id"] for lk in _ledger(sdir)["blocks"][0]["locked"] if lk["layer"] == "parts")
    q = QU.request(sdir, "palette", "parts", "move the clean arp up an octave", "palette.general.R20: range",
                   lock=plock, requeue_self=False)
    assert q["status"] == "queued"
    QU.record_review(sdir, "palette", "pass", model="sonnet")
    nx = QU.next_action(sdir)
    assert nx["unit"] == "parts" and nx["allow"] == [plock]
    SS.step_begin(sdir, "parts", requested_by="palette", reason="range", lock=plock)
    QU.mark_running(sdir, "parts")
    lay = _layers(sdir)
    lay["parts"]["patterns"]["verse.parts"]["clean"]["register"] = "D4"
    LY.write_layers(os.path.join(sdir, "project"), {"parts": lay["parts"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "parts", "parts", "opus", 1, ["clean arp up an octave"], [], [],
                              {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    rep = SS.step_end(sdir, allow=[plock], checks=False)
    assert rep["ok"], rep
    L = _ledger(sdir)
    new = [lk for lk in L["blocks"][-1]["locked"] if lk["layer"] == "parts" and lk["path"] == ""]
    assert len(new) == 1 and new[0]["value"]["patterns"]["verse.parts"]["clean"]["register"] == "D4"
    assert LG.check_locks(L, _layers(sdir))[0] == []              # the changed part binds the later units
    assert "parts" not in PT.port_frozen(SS.load_state(sdir))


def test_without_the_request_a_ported_layer_is_locked(root):
    r = PT.port(POPROCK, "104-held", "composition", "pop_rock", root=root)
    sdir = r["session"]
    SS.step_begin(sdir, "palette")
    lay = _layers(sdir)
    for tr in lay["palette"]["tracks"].values():
        tr["inst"] = {"type": "piano"}
    LY.write_layers(os.path.join(sdir, "project"), {"palette": lay["palette"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "palette", "palette", "opus", 1, ["cast"], [], [], {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    assert SS.step_end(sdir, checks=False)["ok"]
    lay = _layers(sdir)
    lay["form"]["arrangement"][0]["bars"] = 16
    L = _ledger(sdir)
    bad, _ = LG.check_locks(L, lay)
    assert [v["lock"]["layer"] for v in bad] == ["form"]


# ---------------------------------------------------------------- essence mode

def test_essence_starts_at_brief_with_nothing_locked(root):
    r = PT.port(POPROCK, "105-ess", "essence", "pop_rock", reason="keep the feeling, new song", root=root)
    sdir = r["session"]
    assert r["ported"] == []
    st = SS.load_state(sdir)
    assert SS.passed_units(st) == [] and st["port"]["mode"] == "essence"
    assert QU.next_action(sdir)["unit"] == "brief"
    lay = _layers(sdir)
    assert set(lay) == {"brief"}                                   # nothing of the v1 project is a layer
    assert lay["brief"]["seeds"] == "per-track"                   # each track its own random streams (render cache)
    pb = lay["brief"]["port"]
    assert pb["mode"] == "essence" and pb["keeps"] == [] and pb["locked"] == []
    L = _ledger(sdir)
    assert {(lk["layer"], lk["path"]) for lk in L["blocks"][0]["locked"]} == {("brief", "/port/source"),
                                                                             ("brief", "/port/mode")}
    e = json.load(open(os.path.join(sdir, "port", "essence.json")))
    assert e["bpm"] == 124 and e["hook"]["track"] == "vox" and e["chords"]["chords"].startswith("D:16")
    assert [s["name"] for s in e["form"]] == ["verse", "pre", "chorus", "end"]
    md = open(os.path.join(sdir, "port", "essence.md")).read()
    assert "Hook motif" in md and "Chord loop" in md and "not notes to copy" in md
    prompt = open(os.path.join(sdir, "original_prompt.md")).read()
    assert "essence" in prompt and "recognisable" in prompt
    pk = PK.step_md(PK.step_pack(sdir, "brief"))
    assert "## The port" in pk and "essence port" in pk and "port.keeps" in pk
    pk = PK.step_md(PK.step_pack(sdir, "song"))
    assert "## The port" in pk and "not notes to copy" in pk


def test_essence_brief_may_fill_keeps_but_not_change_the_source(root):
    sdir = PT.port(POPROCK, "106-keeps", "essence", "pop_rock", root=root)["session"]
    lay = _layers(sdir)
    lay["brief"]["port"]["keeps"] = ["the falling verse hook, F#-A-B-A"]
    assert LG.check_locks(_ledger(sdir), lay)[0] == []
    lay["brief"]["port"]["mode"] = "composition"
    assert [v["lock"]["path"] for v in LG.check_locks(_ledger(sdir), lay)[0]] == ["/port/mode"]


# ---------------------------------------------------------------- refusals, CLI, storage

def test_refusals(root):
    with pytest.raises(PT.PortError):
        PT.port(POPROCK, "107-x", "remix", "pop_rock", root=root)
    with pytest.raises(PT.PortError):
        PT.port(os.path.join(root, "nope.json"), "107-x", "essence", "pop_rock", root=root)
    sdir = PT.port(POPROCK, "107-x", "essence", "pop_rock", root=root)["session"]
    with pytest.raises(PT.PortError):
        PT.port(POPROCK, "107-x", "essence", "pop_rock", root=root)       # never over an existing session
    with pytest.raises(PT.PortError):
        PT.port(POPROCK, "008-x", "essence", "pop_rock", root=root)       # a published track's number is taken
    with pytest.raises(PT.PortError):
        PT.port(sdir, "108-y", "essence", "pop_rock", root=root)          # a v2 session is reopened, not ported


def test_cli_and_a_v1_session_folder(root, capsys):
    v1 = os.path.join(root, "v1", "999-old-song")
    os.makedirs(v1)
    shutil.copy(POPROCK, os.path.join(v1, "project.json"))
    with open(os.path.join(v1, "PROMPT.md"), "w") as f:
        f.write("A short v1 brief.\n")
    import importlib.util
    spec = importlib.util.spec_from_file_location("v2cli", os.path.join(ROOT, "tools", "v2.py"))
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    rc = cli.main(["port", v1, os.path.join(root, "s", "110-new"), "--mode", "composition", "--genre", "pop_rock",
                   "--reason", "the owner asked"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "passed and locked by the port" in out and "next: palette" in out
    sdir = os.path.join(root, "s", "110-new")
    st = SS.load_state(sdir)
    assert st["port"]["source"]["id"] == "999" and st["port"]["source"]["session"] == "999-old-song"
    assert open(os.path.join(sdir, "port", "v1-prompt.md")).read() == "A short v1 brief.\n"
    with pytest.raises(SystemExit):
        cli.main(["port", v1, os.path.join(root, "s", "111-bad"), "--mode", "nope", "--genre", "pop_rock"])
    assert cli.main(["port", sdir, os.path.join(root, "s", "112-bad"), "--mode", "essence",
                     "--genre", "pop_rock"]) == 2                  # a v2 session: an error, not a traceback


def test_the_port_reference_goes_to_the_bucket():
    sys.path.append(os.path.join(ROOT, "tools"))
    import upload_track as U
    assert U.object_name("port/essence.md") == "v2/port/essence.md"
    assert U.object_name("port/v1-project.json") == "v2/port/v1-project.json"


def test_a_ported_unit_is_never_queued_by_the_gate_or_invalidation(root, monkeypatch):
    from v2 import checkrun as CR
    sdir = PT.port(POPROCK, "113-gate", "composition", "pop_rock", root=root)["session"]
    monkeypatch.setattr(CR, "unit_checks", lambda s, u, wf, invalidation=True: {
        "registry": "test", "failed": ["x.fails"], "results": [{"id": "x.fails", "result": "fail", "message": "m"}]})
    st, wf = SS.load_state(sdir), W.load("pop_rock")
    Q = QU.load(sdir)
    assert QU.complete_gate(sdir, Q, st, wf) == []
    assert {o["unit"] for o in Q["open_items"]} == set(PT.ported_units(st))
    assert all("ported unit" in o["text"] for o in Q["open_items"])
    Q = QU.load(sdir)
    rec = QU.invalidate(sdir, Q, st, wf, "brief", 0)
    later = set(PT.ported_units(st)) - {"brief"}
    assert rec["queued"] == []
    assert {o["unit"] for o in Q["open_items"] if o["source"] == "port" and o["ref"] == "run0"} == later


# ---------------------------------------------------------------- a new track; the source untouched

def _v1_session(root, name="005-old-song"):
    v1 = os.path.join(root, "v1", name)
    os.makedirs(os.path.join(v1, "tools"))
    shutil.copy(POPROCK, os.path.join(v1, "project.json"))
    for rel, text in (("PROMPT.md", "A short v1 brief.\n"), ("journal.md", "v1 journal\n"),
                      ("tools/build.py", "print('v1')\n")):
        with open(os.path.join(v1, rel), "w") as f:
            f.write(text)
    return v1


def _snapshot(d):
    import hashlib
    out = {}
    for base, dirs, files in os.walk(d):
        for n in dirs + files:
            p = os.path.join(base, n)
            st = os.stat(p)
            digest = None if os.path.isdir(p) else hashlib.sha256(open(p, "rb").read()).hexdigest()
            out[os.path.relpath(p, d)] = (st.st_mode, st.st_mtime_ns, st.st_size, digest)
    return out


def _cast_palette(sdir):
    SS.step_begin(sdir, "palette")
    lay = _layers(sdir)
    for tr in lay["palette"]["tracks"].values():
        tr["inst"] = {"type": "piano"}
    LY.write_layers(os.path.join(sdir, "project"), {"palette": lay["palette"]})
    L = _ledger(sdir)
    LG.append(L, LG.new_block(L, "palette", "palette", "opus", 1, ["cast"], [], [], {"version": None, "readout": "-"}))
    LG.save(os.path.join(sdir, "ledger.json"), L)
    rep = SS.step_end(sdir, checks=False)
    assert rep["ok"], rep


def test_the_source_session_is_byte_identical_after_a_port(root):
    v1 = _v1_session(root)
    before = _snapshot(v1)
    sroot = os.path.join(root, "s")
    a = PT.port(v1, "anyway", "composition", "pop_rock", root=sroot, rerun=["parts"])
    b = PT.port(v1, "anyway-essence", "essence", "pop_rock", root=sroot)
    assert _snapshot(v1) == before and os.listdir(os.path.dirname(v1)) == ["005-old-song"]
    for r in (a, b):
        assert not os.path.realpath(r["session"]).startswith(os.path.realpath(v1) + os.sep)
    assert os.path.basename(a["session"]) != os.path.basename(b["session"])


def test_a_bare_name_takes_the_next_free_number_and_records_the_source_id(root):
    v1 = _v1_session(root)
    sroot = os.path.join(root, "s")
    os.makedirs(os.path.join(sroot, "150-other"))
    assert PT.next_free(sroot) == "151"
    sdir = PT.port(v1, "anyway", "composition", "pop_rock", root=sroot)["session"]
    assert os.path.basename(sdir) == "151-anyway" and PT.next_free(sroot) == "152"
    assert SS.load_state(sdir)["port"]["source"]["id"] == "005"
    assert _layers(sdir)["brief"]["port"]["source"]["id"] == "005"
    dec = " ".join(_ledger(sdir)["blocks"][0]["decisions"])
    assert "v1 track 005" in dec and "read only" in dec
    # with no session folders, the next free number follows the published tracks
    empty = os.path.join(root, "empty")
    assert int(PT.next_free(empty)) == max(PT.taken_numbers(empty)) + 1


def test_the_new_folder_is_never_the_source_or_inside_it(root):
    v1 = _v1_session(root)
    before = _snapshot(v1)
    with pytest.raises(PT.PortError):
        PT.port(v1, v1, "essence", "pop_rock")                              # the source itself
    with pytest.raises(PT.PortError):
        PT.port(v1, os.path.join(v1, "206-inside"), "essence", "pop_rock")  # inside the source
    with pytest.raises(PT.PortError):
        PT.port(v1, "005-again", "essence", "pop_rock", root=os.path.join(root, "s"))   # the source's number
    assert _snapshot(v1) == before


def test_composition_keeps_the_arrangement_and_rerun_units_upgrade_it(root):
    # theme, genre and essence kept, the arrangement (form, parts) kept as written, every sound redone; --rerun lets
    # parts and form run again on the v1 material instead of passing them
    r = PT.port(POPROCK, "120-up", "composition", "pop_rock", root=root, rerun=["parts", "form"])
    sdir = r["session"]
    assert r["rerun"] == ["parts", "form"] and not {"parts", "form"} & set(r["ported"])
    assert {"brief", "song", "groove"} <= set(r["ported"])
    lay = _layers(sdir)
    v1 = json.load(open(POPROCK))
    assert "verse.parts" in lay["parts"]["patterns"]
    assert [s["name"] for s in lay["form"]["arrangement"]] == [s["name"] for s in v1["arrangement"]]
    assert lay["brief"]["port"]["rerun"] == ["parts", "form"]
    assert not {lk["layer"] for lk in _ledger(sdir)["blocks"][0]["locked"]} & {"parts", "form"}
    st = SS.load_state(sdir)
    assert st["port"]["rerun"] == ["parts", "form"] and "parts" not in SS.passed_units(st)
    assert QU.next_action(sdir)["unit"] == "palette"
    _cast_palette(sdir)
    QU.record_review(sdir, "palette", "pass", model="sonnet")
    assert QU.next_action(sdir)["unit"] == "parts"                 # groove stays passed; parts runs on the v1 parts
    md = PK.step_md(PK.step_pack(sdir, "parts"))
    assert "starting point" in md and "Upgrade it" in md
    with pytest.raises(PT.PortError):
        PT.port(POPROCK, "121-x", "composition", "pop_rock", root=root, rerun=["palette"])   # not a ported unit
    with pytest.raises(PT.PortError):
        PT.port(POPROCK, "122-x", "essence", "pop_rock", root=root, rerun=["parts"])


def test_a_locked_arrangement_still_changes_through_the_request_queue(root):
    r = PT.port(POPROCK, "125-keep", "composition", "pop_rock", root=root)
    sdir = r["session"]
    assert {"parts", "form", "groove"} <= set(r["ported"])
    _cast_palette(sdir)
    L = _ledger(sdir)
    form_lock = next(lk["id"] for lk in L["blocks"][0]["locked"] if lk["layer"] == "form")
    assert PT.is_port_lock(L, form_lock)
    q = QU.request(sdir, "palette", "form", "a longer outro for the new strings", "palette.general.R20",
                   lock=form_lock, requeue_self=False)
    assert q["status"] == "queued"
    QU.record_review(sdir, "palette", "pass", model="sonnet")
    nx = QU.next_action(sdir)
    assert nx["unit"] == "form" and nx["allow"] == [form_lock]


def test_a_kept_unit_that_runs_again_in_a_later_pass_is_a_pass_unit_not_a_fill_in():
    """030 pass 2: `next` crashed (KeyError 'groove') when a unit the port kept and passed came up in a new-version
    pass: the fill-in line looked it up among the fill-in units. It is a pass unit; a fill-in unit still says so."""
    st = {"port": {"units": ["brief", "song", "groove"], "fill": {"form": ["form.x"]}}, "steps_run": []}
    pss = {"n": 2, "units": ["palette", "groove", "form"], "kind": "new_version", "unit": "palette", "reason": "tune"}
    assert PT.ported_units(st) == ["brief", "song", "groove"]
    assert QU._first_say(st, "groove", pss, []) == "run 'groove' (pass 2, new_version from palette: tune)"
    assert "fills in" in QU._first_say(st, "form", pss, [])
    assert QU._first_say(st, "palette", None, []) == "run 'palette' (first run)"


FULL_BRIEF = {"feeling": "the morning after, lighter than it should be.", "wrong_feelings": ["triumph", "despair"],
              "strand": "indie", "ensemble": "drums, bass, guitars, a lead guitar", "length": "3:00-4:00",
              "references": ["a dry, close drum sound"], "constraints": ["instrumental"], "key_proposed": "E major"}


def _finished_port(root, monkeypatch, name, brief_extra=None):
    """A composition port of POPROCK made the way 030 was (before the port ran its kept units' checks: every
    non-sound unit passed by the port, whatever its checks say), then every other unit run once and passed."""
    real = PT._unit_checks
    monkeypatch.setattr(PT, "_unit_checks", lambda s, wf, us: {u: {"failed": [], "registry": "t", "passed": []}
                                                                for u in us})
    r = PT.port(POPROCK, name, "composition", "pop_rock", root=root)
    monkeypatch.setattr(PT, "_unit_checks", real)
    sdir, wf = r["session"], W.load("pop_rock")
    st = SS.load_state(sdir)
    for k in ("checks", "fill", "digests"):                              # what a port before f3537e3 recorded
        st["port"].pop(k, None)
    for u in W.unit_ids(wf):
        if u not in r["ported"]:
            uu = W.unit(wf, u)
            st["steps_run"].append({"unit": u, "steps": uu["steps"], "layers": uu["layers"], "model": "opus",
                                    "round": 1, "attempt": 1, "began": "t", "ended": "t", "reopen": False,
                                    "requested_by": None, "reason": None, "lock": None, "out_of_order": False,
                                    "result": "pass"})
    SS.save_state(sdir, st)
    if brief_extra:
        b = _layers(sdir)["brief"]
        b.update(brief_extra)
        LY.write_layers(os.path.join(sdir, "project"), {"brief": b})
    Q = QU.load(sdir)
    QU.add_open_item(Q, "brief", "failing checks on the ported composition (a ported unit): brief.fields", "port")
    QU.save(sdir, Q)
    return sdir, wf, r


def test_reopen_turns_a_kept_unit_failing_its_checks_into_a_fill_in_unit(root, monkeypatch):
    """030 retro pass 2 G1: 030 was ported before the port ran its kept units' checks, so Brief and Song stayed
    'ported, runs 0' with brief.fields, harmony.chart_complete and song.forms_and_sketch failing, re-logged at every
    invalidation as open items no unit could close. A reopening runs the kept units' error checks again: a failing
    unit becomes a fill-in unit that runs first, as at a new port; with the fields present Brief stays passed."""
    from v2 import remix as RM
    for name, extra in (("141-nofields", None), ("142-fields", FULL_BRIEF)):
        sdir, wf, r = _finished_port(root, monkeypatch, name, extra)
        assert "brief" in SS.passed_units(SS.load_state(sdir))
        with monkeypatch.context() as m:                              # the track is finished (030 at the reopen)
            m.setattr(QU, "next_action", lambda s: {"action": "done", "say": "done"})
            rec = RM.reopen(sdir, "palette", "the owner hears the guitar out of tune", new_version=True)
        st = SS.load_state(sdir)
        nx = QU.next_action(sdir)
        if extra is None:
            assert "brief.fields" in rec["fill"]["brief"] and "brief.fields" in PT.fill_units(st)["brief"]
            assert "brief" not in SS.passed_units(st) and "brief" not in PT.ported_units(st)
            assert nx["action"] == "run_step" and nx["unit"] == "brief" and "fills in" in nx["say"], nx
            assert "fill-in" in SS.status(sdir)
            assert _layers(sdir)["brief"]["port"]["fill"]["brief"] == rec["fill"]["brief"]
            assert rec["cap"] == 2 * (len(rec["units"]) + len(rec["fill"]))
            assert not any(o["unit"] == "brief" and "ported composition" in o["text"]
                           for o in QU.load(sdir)["open_items"])
            assert any("fill in" in d for d in _ledger(sdir)["blocks"][-1]["decisions"])
        else:
            assert "brief" not in rec.get("fill", {}) and "brief" in SS.passed_units(st)
            assert nx["unit"] != "brief"
            order = W.unit_ids(wf)
            assert order.index(nx["unit"]) < order.index("palette")   # Song (failing its checks) still fills in


def _song_checks(sdir):
    from v2 import checkrun as CR
    return {r["id"]: r for r in CR.unit_checks(sdir, "song", W.load("pop_rock"), audio=False)["results"]}


def _cli():
    import importlib.util
    spec = importlib.util.spec_from_file_location("v2cli", os.path.join(ROOT, "tools", "v2.py"))
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    return cli


def _change_first_note(line):
    toks = line.split()
    f = toks[0].split(":")
    f[1] = "G4" if f[1] != "G4" else "A4"
    toks[0] = ":".join(f)
    return " ".join(toks)


def test_a_composition_port_declares_the_kept_lead_lines_given(root):
    """030 retro pass 2 G2: melody.phrase_rests and the other composed-line checks honour brief.given, but the port
    never wrote it, so v1's lines were judged as newly composed (030: phrase_rests failing on the lines as v1 wrote
    them, which no unit may change). The port declares every kept v1 lead line given (brief.given, locked):
    phrase_rests leaves them out, melody.given_intact guards them and fails when a kept note changes."""
    from checks.music import GIVEN_NA
    r = PT.port(POPROCK, "151-given", "composition", "pop_rock", root=root)
    sdir = r["session"]
    lay = _layers(sdir)
    g = lay["brief"]["given"]
    assert {(x["pattern"], x["track"]) for x in g} == {(p, "vox") for p in lay["melody"]["patterns"]}
    assert all(x["port"] and x["notes"] and x["source"].endswith("v1-project.json") for x in g)
    assert ("brief", "/given") in {(lk["layer"], lk["path"]) for lk in _ledger(sdir)["blocks"][0]["locked"]}
    assert SS.load_state(sdir)["port"]["given"]["lines"] == [f"{x['pattern']}.vox" for x in g]
    res = _song_checks(sdir)
    assert GIVEN_NA in json.dumps(res["melody.phrase_rests"]), res["melody.phrase_rests"]
    gi = res["melody.given_intact"]
    assert gi["result"] == "pass" and gi["value"] == 1.0, gi                  # it runs, on every kept line
    mel = lay["melody"]
    mel["patterns"]["verse.melody"]["vox"] = _change_first_note(mel["patterns"]["verse.melody"]["vox"])
    LY.write_layers(os.path.join(sdir, "project"), {"melody": mel})
    gi = _song_checks(sdir)["melody.given_intact"]
    assert gi["result"] == "fail" and "verse.melody.vox" in json.dumps(gi), gi


def test_port_given_declares_the_lines_of_a_session_ported_before(root, monkeypatch, capsys):
    """G2 for a session ported before the fix (030: its lead lines in the parts layer): `tools/v2.py port-given`
    declares the v1 lines still as v1 wrote them given, found in whichever layer holds them; a line a unit changed
    since stays composed and is measured. Locked in a port ledger block; refused a second time."""
    monkeypatch.setattr(PT, "given_entries", lambda *a, **k: ([], []))          # the port before the fix
    r = PT.port(POPROCK, "152-old", "composition", "pop_rock", root=root)
    monkeypatch.undo()
    sdir, wf = r["session"], W.load("pop_rock")
    st = SS.load_state(sdir)
    st["port"].pop("given")
    SS.save_state(sdir, st)
    v1 = json.load(open(POPROCK))
    old = LY.split(dict(v1, seeds="per-track"), bass=wf["bass"] or "parts", skip=wf["skip"],
                   tempo_layer=W.tempo_layer(wf), lead=[])                    # the older split: leads in parts
    old = old[0] if isinstance(old, tuple) else old
    pdir = os.path.join(sdir, "project")
    os.remove(os.path.join(pdir, "melody.json"))
    ch = old["parts"]["patterns"]["chorus"]
    ch["vox"] = _change_first_note(ch["vox"])                                  # a unit changed the chorus line
    LY.write_layers(pdir, {ly: old[ly] for ly in ("harmony", "groove", "form", "parts") if ly in old})
    assert "given" not in _layers(sdir)["brief"]
    assert _cli().main(["port-given", sdir]) == 0
    out = capsys.readouterr().out
    assert "pre.vox" in out and "verse.vox" in out and "chorus.vox" in out
    st = SS.load_state(sdir)
    assert sorted(st["port"]["given"]["lines"]) == ["pre.vox", "verse.vox"]
    assert st["port"]["given"]["changed"] == ["chorus.vox"]
    g = _layers(sdir)["brief"]["given"]
    assert {(x["pattern"], x["track"]) for x in g} == {("pre", "vox"), ("verse", "vox")}
    L = _ledger(sdir)
    b = L["blocks"][-1]
    assert b["step"] == "port" and b["unit"] == "port:given"
    assert [(lk["layer"], lk["path"]) for lk in b["locked"]] == [("brief", "/given")]
    assert b["locked"][0]["value"] == g          # (the test's own older-split rewrite breaks the other port locks)
    assert not [v for v in LG.check_locks(L, _layers(sdir))[0] if v["lock"]["path"] == "/given"]
    res = _song_checks(sdir)
    assert res["melody.given_intact"]["result"] == "pass", res["melody.given_intact"]
    with pytest.raises(PT.PortError):
        PT.declare_given(sdir, SS.load_state(sdir))



def test_a_reopening_that_fails_after_declaring_the_given_writes_nothing(root, monkeypatch):
    """G2 follow-up: remix.reopen declares a pre-fix port's given lines (port.declare_given writes brief.given and a
    port:given ledger block) before it rechecks the kept units and saves v2.json; a failure in between left the
    layers and the ledger saying the lines were declared while v2.json did not, and a retry then declared them a
    second time. A reopening's writes land together or not at all: after a forced failure every session file is as
    it was, and a retry succeeds."""
    from v2 import remix as RM
    sdir, wf, r = _finished_port(root, monkeypatch, "153-atomic", FULL_BRIEF)
    st = SS.load_state(sdir)
    st["port"].pop("given", None)                                        # ported before the port declared it
    SS.save_state(sdir, st)
    b = _layers(sdir)["brief"]
    b.pop("given", None)
    LY.write_layers(os.path.join(sdir, "project"), {"brief": b})
    files = [os.path.join(sdir, "project", "brief.json"), os.path.join(sdir, "ledger.json"),
             os.path.join(sdir, "queue.json"), os.path.join(sdir, "v2.json"), os.path.join(sdir, "scorecard.json")]
    before = {p: open(p, "rb").read() for p in files}
    monkeypatch.setattr(QU, "next_action", lambda s: {"action": "done", "say": "done"})
    calls = []

    def boom(*a, **k):
        calls.append(1)
        raise RuntimeError("a check crashed")
    real = PT.recheck_kept
    monkeypatch.setattr(PT, "recheck_kept", boom)
    with pytest.raises(RuntimeError):
        RM.reopen(sdir, "palette", "the owner hears the guitar out of tune", new_version=True)
    assert calls                                                          # it failed after the declaration
    for p in files:
        assert open(p, "rb").read() == before[p], f"{os.path.basename(p)} was written"
    assert not [f for f in os.listdir(sdir) if ".tmp" in f]
    monkeypatch.setattr(PT, "recheck_kept", real)
    rec = RM.reopen(sdir, "palette", "the owner hears the guitar out of tune", new_version=True)
    st = SS.load_state(sdir)
    assert st["port"]["given"]["lines"] and st["passes"][-1]["n"] == rec["n"] == 2
    assert _layers(sdir)["brief"]["given"]
    assert [x["unit"] for x in _ledger(sdir)["blocks"]].count("port:given") == 1
