"""Engine gaps from sessions 039-041 (three energetic jazz_swing_combo covers).

G1  solo sections are read from the form's `soloist` mark, and one solo cut in several sections has one peak
    (performance.solo_peak, genre.solo_sections, genre.solo_runs).
G2  form.chorus_grid reads each chart's own length (040: AABC of 4+4+4+8 bars), not equal shares.
Run: python3 -m pytest -q tools/test_engine_xmas_covers.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from test_engine_dinner_jazz import G, _ctx  # noqa: E402
from checks import config as CF, genre as GN  # noqa: E402
from checks import registry as RG  # noqa: E402


def _solo(peak_at=2, marks=None):
    """intro (comp), head, two 2-bar solo sections, out head; the sax tops in bar `peak_at` of the solo (0-3)."""
    def bar(i):
        return f"{(i % 2) * 16}:{'C5' if i == peak_at else 'C4'}:4:{0.9 if i // 2 == peak_at // 2 else 0.5}"
    pats = {f"s{k}": {"bars": 2, "sax": f"{bar(2 * k)} {bar(2 * k + 1)}"} for k in (0, 1)}
    pats["h"] = {"bars": 2, "sax": "0:E4:4"}
    sec = {"intro": {"lead": "comp"}, "h1": {"lead": "lead", "statement": "plain"},
           "s1": {"lead": "lead", "soloist": "sax"}, "s2": {"lead": "lead", "soloist": "sax", "solo_peak": [1, 2]},
           "out": {"lead": "lead", "statement": "plain"}}
    for k, v in (marks or {}).items():
        sec[k].update(v)
    return _ctx({"palette": {"tracks": {"sax": {"inst": {"type": "sax"}, "role": "lead"},
                                        "piano": {"inst": {"type": "piano"}, "role": "keys"}}},
                 "melody": {"patterns": pats},
                 "form": {"arrangement": [{"name": "intro", "bars": 2, "play": ["h"]},
                                          {"name": "h1", "bars": 2, "play": ["h"]},
                                          {"name": "s1", "bars": 2, "play": ["s0"]},
                                          {"name": "s2", "bars": 2, "play": ["s1"]},
                                          {"name": "out", "bars": 2, "play": ["h"]}],
                          "marks": {"sections": sec}}})


def _peak(c):
    return RG.get("performance.solo_peak").fn(c, "performance", CF.effective("performance.solo_peak", "performance", G)["params"])


def test_g1_solo_sections_come_from_the_soloist_mark():
    c = _solo()
    assert [s["name"] for s in GN.solo_sections(c)] == ["s1", "s2"]
    assert [[s["name"] for s in r] for r in GN.solo_runs(c)] == [["s1", "s2"]]


def test_g1_one_solo_in_two_sections_has_one_peak():
    r = _peak(_solo(2))
    assert not r["fail"], r
    r = _peak(_solo(0))
    assert r["fail"] and "s1..s2: highest note" in r["items"][0], r
    r = _peak(_solo(2, {"s2": {"solo_peak": None}}))
    assert r["fail"] and "no solo_peak" in r["items"][0], r


def test_g1_every_section_with_its_own_peak_is_read_alone():
    r = _peak(_solo(2, {"s1": {"solo_peak": [1, 1]}}))
    assert not any("s1..s2" in x for x in r.get("items") or []), r


def test_g1_soloist_as_a_sentence_and_comp_without_any_soloist():
    c = _solo(2, {"s1": {"soloist": "piano, then the sax alone"}})
    assert GN.A.section_soloists(c, "s1") == ["piano", "sax"]
    assert len(GN.solo_runs(c)) == 1
    c = _solo(2, {"s1": {"soloist": None}, "s2": {"soloist": None}})
    assert [s["name"] for s in GN.solo_sections(c)] == ["intro"]


def _grid(c_bars, lens=(4, 4, 4, 8)):
    names = ["A1", "A2", "B", "C"]
    c = _ctx({"harmony": {"marks": {"chorus_form": {"form": "AABC", "bars": 20, "charts": names},
                                    "sections": {n: {"bars": b} for n, b in zip(names, lens)}}},
              "palette": {"tracks": {"sax": {"inst": {"type": "sax"}, "role": "lead"}}},
              "melody": {"patterns": {"h": {"bars": 4, "sax": "0:C4:4"}}},
              "form": {"arrangement": [{"name": f"head_{n}", "bars": b, "play": ["h"]}
                                       for n, b in zip(names, (4, 4, 4, c_bars))],
                       "marks": {"sections": {f"head_{n}": {"chorus": {"n": 1, "covers": n[0]}} for n in names}}}})
    return RG.get("form.chorus_grid").fn(c, "form", CF.effective("form.chorus_grid", "form", G)["params"])


def test_g2_chorus_grid_uses_the_charts_own_lengths():
    assert not _grid(8)["fail"], _grid(8)
    r = _grid(4)
    assert r["fail"] and "head_C: 4 bars for C (8 expected)" in r["items"][0], r
    r = _grid(8, (None,) * 4)      # no chart lengths: equal shares, as before
    assert r["fail"] and "(5 expected)" in r["items"][0], r
