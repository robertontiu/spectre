"""Engine gaps from the 031-crawl-out retro (studio.py, the fx, the kit, the meters):

G10 a solo render writes beside the project it renders and combines with --section; listen --ring-at honours --tracks
    (the stems' sum, as --ring --tracks).
G13 drive's make-up gain (`"makeup": "auto"` matches the input RMS; off by default).
G15 the pedal-hat step (`p`/`P` in a hat track's step string: GM 44).
G19 the velocity map (`{"type": "velocity"}`): a sustained, driven lead keeps its touch.
G20 an exit cut silences the cut tracks' sends for its length (`"tails": true` keeps them).

Every test renders a few bars of a tiny project (no bank instruments, no stem cache).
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
os.environ["SPECTRE_STEM_CACHE"] = "0"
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
