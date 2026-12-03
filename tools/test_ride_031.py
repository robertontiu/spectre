"""The ride's ears fixed after track 031's retro (engine/tension.py): G1, a fill or stop leading into a section is a
highlight though its departure runs on into the section; G5, a tone the written notes explain is reported, not
flagged by ring.tone.

The tests render tiny projects (a few seconds each; skipped without librosa, which the ride needs) and read them with
the ride's own functions. The 031 and calibration tests read sessions that are not in git and skip without them.
Run: python3 -m pytest -q tools/test_ride_031.py"""
import json
import os
import sys
import types

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
# sessions are not in git: this checkout's, else (a worktree) the main checkout's
SESSIONS = os.environ.get("SPECTRE_SESSIONS") or next(
    (p for p in (os.path.join(ROOT, "sessions"), os.path.join(ROOT.split(os.sep + ".claude" + os.sep)[0], "sessions"))
     if os.path.isdir(p)), os.path.join(ROOT, "sessions"))

pytest.importorskip("librosa")
import seams as S  # noqa: E402
import tension as TN  # noqa: E402


def _render(tmp_path, P, name="t"):
    """Render P to tmp_path (wav + meta + project) and return the ride's Track on it."""
    import soundfile as sf
    import studio as ST
    mix, meta = ST.render(json.loads(json.dumps(P)), quiet=True)
    pre = meta.pop("_premaster")
    meta.pop("bank", None)
    wav, mp = str(tmp_path / f"{name}.premaster.wav"), str(tmp_path / f"{name}.meta.json")
    sf.write(wav, pre.T, 44100, subtype="FLOAT")
    (tmp_path / f"{name}.meta.json").write_text(json.dumps(meta, default=float))
    (tmp_path / f"{name}.project.json").write_text(json.dumps(P))
    return _track(wav, mp, P.get("genre"))


def _track(wav, mp, genre=None):
    a = types.SimpleNamespace(genre=genre, map=mp, wav=wav)
    return TN.Track(a, wav, S.load_map(mp), mp)


def _events(T):
    kick, _ = T.kick_beats()
    return TN.run_events(T, kick)[1]


# ------------------------------------------------------------------ G1: seam devices are highlights
def _drums(bars, kick, snare, hat, last=None):
    """Step strings for `bars` bars; `last` replaces the final bar's (kick, snare, hat)."""
    out = [kick * bars, snare * bars, hat * bars]
    if last:
        for i in range(3):
            out[i] = out[i][:-16] + last[i]
    return out


def _song():
    """Three 8-bar sections: a groove whose last bar is a one-bar snare fill into B; B a new groove (open hats, an
    organ chord) whose last beat is a stop (everything silent) into C; C drops to the kick, snare and bass (a
    half-time kick, no hats, no organ). The fill and the stop each run on into the section after them."""
    K, Sn, H = "X.......X.......", "....X.......X...", "x.x.x.x.x.x.x.x."
    a = _drums(8, K, Sn, H, last=(K, "XXXXXXXXXXXXXXXX", "................"))
    # B: four on the floor, open hats on the offbeats; the last beat silent
    bk = "X...X...X...X..." * 7 + "X...X...X......."
    bs = "....X.......X..." * 7 + "....X.......X..."[:12] + "...."
    bh = "..x...x...x...x." * 7 + "..x...x...x....."
    org_b = " ".join(f"{i * 16}:{n}:16" for i in range(7) for n in ("C4", "E4", "G4")) + " 112:C4:12 112:E4:12 112:G4:12"
    bass = lambda n: " ".join(f"{i * 8}:{x}:6" for i, x in zip(range(n * 2), ["C2", "G1"] * n))
    return {"title": "seams", "bpm": 120, "seed": 5, "seeds": "per-track", "genre": "rock",
            "tracks": {"kick": {"inst": {"type": "kick"}, "role": "kick"},
                       "snare": {"inst": {"type": "snare"}, "role": "snare"},
                       "hat": {"inst": {"type": "hat"}, "role": "hats"},
                       "ohat": {"inst": {"type": "openhat"}, "role": "hats"},
                       "bass": {"inst": {"type": "bass"}, "role": "bass"},
                       "organ": {"inst": {"type": "organ"}, "role": "organ", "gain_db": -4}},
            "patterns": {"A": {"bars": 8, "kick": a[0], "snare": a[1], "hat": a[2], "bass": bass(8)},
                         "B": {"bars": 8, "kick": bk, "snare": bs, "ohat": bh, "bass": bass(7) + " 112:C2:6 120:G1:4",
                               "organ": org_b},
                         "C": {"bars": 8, "kick": "X.......X......." * 8, "snare": "....X.......X..." * 8,
                               "bass": bass(8)}},
            "arrangement": [{"name": "A", "bars": 8, "play": ["A"]}, {"name": "B", "bars": 8, "play": ["B"]},
                            {"name": "C", "bars": 8, "play": ["C"]}]}


def test_fill_and_stop_before_section_lines_are_highlights(tmp_path):
    """Before G1 each ran on into the section after it as one lasting change (9 and 11 beats)."""
    T = _render(tmp_path, _song())
    ev = _events(T)["events"]

    def at(beat):   # the event holding this beat (0-based, 4 per bar)
        return next((e for e in ev if e["beat"] <= beat < e["beat"] + e["beats"]), None)
    # the fill: bar 8 (the last of A), a highlight ending at the line; B's own departure follows as its own event
    fill = at(7 * 4 + 3)
    assert fill and fill["cls"] == "highlight" and fill.get("seam") and fill["section"] == "A", ev
    assert fill["beat"] + fill["beats"] == 8 * 4 and at(8 * 4) and at(8 * 4)["section"] == "B", ev
    # the stop: bar 16 beat 4, in a highlight ending at the line; C's drop is an event of its own
    stop = at(15 * 4 + 3)
    assert stop and stop["cls"] == "highlight" and stop.get("seam") and "freeze" in stop["kinds"], ev
    assert stop["beat"] + stop["beats"] == 16 * 4 and at(16 * 4) and at(16 * 4)["section"] == "C", ev


def test_031_v007_passes_highlight_drought():
    """031 v007 (the render Form failed on, 46 bars 39-84): the stop into the outro (76.4) and the dip into the
    bridge (52.3) now count; the longest stretch without a highlight is 23 bars (53-75)."""
    r = os.path.join(SESSIONS, "031-crawl-out", "renders")
    wav, mp = os.path.join(r, "v007.wav"), os.path.join(r, "v007.meta.json")
    if not (os.path.exists(wav) and os.path.exists(mp)):
        pytest.skip("session 031-crawl-out not here")
    ev = _events(_track(wav, mp))
    assert not ev["flag_highlight"] and ev["longest_without_highlight"]["n"] <= 32, ev["longest_without_highlight"]
    seam = {(e["bar"], e["beat_in_bar"]) for e in ev["events"] if e.get("seam")}
    assert {(52, 3), (76, 4)} <= seam, seam
    # the split devices are not read for their approach (events.bare_freeze unchanged)
    assert not set(ev["bare"]) & {f"{x}.{y}" for x, y in seam}, ev["bare"]


# ------------------------------------------------------------------ G5: the song's own notes are not a ring
def _diatonic(bongo=False, bars=32):
    """G major, 120 bpm, no resonant source: a clean guitar holding the tonic chord (G3 B3 D4) or the IV and V around
    it, a lead whose line holds G4 in every bar, a kick and a moving bass. With `bongo`, an open bongo tuned to E5
    (659 Hz, as Redline's) struck on every eighth: a pitch only the IV chord's E4 reaches (its octave), one bar in four."""
    chords = [("G3", "B3", "D4"), ("C4", "E4", "G4"), ("D4", "F#4", "A4"), ("G3", "B3", "D4")]
    org = " ".join(f"{b * 16}:{n}:16" for b in range(bars) for n in chords[b % 4])
    lead = " ".join(f"{b * 16}:G4:8 {b * 16 + 8}:{['B4', 'A4', 'F#4', 'D4'][b % 4]}:8" for b in range(bars))
    bass = " ".join(f"{b * 16 + i * 4}:{chords[b % 4][0][:-1]}2:3" for b in range(bars) for i in range(4))
    P = {"title": "diatonic", "bpm": 120, "seed": 7, "seeds": "per-track", "key": "G major",
         "tracks": {"kick": {"inst": {"type": "kick"}, "role": "kick"},
                    "bass": {"inst": {"type": "bass"}, "role": "bass"},
                    "organ": {"inst": {"type": "cleanguitar"}, "role": "rhythm guitar"},
                    "lead": {"inst": {"type": "pluck"}, "role": "lead"}},
         "patterns": {"song": {"bars": bars, "kick": "X...X...X...X..." * bars, "bass": bass, "organ": org,
                               "lead": lead}},
         "arrangement": [{"name": "verse", "bars": bars, "play": ["song"]}]}
    if bongo:
        P["tracks"]["bongo"] = {"inst": {"type": "bongo", "tune": 659.26}, "role": "perc"}
        P["patterns"]["song"]["bongo"] = "x.x.x.x.x.x.x.x." * bars
    return P


def _ring(T):
    return TN.run_ring(T, stems_render=False)["rows"]


def test_tonic_held_by_the_notes_is_reported_not_flagged(tmp_path):
    rows = _ring(_render(tmp_path, _diatonic()))
    assert not [r for r in rows if r["flag"]], rows
    g4 = [r for r in rows if abs(12 * np.log2(r["hz"] / 392.0)) < 0.5]
    # it stands out as a ring would (the old verdict), and the notes account for it
    assert g4 and g4[0]["explained"] and g4[0]["notes_share"] >= 0.5, g4 or rows


def test_tuned_drum_ringing_over_chords_without_it_still_fails(tmp_path):
    rows = _ring(_render(tmp_path, _diatonic(bongo=True)))
    e5 = [r for r in rows if r["flag"] and abs(12 * np.log2(r["hz"] / 659.26)) < 0.5]
    assert e5 and not e5[0]["explained"], rows
    assert not [r for r in rows if r["flag"] and abs(12 * np.log2(r["hz"] / 392.0)) < 0.5], rows


def test_calibration_verdicts_hold():
    """The owner's verdicts the thresholds rest on (docs/steps/SOURCES.md 4c): Redline v030 rings (659.5 Hz, the
    open bongo tuned to E5, though its acid plays A3, whose twelfth is that pitch), All Hands v035 does not. Read from
    their published masters and render metas (about a minute)."""
    out = {}
    for sess, ver, name in (("019-fast", "v030", "redline"), ("020-allhands", "v035", "allhands")):
        r = os.path.join(SESSIONS, sess, "renders", ver)
        if not all(os.path.exists(r + x) for x in (".master.mp3", ".meta.json", ".project.json")):
            pytest.skip(f"session {sess} not here")
        out[name] = _ring(_track(r + ".master.mp3", r + ".meta.json"))
    e5 = [r for r in out["redline"] if r["flag"] and abs(r["hz"] - 659.5) < 5]
    assert e5 and len(e5[0]["blocks_unexplained"]) >= 20, out["redline"]   # 21 of 28 blocks, as calibrated
    assert not [r for r in out["allhands"] if r["flag"]], out["allhands"]


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-q"]))
