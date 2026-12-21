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
