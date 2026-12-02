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


def test_guitar_notes_hold_their_pitch_from_attack_to_tail():
    # the drift curve: one fixed correction per sample held one moment of a pluck in tune; Emily's notes start sharp
    # and fall flat of their half-second mean as they ring (030's long notes read settled -0.2 to -4 and tails -1.7
    # to -2.1 cents, the -3 cent palette offset taken out). Notes of 1.66 s, attack to tail
    need("guitar.electric.emily")
    x, ev = render_notes("guitar_clean", ["E2", "B3", "B4", "C#5", "E5"], 14)
    for r in readings(x, ev):
        for k in ("attack", "settled", "tail", "heard"):
            assert r[k] is not None and abs(r[k]) <= TOL, (k, r)


def test_hook_round_robins_and_lengths_are_in_tune():
    # 030's hook read +3.6 to +5.9 cents heard on its 0.24 s notes (each round robin, the palette offset taken out)
    # and -0.2 to -0.8 on its 1 s notes: the pluck's sharp start weighs more in a short note than in the half-second
    # the fixed correction was read over. Three of each note in a row (sfizz picks the round robin), every length
    # from a sixteenth to a half note, three velocities
    need("guitar.electric.emily")
    for vel in (0.5, 0.8, 1.0):
        for len16 in (1, 2, 8):
            x, ev = render_notes("guitar_clean", ["B4"] * 3 + ["C#5"] * 3 + ["E5"] * 3, len16, vel)
            for r in readings(x, ev):
                assert r["heard"] is not None and abs(r["heard"]) <= TOL, (vel, len16, r)


def test_pitch_articulations_compose_with_the_drift_curve():
    # the curve is the region's pitch envelope and the articulations ride the pitch wheel on top of it: a scoop and a
    # bend with their own lengths (retro 030 G11) and a written bend land on the written pitch; a vibrato keeps its
    # swing (20 cents each way) around it
    need("guitar.electric.emily")
    for art in ("scoop-1~0.04", "bend-2~0.08", "bend-2", "scoop-0.5"):
        x, ev = render_notes("guitar_clean", ["E5", "B4"], f"14/{art}")
        for r in readings(x, ev):
            assert abs(r["settled"]) <= TOL and abs(r["tail"]) <= TOL, (art, r)
    x, ev = render_notes("guitar_clean", ["E5"], "14/vib")
    a = int(round(ev[0]["t"] * IN.SR))
    t, c, pw = IN.yin_track(x[a:a + int(1.6 * IN.SR)], IN.SR, IN.hz(ev[0]["midi"]))
    v = c[np.isfinite(c) & (t >= 0.4) & (t <= 1.5)]
    lo, mid, hi = np.percentile(v, [5, 50, 95])
    assert abs(mid) <= TOL and hi - lo > 30, (lo, mid, hi)


def test_growlybass_forte_and_a2_are_in_tune():
    # its fortissimo E1 plucks start 80 cents sharp and settle near +30 (every partial agrees: the string's own
    # glide); the old maps capped a sample's correction at 60 cents on a reading weighted by the attack, so they had
    # none. 030's bass read A2 +4.2, B1 -13.6 and C#2 -21.9 cents (tail median -10.6)
    need("bass.electric.growlybass")
    for vel in (0.5, 1.0):
        x, ev = render_notes("bass", ["E1", "B1", "C#2", "A2"], 8, vel)   # 0.95 s
        for r in readings(x, ev):
            for k in ("settled", "tail", "heard"):
                assert r[k] is not None and abs(r[k]) <= TOL, (vel, k, r)


def test_growlybass_eighths_are_read_in_tune_through_their_eq():
    # 030's bass eighths (0.24 s, each previous note's release under the next) read 3-7 cents off `heard` on about
    # 20% of its notes: through the track's EQ inserts (low shelves and peaks lifting the fundamental, notches on
    # harmonics) YIN misreads two overlapping voices that are in tune (an exactly in-tune synthetic line: 1 of 494
    # notes over 3 cents dry, 183 through those inserts). The ear reads a track before its inserts (this line read
    # after them: 9 of 32 notes over 3 cents, to -4.7 and +4.4). These keys play samples that read within 1.5 cents as
    # isolated 0.24 s notes (B1-C#2 and B2 have one each that reads +3.1 to +3.3: not asserted here)
    need("bass.electric.growlybass")
    # 030's bass chain (v084): the instrument's inserts, then the track's (its kick-keyed dynamic EQ and gain left out)
    inst_fx = [{"type": "hpf", "hz": 35, "slope": 12}, {"type": "lowshelf", "hz": 100, "gain_db": 9},
               {"type": "eq", "hz": 240, "gain_db": -3, "q": 1.0}, {"type": "eq", "hz": 900, "gain_db": 2, "q": 0.9},
               {"type": "sat", "amount": 0.25}, {"type": "lpf", "hz": 3400}]
    fx = [{"type": "lowshelf", "hz": 130, "gain_db": 6}, {"type": "eq", "hz": 115, "gain_db": 4, "q": 0.9},
          {"type": "eq", "hz": 280, "gain_db": 4, "q": 0.9}, {"type": "eq", "hz": 600, "gain_db": -4, "q": 1.0},
          {"type": "eq", "hz": 493.9, "gain_db": -6, "q": 14}, {"type": "eq", "hz": 329.6, "gain_db": -5, "q": 6}]
    seq = ["E2"] * 8 + ["A2"] * 8 + ["D#2"] * 4 + ["E2", "A2"] * 4 + ["E2"] * 4
    toks = " ".join(f"{2 * i}:{n}:2:0.85" for i, n in enumerate(seq))
    bars = len(seq) // 8 + 1
    P = {"title": "t", "bpm": 122, "seed": 1, "engine": 2, "genre": "pop_rock",
         "tracks": {"x": {"inst": {"type": "bank", "genre": "pop_rock", "role": "bass", "fx": inst_fx},
                          "humanize_ms": 0, "fx": fx}},
         "patterns": {"p": {"bars": bars, "x": toks}}, "arrangement": [{"name": "a", "bars": bars, "play": ["p"]}],
         "mix": {"reverb": {"amount": 0}}, "master": {"glue": False, "sat": 0}}
    rows, _ = IN.read_tracks(P, ["x"])
    h = [r["heard"] for r in rows["x"]]
    assert len(h) == len(seq) and all(v is not None and abs(v) <= TOL for v in h), h


def play_sample(did, smp, dur, tmp, fixed=True):
    """One of a definition's samples (a release-triggered one too) alone at its own key, a note of dur s, with its
    stored correction (tune and drift; none when not `fixed`) -> (mono output, the note it sounds as midi)."""
    sys.path.insert(0, HERE)
    import librarian as LB
    d, path = LB._def_sfz(did)
    base = os.path.dirname(path)
    r = next(r for r in LB._played_regions(d, path, release=True) if r["sample"] == smp)
    op = {k: v for k, v in r["op"].items() if k in ("tune", "transpose", "offset", "volume", "ampeg_attack",
                                                  "ampeg_decay", "ampeg_sustain", "ampeg_release")}
    sfz = os.path.join(str(tmp), "one.sfz")
    with open(sfz, "w") as fh:
        fh.write(f"<control> default_path={base}/\n<region> sample={smp} key={r['key']} pitch_keycenter={r['key']} "
                 + " ".join(f"{k}={v}" for k, v in op.items()) + "\n")
    m, key = B.measured(did), f"{base}/{smp}"
    fix = {"tune": {key: m["tune"][smp]} if smp in m["tune"] and fixed else {},
           "drift": {key: m["drift"][smp]} if smp in m.get("drift", {}) and fixed else {}}
    vel = (r["lovel"] + r["hivel"]) / 2 / 127
    job = dict(player="sfizz", path=sfz, sr=IN.SR, total_n=int((dur + 1.0) * IN.SR), tune_hz=440.0, bank=0,
               program=0, channel=0, fix=fix, msgs=[[0, "on", r["key"], vel], [int(dur * IN.SR), "off", r["key"], 0.0]])
    return B.run_player(job).mean(axis=0).astype(np.float64), r["sounds"]


def first_40ms(y, midi):
    """The median pitch over a note's first 40 ms, read with the drift curve's attack frames (2.2 periods of the
    lowest pitch searched, every 2 ms, a frame reading only where periodic), or None where no frame reads."""
    sys.path.insert(0, HERE)
    import librarian as LB
    f = 440.0 * 2 ** ((midi - 69) / 12)
    fa = LB.attack_frame(f, IN.SR)
    t, c, pw = IN.yin_track(y[:int(0.06 * IN.SR) + fa], IN.SR, f, fa, 88, onset=True)
    ok = (t <= 0.04) & np.isfinite(c) & (pw > pw.max() * 10 ** (-IN.FLOOR_DB / 10))
    return float(np.median(c[ok])) if ok.any() else None


FIRST_40MS = 7.0  # cents [H]: two pitch limens (JND_CENTS); a 40 ms stretch is heard less finely than a long tone
#                   (limens rise as a tone shortens under 100-200 ms: Moore, JASA 54, 1973), so this errs tight


def test_growlybass_fast_attacks_are_in_tune_from_the_onset(tmp_path):
    # Its forte and fortissimo C3 and C2 plucks start up to 60 cents sharp and fall within 30-60 ms (every partial
    # agrees). With the maps before 2026-12-02 (full-band YIN; the curve a weighted mean, sigma 0.3 t from 10 ms, which
    # lags such a fall) these 0.24 s notes read -8.1, -1.4 and +2.0 heard, -10.3, -8.4 and +12.5 over their first 40 ms,
    # and c4_ff_rr1 had no correction (left alone as "inharmonic") and read +15.6 heard. Its first 40 ms is the pick (no
    # periodic frame): read heard only.
    need("bass.electric.growlybass")
    did = "bass.electric.growlybass"
    assert "sustain/c4_ff_rr1.wav" in B.measured(did)["tune"]
    for smp in ("sustain/c4_f_rr1.wav", "sustain/c3_f_rr2.wav", "sustain/c3_ff_rr4.wav", "sustain/c4_ff_rr1.wav"):
        y, midi = play_sample(did, smp, 0.24, tmp_path)
        heard, a = IN.read_note(y, IN.SR, midi, 0.24)["heard"], first_40ms(y, midi)
        assert heard is not None and abs(heard) <= TOL, (smp, heard)
        assert (a is None if smp.endswith("c4_ff_rr1.wav") else a is not None and abs(a) <= FIRST_40MS), (smp, a)


def test_piano_lowest_strings_are_left_alone():
    # The Headroom piano's A0-C1 strings are stretched (no single pitch: YIN in their dominance band and their lowest
    # partial differ by 29.5-50.5 cents where they have settled): no correction is stored for them
    need("piano.grand.headroom")
    sys.path.insert(0, HERE)
    import librarian as LB
    did = "piano.grand.headroom"
    d, path = LB._def_sfz(did)
    low = {r["sample"] for r in LB._played_regions(d, path) if r["sounds"] <= 24}
    m = B.measured(did)
    assert low and not low & (set(m["tune"]) | set(m.get("drift", {}))), sorted(low & set(m["tune"]))


def test_growlybass_release_samples_are_corrected(tmp_path):
    # A note's release-triggered sample sounds under the next note. Growlybass's, where periodic, read +5 to +60 cents
    # (the rest are noise: no pitch) and had no correction until 2026-12-02 (the librarian read attack-triggered
    # samples only): through them 030's bass read 19 of 494 notes over 3 cents, 7 with them corrected. Each is
    # corrected by its fixed part only (a drift curve over a quarter second misled: db2_rel_rr1 +19.6 with one).
    # Read alone (0.3 s): all 33 corrected within 2.8 cents, raw up to 41
    need("bass.electric.growlybass")
    did = "bass.electric.growlybass"
    rel = sorted(s for s in B.measured(did)["tune"] if s.startswith("release/"))
    assert len(rel) >= 30, len(rel)
    bad = []
    for smp in rel:
        assert smp not in B.measured(did).get("drift", {}), smp
        y, midi = play_sample(did, smp, 0.3, tmp_path)
        h = IN.read_note(y, IN.SR, midi, 0.3)["heard"]
        if h is None or abs(h) > TOL:
            bad.append((smp, h))
    assert not bad, bad
