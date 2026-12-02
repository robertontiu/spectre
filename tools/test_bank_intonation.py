"""The bank's measured pitch corrections heard through a render (030 retro G12, G13): single notes of the pop_rock
pool's sampled guitar and strings, rendered on engine 2 (corrections on), read by the intonation ear
(engine/intonation.py). Skipped where sfizz or the instrument is not installed (CI).

Run `tools/remix/waitfree.sh render` first: python3 -m pytest -q tools/test_bank_intonation.py"""
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "engine"))
import bank as B  # noqa: E402
import intonation as IN  # noqa: E402

TOL = 3.0  # cents: the gap's bound, under the pitch JND of about 3.5 (docs/steps/SOURCES.md "4d. Intonation")


def need(did):
    d = B.definitions()[did]
    if not B.find_sfizz() or not B.installed(d, B.libraries()[d["library"]]):
        pytest.skip(f"{did} or sfizz is not installed")


def render_notes(role, names, len16, vel=0.8):
    """One note per bar at 120 bpm (len16 sixteenths long), the role's instrument dry, no hand offset -> (mono stem,
    performed events)."""
    import studio as ST
    toks = " ".join(f"{i * 16}:{n}:{len16}:{vel}" for i, n in enumerate(names))
    bars = len(names) + 1
    P = {"title": "t", "bpm": 120, "seed": 1, "engine": 2, "genre": "pop_rock",
         "tracks": {"x": {"inst": {"type": "bank", "genre": "pop_rock", "role": role, "fx": []}, "humanize_ms": 0}},
         "patterns": {"p": {"bars": bars, "x": toks}},
         "arrangement": [{"name": "a", "bars": bars, "play": ["p"]}],
         "mix": {"reverb": {"amount": 0}}, "master": {"glue": False, "sat": 0}}
    out = {}

    def hook(n, st):
        if n == "x":
            out["x"], out["ev"] = np.array(st, dtype=np.float64).mean(axis=0), list(ST._CTX["events"]["x"])
    ST.render(P, stem_hook=hook, quiet=True)
    return out["x"], out["ev"]


def readings(x, ev):
    rows = []
    for e in ev:
        a = int(round(e["t"] * IN.SR))
        rows.append(dict(IN.read_note(x[a:], IN.SR, e["midi"], e["dur"]), note=IN.note_name(e["midi"]), at=a))
    return rows


def test_short_guitar_notes_are_heard_in_tune():
    # G12: Emily's plucks start 5-20 cents sharp and settle; a quarter-second note never reaches the part the old
    # correction read (0.4-1.4 s) and was heard 5.6-8.6 cents sharp (B4 +8.6, C#5 +8.5, D#5 +5.8, E5 +5.6)
    need("guitar.electric.emily")
    x, ev = render_notes("guitar_clean", ["B4", "C#5", "D#5", "E5"], 2)
    rows = readings(x, ev)
    assert len(rows) == 4 and all(0.2 < e["dur"] < 0.3 for e in ev), ev
    for r in rows:
        assert r["heard"] is not None and abs(r["heard"]) <= TOL, r


def test_viola_c_sharp_and_d_sharp_are_in_tune():
    # G13: C#4 and D#4 both play the VSCO viola D3 sample, flat by 5 cents from 0.2 to 0.6 s and in tune after; the
    # old correction read 0.3-3 s (within 1 cent: none stored), so 030's half-second notes sat 4-5 cents flat
    # (settled C#4 -4.0, D#4 -4.5; heard -3.1, -4.1)
    need("strings.violas.vsco")
    x, ev = render_notes("strings_pad", ["C#4", "D#4"], 4)   # 030's viola notes: 0.49 s
    for r in readings(x, ev):
        assert abs(r["heard"]) <= TOL and abs(r["settled"]) <= TOL, r
    # the gap's own reading, long notes over 0.4-1.4 s (in tune before the change too: -1.0, -0.6)
    x, ev = render_notes("strings_pad", ["C#4", "D#4"], 14)
    for e in ev:
        a = int(round(e["t"] * IN.SR))
        t, c, pw = IN.yin_track(x[a:a + int(1.6 * IN.SR)], IN.SR, IN.hz(e["midi"]))
        m = np.isfinite(c) & (t >= 0.4) & (t <= 1.4)
        assert m.sum() > 20 and abs(float(np.median(c[m]))) <= TOL, (e["midi"], float(np.median(c[m])))
