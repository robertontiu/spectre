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
