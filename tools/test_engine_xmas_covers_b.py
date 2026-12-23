"""Engine gaps from the retros of 039 and 041, and two small ones from 040 (tension, bank, master, the check runner,
mix_space, holistic, the v2 tools). The gap numbers are those of the sessions' retro reports.

039 G1   ring.tone's stem is read where the tone is strongest, not in the middle of its span.
039 G9   the jazz EQ map has `perc` and `support` rows, for the clarity check only (no preset: finished tracks keep
         their sound).
039 G10  a bank player that fails once is run again; a check that raises is a tool error, not a fail or a warn.
039 G12  `v2.py try` in the holistic step runs every passed step's checks.
041 G1   a review files open items for later steps, with a pass too; they are in the holistic pack and a valid cause.
041 G2   the step pack's open items include those of the ledger's current blocks.
041 G3   encode_mp3 goes on until the MP3 is under the ceiling, or keeps the best encode and warns.
041 G4   mix.lead_level compares at the precision it shows.
041 G5   mix.aliasing measures the sax's growl.
041 G11  `ledger add --block` takes locks written as strings.
041 G13  a brief with only `tempo_proposed` is not warned about a missing bpm.
040      `ledger replace --readout` keeps the block's render version; holistic.no_regression shows a pass-to-warn.
Run: python3 -m pytest -q tools/test_engine_xmas_covers_b.py"""
import json
import os
import subprocess
import sys
import types

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.environ["SPECTRE_CHECKS_NO_WAIT"] = "1"
from test_engine_dinner_jazz import G, _ctx  # noqa: E402
from test_v2_flow import _Sess, _cli  # noqa: E402
import checks as CK  # noqa: E402
from checks import config as CF, registry as RG  # noqa: E402
from v2 import layers as LY, ledger as LG, packs as PK, queue as QU, session as SS  # noqa: E402


@pytest.fixture
def sess():
    s = _Sess()
    yield s
    s.close()


# ------------------------------------------------------------------ 039
def test_039_g1_a_ring_is_attributed_where_it_sounds(tmp_path):
    """The bongo rings in four of five blocks and rests in the middle one, where the old window was."""
    pytest.importorskip("librosa")
    import tension as TN
    from test_ride_031 import _diatonic, _render
    P = _diatonic(bongo=True, bars=40)
    step = "x.x.x.x.x.x.x.x."
    P["patterns"]["song"]["bongo"] = step * 16 + "................" * 8 + step * 16
    rows = TN.run_ring(_render(tmp_path, P))["rows"]
    e5 = [r for r in rows if r["flag"] and abs(12 * np.log2(r["hz"] / 659.26)) < 0.5]
    assert e5, rows
    assert e5[0]["stems"][0].startswith("bongo "), e5[0]["stems"]
    first = int(e5[0]["stems"][-1].split()[1].split("-")[0])
    assert not 17 <= first <= 24, e5[0]["stems"]


def test_039_g9_toms_and_vibes_have_rows_and_no_preset():
    import mixbus
    c = _ctx({"palette": {"tracks": {"sax": {"inst": {"type": "sax"}, "role": "lead"},
                                     "vibes": {"inst": {"type": "vibraphone"}, "role": "support"},
                                     "tom": {"inst": {"type": "jazztom"}, "role": "perc"}}}})
    r = RG.get("palette.roles_declared").fn(c, "palette",
                                            CF.effective("palette.roles_declared", "palette", G)["params"])
    assert not any("no row" in x for x in r.get("items") or []), r
    for role in ("perc", "support"):       # 039's vibes and toms and 041's toms are `eq: auto`: they stay as rendered
        assert mixbus.role_eq("jazz", role, "auto") == []
    assert mixbus.role_eq("jazz", "keys", "auto") and mixbus.role_eq("jazz_contemporary", "perc", "auto")


def _player(monkeypatch, fails):
    """bank.run_player with a player process that fails its first `fails` runs."""
    import bank as B
    n = []

    def run(cmd, **kw):
        n.append(1)
        if len(n) > fails:
            np.save(cmd[-1], np.ones((2, 8), np.float32))
            return types.SimpleNamespace(returncode=0, stderr="", stdout="")
        return types.SimpleNamespace(returncode=-11, stderr="", stdout="")
    monkeypatch.setattr(B, "subprocess", types.SimpleNamespace(run=run))
    return (lambda: B.run_player({"player": "sfizz", "path": "x.sfz"})), n


def test_039_g10_a_player_that_fails_once_is_run_again(monkeypatch, capsys):
    play, n = _player(monkeypatch, 1)
    assert play().shape == (2, 8) and len(n) == 2
    assert "running it once more" in capsys.readouterr().err
    play, n = _player(monkeypatch, 9)
    with pytest.raises(RuntimeError, match="failed twice.*exit -11"):
        play()
    assert len(n) == 2


def test_039_g10_a_check_that_raises_is_a_tool_error(monkeypatch):
    chk = RG.get("palette.roles_declared")

    def boom(*a):
        raise RuntimeError("bank player (sfizz) failed")
    monkeypatch.setitem(RG.REGISTRY, "palette.roles_declared", types.SimpleNamespace(
        **{**{k: getattr(chk, k) for k in ("needs", "prefetch")}, "fn": boom}))
    r = CK.run_one(_ctx({}), "palette.roles_declared", "palette")
    assert r["result"] == "error" and "TOOL ERROR" in r["message"] and "None against None" not in r["message"], r
    assert CK.blocks(dict(r, severity="error")) and not CK.blocks(dict(r, severity="warn"))   # never a silent pass
    assert CK.summary([dict(r, severity="error")])["failed"] == ["palette.roles_declared"]


def test_039_g12_a_holistic_try_lists_what_mix_still_warns(sess, monkeypatch, capsys):
    """Through the registry's own step-to-check mapping: only the measuring is stubbed."""
    ran = []

    def one(ctx, cid, step, audio=True):
        ran.append(cid)
        res = "warn" if cid == "mix.lead_level" else "pass"
        return {"id": cid, "step": step, "result": res, "severity": "warn", "value": 1, "threshold": 1,
                "message": f"{cid}: {res}", "needs": []}
    monkeypatch.setattr(CK, "run_cached", one)
    monkeypatch.setenv("SPECTRE_CHECKS_PREFETCH", "0")
    cli = _cli()
    sess.through("mix")
    SS.step_begin(sess.sdir, "holistic")
    assert cli.main(["try", sess.sdir, "--no-render"]) == 0
    out = capsys.readouterr().out
    assert "mix.lead_level: warn" in out and "holistic.change_budget" in ran, out
    assert not [c for c in ran if c.startswith("master.")]


# ------------------------------------------------------------------ 041
NOTE = "the ending is one bar short for the fade (form, performance)"


def test_041_g1_an_item_filed_with_a_pass_reaches_the_holistic_pass(sess):
    from checks.ctx import Ctx
    cli = _cli()
    sess.through("mix")
    sess.passes("mix")                                       # a second mix run: its review is pending
    assert cli.main(["review", sess.sdir, "mix", "--verdict", "pass", "--open", NOTE]) == 0
    assert [(o["unit"], o["text"], o["source"]) for o in sess.Q()["open_items"]] == [("mix", NOTE, "review_note")]
    SS.step_begin(sess.sdir, "holistic")
    assert NOTE in PK.holistic_md(PK.holistic_pack(sess.sdir), inline=False)
    wl = PK.holistic_review(sess.sdir, {}, {"steps_run": [{"unit": "holistic", "began": "2099-01-01T00:00:00Z"}]})["worklist"]
    assert wl["review_open"] == [f"mix round 1: {NOTE}"], wl
    ly = LY.read_layers(os.path.join(sess.sdir, "project"))
    ly["parts"]["patterns"]["walk"]["db"] = "0:C2:8 8:G2:8"

    def cause(item):
        ly["parts"].setdefault("marks", {})["changes"] = [{"layer": "parts", "item": item, "what": "x"}]
        return RG.get("holistic.change_has_cause").fn(Ctx(sess.sdir, unit="holistic", layers=ly, genre=G), "holistic", {})
    assert not cause(NOTE)["fail"], cause(NOTE)
    assert cause("the vibes are dull")["fail"]


def test_041_g2_a_ledger_blocks_open_item_is_handed_forward(sess):
    sess.through("melody")
    L = LG.load(os.path.join(sess.sdir, "ledger.json"))
    LG.append(L, LG.new_block(L, "melody", "melody", "opus", 1, ["x"], [], ["the piano's last chord is thin"],
                              {"version": None, "readout": "-"}))
    LG.save(os.path.join(sess.sdir, "ledger.json"), L)
    pk = PK.step_pack(sess.sdir, "mix")
    assert [(o["source"], o["text"]) for o in pk["open_items"]] == [("ledger #1", "the piano's last chord is thin")]
    sec = PK.step_md(pk, inline=False).split("## Open items handed forward")[1].split("\n## ")[0]
    assert "- (ledger #1, melody) the piano's last chord is thin" in sec and "- none" not in sec
    assert PK.holistic_pack(sess.sdir)["open_items"] == pk["open_items"]


def _encoder(monkeypatch, tmp_path, peak):
    """master.encode_mp3 with an encoder whose MP3 peaks at peak(trim) dBTP. -> (tp, trim, the shipped file's trim)."""
    import master as MA
    cur = {}

    def run(cmd, **kw):
        if "320k" in cmd:
            af = next((x for x in cmd if x.startswith("volume=")), "volume=-0dB")
            cur["trim"] = -float(af[len("volume="):-2])
            with open(cmd[-1], "w") as f:
                f.write(f"{cur['trim']:.3f}")
        return types.SimpleNamespace(stdout=np.zeros(8, np.float32).tobytes(), returncode=0)
    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(MA, "true_peak_db", lambda x: peak(cur["trim"]))
    mp3 = tmp_path / "m.mp3"
    tp, trim = MA.encode_mp3("m.wav", str(mp3), -1.0)
    return tp, trim, float(mp3.read_text())


def test_041_g3_the_mp3_ends_under_the_ceiling_or_warns(monkeypatch, tmp_path, capsys):
    # the overshoot eats most of each trim: four encodes end over the ceiling
    tp, trim, kept = _encoder(monkeypatch, tmp_path, lambda t: -0.80 - 0.25 * t)
    assert tp <= -1.0 and kept == trim <= 1.0, (tp, trim, kept)
    assert "WARN" not in capsys.readouterr().out
    # never under it: the encode with the lowest peak is the one that ships, and it says so
    tp, trim, kept = _encoder(monkeypatch, tmp_path, lambda t: -0.96 if 0.2 < t < 0.4 else -0.80)
    assert tp == -0.96 and kept == trim and 0.2 < trim < 0.4, (tp, trim, kept)
    assert "WARN" in capsys.readouterr().out
    # settled within four encodes: as before, no further encode
    assert _encoder(monkeypatch, tmp_path, lambda t: -0.9 - t)[1] == pytest.approx(0.155)


def test_041_g4_lead_level_compares_what_it_shows(monkeypatch):
    import checks.audio as AU
    lv = {("sax",): 0.0}
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    monkeypatch.setattr(AU, "stem_env", lambda ctx, names: (tuple(names), 1) if names else (None, 1))
    monkeypatch.setattr(AU, "env_db", lambda e, hop, a, b: lv.get(e))
    monkeypatch.setattr(AU, "section_spans", lambda ctx: [("head", 0, 1)])
    monkeypatch.setattr(AU, "section_soloists", lambda ctx, s: None)
    c = _ctx({"palette": {"tracks": {"sax": {"inst": {"type": "sax"}, "role": "lead"},
                                     "piano": {"inst": {"type": "piano"}, "role": "keys"}}}})
    monkeypatch.setattr(c, "meta", lambda: {"stems_rms": {"sax": 1, "piano": 1}})
    monkeypatch.setattr(c, "chord_tracks", lambda: ["piano"])

    def run(d, p):
        lv[("piano",)] = -d
        return RG.get("mix.lead_level").fn(c, "mix", p)
    for p in ({"comp_range_db": [6, 10]}, {"range_db": [6, 10]}):
        assert not run(10.04, p)["fail"], run(10.04, p)
        assert run(10.06, p)["fail"] and "+10.1 dB" in run(10.06, p)["items"][0]
        assert not run(5.96, p)["fail"] and run(5.94, p)["fail"]


def test_041_g5_the_growl_is_measured(tmp_path, monkeypatch):
    import oversample as OS
    import sax as SX
    import studio as ST

    def run(growl):
        P = {"title": "g", "bpm": 120, "seed": 3, "seeds": "per-track",
             "tracks": {"tenor": {"inst": {"type": "sax", "growl": growl}, "role": "lead"}},
             "patterns": {"a": {"bars": 1, "tenor": "0:C5:6:.9 8:E5:6:.9"}},
             "arrangement": [{"name": "a", "bars": 1, "play": ["a"]}]}
        path = tmp_path / "p.json"
        path.write_text(json.dumps(P))
        secs = ST.performed(json.loads(json.dumps(P)))[2][2]
        meta = {"sections": secs, "rms_hop": 0.05, "stems_rms": {"tenor": [1.0] * 60}}
        c = types.SimpleNamespace(sdir=None, render={"ver": "v001", "project": str(path)}, meta=lambda: meta, c={},
                                  _once=lambda k, f: f())
        return RG.get("mix.aliasing").fn(c, "mix", CF.effective("mix.aliasing", "mix", G)["params"])
    real = SX.sax_line
    r = run(0.4)
    assert "tenor (sax growl)" in (r["value"] or {}), r
    assert r["value"]["tenor (sax growl)"]["nmr_db"] < -10 and not r["fail"], r     # the engine's own growl is clean
    soft = OS.tanh_gain
    with monkeypatch.context() as m, OS.oversampling(1):    # a hard, unoversampled one is not, and the check hears it
        m.setattr(OS, "tanh_gain", lambda x, g, *a, **kw: soft(x, 60 * g, *a, **kw))
        hard = run(0.4)
    assert hard["value"]["tenor (sax growl)"]["nmr_db"] > -60, hard
    assert "growl" in run(0.0)["na"]                       # no growl: nothing to measure, and it says what it reads
    assert SX.sax_line is real


def test_041_g11_a_string_lock_in_a_block_file(sess, tmp_path, capsys):
    cli = _cli()
    sess.through("palette")
    SS.step_begin(sess.sdir, "harmony")
    f = tmp_path / "b.json"
    block = {"decisions": ["x"], "locked": ["the feel stays", "tempo@harmony:/bpm"], "open": [],
             "render": {"version": None, "readout": "-"}}
    f.write_text(json.dumps(dict(block, locked=["ok", 7])))
    assert cli.main(["ledger", "add", sess.sdir, "--block", str(f)]) == 2
    assert "locked[1]: 7 is not a lock" in capsys.readouterr().err
    f.write_text(json.dumps(block))
    assert cli.main(["ledger", "add", sess.sdir, "--block", str(f)]) == 0
    lk = LG.load(os.path.join(sess.sdir, "ledger.json"))["blocks"][-1]["locked"]
    assert lk[0]["text"] == "the feel stays" and (lk[1]["layer"], lk[1]["path"]) == ("harmony", "/bpm")
    assert "value" in lk[1]


def test_041_g13_tempo_proposed_answers_the_bpm_warning():
    def msgs(brief, complete=False):
        errs, warns = LY.validate({"brief": dict({"genre": G}, **brief)}, tempo_layer="harmony", bass="parts",
                                  complete=complete)
        return [m for m in (errs if complete else warns) if "no bpm yet" in m]
    assert msgs({}) and not msgs({"tempo_proposed": 116}) and not msgs({"proposed": {"bpm": 116}})
    assert msgs({"tempo_proposed": 116}, complete=True)     # a finished project still needs the bpm itself


# ------------------------------------------------------------------ 040
def test_040_ledger_replace_keeps_the_render_it_reads(sess):
    cli = _cli()
    sess.through("palette")
    SS.step_begin(sess.sdir, "harmony")

    def render(*args):
        assert cli.main(["ledger", *args]) == 0
        return LG.load(os.path.join(sess.sdir, "ledger.json"))["blocks"][-1]
    render("add", sess.sdir, "--decision", "x", "--render", "v004", "--readout", "old")
    b = render("replace", sess.sdir, "--readout", "new")
    assert b["render"] == {"version": "v004", "readout": "new"} and b["decisions"] == ["x"]
    assert render("replace", sess.sdir, "--render", "none", "--readout", "-")["render"]["version"] is None


def test_040_ledger_replace_with_a_block_file_carries_what_it_leaves_out(sess, tmp_path):
    cli = _cli()
    sess.through("palette")
    SS.step_begin(sess.sdir, "harmony")
    assert cli.main(["ledger", "add", sess.sdir, "--decision", "x", "--render", "v004", "--readout", "r"]) == 0
    f = tmp_path / "b.json"
    f.write_text(json.dumps({"open": ["y"]}))
    assert cli.main(["ledger", "replace", sess.sdir, "--block", str(f)]) == 0
    b = LG.load(os.path.join(sess.sdir, "ledger.json"))["blocks"][-1]
    assert (b["decisions"], b["open"], b["render"]["version"]) == (["x"], ["y"], "v004")


def test_040_no_regression_shows_a_pass_that_became_a_warn(monkeypatch):
    from checks import holistic as HO
    before = {("a.x", "mix"): "pass", ("a.y", "mix"): "pass", ("a.z", "mix"): "warn"}
    after = {}
    monkeypatch.setattr(HO, "snap_layers", lambda ctx: {})
    monkeypatch.setattr(HO, "_earlier", lambda ctx: (["mix"], ["a.x", "a.y", "a.z"]))
    monkeypatch.setattr(HO, "_both_rendered", lambda ctx: True)
    monkeypatch.setattr(HO, "_run_set", lambda *a: before)
    monkeypatch.setattr(HO, "_after", lambda *a: after)

    def run(**kw):
        after.clear()
        after.update(before)
        after.update({("a." + k, "mix"): v for k, v in kw.items()})
        r = RG.get("holistic.no_regression").fn(_ctx({}), "holistic", {})
        return CK._status({"severity": "error"}, r), r
    assert run()[0] == "pass"
    st, r = run(x="warn")
    assert st == "warn" and r["value"] == 0 and r["items"] == ["a.x (mix): pass before, warn after"], r
    assert run(x="warn", y="fail")[0] == "fail"
