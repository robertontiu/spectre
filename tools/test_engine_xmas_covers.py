"""Engine gaps from sessions 039-041 (three energetic jazz_swing_combo covers).

G1  solo sections are read from the form's `soloist` mark, and one solo cut in several sections has one peak
    (performance.solo_peak, genre.solo_sections, genre.solo_runs).
G2  form.chorus_grid reads each chart's own length (040: AABC of 4+4+4+8 bars), not equal shares.
G3  a check a unit deferred to one that has not run yet does not reopen that unit (queue.invalidate).
G4  parts.one_comper counts the tracks that play chords, not a comper's single-note lines (039's vibraphone).
G5  intonation.read_note reads a short scoop that never reaches its pitch (041's tenor; it crashed the view).
G6  performance.solo_peak takes a note on the peak's first step (039: float rounding).
G7  a lock the holistic pass moved under a change record is taken again in its block (041: the stale lock failed the
    master's step-end and reopened Mix).
G8  the checks that need the holistic pass's own snapshot are skipped on the finished track (041: an aborted step
    had cleared it, and holistic.open_items reopened a finished pass).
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


def test_g3_a_deferred_check_does_not_reopen_the_unit_before_the_receiver_has_run():
    """040: Palette (ring.tone) and Form (seams.unprepared_swap), both deferred to Mix, reopened each other in turn.
    A check other than ring.tone here, which is also held while the band is unwritten (test_040_g3_... in _d)."""
    import test_v2_flow as TF
    from v2 import checkrun as CR, queue as QU, session as SS
    real = CR.unit_checks
    fails = {"palette": ["phone.top_end"]}
    CR.unit_checks = lambda sdir, u, wf=None, invalidation=False, audio=True: {
        "registry": "used", "failed": list(fails.get(u, [])),
        "results": [{"id": c, "result": "fail", "message": "x"} for c in fails.get(u, [])]}
    s = TF._Sess()
    try:
        s.through("melody")
        st, wf = SS.load_state(s.sdir), QU._ctx(s.sdir)[1]

        def run(receiver="mix"):
            Q = s.Q()
            Q["open_items"], Q["items"] = [], []
            if receiver:
                QU.add_open_item(Q, receiver, "deferred by palette: its failing checks (phone.top_end) are ...", "palette",
                                 "run2")["checks"] = ["phone.top_end"]
            return QU.invalidate(s.sdir, Q, st, wf, "melody", 9, earlier=True)

        rec = run()
        assert rec["queued"] == [] and rec["deferred"] == {"palette": ["phone.top_end"]}, rec
        assert run(None)["queued"] == ["palette"]          # nothing deferred: queued as before
        assert run("harmony")["queued"] == ["palette"]     # the receiver has passed already: it is owed again
        fails["palette"] = ["phone.top_end", "palette.static_guard"]
        assert run()["queued"] == ["palette"]              # another failure still reopens it
    finally:
        CR.unit_checks = real
        s.close()


def test_g4_a_single_note_line_is_not_a_second_comper():
    def run(vibes):
        c = _ctx({"palette": {"tracks": {"sax": {"inst": {"type": "sax"}, "role": "lead"},
                                         "piano": {"inst": {"type": "piano"}, "role": "keys"},
                                         "vibes": {"inst": {"type": "piano"}, "role": "support"}}},
                  "parts": {"patterns": {"a": {"bars": 1, "sax": "0:E5:4", "piano": "4:E4:2 4:Bb4:2",
                                               "vibes": vibes}}},
                  "form": {"arrangement": [{"name": "a", "bars": 1, "play": ["a"]}]}})
        return RG.get("parts.one_comper").fn(
            c, "parts", CF.effective("parts.one_comper", "parts", G)["params"])

    r = run("8:G4:2 12:C5:2")
    assert not r["fail"] and r["value"] == 1, r
    r = run("8:G4:2 8:C5:2")
    assert r["fail"] and "piano" in r["items"][0] and "vibes" in r["items"][0], r


def test_g5_a_short_scoop_that_never_settles_is_read():
    import numpy as np
    import intonation as IT
    sr, dur = 44100, 0.12
    f = IT.hz(60) * 2 ** (-1.0 / 12)           # 100 cents under the written note, too short to settle
    t = np.arange(int(sr * 0.3)) / sr
    r = IT.read_note(np.sin(2 * np.pi * f * t), sr, 60, dur)
    assert r["settled"] is None and r["heard"] is None and r["frames"], r
    assert abs(r["attack_extreme"] + 100) < 10, r


def test_g6_a_note_on_the_peaks_first_step_is_inside():
    c = _solo(2)
    real = c.notes
    for eps in (-1e-6, 0, 1e-6):       # what the seconds -> steps round trip leaves
        c.notes = lambda *a, _e=eps, **k: [dict(n, pos16=n["pos16"] + _e) for n in real(*a, **k)]
        assert not _peak(c)["fail"], eps


def test_g7_a_lock_the_holistic_pass_moved_is_taken_again(tmp_path):
    from v2 import ledger as LG, session as SS

    def block(L, unit, locked, layers):
        LG.append(L, LG.new_block(L, unit, unit, "opus", 1, ["x"], locked, [], {"version": None, "readout": "-"},
                                  layers=layers))

    def run(unit):
        L, old = {"blocks": []}, {"mix": {"sections": {"end": {"piano": 0}}}}
        block(L, "mix", [{"text": "rides", "layer": "mix", "path": "/sections"}], old)
        lid = L["blocks"][0]["locked"][0]["id"]
        now = {"mix": {"sections": {"end": {"piano": 8}}}}
        block(L, unit, [], now)
        _, allowed = LG.check_locks({"blocks": L["blocks"][:1]}, now, allow=(lid,))
        assert len(allowed) == 1
        rep = {"warnings": []}
        SS._retake_moved_locks(str(tmp_path / "ledger.json"), L, 1, {"unit": unit, "layers": ["mix"]}, allowed, rep)
        return LG.check_locks(L, now)[0], rep["warnings"]

    bad, warned = run("holistic")
    assert bad == [] and "retaken" in warned[0]      # the master's gate no longer sees the old value
    bad, warned = run("parts")
    assert len(bad) == 1 and not warned              # any other unit takes its locks itself


def test_g8_checks_that_need_the_pass_snapshot_are_skipped_on_the_finished_track():
    import inspect
    from checks import holistic as HO
    from v2 import checkrun as CR
    need = {c for c in ("holistic.change_budget", "holistic.change_has_cause", "holistic.no_regression",
                        "holistic.contour_delta", "holistic.open_items", "holistic.locks_intact")
            if "no_snap()" in inspect.getsource(RG.get(c).fn)}
    assert "holistic.open_items" in need and HO.no_snap()["fail"]
    assert need <= set(CR.OWN_DIFF), need - set(CR.OWN_DIFF)
