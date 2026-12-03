"""Engine gaps from the 031-crawl-out retro (studio.py, the fx, the kit, the meters):

G10 a solo render writes beside the project it renders and combines with --section; listen --ring-at honours --tracks
    (the stems' sum, as --ring --tracks).
G13 drive's make-up gain (`"makeup": "auto"` matches the input RMS; off by default).
G15 the pedal-hat step (`p`/`P` in a hat track's step string: GM 44).
G19 the velocity map (`{"type": "velocity"}`): a sustained, driven lead keeps its touch.
G20 an exit cut silences the cut tracks' sends for its length (`"tails": true` keeps them).

Every test renders a few bars of a tiny project (no bank instruments; renders here pass no stem cache).
Run: python3 -m pytest -q tools/test_engine_retro031.py"""
import json
import os
import subprocess
import sys
from types import SimpleNamespace

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import studio as ST  # noqa: E402

SR = ST.SR


def _render(P, **kw):
    mix, meta = ST.render(json.loads(json.dumps(P)), quiet=True, **kw)
    return mix, meta


def _rms_db(x):
    return 10 * np.log10(np.mean(np.asarray(x, np.float64) ** 2) + 1e-30)


# ------------------------------------------------------------------ G10: solo and ring tools around the session folder

def _ring_project(bars=16):
    """A kick on the quarters, a bass moving every half bar, an organ holding A4 all through (tools/test_ring_scope)."""
    bass = " ".join(f"{i * 8}:{n}:6" for i, n in zip(range(bars * 2), ["A1", "C2", "D2", "E2", "G1", "F2"] * bars))
    return {"title": "ring-at", "bpm": 120, "seed": 3, "seeds": "per-track",
            "tracks": {"kick": {"inst": {"type": "kick"}, "role": "kick"},
                       "bass": {"inst": {"type": "bass"}, "role": "bass"},
                       "organ": {"inst": {"type": "organ"}, "role": "organ"}},
            "patterns": {"beat": {"bars": bars, "kick": "X...X...X...X..." * bars},
                         "low": {"bars": bars, "bass": bass},
                         "hold": {"bars": bars, "organ": " ".join(f"{i * 64}:A4:64" for i in range(bars // 4))}},
            "arrangement": [{"name": "a", "bars": bars // 2, "play": ["beat", "low", "hold"]},
                            {"name": "b", "bars": bars // 2, "play": ["beat", "low", "hold"]}]}


def _listing(d):
    return sorted(os.listdir(d)) if os.path.isdir(d) else None


def test_g10_solo_section_writes_beside_the_project(tmp_path):
    P = _ring_project(bars=4)
    proj = tmp_path / "song" / "project.json"
    proj.parent.mkdir()
    proj.write_text(json.dumps(P))
    repo_renders = os.path.join(ROOT, "renders")
    before = _listing(repo_renders)
    env = {k: v for k, v in os.environ.items() if k != "BEAT_DIR"}
    env["SPECTRE_STEM_CACHE"] = "0"
    r = subprocess.run([sys.executable, os.path.join(ROOT, "engine", "studio.py"), "render", str(proj),
                        "--solo", "organ", "--section", "b"], cwd=ROOT, env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]
    out = tmp_path / "song" / "renders" / "solo_organ.sec-b.wav"
    assert out.exists(), r.stdout
    meta = json.loads(out.with_suffix(".meta.json").read_text())
    assert meta["solo"] == "organ" and meta["section_render"]["sections"] == ["b"]
    assert _listing(repo_renders) == before           # the repository's renders/ untouched
    # the solo over the span is the full solo's span (its real level; the organ alone)
    import soundfile as sf
    x, _ = sf.read(str(out), always_2d=True)
    assert np.abs(x).max() > 1e-3


def test_g10_solo_dir(tmp_path):
    (tmp_path / "s" / "project").mkdir(parents=True)          # a v2 session: its folder, its project/ folder
    assert ST.solo_dir(str(tmp_path / "s")) == str(tmp_path / "s" / "renders")
    assert ST.solo_dir(str(tmp_path / "s" / "project")) == str(tmp_path / "s" / "renders")
    (tmp_path / "s" / "renders").mkdir()
    (tmp_path / "s" / "renders" / "v003.project.json").write_text("{}")  # a past render's project: its own folder
    assert ST.solo_dir(str(tmp_path / "s" / "renders" / "v003.project.json")) == str(tmp_path / "s" / "renders")


def test_g10_ring_at_honours_tracks(tmp_path):
    pytest.importorskip("librosa")
    import soundfile as sf
    import meters as MT
    P = _ring_project()
    mix, meta = _render(P)
    pre = meta.pop("_premaster")
    meta.pop("bank", None)
    rd = tmp_path / "renders"
    rd.mkdir()
    (rd / "v001.project.json").write_text(json.dumps(P))
    sf.write(str(rd / "v001.wav"), mix.T, SR, subtype="PCM_16")
    sf.write(str(rd / "v001.premaster.wav"), pre.T, SR, subtype="FLOAT")
    (rd / "v001.meta.json").write_text(json.dumps(meta, default=float))
    latest = str(rd / "v001.wav")
    a = SimpleNamespace(ring_at="440", tracks=None, section=None, bars=None)
    whole = MT.ring_at(a, latest, meta)["rows"][0]["track"]
    a.tracks = "kick,bass"                             # neither holds A4
    stems = MT.ring_at(a, latest, meta)
    assert stems["tracks"] == ["kick", "bass"]
    rhythm = stems["rows"][0]["track"]
    # measured: premaster share 1.0, prominence 24 dB, excess 8.6 dB; kick and bass 0.29, 3 dB, -11 dB
    assert whole["share"] >= 0.9 and whole["prominence_db"] > 15, whole
    assert rhythm is None or (rhythm["share"] < whole["share"] - 0.4 and
                              rhythm["prominence_db"] < whole["prominence_db"] - 10), (whole, rhythm)


# ------------------------------------------------------------------ G13: drive's make-up gain

def _sine(amp=0.1, hz=220.0, sec=1.0):
    t = np.arange(int(sec * SR)) / SR
    x = (amp * np.sin(2 * np.pi * hz * t)).astype(np.float32)
    return np.stack([x, x])


def test_g13_drive_makeup_auto_keeps_the_rms():
    x = _sine()
    for amt in (0, 6, 12, 20, 32, 48):
        plain = ST.apply_fx(x.copy(), [{"type": "drive", "db": amt}], 120)
        auto = ST.apply_fx(x.copy(), [{"type": "drive", "db": amt, "makeup": "auto"}], 120)
        assert abs(_rms_db(auto) - _rms_db(x)) < 1.0, (amt, _rms_db(auto), _rms_db(x))
        if amt >= 20:
            assert abs(_rms_db(plain) - _rms_db(x)) > 6       # without it the drive moves the level a lot
    fixed = ST.apply_fx(x.copy(), [{"type": "drive", "db": 20, "makeup": -6}], 120)
    plain = ST.apply_fx(x.copy(), [{"type": "drive", "db": 20}], 120)
    assert abs(_rms_db(fixed) - _rms_db(plain) + 6) < 0.01


def test_g13_drive_default_unchanged():
    import oversample as OS
    x = _sine(0.3)
    a = ST.apply_fx(x.copy(), [{"type": "drive", "db": 18}], 120)
    b = OS.tanh_gain(x.copy(), 10 ** (18 / 20))
    assert np.array_equal(np.asarray(a, np.float32), np.asarray(b, np.float32))


# ------------------------------------------------------------------ G19: the velocity map ahead of drive

def _lead(fx_mid, typ="lead"):
    """A soft (vel 40) and a hard (vel 110) A4 through a sustainer (comp 6:1 at -44 dB, as 031's lead), fx_mid and a
    32 dB drive. -> (hard - soft) RMS in dB over each note's 0.3-0.9 s."""
    fx = ([{"type": "comp", "threshold_db": -44, "ratio": 6, "attack_ms": 12, "release_ms": 300}] + fx_mid
          + [{"type": "drive", "db": 32}])
    P = {"bpm": 120, "seed": 1, "seeds": "per-track",
         "tracks": {"ld": {"inst": {"type": typ}, "fx": fx, "vel_jitter": 0}},
         "patterns": {"p": {"bars": 2, "ld": f"0:A4:8:{40 / 127:.4f} 16:A4:8:{110 / 127:.4f}"}},
         "arrangement": [{"name": "a", "bars": 2, "play": ["p"]}]}
    got = {}
    _render(P, quick_master=False, stem_hook=lambda n, x: got.setdefault(n, x.copy()))
    x = got["ld"]
    a, b, s0 = int(0.3 * SR), int(0.9 * SR), int(2.0 * SR)
    return _rms_db(x[:, s0 + a:s0 + b]) - _rms_db(x[:, a:b])


def test_g19_velocity_map_keeps_the_touch_through_drive():
    flat = _lead([])
    kept = _lead([{"type": "velocity"}])
    assert flat < 3.0, flat                  # measured 1.4 dB: the sustainer and the drive flatten the touch
    assert kept >= 6.0, kept                 # measured 7.9 dB with the default 12 dB range


def test_g19_velocity_gain_curve():
    g = ST.velocity_gain([{"t": 0.5, "vel": 0.5}, {"t": 1.0, "vel": 1.0}, {"t": 1.01, "vel": 0.2}], 2 * SR, 12.0)
    assert g[0] == pytest.approx(-6.0) and g[int(0.9 * SR)] == pytest.approx(-6.0)
    assert g[int(1.5 * SR)] == pytest.approx(0.0)          # a chord: its loudest note counts
    with pytest.raises(ValueError):
        ST.apply_fx(_sine(), [{"type": "velocity"}], 120, owner="nobody")


# ------------------------------------------------------------------ G15: the pedal-hat step

def _hat_project(steps, inst=None):
    return {"bpm": 120, "seed": 2, "seeds": "per-track",
            "tracks": {"hat": {"inst": inst or {"type": "kithat"}, "role": "hats", "humanize_ms": 0, "vel_jitter": 0}},
            "patterns": {"p": {"bars": 1, "hat": steps}},
            "arrangement": [{"name": "a", "bars": 1, "play": ["p"]}]}


def _hat_stem(steps, inst=None):
    got = {}
    _render(_hat_project(steps, inst), stem_hook=lambda n, x: got.setdefault(n, x.copy()))
    return got["hat"]


@pytest.mark.parametrize("inst", [{"type": "kithat"}, {"type": "jazzhat", "stroke": "stick"}])
def test_g15_pedal_hat_steps_render_on_the_hat_stem(inst):
    """`P` on beats 2 and 4 of a hat track: the foot chick sounds there, on the hat's own stem, and is not the
    closed stick hit."""
    beat = int(0.5 * SR)
    ped = _hat_stem("x...P...x...P...", inst)
    rest = _hat_stem("x.......x.......", inst)
    stick = _hat_stem("x...x...x...x...", inst)
    win = slice(beat, beat + int(0.1 * SR))
    assert _rms_db(ped[:, win]) > _rms_db(rest[:, win]) + 20      # the pedal hits sound
    assert not np.allclose(ped[:, win], stick[:, win], atol=1e-4)  # and are not the closed hat


def test_g15_pedal_hat_events_and_midi():
    import hand as HD
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import export_midi as EM
    ev = HD.Hand(120, 0.5, 1).drum_events("x...P...x...p...", 1, 0.0, {"humanize_ms": 0, "vel_jitter": 0})
    assert [e.get("art") for e in ev] == [None, "pedal", None, "pedal"]
    rows = {r["name"]: r for r in EM.performance(_hat_project("x...P...x...p..."))[3]}
    assert [n[2] for n in rows["hat"]["notes"]] == [42, 44, 42, 44]
    with pytest.raises(ValueError):
        _render(dict(_hat_project("x...P..."), tracks={"hat": {"inst": {"type": "kitsnare"}}}))


def test_g15_pedal_hat_on_a_bank_kit_plays_its_pedal_articulation():
    import bank as BK
    d = {"pieces": {"hat": {"note": "F#2", "articulations": {"pedal": "G#2"}}, "kick": {"note": "C2"}}}
    evs = [{"t": 0.0, "vel": 0.8, "ps": 0.0}, {"t": 0.5, "vel": 0.8, "ps": 0.0, "art": "pedal"}]
    ons = [m[2] for m in BK.messages("hat", {"def": "k", "piece": "hat"}, d, evs, 120, SR, kit=True) if m[1] == "on"]
    assert ons == [BK.note_number("F#2"), BK.note_number("G#2")]
    with pytest.raises(ValueError):
        BK.messages("kick", {"def": "k", "piece": "kick"}, d, evs, 120, SR, kit=True)


# ------------------------------------------------------------------ G20: an exit cut stops the cut tracks' tails

def _cut_project(cut, shared=False):
    """An organ holding a chord through section a (4 bars at 120) into a long reverb (named return "hall" or the
    shared reverb, pedalboard size 0.9), a one-beat exit cut at a's end; b is empty (the hole and after read the
    returns only)."""
    tr = {"inst": {"type": "organ"}, "role": "organ"}
    tr.update({"send_reverb": 0.6} if shared else {"sends": {"hall": 0.6}})
    P = {"bpm": 120, "seed": 4, "seeds": "per-track", "tracks": {"organ": tr},
         "patterns": {"hold": {"bars": 4, "organ": "0:A4:60 0:C5:60 0:E5:60"}},
         "arrangement": [{"name": "a", "bars": 4, "play": ["hold"], "exit": {"cut": cut}},
                         {"name": "b", "bars": 2, "play": []}],
         "mix": {"returns": {"hall": {"type": "reverb", "size": 0.9}}, "reverb": {"size": 0.9}}}
    got = {}
    mix, _ = _render(P, quick_master=False, stem_hook=lambda n, x: got.setdefault(n, x.copy()))
    return mix, got["(reverb)" if shared else "(hall)"]


@pytest.mark.parametrize("shared", [False, True])
def test_g20_cut_stops_the_reverb_tail(shared):
    end = 8.0                                            # a's end: 4 bars at 120
    hole = slice(int((end - 0.5 + 0.03) * SR), int((end - 0.03) * SR))
    before = slice(int((end - 1.5) * SR), int((end - 0.6) * SR))
    mix, wet = _cut_project({"tracks": ["organ"], "beats": 1}, shared)
    mix_t, wet_t = _cut_project({"tracks": ["organ"], "beats": 1, "tails": True}, shared)
    ring = _rms_db(wet_t[:, before]) - _rms_db(wet_t[:, hole])
    assert ring < 15, ring                               # with tails the reverb rings on into the hole
    down = _rms_db(wet[:, before]) - _rms_db(wet[:, hole])
    assert down >= 40, down                              # the cut: at least 40 dB down in the hole
    assert _rms_db(mix[:, before]) - _rms_db(mix[:, hole]) >= 40
    after = slice(int((end + 0.05) * SR), int((end + 1.0) * SR))   # and the tail does not come back after the hole
    assert _rms_db(wet_t[:, after]) - _rms_db(wet[:, after]) >= 40
    # before the hole (and its 12 ms fade) nothing changes
    a = int((end - 0.5 - 0.013) * SR)
    assert np.array_equal(mix[:, :a], mix_t[:, :a])
    assert np.array_equal(wet[:, :a], wet_t[:, :a])


def test_g20_cut_groups():
    P = {"arrangement": [{"name": "a", "exit": {"cut": {"tracks": ["x"], "beats": 1}}},
                         {"name": "b", "exit": {"cut": {"tracks": "all", "beats": 2}}},
                         {"name": "c", "exit": {"cut": {"tracks": ["x"], "beats": 1, "tails": True}}}]}
    sec = {"a": {"end": 2.0}, "b": {"end": 4.0}, "c": {"end": 6.0}}
    g = ST._cut_groups(P, sec, 0.5)
    assert [(x.names, x.holes) for x in g] == [(frozenset({"x"}), [(int(1.5 * SR), 2 * SR)]),
                                              ("all", [(3 * SR, 4 * SR)])]
    assert g[1].has("anything") and not g[0].has("y")
