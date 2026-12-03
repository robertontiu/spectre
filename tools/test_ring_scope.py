"""ring.tone's scope by step (engine/checks/audio.py ring_tracks): at palette and mix it hears the whole premaster; at
groove only the rhythm voices (the kit and the bass), the sum of their stems (listen --ring --tracks). On 031 the
chord instruments' G4 and B4 failed Groove once Form had put them in every section, though no rhythm voice rang.

The first tests fake the listen (they need no audio stack); the last renders a tiny project where a held organ rings
over a kick and a moving bass, and runs the real listen: groove passes, mix fails (skipped without librosa, which
`listen --ring` needs). The organ's ring is a resonance (a narrow EQ boost on its 4th partial, A6), not the note it
holds: a tone the written notes explain (the held A4) is reported, not flagged (G5).
Run: python3 -m pytest -q tools/test_ring_scope.py"""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import checks as CK  # noqa: E402,F401  (registers every check)
from checks import audio as AU  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402

os.environ["SPECTRE_CHECKS_NO_WAIT"] = "1"


def _project(bars=24):
    """A kick on the quarters, a bass moving every half bar (no note held), and an organ holding A4 all through with a
    resonance on its 4th partial (A6, 1760 Hz: no written note's first three harmonics reach it)."""
    bass = " ".join(f"{i * 8}:{n}:6" for i, n in zip(range(bars * 2), ["A1", "C2", "D2", "E2", "G1", "F2"] * bars))
    return {"title": "ring-scope", "bpm": 120, "seed": 3, "seeds": "per-track",
            "tracks": {"kick": {"inst": {"type": "kick"}, "role": "kick"},
                       "bass": {"inst": {"type": "bass"}, "role": "bass"},
                       "organ": {"inst": {"type": "organ"}, "role": "organ",
                                 "fx": [{"type": "eq", "hz": 1760, "gain_db": 24, "q": 30}]}},
            "patterns": {"beat": {"bars": bars, "kick": "X...X...X...X..." * bars},
                         "low": {"bars": bars, "bass": bass},
                         "hold": {"bars": bars, "organ": " ".join(f"{i * 64}:A4:64" for i in range(bars // 4))}},
            "arrangement": [{"name": "verse", "bars": bars, "play": ["beat", "low", "hold"]}]}


def _session(sdir, P):
    """A session folder with P's layers and one render of them (wav, premaster, meta, project). -> Ctx factory."""
    import soundfile as sf
    import studio as ST
    wf = W.load("hiphop")
    L = LY.split(P, bass=wf["bass"], tempo_layer=W.tempo_layer(wf))[0]
    LY.write_layers(str(sdir / "project"), L)
    merged = LY.merge(L, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])[0]
    rd = sdir / "renders"
    rd.mkdir(parents=True)
    mix, meta = ST.render(json.loads(json.dumps(merged)), quiet=True)
    pre = meta.pop("_premaster")
    meta.pop("bank", None)
    (rd / "v001.project.json").write_text(json.dumps(merged))
    sf.write(str(rd / "v001.wav"), mix.T, 44100, subtype="PCM_16")
    sf.write(str(rd / "v001.premaster.wav"), pre.T, 44100, subtype="FLOAT")
    (rd / "v001.meta.json").write_text(json.dumps(meta, default=float))
    return lambda step: Ctx(str(sdir), unit=step, steps=[step], genre="hiphop", wf=wf)


class _FakeListen(Ctx):
    """The project's layers, a render on disk, and listen runs recorded (with their arguments), not run."""
    def __init__(self, tmp_path, step):
        wf = W.load("hiphop")
        L = LY.split(_project(), bass=wf["bass"], tempo_layer=W.tempo_layer(wf))[0]
        super().__init__(None, unit=step, steps=[step], layers=L, genre="hiphop", wf=wf)
        self.c["render"] = {"ver": "v001", "wav": str(tmp_path / "v001.wav"),
                            "premaster": str(tmp_path / "v001.premaster.wav")}
        open(self.c["render"]["premaster"], "w").close()
        self.calls = []

    def listen(self, mode, wav=None, extra=()):
        self.calls.append((mode, wav, tuple(extra)))
        return {"ride": {"ring": [{"hz": 440.0, "note": "A4", "excess_db": 2.0, "span": "3/3 8-bar blocks",
                                   "flag": "--tracks" not in extra}]}}


def test_rhythm_voices_are_the_kit_and_the_bass(tmp_path):
    c = _FakeListen(tmp_path, "groove")
    assert AU.rhythm_tracks(c) == ["kick", "bass"]
    assert AU.ring_tracks(c, "groove") == ["kick", "bass"]
    assert AU.ring_tracks(c, "mix") is None and AU.ring_tracks(c, "palette") is None


def test_groove_hears_the_rhythm_stems_mix_and_palette_the_premaster(tmp_path):
    chk = RG.get("ring.tone")
    for step in ("palette", "mix"):
        c = _FakeListen(tmp_path, step)
        r = chk.fn(c, step, {})
        assert c.calls == [("ring", c.render["premaster"], ())], c.calls
        assert r["fail"] and "premaster" in r["note"], r
    c = _FakeListen(tmp_path, "groove")
    r = chk.fn(c, "groove", {})
    assert c.calls == [("ring", c.render["premaster"], ("--tracks", "kick,bass"))], c.calls
    assert not r["fail"] and "rhythm voices" in r["note"] and "kick, bass" in r["note"], r


def test_groove_without_a_rhythm_voice_is_not_applicable(tmp_path):
    c = _FakeListen(tmp_path, "groove")
    c.c["roles"] = {"kick": "organ", "bass": "organ", "organ": "organ"}   # nothing a rhythm voice
    c.tracks["kick"]["inst"] = {"type": "organ"}
    c.tracks["bass"]["inst"] = {"type": "organ"}
    assert AU.rhythm_tracks(c) == []
    r = RG.get("ring.tone").fn(c, "groove", {})
    assert "no rhythm voice" in (r.get("na") or ""), r
    assert c.calls == []


def test_prefetch_follows_the_step(tmp_path):
    """The unit run's prefetch starts the listen the check will read at its step: the rhythm stems at groove, the
    premaster at mix; palette and mix share one run."""
    sdir = tmp_path / "s"
    mk = _session(sdir, _project(bars=8))
    c = mk("groove")
    g, m, p = (CK.PREFETCH["ring"](c, s) for s in ("groove", "mix", "palette"))
    assert g[0] != m[0] and m[0] == p[0]
    assert "trackskick,bass" in g[0] and g[0].endswith("done.json")
    runs, later = CK._prefetch_plan(c, [("ring.tone", "palette"), ("ring.tone", "mix")], True)
    assert len(runs) == 1 and later == {"ring.tone"}


def test_long_track_list_tag_is_a_digest(tmp_path):
    sdir = tmp_path / "s"
    mk = _session(sdir, _project(bars=8))
    c = mk("groove")
    tag = c.listen_job("ring", wav=c.render["premaster"], extra=("--tracks", ",".join(f"track{i}" for i in range(40))))[0]
    assert len(tag) < 64 and tag.startswith("ring_premaster_wav"), tag


def test_organ_ring_fails_mix_not_groove(tmp_path, monkeypatch):
    pytest.importorskip("librosa")
    monkeypatch.setenv("SPECTRE_STEM_CACHE", "0")
    mk = _session(tmp_path / "s", _project())
    chk = RG.get("ring.tone")
    mix = chk.fn(mk("mix"), "mix", {})
    assert mix["fail"] and any("A6" in x for x in mix["items"]), mix
    gr = chk.fn(mk("groove"), "groove", {})
    assert not gr.get("fail") and gr["value"] == 0, gr
    assert "rhythm voices' stems (kick, bass)" in gr["note"], gr
    ride = json.load(open(next((tmp_path / "s" / ".v2" / "checks" / "v001").glob("ring_*tracks*/ride.json"))))
    assert ride["ring_tracks"] == ["kick", "bass"]


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-q"]))
