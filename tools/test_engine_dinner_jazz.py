"""Engine gaps from sessions 036-038 (three jazz_swing_combo dinner songs).

G1  groove.tools_match_form: a brushed own ride (jazzride with its stick ping turned down) may sound in a `brushes`
    section; a stick ride still may not.
Run: python3 -m pytest -q tools/test_engine_dinner_jazz.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import checks as CK  # noqa: E402,F401  (imports the genre modules)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402

G = "jazz_swing_combo"


def _ctx(L):
    base = {"brief": {"genre": G, "proposed": {"bpm": 120, "key": "C major"}}}
    base.update({k: {} for k in ("harmony", "melody", "parts", "performance", "detail", "mix", "master")})
    base.update(L)
    c = Ctx(None, layers=base, genre=G)
    c.c["wf"] = None
    return c


def _ride(tools, **inst):
    r = RG.get("groove.tools_match_form").fn(
        _ctx({"palette": {"tracks": {"ride": {"inst": dict(type="jazzride", **inst), "role": "cymbals"}}},
              "groove": {"patterns": {"r": {"bars": 1, "ride": "3...3...3...3..."}}},
              "form": {"arrangement": [{"name": "A", "bars": 4, "play": ["r"]}],
                       "marks": {"sections": {"A": {"drum_tools": tools}}}}}),
        "groove", CF.effective("groove.tools_match_form", "groove", G)["params"])
    return r


def test_g1_stick_ride_fails_and_brushed_ride_passes_in_a_brushes_section():
    assert _ride("brushes")["fail"]
    assert _ride("brushes", ping=0.5)["fail"]
    assert not _ride("brushes", ping=0.2)["fail"]
    assert not _ride("sticks")["fail"]


def test_even_map_levels_the_key_zones():
    """038: a sampled piano's zones at different levels go onto one curve, and no layer starts quieter than the one
    under it ends."""
    import librarian as LB
    layers = [(1, 59), (60, 127)]
    odd = {33: -9.0, 48: 6.0, 60: -4.0}
    lv = {}
    for k in range(21, 109, 3):
        base = -40 - 0.1 * abs(k - 60)
        lv[k] = {1: base - 20 + odd.get(k, 0), 59: base - 8 + odd.get(k, 0), 60: base - 9, 127: base}
    add = LB.even_map(lv, layers)
    out = {k: {v: x + add[(k, layers[0] if v < 60 else layers[1])] for v, x in d.items()} for k, d in lv.items()}
    keys = sorted(out)
    for v in (59, 127):
        assert max(abs(out[b][v] - out[a][v]) for a, b in zip(keys, keys[1:])) < 0.7
    assert min(out[k][60] - out[k][59] for k in keys) > -0.3


def test_microphones_of_one_strike_share_a_correction():
    """038: samples that always sound together are one group; round robins and velocity layers are not."""
    import librarian as LB

    def reg(smp, lo=1, hi=59, **op):
        return dict(sample=smp, key=60, lokey=59, hikey=61, lovel=lo, hivel=hi, release=False, op=op)
    g = LB.mic_groups([reg("close"), reg("decca"), reg("loud", 60, 127), reg("rr1", 60, 90, seq_position="1"),
                       reg("rr2", 60, 90, seq_position="2")])
    assert g == {"close": ["close", "decca"], "decca": ["close", "decca"]}
    m = LB.B.measured("piano.grand.headroom")
    for part in ("tune", "drift"):
        for smp, c in m[part].items():
            assert m[part].get(smp.replace("CLOSE", "DECCA")) == c, smp


def test_the_mix_can_name_the_master_it_is_made_for():
    """036: an xmas brief for a small group may take the genre's own master row; before the master step the mix says so."""
    from checks import master_checks as MC
    from checks import music as MU

    def c(mix=None, master=None):
        x = _ctx({"brief": {"genre": G, "strand": "xmas", "proposed": {"bpm": 120, "key": "C major"}},
                  "mix": mix or {}, "master": master or {}})
        return x
    assert MC.trial_args(c())[1] == "xmas"
    own = {"marks": {"release": {"strand": None, "lufs": -16}}}
    assert MC.trial_args(c(own))[1:] == (None, {"lufs": -16})
    assert MU.release_settings(c(own))[1]["target"] != MU.release_settings(c())[1]["target"]
    assert c(own).listen_strand() is None and c().listen_strand() == "xmas"
    assert MC.trial_args(c(own, {"release": {"strand": "xmas"}}))[1:] == ("xmas", {})      # the master's word is last


def test_the_master_fades_a_cut_ending_and_takes_a_null_strand(tmp_path, monkeypatch):
    """036: release {"strand": null, "end_fade": 2.5} reaches master.py as flags it accepts, and the fade ends in
    silence without touching what comes before."""
    import argparse
    import importlib.util
    import json

    import master as MA
    import numpy as np
    spec = importlib.util.spec_from_file_location("v2cli", os.path.join(ROOT, "tools", "v2.py"))
    V = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(V)
    (tmp_path / "project").mkdir()
    (tmp_path / "project" / "master.json").write_text(json.dumps(
        {"release": {"strand": None, "lufs": -16, "end_fade": 2.5}}))
    seen = []
    monkeypatch.setattr(V, "_sess", lambda a: str(tmp_path))
    monkeypatch.setattr(V, "_wait", lambda *a: None)
    monkeypatch.setattr(V, "_studio", lambda sdir, args: seen.extend(args) or 0)
    V.cmd_master(argparse.Namespace(version="v001", rest=[]))
    assert seen == ["master", "v001", "--lufs", "-16", "--end-fade", "2.5"]
    x = np.full((2, 5 * MA.SR), 0.1)
    y = MA.end_fade(x, 2.5)
    assert MA.tail_db(x) > MA.TAIL_CUT_DB > MA.tail_db(y) and (y[:, :int(2.4 * MA.SR)] == 0.1).all()


def _tone_render(tmp_path, premaster, master):
    """A Ctx over a render of three 3 s sections of noise at the given levels (dBFS), with and without a master."""
    import numpy as np
    import soundfile as sf
    names = ["A", "B", "C"]
    base = np.random.default_rng(1).standard_normal((2, 3 * 44100)) * 0.1

    def wav(name, levels):
        x = np.concatenate([base * 10 ** (d / 20) for d in levels], 1)
        sf.write(str(tmp_path / name), x.T, 44100, subtype="FLOAT")
    wav("v001.wav", premaster)
    wav("v001.premaster.wav", premaster)
    if master:
        wav("v001.master.wav", master)
    c = _ctx({"form": {"marks": {"sections": {n: {"energy": i + 1} for i, n in enumerate(names)}}}})
    c.c["render"] = {"ver": "v001", "wav": str(tmp_path / "v001.wav"), "premaster": str(tmp_path / "v001.premaster.wav"),
                     "meta": None, "project": None}
    c.c["meta"] = {"sections": [{"name": n, "start": 3.0 * i, "end": 3.0 * i + 3} for i, n in enumerate(names)]}
    return c


def test_036_038_energy_curve_reads_the_master_at_the_master_step(tmp_path):
    """master.jazz_swing_combo.R4: a master that flattens the form fails at master, on the master file; Mix still reads
    the premaster, and before a master exists the note says so."""
    e = CF.effective("form.energy_curve", "master", G)
    assert e["severity"] == "warn" and e["params"]["span_lu"] == 4 and e["params"]["span_max_lu"] == 8, e
    assert "form.energy_curve" in CF.ids_for(["master"], G)
    fn = RG.get("form.energy_curve").fn
    c = _tone_render(tmp_path, [-6, -3, 0], [-2, -1, 0])
    m, x = fn(c, "master", e["params"]), fn(c, "mix", e["params"])
    assert m["fail"] and m["value"]["span_lu"] == 2.0 and "v001.master.wav" in m["note"], m
    assert not x["fail"] and x["value"]["span_lu"] == 6.0, x
    (tmp_path / "none").mkdir()
    n = fn(_tone_render(tmp_path / "none", [-6, -3, 0], None), "master", e["params"])
    assert not n["fail"] and "no master yet" in n["note"], n


# ---------------------------------------------------------------- the form, the charts, the lines (checks on layers)
CF32 = {"chorus_form": {"form": "AABA", "bars": 32}}


def _run(cid, step, c, **over):
    return RG.get(cid).fn(c, step, dict(CF.effective(cid, step, G)["params"], **over))


def _form(rows, marks, **layers):
    """A form of (name, bars, play...) rows with form.marks.sections `marks`."""
    return _ctx(dict({"form": {"arrangement": [{"name": n, "bars": b, "play": list(pl)} for n, b, *pl in rows],
                               "marks": {"sections": marks}},
                      "palette": {"tracks": {"lead": {"inst": {"type": "vibraphone"}, "role": "lead"},
                                             "gtr": {"inst": {"type": "archtop"}, "role": "chords"},
                                             "bass": {"inst": {"type": "upright"}, "role": "bass"}}}}, **layers))


def _ch(n, cov):
    return {"chorus": {"n": n, "covers": cov}}


def test_036_g2_a_turn_between_tag_and_ending_is_outside_the_chorus_grid():
    H = {"harmony": {"marks": CF32}}
    rows = [("intro", 8), ("vamp", 4), ("head", 32), ("tag", 8), ("turn", 2), ("ending", 2)]
    r = _run("form.chorus_grid", "form", _form(rows, {"head": _ch(1, "AABA")}, **H))
    assert r["fail"] and r["items"] == ["vamp: no chorus mapping"], r       # not closed off by an intro after it
    rows.pop(1)
    assert not _run("form.chorus_grid", "form", _form(rows, {"head": _ch(1, "AABA")}, **H))["fail"]
    rows[1:2] = [("head", 32), ("solo", 32), ("out", 32)]
    r = _run("form.chorus_grid", "form", _form(rows, {"head": _ch(1, "AABA"), "out": _ch(3, "AABA")}, **H))
    assert r["fail"] and r["items"] == ["solo: no chorus mapping"], r


def test_037_a_stop_inside_a_chorus_part_keeps_its_place_in_the_grid():
    rows = [("a1", 8), ("a2", 8), ("b", 8), ("a3", 8)]
    m = {"a1": _ch(1, "A"), "a2": _ch(1, "A"), "b": dict(_ch(1, "B"), stop={"bar": 8, "beat": 4}), "a3": _ch(1, "A")}
    H = {"harmony": {"marks": CF32}}
    assert not _run("form.chorus_grid", "form", _form(rows, m, **H))["fail"]
    m["break"] = {"break": True}                                            # a band break of its own still passes
    assert not _run("form.chorus_grid", "form", _form(rows + [("break", 2)], m, **H))["fail"]


def test_038_g1_bar_counts_reads_the_genre_ranges_and_named_departures():
    """form.jazz_swing_combo.R4: ending 1-2 bars; off it only with a reason."""
    def run(end, mark=None, intro=4, imark=None):
        return _run("form.bar_counts", "form", _form([("intro", intro), ("head", 32), ("tag", 4), ("ending", end)],
                                                     {"ending": mark or {}, "intro": imark or {}}))
    r = run(4)
    assert r["fail"] and r["items"] == ["ending: 4 bars (genre [1, 2])"], r
    assert run(4, {"irregular": True})["fail"]                              # no reason given
    r = run(4, {"irregular": "a 2-bar rock, then the held chord"})
    assert not r["fail"] and "ending 4 bars: a 2-bar rock" in r["note"], r
    assert not run(2)["fail"]
    assert run(2, intro=2)["fail"] and not run(2, intro=2, imark={"rubato": "the verse, free"})["fail"]
    c = _form([("intro", 4), ("solo", 30), ("break", 2), ("head", 32), ("tag", 4), ("ending", 2)],
              {"break": {"irregular": "break"}})
    assert not _run("form.bar_counts", "form", c)["fail"]


def _syms(c, sec):
    return [x["sym"] for x in c.chord_timeline() if x["sec"] == sec]


def test_036_g7_a_chart_split_over_two_sections_goes_on():
    H = {"harmony": {"charts": {"end": "Gm7:16 Gbmaj7:16 F6/9:32", "A": "Dm7:16 G7:16"}}}
    m = {k: {"chart": "end"} for k in ("tag_turn", "ending")}
    c = _form([("tag_turn", 2), ("ending", 2)], m, **H)
    assert _syms(c, "tag_turn") == ["Gm7", "Gbmaj7"] and set(_syms(c, "ending")) == {"F6/9"}
    assert [(x["s"], x["e"]) for x in c.chord_timeline() if x["sec"] == "ending"][0][0] == 32
    c = _form([("a", 2), ("b", 2)], {"a": {"chart": "A"}, "b": {"chart": "A"}}, **H)     # a whole chart starts again
    assert _syms(c, "b") == ["Dm7", "G7"]
    c = _form([("x", 2)], {"x": {"chart": "end", "chart_bar": 3}}, **H)
    assert set(_syms(c, "x")) == {"F6/9"}


def test_037_the_timeline_reads_a_list_of_charts():
    H = {"harmony": {"charts": {"A2": "Dm7:16 G7:16", "C": "Fm7:32", "Cturn": "Em7:16 A7:16"},
                     "marks": {"chorus_form": {"form": "AC", "bars": 4, "charts": ["A2", "C"]}}}}
    m = {"valley": dict(_ch(1, "AC"), charts=["A2", "Cturn"])}
    c = _form([("valley", 4)], m, **H)
    assert _syms(c, "valley") == ["Dm7", "G7", "Em7", "A7"]
    m["valley"]["charts"] = ["A2", "nope"]
    r = _run("form.references_resolve", "form", _form([("valley", 4)], m, **H))
    assert r["fail"] and any("nope" in i for i in r["items"]), r


def test_038_g4_a_note_held_over_the_change_is_a_chord_tone():
    """038 head_A bar 8: Cb held from Abm7 is Db9's seventh, though it starts two beats before the change."""
    def run(held):
        P = {"parts": {"patterns": {"p": {"bars": 2, "gtr": f"0:Ab3:16 0:Eb4:16 0:Gb3:16 8:B3:{held} 16:Db3:16 16:F3:16 16:Eb4:16"}}},
             "harmony": {"charts": {"A": "Abm7:16 Db9:16"}}}
        return _run("parts.chart_fidelity", "parts", _form([("A", 2, "p")], {"A": {"chart": "A"}}, **P))
    assert not run(24).get("items"), run(24)
    assert any("Db9" in i and "missing [11]" in i for i in run(8)["items"])


def _bass(marks):
    toks = " ".join(f"{b * 16 + i}:{n}:4" for b in range(8) for i, n in
                    (((0, "C2"), (4, "E2"), (8, "G2"), (12, "A2")) if b == 7 else ((0, "C2"), (8, "G2"))))
    return _run("bass.walking", "parts", _form([("head_B", 8, "b")], {"head_B": dict({"bass_feel": "two"}, **marks)},
                                               parts={"patterns": {"b": {"bars": 8, "bass": toks}}}))


def test_036_g5_a_two_feel_may_walk_the_bars_the_form_names():
    assert _bass({})["fail"]
    assert not _bass({"walk_bars": [8]})["fail"]
    assert _bass({"walk_bars": [7]})["fail"]


def test_036_g6_a_kick_can_land_on_the_beat():
    def run(kicks, at):
        return _run("parts.kicks_aligned", "parts", _form(
            [("out", 4, "p")], {"out": {"kicks": kicks}},
            parts={"patterns": {"p": {"bars": 4, "gtr": f"{at}:E3:4 {at}:G3:4 {at}:C4:4"}}}))
    assert run([4], 48)["value"] == 0.0 and run([4], 46)["value"] == 1.0
    assert run([{"bar": 4, "beat": 1}], 48)["value"] == 1.0 and run([{"bar": 4, "beat": 1}], 46)["fail"]
    assert run([{"bar": 4}], 46)["value"] == 1.0


def _solo(toks, track="gtr", swing=None):
    L = {"performance": {"patterns": {"s": {"bars": 2, track: toks}}}}
    if swing:
        L["performance"]["tracks"] = {track: {"swing8": swing}}
    return _form([("valley", 2, "s")], {"valley": {"lead": "comp", "soloist": "gtr"}}, **L)


def test_036_g8_sounding_share_reads_the_soloist():
    c = _solo("0:E4:16 0:G4:16 16:E4:8")
    r = _run("melody.sounding_share", "performance", c)
    assert r["value"] == {"valley@1": 0.75}, r                              # a chord counts once
    assert _run("melody.sounding_share", "performance", _solo("0:E4:16 16:E4:16"))["fail"]


def test_036_g9_nine_swung_eighths_count_nine():
    nine = " ".join(f"{i * 2}:{'C4' if i % 2 else 'E4'}:2" for i in range(9))
    r = _run("melody.eighth_run", "performance", _solo(nine, swing=0.62))
    assert r["value"] == 9 and r["fail"], r
    r = _run("melody.eighth_run", "performance", _solo("0:C4:2 0:E4:2 2:D4:2 2:F4:2 4:C4:4 8:C4:2 10:D4:2 12:E4:2", swing=0.62))
    assert r["value"] == 3 and not r["fail"], r


def test_037_a_one_chorus_form_has_head_statements():
    """A1 B A2 C with chart marks only (Melody's provisional form): its repeats and shares are read, an A against the
    first A and never a B against it."""
    H = {"harmony": {"charts": {k: "C:16 C:16" for k in ("A1", "B", "A2", "C")},
                     "marks": {"chorus_form": {"form": "ABAC", "bars": 8, "charts": ["A1", "B", "A2", "C"]}}}}
    pats = {"a": {"bars": 2, "lead": "0:E4:4 8:G4:4 16:C5:8"}, "b": {"bars": 2, "lead": "2:E4:4 20:C5:8"},
            "x": {"bars": 2, "lead": "6:E4:4 26:C5:4"}}

    def c(a2):
        return _form([("A1", 2, "a"), ("B", 2, "b"), ("A2", 2, a2), ("C", 2, "b")],
                     {k: {"chart": k} for k in ("A1", "B", "A2", "C")}, melody={"patterns": pats}, **H)
    r = _run("melody.section_rhythm_match", "melody", c("a"))
    assert r["value"] == {"A2": 1.0} and not r["fail"], r
    assert _run("melody.section_rhythm_match", "melody", c("x"))["fail"]
    r = _run("melody.sounding_share", "melody", c("a"))
    assert r["value"] == {"A1": 0.5, "B": 0.375, "A2": 0.5, "C": 0.375}, r


def test_037_a_sampled_stick_ride_is_a_stick_voice():
    def run(**inst):
        return _run("groove.tools_match_form", "groove", _ctx(
            {"palette": {"tracks": {"r": {"inst": dict(type="bankkit", **inst), "role": "cymbals"}}},
             "groove": {"patterns": {"r": {"bars": 1, "r": "3...3...3...3..."}}},
             "form": {"arrangement": [{"name": "A", "bars": 4, "play": ["r"]}],
                      "marks": {"sections": {"A": {"drum_tools": "brushes"}}}}}))
    for piece in ("ride", "snare"):
        assert run(**{"def": "kit.jazz.virtuosity", "piece": piece})["fail"]
    assert not run(**{"def": "kit.jazz.virtuosity", "piece": "hat"})["fail"]
    assert not run(**{"def": "kit.brushes.swirly", "piece": "ride"})["fail"]


# ---------------------------------------------------------------- the mix's levels and compressors
def test_036_g11_makeup_after_an_eq_cut_is_no_level_move():
    from checks.genre import _gain_levels
    eq = [{"type": "eq", "hz": 900, "gain_db": -4.5}, {"type": "highshelf", "hz": 5000, "gain_db": 3.5}]

    def lv(*fx):
        return _gain_levels({"tracks": {"v": {"gain_db": 1.5, "fx": list(fx)}}}, "v")
    assert lv(*eq, {"type": "gain", "db": 2}) == [[1.5]]
    assert lv(*eq, {"type": "gain", "db": 6}) == [[3.0]]                    # past the deepest cut it counts
    assert lv(eq[1], {"type": "gain", "db": 2}) == [[3.5]]                  # nothing was cut
    assert lv(*eq, {"type": "comp"}, {"type": "gain", "db": 2}) == [[3.5]]
    assert lv(*eq, {"type": "gain", "db": -2}) == [[-0.5]]


def _mixed(tmp_path, first, now):
    """A session whose first render since Mix began has the tracks' mix keys `first`, and whose layers have `now`."""
    import json
    (tmp_path / "renders").mkdir(exist_ok=True)
    c = _form([("A", 2)], {"A": {}}, mix={"tracks": now})
    c.sdir = str(tmp_path)
    c.c["state"] = {"current": {"unit": "mix", "steps": ["mix"], "began": "2020-01-01T00:00:00Z"}}
    P = json.loads(json.dumps(c.P))
    for t, d in P["tracks"].items():
        for k in ("gain_db", "level_db"):
            d.pop(k, None)
        d.update(first.get(t, {}))
    (tmp_path / "renders" / "v001.project.json").write_text(json.dumps(P))
    return c


def test_038_g5_the_starting_balance_is_found_in_a_level_db_mix(tmp_path):
    c = _mixed(tmp_path, {"gtr": {"level_db": 7.5}, "bass": {"level_db": 1}}, {"gtr": {"level_db": 7.5},
                                                                              "bass": {"level_db": 5}})
    r = _run("mix.level_budget", "mix", c)
    assert r["fail"] and r["items"] == ["bass: 4.0 dB"] and "v001" in r["note"], r
    c = _mixed(tmp_path, {}, {"gtr": {"level_db": 7.5}})                    # an unmixed render is no balance
    assert "current balance" in _run("mix.level_budget", "mix", c)["note"]


def test_037_g7_a_reference_from_before_a_new_levelling_is_passed_over(tmp_path, monkeypatch):
    """037's budget counted from a render made before the sampled piano was levelled anew: 3.9 dB for a 0.9 dB move."""
    import json

    import bank as BK
    from checks import audio as A
    did = "piano.grand.headroom"
    now = BK.levels_digest(did)
    assert now and BK.levels_digest(did, 1) is None
    P = {"engine": 2, "tracks": {"piano": {"inst": {"type": "bank", "def": did}}}}
    assert BK.used(P)[0]["levels"] == now                                    # what a render's meta records
    c = _mixed(tmp_path, {"gtr": {"level_db": 7.5}, "bass": {"level_db": 1}},
               {"gtr": {"level_db": 7.5}, "bass": {"level_db": 5}})
    c.P["engine"] = 2
    meta = next(iter(tmp_path.rglob("v001.project.json"))).with_name("v001.meta.json")

    def run(levels):
        meta.write_text(json.dumps({"bank": [dict({"track": "bass", "def": did}, **levels)]}))
        return _run("mix.level_budget", "mix", c)
    for same in ({}, {"levels": now}):                                       # no digest (an older render), or the same
        assert run(same)["items"] == ["bass: 4.0 dB"] and not A.stale_levels(c, "v001")
    old = run({"levels": "0123456789"})
    assert A.stale_levels(c, "v001") == ["bass"] and not old["fail"] and "current balance" in old["note"], old


def test_038_g6_track_comp_measures_the_gain_reduction(tmp_path, monkeypatch):
    """037's piano compressor reached 5.6 dB and passed on its ratio."""
    import json

    import studio as ST

    def run(thr):
        fx = [{"type": "comp", "threshold_db": thr, "ratio": 2, "attack_ms": 5, "release_ms": 100}] if thr else []
        c = _form([("A", 2, "b")], {"A": {}}, parts={"patterns": {"b": {"bars": 2, "bass": "0:C2:8 8:G2:8 16:C2:16"}}},
                  mix={"tracks": {"bass": {"fx": fx}}})
        if thr is not None:
            pj = tmp_path / f"v{abs(thr):03d}.project.json"
            pj.write_text(json.dumps(c.P))
            _x, meta = ST.render(c.P, quiet=True, quick_master=False)
            c.c["render"], c.c["meta"] = {"ver": "v001", "project": str(pj)}, meta
        else:
            c.c["render"] = None
        return _run("mix.track_comp", "mix", c), c
    hot, _ = run(-45)
    assert hot["fail"] and hot["gr_db"]["bass"][1] > 4 and "bass: gain reduction up to" in hot["items"][0], hot
    mild, _ = run(-18)
    assert not mild["fail"] and mild["gr_db"]["bass"][1] < 4, mild


# ---------------------------------------------------------------- the session tools
def _cli():
    import importlib.util
    spec = importlib.util.spec_from_file_location("v2cli", os.path.join(ROOT, "tools", "v2.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_036_g1_a_check_by_hand_reads_the_open_steps_provisional_arrangement(tmp_path, capsys, monkeypatch):
    """036 Palette: `check` skipped 'no notes yet' on layers try and step-end measured with the kept audition."""
    import json

    from test_v2_provisional import AUDITION, AUDITION_LAYERS
    from test_v2_flow import _Sess
    from checks import views as VW
    from v2 import session as SS
    cli = _cli()
    s = _Sess(layers=AUDITION_LAYERS, genre="game_loop")
    seen = []
    monkeypatch.setattr(CK, "run_unit", lambda sdir, unit, layers=None, **k: seen.append(layers) or [])
    monkeypatch.setattr(VW, "run", lambda sdir, step, layers=None, **k: seen.append(layers) or {})
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        f = tmp_path / "aud.json"
        f.write_text(json.dumps(AUDITION))
        cli.main(["try", s.sdir, "--no-render", "--no-audio", "--arrangement", str(f)])
        seen.clear()
        assert cli.main(["check", s.sdir, "palette"]) == 0 and cli.main(["view", s.sdir, "palette"]) == 0
        assert [x["form"]["arrangement"][0]["play"] for x in seen] == [["aud"], ["aud"]]
        assert "provisional arrangement" in capsys.readouterr().out
        seen.clear()
        cli.main(["check", s.sdir, "mix"])                                  # not the open step: the layers as they are
        assert seen == [None]
    finally:
        s.close()


def test_037_ledger_replace_keeps_the_fields_not_given():
    from test_v2_flow import _Sess
    from v2 import ledger as LG
    from v2 import session as SS
    cli = _cli()
    s = _Sess()
    P = os.path.join(s.sdir, "ledger.json")
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        assert cli.main(["ledger", "add", s.sdir, "--decision", "piano lead", "--lock", "the cast", "--lock",
                         "lead role@palette:/tracks/tp/role", "--open", "stale", "--render", "v001",
                         "--readout", "ok"]) == 0
        a = LG.load(P)["blocks"][-1]
        assert cli.main(["ledger", "replace", s.sdir, "--open", "fresh"]) == 0
        L = LG.load(P)
        b = L["blocks"][-1]
        assert b["n"] == a["n"] and b["open"] == ["fresh"]
        assert [b[k] for k in ("decisions", "locked", "render")] == [a[k] for k in ("decisions", "locked", "render")]
        lid = {lk["text"]: lk["id"] for lk in b["locked"]}
        assert cli.main(["ledger", "replace", s.sdir, "--lock", "new one", "--lock", "the cast"]) == 0
        c = LG.load(P)["blocks"][-1]
        ids = {lk["text"]: lk["id"] for lk in c["locked"]}
        assert ids["the cast"] == lid["the cast"] and ids["new one"] not in lid.values() and c["open"] == ["fresh"]
        assert cli.main(["ledger", "replace", s.sdir, "--open", ""]) == 0 and LG.load(P)["blocks"][-1]["open"] == []
    finally:
        s.close()


def test_036_g13_contour_delta_names_a_missing_render_and_skips_an_unmixed_one(tmp_path):
    import json

    from checks import holistic as HO
    c = _form([("A", 2)], {"A": {}}, mix={"tracks": {"gtr": {"gain_db": 3}}})
    c.sdir = str(tmp_path)
    r, snap = tmp_path / "renders", tmp_path / ".v2" / "snap" / "project"
    r.mkdir()
    snap.mkdir(parents=True)
    for ly, d in c._layers.items():
        (snap / f"{ly}.json").write_text(json.dumps(d))
    dry = json.loads(json.dumps(c.P))
    dry["tracks"]["gtr"].pop("gain_db")

    def put(v, P, wav):
        (r / f"{v}.project.json").write_text(json.dumps(P))
        (r / f"{v}.meta.json").write_text("{}")
        if wav:
            (r / f"{v}.wav").write_bytes(b"x")
    put("v016", dry, True)
    mixed = Ctx(str(tmp_path), layers=HO.snap_layers(c), genre=G)
    assert mixed.render is None                                             # v016 is from before the mix
    put("v022", c.P, False)
    c.c["render"] = {"ver": "v023"}
    out = _run_h("holistic.contour_delta", c)
    assert "v022" in out.get("skip", ""), out


def _run_h(cid, c):
    return RG.get(cid).fn(c, "holistic", {"max_lu": 1})


def test_036_g14_explain_describes_the_step_end_builtins():
    from checks import explain as EX
    for cid in ("scope.layer_ownership", "ledger.block_shape"):
        t = EX.text(EX.explain(cid, G))
        assert "step-end" in t and "error" in t, t
    import pytest
    with pytest.raises(KeyError):
        EX.explain("no.such_check", G)


def test_036_g15_a_render_of_a_named_project_goes_beside_it(tmp_path):
    import json
    import subprocess
    pj = tmp_path / "song" / "project.json"
    pj.parent.mkdir()
    pj.write_text(json.dumps({"bpm": 120, "tracks": {"k": {"inst": {"type": "kick"}}},
                              "patterns": {"p": {"bars": 1, "k": "x...x...x...x..."}},
                              "arrangement": [{"name": "A", "bars": 1, "play": ["p"]}]}))
    here = tmp_path / "repo"
    here.mkdir()
    cmd = [sys.executable, os.path.join(ROOT, "engine", "studio.py"), "render", "--no-cache"]
    env = {k: v for k, v in os.environ.items() if k != "BEAT_DIR"}
    subprocess.run(cmd + [str(pj)], cwd=here, env=env, check=True, capture_output=True)
    assert not (here / "renders").exists() and (pj.parent / "renders" / "v001.wav").exists()
    assert json.load(open(pj.parent / "renders" / "latest.json"))["wav"].startswith(str(pj.parent))
    subprocess.run(cmd + [str(pj)], cwd=here, env=dict(env, BEAT_DIR=str(here)), check=True, capture_output=True)
    assert (here / "renders" / "v001.wav").exists()                         # a BEAT_DIR still says where


def test_036_g16_every_check_still_warning_has_its_own_open_line(tmp_path, monkeypatch):
    import json

    from checks import holistic as HO
    warn = ["melody.climax", "melody.leap_recovery", "mix.section_contour"]
    monkeypatch.setattr(HO, "_earlier", lambda ctx: (["mix"], warn + ["mix.width"]))
    monkeypatch.setattr(HO, "_run_set", lambda ctx, layers, ids, steps, audio: {
        (i, "mix"): "warn" if i in warn else "pass" for i in ids})
    monkeypatch.setattr(HO, "_both_rendered", lambda ctx: False)

    def run(*lines):
        c = _ctx({})
        c.sdir, c._unit = str(tmp_path), "holistic"
        c.c["ledger"] = {"blocks": [{"unit": "mix"}] + ([{"unit": "holistic", "open": list(lines)}] if lines else [])}
        return _run_h("holistic.open_items", c)
    (tmp_path / ".v2" / "snap").mkdir(parents=True)
    (tmp_path / ".v2" / "snap" / "ledger.json").write_text(json.dumps({"blocks": [{"unit": "mix"}]}))
    assert "skip" in run()
    r = run("section_contour: ending +4.4 (1.5)", "leap_recovery .67 (.7), climax tag: melody locked")
    assert r["fail"] and r["items"] == ["melody.climax: named only in another check's line"], r
    r = run("section_contour: ending louder", "leap recovery .67", "melody.climax: 25%")
    assert r["fail"] and r["items"] == ["mix.section_contour: its line gives no number"], r
    assert not run("mix.section_contour: ending +4.4", "leap_recovery: .67 (.7)", "climax: tag 76 x4 (2)")["fail"]
    assert CF.effective("holistic.open_items", "holistic", G)["severity"] == "error"


# ---------------------------------------------------------------- the engine: sounds from version 3, marks, rides
def _drum(steps, engine, inst, bars=1, **tr):
    """(events, stereo stem at default levels) of one synthesized drum track."""
    import numpy as np
    import studio as ST
    P = {"bpm": 120, "seed": 1, "tracks": {"d": dict({"inst": inst, "humanize_ms": 0, "vel_jitter": 0}, **tr)},
         "patterns": {"p": {"bars": bars, "d": steps}}, "arrangement": [{"name": "A", "bars": bars, "play": ["p"]}]}
    if engine:
        P["engine"] = engine
    P, _, (ev, _, _, _) = ST.performed(P)
    x = ST.render_track("d", P["tracks"]["d"], ev["d"], [], int(ST.SR * (bars * 2 + 1)), 120)
    return ev["d"], np.asarray(x, dtype=float), P


def _loud(x):
    """The loudest 50 ms, in dB."""
    import numpy as np
    w = 2205
    m = x.mean(0)[:x.shape[1] // w * w].reshape(-1, w)
    return float(20 * np.log10(np.sqrt((m ** 2).mean(1)).max() + 1e-12))


def test_036_g3_a_brush_tap_and_a_sweep_at_one_velocity_sit_together():
    from studio import DEFAULT_GAIN
    lv = {(s, e): _loud(_drum("4.......", e, {"type": "brushes", "stroke": s})[1])
          for s in ("sweep", "tap", "slap") for e in (2, 3)}
    assert 0 <= lv["tap", 3] - lv["sweep", 3] <= 6, lv                      # struck: over the bed, not 17 dB over
    assert 0 <= lv["slap", 3] - lv["tap", 3] <= 6, lv
    assert lv["tap", 2] - lv["sweep", 2] > 12, lv                           # an older project keeps its sound
    assert abs(lv["sweep", 3] - lv["sweep", 2]) < 1.0 and DEFAULT_GAIN["brushes"] == -2, lv


def test_038_g2_dyn_shapes_every_grid_and_rolls():
    from pytest import approx

    from v2 import layers as LY
    d = {"type": "kitsnare"}
    v = lambda s, e, dyn=(1, .9, .5, .9): [round(x["vel"], 3) for x in _drum(s, e, d, dyn=list(dyn))[0]]
    assert v("xxxxxxxx", 3) == v("x.x.x.x.x.x.x.x.", 3) == v("x.x.x.x.x.x.x.x.", 2) == approx([.82, .41] * 4, abs=.001)
    assert v("xxxxxxxx", 2) == approx([.82] * 8)                            # an older project keeps its sound
    assert v("..r.............", 3) == approx([.36, .32]) and v("..r.............", 2) == approx([.72, .64])
    L = lambda e, s: {"brief": dict({"engine": e} if e else {}), "palette": {"tracks": {"sn": {"inst": d}}},
                      "groove": {"tracks": {"sn": {"dyn": [1, .5]}}, "patterns": {"beat": {"bars": 1, "sn": s}}}}
    said = lambda e, s: [w for w in LY.validate(L(e, s))[1] if "dyn" in w]
    assert len(said(2, "xxxxxxxx")) == 1 and "'sn'" in said(2, "xxxxxxxx")[0] and "beat" in said(2, "xxxxxxxx")[0]
    assert said(None, "x...r...x...x...") and not said(2, "x...x...x...x...") and not said(3, "xxxxxxxx")


def test_038_g3_soft_drum_hits_keep_their_level():
    tap = {"type": "brushes", "stroke": "tap"}

    def lv(v, e):
        return _loud(_drum("X.......", e, tap, dyn=[v])[1] if e == 3 else _drum("X" + "." * 15, e, tap, dyn=[v])[1])
    a = [lv(v, 3) for v in (.035, .05, .08, .11, .2, .3)]
    assert a[0] > -90 and all(y - x > 1.0 for x, y in zip(a, a[1:])), a
    b = [lv(v, 2) for v in (.035, .05, .08, .11)]
    assert b[0] < -200 and max(b[1:]) - min(b[1:]) < 1.0, b                 # as published: silent, then one level
    assert all("_engine" not in t["inst"] for t in _drum("X...", 2, tap)[2]["tracks"].values())


def test_036_g4_the_manual_states_the_digit_velocities():
    man = open(os.path.join(ROOT, "docs", "MANUAL.md")).read()
    for ch, want in (("1", .11), ("2", .22), ("5", .56), ("9", 1.0)):
        assert round(_drum(ch + "." * 7, None, {"type": "kick"})[0][0]["vel"], 2) == want
        assert f"`{ch}` {want:.2f}" in man, ch
    assert "exact velocity" not in man


def test_036_g10_marks_an_instrument_does_not_read_are_reported():
    from v2 import layers as LY
    L = {"palette": {"tracks": {"vib": {"inst": {"type": "vibraphone"}}, "vn": {"inst": {"type": "violin"}},
                                "st": {"layers": [{"inst": {"type": "piano"}}, {"inst": {"type": "cello"}}]}}},
         "melody": {"patterns": {"m": {"bars": 1, "vib": "0:C5:4/g-1 4:D5:4", "vn": "0:C5:4/g-1", "st": "0:C4:4/pz"}}},
         "performance": {"articulate": {"m": {"vib": {"4": {"art": ["tr+1"]}}, "vn": {"0": {"art": ["acc"]}}}}}}
    w = [x for x in LY.validate(L)[1] if "articulation marks" in x]
    assert len(w) == 2 and all("'vib' (vibraphone)" in x for x in w), w
    assert "0:C5:4/g-1" in w[0] and "tr+1" in w[1] and "articulate.m.vib.4" in w[1], w
    L["melody"]["patterns"]["m"]["vib"] = "0:C5:4 4:D5:4"
    del L["performance"]
    assert not [x for x in LY.validate(L)[1] if "articulation marks" in x]


def test_036_g12_mix_rides_a_section_level_where_detail_is_skipped():
    from v2 import layers as LY
    ride = {"A": {"auto": {"gtr": {"gain_db": 2.5}}}}

    def L(genre=G, sections=ride, **more):
        c = _form([("A", 2), ("B", 2)], {"A": {}, "B": {}}, mix={"sections": sections}, **more)
        return dict(c._layers, brief=dict(c._layers.get("brief") or {}, genre=genre))
    P, _ = LY.merge(L())
    assert P["arrangement"][0]["auto"] == {"gtr": {"gain_db": 2.5}} and "auto" not in P["arrangement"][1]
    import checks.genre as GN
    assert GN._gain_levels(P, "gtr") == [[2.5], [0]]                        # what mix.level_budget reads
    errs = lambda **k: LY.validate(L(**k))[0]
    assert not errs() and any("belongs to detail" in e for e in errs(genre="pop_rock"))
    assert any("level ride only" in e for e in errs(sections={"A": {"auto": {"gtr": {"lpf": [200, 900]}}}}))
    assert any("no such track or bus" in e for e in errs(sections={"A": {"auto": {"gtx": {"gain_db": 1}}}}))
    assert any("not a form section" in e for e in errs(sections={"Z": ride["A"]}))
    assert any("detail rides the same" in e for e in errs(detail={"sections": ride}))
    P, _ = LY.merge(L(detail={"sections": {"A": {"auto": {"gtr": {"lpf": [200, 900]}}}}}))
    assert P["arrangement"][0]["auto"]["gtr"] == {"gain_db": 2.5, "lpf": [200, 900]}
