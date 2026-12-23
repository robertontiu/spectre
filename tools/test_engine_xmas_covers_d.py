"""Engine gaps from the retro of 040, numbered as in its report (the queue, the ledger, the master step's try, the form,
seams and jazz checks). G2 is wording in the prompts only.

G3   a Palette ring.tone that fails after Form is held until Groove and Parts have written the band.
G4   seams.unprepared_swap at Form only warns while the band is unwritten; Mix still fails it.
G6   `ledger replace` prints the decisions and open lines the new block drops.
G7   the holistic pass closes a review item it names, once its own review passes.
G9   a rough phrase slurred over a section line counts once.
G10  the brief's ensemble reads the instrument, not what a line says about it.
G11  form.near_twins: the ear's 'sounds almost identical', with declared repeats left out.
G12  a master step's try after a change of the release settings renders nothing and fails nothing for the missing report.
Run: python3 -m pytest -q tools/test_engine_xmas_covers_d.py"""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.environ["SPECTRE_CHECKS_NO_WAIT"] = "1"
from test_engine_dinner_jazz import G, _ctx  # noqa: E402
from test_v2_flow import _Sess, _cli  # noqa: E402
import checks as CK  # noqa: E402
from checks import audio as AU, config as CF, registry as RG  # noqa: E402
from v2 import checkrun as CR, ledger as LG, queue as QU, session as SS, workflow as W  # noqa: E402

BAND = {"bars": 4, "bass": "0:C2:4"}


@pytest.fixture
def sess():
    s = _Sess()
    yield s
    s.close()


def _verdict(c, cid, step, genre=G):
    """(the runner's verdict, the check's output) at the genre's own settings."""
    eff = CF.effective(cid, step, genre)
    r = RG.get(cid).fn(c, step, eff["params"])
    return CK._status(eff, r), r


def _layer(sess, name, **kw):
    p = os.path.join(sess.sdir, "project", f"{name}.json")
    d = json.load(open(p)) if os.path.exists(p) else {}
    d.update(kw)
    with open(p, "w") as f:
        json.dump(d, f)


def test_040_g3_a_ringing_bare_lead_waits_for_the_band(sess, monkeypatch):
    asked = []

    def unit_checks(sdir, u, wf=None, invalidation=False, audio=True, ids=None):
        asked.append((u, ids))
        bad = ["ring.tone"] if u == "palette" else []
        return {"registry": "used", "failed": bad,
                "results": [{"id": c, "result": "fail", "message": "1569 Hz"} for c in bad]}
    monkeypatch.setattr(CR, "unit_checks", unit_checks)
    for ly in ("groove", "parts"):
        _layer(sess, ly, patterns={})

    def queued():
        return [i["unit"] for i in QU.sync(sess.sdir)["items"]]
    sess.through("form")
    assert queued() == [] and sess.Q()["held"] == {"palette": ["ring.tone"]}, sess.Q()["invalidation"]
    sess.passes("groove")
    assert queued() == [] and sess.Q()["held"]
    del asked[:]
    sess.passes("parts")
    assert queued() == ["palette"] and sess.Q()["held"] == {}
    assert asked == [("palette", ["ring.tone"])]


def test_040_g3_a_written_band_is_not_waited_for():
    wf = W.load(G)
    assert W.unwritten_band(wf, {}) == ["groove", "parts"]
    assert W.unwritten_band(wf, {"groove": {"patterns": {"k": BAND}}}, ["groove"]) == ["parts"]
    assert W.unwritten_band(wf, {}, ["groove", "parts"]) == []     # both ran and left their layers empty
    assert W.unwritten_band(wf, {"groove": {"patterns": {"k": BAND}}, "parts": {"patterns": {"b": BAND}}}) == []


def _band_ctx(monkeypatch, written, **layers):
    L = dict(layers)
    if written:
        L.update(groove={"patterns": {"k": BAND}}, parts={"patterns": {"b": BAND}})
    c = _ctx(L)
    c.c["wf"] = W.load(G)
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    return c


def test_040_g4_a_seam_of_the_bare_lead_is_no_fail_at_form(monkeypatch):
    seam = {"seam": "intro > head", "bar": 5, "flag": True, "prep": 0.1, "jumps": 4}
    monkeypatch.setattr(AU, "seams_out", lambda ctx: ({"seams": [seam]}, None, {}))

    def run(written, step):
        return _verdict(_band_ctx(monkeypatch, written), "seams.unprepared_swap", step)
    st, r = run(False, "form")
    assert st == "warn" and "intro > head" in r["items"][0] and "Mix" in r["note"], r
    assert run(False, "mix")[0] == "fail"
    assert run(True, "form")[0] == "fail" and run(True, "mix")[0] == "fail"


def test_040_g6_ledger_replace_names_what_it_drops(sess, capsys):
    cli = _cli()
    sess.through("palette")
    SS.step_begin(sess.sdir, "harmony")

    def ledger(*args):
        assert cli.main(["ledger", args[0], sess.sdir, *args[1:]]) == 0
        return capsys.readouterr().out
    ledger("add", "--decision", "a turnaround", "--decision", "Exposed: tenor, riff", "--open", "Mix: lift it")
    out = ledger("replace", "--decision", "a turnaround", "--open", "", "--dry-run")
    assert "decision: Exposed: tenor, riff" in out and "open: Mix: lift it" in out and "a turnaround" not in out, out
    assert "not in the new block" not in ledger("replace", "--readout", "new")
    assert "decision: Exposed: tenor, riff" in ledger("replace", "--decision", "a turnaround")
    assert LG.load(os.path.join(sess.sdir, "ledger.json"))["blocks"][-1]["decisions"] == ["a turnaround"]


R15 = "performance.general.R15: the new ledger block lists no exposed lines"
R9 = "mix.general.R9: the ending is 2 LU over the head"
R12 = "form.general.R12: the piano stays full under the tenor"


def test_040_g7_the_holistic_pass_closes_the_items_it_names(sess):
    sess.through("mix")
    Q = sess.Q()
    for u, t in (("performance", R15), ("mix", R9), ("form", R12)):
        QU.add_open_item(Q, u, t, "review", "round2")
    QU.save(sess.sdir, Q)
    _layer(sess, "mix", marks={"changes": [{"layer": "mix", "item": R9, "what": "ending -2 dB"}]})
    p = os.path.join(sess.sdir, "ledger.json")
    L = LG.load(p)
    LG.append(L, LG.new_block(L, "holistic", "holistic", "opus", 1, ["piano -1 dB (form.general.R12)"], [],
                              ["Exposed lines (performance R15 closed): tenor, riff"], {"version": None, "readout": "-"}))
    LG.save(p, L)
    sess.passes("holistic")
    QU.sync(sess.sdir)
    assert len(sess.Q()["open_items"]) == 3                   # nothing before the review
    r = QU.record_review(sess.sdir, "holistic", "pass", model="sonnet")
    assert r["closed"] == [R15, R9], r
    assert [i["text"] for i in sess.Q()["open_items"]] == [R12]    # cited as a reason only: it stays


def test_040_g7_only_a_line_that_says_so_closes():
    def closed(*lines, items=(R15,)):
        return [i["text"] for i in QU.closed_items([{"text": t} for t in items], [], lines)]
    assert closed("performance.general.R15 closed: listed again") == [R15] == closed("closed performance R15")
    for line in ("performance R15 not closed", "performance R15 is still to be closed", "performance R1 closed",
                 "performance R15 open; mix R9 closed", "exposed lines as performance.general.R15 asks"):
        assert closed(line) == [], line
    twin = "performance.general.R15: another point"
    assert closed("performance R15 closed", items=(R15, twin)) == []      # which one? neither


def test_040_g9_a_growl_slurred_over_a_section_line_is_one_phrase():
    def run(tail, head, crowd=()):
        c = _ctx({"palette": {"tracks": {"sax": {"inst": {"type": "sax"}, "role": "lead"}}},
                  "performance": {"patterns": {"a": {"bars": 2, "sax": tail}, "b": {"bars": 2, "sax": head}}},
                  "form": {"arrangement": [{"name": n, "bars": 2, "play": [n]} for n in ("a", "b")],
                           "marks": {"sections": {n: {"crowd": True} for n in crowd}}}})
        return _verdict(c, "performance.ornament_kinds", "performance")[1]["value"]["rough_phrases"]
    assert run("24:E5:8/growl", "0:Eb5:8/growl") == 1
    assert run("16:E5:8/growl", "0:Eb5:8/growl") == 2          # half a bar of rest between them
    assert run("24:E5:8/growl", "0:Eb5:8/growl", crowd=("a", "b")) == 0
    assert run("24:E5:8", "0:Eb5:8/growl", crowd=("a",)) == 1  # the growl is outside the crowd section


def test_040_g10_a_piano_that_doubles_the_bass_is_a_piano():
    def value(*ens):
        return _verdict(_ctx({"brief": {"genre": G, "ensemble": list(ens)}}), "brief.ensemble", "brief")[1]["value"]
    for line in ("piano (doubles the bass riff)", "piano - doubles the bass riff", "piano: doubles the bass riff"):
        assert value(line, "upright bass", "drums")["bass"] == 1, line
    assert value("piano", "upright bass (the riff)", "drums")["bass"] == 1
    assert value("piano (answers the drums)", "bass (locks with the kick drum)", "kit (bass drum feathered)") \
        ["drummers"] == 1
    from checks import genre_jazz as GJ
    assert GJ._family({"name": "piano (under the tenor sax)"}) == "rhythm"
    assert GJ._family({"name": "lead: tenor sax"}) == "sax"


def _row(name, lufs=-10.0, bands=(-20.0, -10.0, -12.0, -20.0, -30.0), ons=4.0):
    return {"name": name, "lufs": lufs, "bands": list(bands), "onsets_per_s": ons}


def _twins(monkeypatch, rows, marks=None, written=True, plays=None):
    c = _band_ctx(monkeypatch, written, melody={"patterns": {"h": {"bars": 4, "sax": "0:C4:4"}}},
                  form={"arrangement": [{"name": r["name"], "bars": 4, "play": (plays or {}).get(r["name"], ["h"])}
                                        for r in rows], "marks": {"sections": marks or {}}})
    monkeypatch.setattr(AU, "ear_rows", lambda ctx: rows)
    monkeypatch.setattr(AU, "section_spans", lambda ctx: [(r["name"], 0, 1) for r in rows])
    out = {step: _verdict(c, "form.near_twins", step) for step in ("form", "mix")}
    assert out["form"][0] == out["mix"][0]
    return out["mix"]


def test_040_g11_two_sections_that_sound_the_same_warn(monkeypatch):
    twins = [_row("A1"), _row("A2", lufs=-10.4), _row("B", lufs=-8.0)]
    st, r = _twins(monkeypatch, twins)
    assert st == "warn" and r["value"] == 1 and r["items"][0].startswith("A2 like A1"), r     # never a fail
    for repeat in (True, "A1"):
        st, r = _twins(monkeypatch, twins, marks={"A2": {"repeat": repeat}})
        assert st == "pass" and "declared repeats: A2 like A1" in r["note"], r
    assert _twins(monkeypatch, twins, marks={"A2": {"repeat": "B"}})[0] == "warn"     # a repeat of something else
    three = [_row("A1"), _row("A2"), _row("A3")]
    assert _twins(monkeypatch, three, marks={"A2": {"repeat": True}, "A3": {"repeat": "A1"}})[0] == "pass"
    for other in (_row("A2", lufs=-9.0), _row("A2", ons=5.0), _row("A2", bands=(-19, -9, -11, -19, -29))):
        assert _twins(monkeypatch, [_row("A1"), other])[0] == "pass", other
    assert _twins(monkeypatch, twins, written=False)[0] == "skip"
    st, r = _twins(monkeypatch, twins, plays={"A2": ["h", "A2_solo"]})
    assert st == "pass" and "unwritten: A2 like A1" in r["note"], r


def test_040_g11_the_check_and_the_ears_line_share_their_limits():
    import ear
    for step in ("form", "mix"):
        eff = CF.effective("form.near_twins", step)
        assert eff["params"] == ear.TWINS and eff["severity"] == "warn"
        assert "form.near_twins" in CF.ids_for([step], G)


def test_040_g12_a_release_setting_renders_nothing_and_the_master_is_not_run_yet(sess, monkeypatch, capsys):
    cli = _cli()
    renders, unmastered = [], [True]

    def fake_render(a, sdir, *rest):
        renders.append(1)
        v = f"v{len(renders):03d}"
        return 0, v, f"rendered {v}.wav  1:00.0  (3s)\n", []

    def run_unit(sdir, unit, **kw):
        eff = {"severity": "error"}
        r = {"fail": True, "note": "no master report for v001 (run the master)"} if unmastered[0] else {"value": -13.5}
        st = CK._status(eff, r)
        return [{"id": "master.lufs", "result": st, "severity": "error", "value": r.get("value"), "threshold": None,
                 "note": r.get("note"), "message": CK._message("master.lufs", st, r)}]
    monkeypatch.setattr(cli, "_try_render", fake_render)
    sess.through("mix")
    SS.step_begin(sess.sdir, "holistic")
    monkeypatch.setattr(CK, "run_unit", lambda *a, **k: [])
    assert cli.main(["try", sess.sdir, "--no-wait"]) == 0
    _layer(sess, "mix", marks={"changes": [{"layer": "mix", "item": "x"}]})   # 040: the pass wrote its change record
    assert cli.main(["try", sess.sdir, "--no-render"]) == 0                   # and its last try did not render
    st = SS.load_state(sess.sdir)
    st["current"] = None
    SS.save_state(sess.sdir, st)
    sess.passes("holistic")
    SS.step_begin(sess.sdir, "master")
    monkeypatch.setattr(CK, "run_unit", run_unit)
    _layer(sess, "master", release={"genre": "jazz", "lufs": -13.5}, marks={"overrides": {"lufs": "the brief"}})
    capsys.readouterr()
    assert cli.main(["try", sess.sdir, "--no-wait"]) == 0
    out = capsys.readouterr().out
    assert len(renders) == 1 and "nothing changed since v001" in out, out
    assert "not run yet" in out and "master.lufs" in out and "FAIL" not in out, out
    unmastered[0] = False
    assert cli.main(["try", sess.sdir, "--no-wait"]) == 0 and "not run yet" not in capsys.readouterr().out
    _layer(sess, "master", master={"x": 1})                        # the merge reads this key: another render
    assert cli.main(["try", sess.sdir, "--no-wait"]) == 0 and len(renders) == 2
