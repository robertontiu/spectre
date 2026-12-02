"""The intonation ear (engine/intonation.py, `studio.py listen --intonation`, retro 030 G14): synthetic stems with a
known detuning read back per note.
Run: python3 -m pytest -q tools/test_intonation.py"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "engine"))
import intonation as IN  # noqa: E402

SR = IN.SR


def tone(f, dur, harmonics=1, cents=None):
    """A note of `dur` s at f Hz with a fade in and out; `cents` (an array per sample, or None) bends it."""
    n = int(dur * SR)
    inst = f * (2 ** ((cents if cents is not None else np.zeros(n)) / 1200))
    ph = 2 * np.pi * np.cumsum(inst) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, harmonics + 1))
    env = np.minimum(1, np.minimum(np.arange(n) / (0.005 * SR), (n - np.arange(n)) / (0.02 * SR)))
    return 0.3 * x * env


def stem_of(notes, gap=0.1):
    """A mono stem of (midi, dur, cents, harmonics) notes one after another -> (stem, events)."""
    parts, evs, t = [], [], 0.0
    for midi, dur, cents, h in notes:
        parts += [tone(IN.hz(midi) * 2 ** (cents / 1200), dur, h), np.zeros(int(gap * SR))]
        evs.append({"t": t, "dur": dur, "midi": midi})
        t += dur + gap
    return np.concatenate(parts + [np.zeros(SR)]), evs


def test_yin_reads_a_sine_without_bias():
    # librosa.yin reads these 2-15 cents sharp; the refined YIN reads within 0.2 cent
    for midi in (28, 40, 52, 64, 69, 76, 88, 100):
        f = IN.hz(midi)
        t, c, pw = IN.yin_track(tone(f, 1.0), SR, f)
        v = c[(t > 0.1) & (t < 0.9)]
        assert np.all(np.isfinite(v)), midi
        assert abs(np.median(v)) < 0.2, (midi, np.median(v))


def test_sines_ten_cents_sharp_read_plus_ten_per_note():
    notes = [(m, 0.6, 10.0, h) for m in (40, 47, 52, 57, 64, 69, 76, 83, 88) for h in (1, 6)]
    st, evs = stem_of(notes)
    rows, chord = IN.read_stem(st, SR, evs)
    assert chord == 0 and len(rows) == len(notes)
    for r in rows:
        for k in ("heard", "settled", "attack"):
            assert r[k] is not None and abs(r[k] - 10.0) < 1.0, (r["note"], k, r[k])
    s = IN.summarise(rows)
    assert abs(s["heard"]["median"] - 10) < 0.5 and s["heard"]["p90"] - s["heard"]["p10"] < 1.0


def test_a_written_scoop_reads_its_depth_in_the_first_tenth():
    # a scoop from `depth` cents up to the note over 80 ms, then held in tune: the attack window reads the scoop (the
    # first frame is centred 12 ms in, so it reads most of the depth, not all), the settled part reads 0
    for midi, depth in ((64, -40.0), (69, -100.0), (57, 30.0)):
        n = int(0.8 * SR)
        ramp = int(0.08 * SR)
        cents = np.zeros(n)
        cents[:ramp] = depth * (1 - np.arange(ramp) / ramp)
        x = np.concatenate([tone(IN.hz(midi), 0.8, 4, cents), np.zeros(SR // 2)])
        r = IN.read_note(x, SR, midi, 0.8)
        assert abs(r["settled"]) < 1.0, r
        assert abs(r["attack_extreme"] - depth) < 0.2 * abs(depth), (depth, r)
        assert np.sign(r["attack"]) == np.sign(depth), (depth, r)
        # the in-tune note read the same way shows no scoop
        r0 = IN.read_note(np.concatenate([tone(IN.hz(midi), 0.8, 4), np.zeros(SR // 2)]), SR, midi, 0.8)
        assert abs(r0["attack_extreme"]) < 3.0, r0  # the 5 ms fade-in moves the first frame a little


def test_heard_leaves_out_a_neighbours_tail():
    # the note's first 60 ms still sound the previous note a whole tone down (a legato tail): heard reads the note
    midi = 62
    n = int(0.5 * SR)
    cents = np.zeros(n)
    cents[:int(0.06 * SR)] = -200 + 30  # 170 cents low, inside the search, more than half a semitone off
    x = np.concatenate([tone(IN.hz(midi), 0.5, 3, cents), np.zeros(SR // 2)])
    r = IN.read_note(x, SR, midi, 0.5)
    assert abs(r["heard"]) < 1.0, r


def test_chord_notes_are_counted_not_read():
    evs = [{"t": 0.0, "dur": 1.0, "midi": 60}, {"t": 0.0, "dur": 1.0, "midi": 64}, {"t": 1.2, "dur": 0.5, "midi": 67},
           {"t": 1.68, "dur": 0.4, "midi": 69}]  # the last two touch for 20 ms (legato), under OVERLAP_S
    keep, chord = IN.mono_notes(evs)
    assert chord == 2 and keep == [2, 3]


def test_tracks_on_the_same_pitch_class_are_compared():
    a, ea = stem_of([(57, 1.0, 6.0, 4), (60, 1.0, 0.0, 4)], gap=0.0)
    b, eb = stem_of([(69, 1.0, -4.0, 4), (62, 1.0, 0.0, 4)], gap=0.0)
    readings = {"a": IN.read_stem(a, SR, ea)[0], "b": IN.read_stem(b, SR, eb)[0]}
    g = IN.cross_gaps(readings)
    assert list(g) == ["a|b"] and g["a|b"]["n"] == 1  # A3 against A4 together; C4 and D4 are not compared
    assert abs(g["a|b"]["worst"][0]["gap"] - 10.0) < 1.0


def _organ_line(fx):
    """16 bars of an engine organ bass line of eighths, in tune by construction (sines at the note's frequency, an
    80 ms release under the next note), through `fx`."""
    seq = "E2 E2 E2 E2 A2 A2 B2 B2 E2 E2 D2 D2 E2 E2 G2 A2".split()
    return {"title": "t", "bpm": 122, "seed": 1, "mix": {}, "master": {},
            "tracks": {"bass": {"inst": {"type": "organ", "drawbars": [1, 0.5, 0.33, 0.25, 0.2, 0.17, 0.14, 0.12]},
                                "fx": fx}},
            "patterns": {"b": {"bars": 2, "bass": " ".join(f"{2 * i}:{n}:2" for i, n in enumerate(seq))}},
            "arrangement": [{"name": "a", "bars": 16, "play": ["b"]}]}


# track 030's bass inserts, the static ones: shelves and peaks that lift the fundamental, notches on harmonics
EQ_030 = [{"type": "lowshelf", "hz": 100, "gain_db": 9}, {"type": "lowshelf", "hz": 130, "gain_db": 6},
          {"type": "eq", "hz": 115, "gain_db": 4, "q": 0.9}, {"type": "eq", "hz": 240, "gain_db": -3, "q": 1.0},
          {"type": "eq", "hz": 280, "gain_db": 4, "q": 0.9}, {"type": "eq", "hz": 329.6, "gain_db": -5, "q": 6},
          {"type": "eq", "hz": 493.9, "gain_db": -6, "q": 14}]


def test_a_track_is_read_before_its_inserts():
    # an EQ does not move a pitch, but where a release overlaps the next note it moves YIN's reading (track 030's
    # bass eighths read 3-7 cents off through their inserts): the ear reads the instrument's output, so the
    # readings are the same with the inserts as without, and the in-tune line reads in tune
    import studio as ST
    wet = {}

    def hook(name, st):
        wet["rows"] = IN.read_stem(st, SR, ST._CTX["events"][name])[0]
    ST.render(_organ_line(EQ_030), solo="bass", stem_hook=hook, quiet=True, quick_master=False)
    off = [r["heard"] for r in wet["rows"] if r["heard"] is not None and abs(r["heard"]) > 3]
    assert len(off) >= 3, off  # the signal after the inserts misreads (why the ear does not read there)
    eq, _ = IN.read_tracks(_organ_line(EQ_030), ["bass"])
    plain, _ = IN.read_tracks(_organ_line([]), ["bass"])
    a = [r["heard"] for r in eq["bass"]]
    assert len(a) == 128 and a == [r["heard"] for r in plain["bass"]]
    assert max(abs(v) for v in a) < 3.0, max(abs(v) for v in a)


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v()
            print("ok", k)
