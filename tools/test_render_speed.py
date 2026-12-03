"""Render speed-ups that must leave the audio exactly as it was (2026-12-02): tracks rendered on worker processes,
the stem cache reusing every track on a mix change (a fader, a sampler track, the ears' hooks, a bus), and section
renders (`studio.py render --section`).

Every comparison is sample for sample (or below -90 dBFS for a section against the same span of the full render)."""
import copy
import json
import os
import subprocess
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

import stemcache as SC  # noqa: E402
import studio as ST  # noqa: E402


def _project():
    """A small per-track-seed project: drums with two crashes sharing one wash (carried state: the second must be
    rendered in order), a ride, synths, a sampler playing another track, a bus, a named return, sections."""
    with open(os.path.join(ROOT, "examples", "engine-test.json")) as f:
        P = json.load(f)
    P["seeds"] = "per-track"
    P["arrangement"][2]["bars"] = 8  # shorter: the tests render it often
    T = P["tracks"]
    T["ride"] = {"inst": {"type": "kitride"}, "bus": "kit", "sends": {"room": 0.2}}
    T["crashA"] = {"inst": {"type": "kitcrash"}, "bus": "kit", "pan": -0.3}
    T["crashB"] = {"inst": {"type": "kitcrash"}, "bus": "kit", "pan": 0.3, "level_db": -2}
    T["chop"] = {"inst": {"type": "sampler", "source": "keys", "from_bar": 5, "bars": 1, "mode": "slice", "slices": 8,
                          "root": "C3"}, "gain_db": -6}
    T["kick"] = {"role": "kick", "bus": "kit",
                 "layers": [{"name": "sub", "inst": {"type": "kicksub", "note": "F1", "tail": 0.1}, "role": "kick"},
                            {"name": "click", "inst": {"type": "kickclick", "tone": 3000}, "role": "kick"}]}
    for n in ("snare", "hat"):
        T[n]["bus"] = "kit"
    P["buses"] = {"kit": {"fx": [{"type": "comp", "threshold_db": -14, "ratio": 3}, {"type": "sat", "drive": 0.3}]}}
    P["mix"] = dict(P.get("mix") or {}, returns={"room": {"type": "reverb", "size": 0.4, "return_db": -8}})
    for pat in P["patterns"].values():
        if "kick" in pat:
            pat["ride"] = "x.x.x.x.x.x.x.x."[:len(pat["kick"])] if len(pat["kick"]) == 16 else None
            pat["crashA"] = "X" + "." * (len(pat["kick"]) - 1)
            pat["crashB"] = "." * 8 + "X" + "." * (len(pat["kick"]) - 9)
            if pat["ride"] is None:
                del pat["ride"]
    P["patterns"]["chops"] = {"bars": 1, "chop": "0:C3:2 2:D3:1 4:C3:2 6:F3:2 8:G3:2 12:A3:2"}
    P["arrangement"][1]["play"] = P["arrangement"][1]["play"] + ["chops"]
    return P


@pytest.fixture
def workers(monkeypatch):
    def set_(n):
        monkeypatch.setenv("SPECTRE_RENDER_WORKERS", str(n))
    return set_


def _render(P, **kw):
    mix, meta = ST.render(copy.deepcopy(P), quiet=True, **kw)
    return mix, meta


def _same(a, b):
    assert a.shape == b.shape
    assert np.array_equal(a, b), float(np.max(np.abs(a - b)))


def test_parallel_equals_serial(workers, capfd):
    P = _project()
    workers(1)
    serial, m1 = _render(P)
    workers(3)
    par, m2 = _render(P)
    _same(serial, par)
    _same(m1["_premaster"] if "_premaster" in m1 else serial, m2["_premaster"] if "_premaster" in m2 else par)


def test_parallel_redoes_a_track_that_reads_carried_state(workers, monkeypatch):
    """crashB plays the wash crashA filled: a worker renders it from a fresh state, the parent renders it again."""
    P = _project()
    workers(3)
    seen = []
    orig = ST._ParTracks.close

    def close(self):
        seen.append(list(self.redone))
        orig(self)
    monkeypatch.setattr(ST._ParTracks, "close", close)
    _render(P)
    assert seen and "crashB" in seen[0], seen


def test_parallel_window_equals_serial(workers):
    P = _project()
    workers(1)
    a, _ = _render(P, window=(10.0, 16.0))
    workers(3)
    b, _ = _render(P, window=(10.0, 16.0))
    _same(a, b)


def test_cache_reuses_every_track_on_a_mix_change(workers, tmp_path):
    P = _project()
    workers(1)
    fresh, _ = _render(P)
    C = SC.StemCache(str(tmp_path), min_sec=0)
    cached1, _ = _render(P, cache=C)
    _same(fresh, cached1)
    # a fader on one track, a sampler track's send, the bus and a return: every track is read back
    Q = copy.deepcopy(P)
    Q["tracks"]["bells"]["level_db"] = -3.5  # (the sampler plays keys: a fader there is in its sound)
    Q["tracks"]["chop"]["send_reverb"] = 0.2
    Q["buses"]["kit"]["gain_db"] = -1
    Q["mix"]["returns"]["room"]["return_db"] = -10
    fresh2, _ = _render(Q)
    C2 = SC.StemCache(str(tmp_path), min_sec=0)
    cached2, _ = _render(Q, cache=C2)
    _same(fresh2, cached2)
    tracks = [h for h in C2.misses if h[0] == "track"]
    assert not tracks, C2.misses
    assert ("track", "chop") in C2.hits and ("track", "bells") in C2.hits, C2.hits


def test_cache_parallel_matches_and_reuses(workers, tmp_path):
    P = _project()
    workers(1)
    fresh, _ = _render(P)
    workers(3)
    C = SC.StemCache(str(tmp_path), min_sec=0)
    a, _ = _render(P, cache=C)
    C2 = SC.StemCache(str(tmp_path), min_sec=0)
    b, _ = _render(P, cache=C2)
    _same(fresh, a)
    _same(fresh, b)
    assert not [h for h in C2.misses if h[0] == "track"], C2.misses


def test_sampler_key_follows_its_source(workers, tmp_path):
    """A change to the sampled track renders the sampler track again."""
    P = _project()
    workers(1)
    C = SC.StemCache(str(tmp_path), min_sec=0)
    _render(P, cache=C)
    Q = copy.deepcopy(P)
    Q["tracks"]["keys"]["inst"]["bright"] = 0.3
    C2 = SC.StemCache(str(tmp_path), min_sec=0)
    b, _ = _render(Q, cache=C2)
    assert ("track", "chop") in C2.misses, C2.misses
    fresh, _ = _render(Q)
    _same(fresh, b)


def test_hooks_replayed_from_cache(workers, tmp_path):
    P = _project()
    workers(1)

    def run(cache):
        got = []
        _render(P, cache=cache, quick_master=False, dry_hook=lambda n, x: got.append(("dry", n, x.copy())),
                layer_hook=lambda n, ln, role, x: got.append(("layer", n, ln, role, x.copy())))
        return got
    a = run(None)
    assert any(g[0] == "layer" for g in a) and any(g[0] == "dry" for g in a)
    C = SC.StemCache(str(tmp_path), min_sec=0)
    b = run(C)  # filled: the hooks hear the render
    C2 = SC.StemCache(str(tmp_path), min_sec=0)
    c = run(C2)  # read back: the hooks hear the stored signals
    assert not [h for h in C2.misses if h[0] == "track"], C2.misses
    workers(3)
    d = run(SC.StemCache(str(tmp_path / "par"), min_sec=0))  # on workers: their calls, in track order
    for other in (b, c, d):
        assert [g[:-1] for g in a] == [g[:-1] for g in other]
        for g, h in zip(a, other):
            _same(g[-1], h[-1])


def _sec_span(meta, names):
    S = {s["name"]: s for s in meta["sections"]}
    return S[names[0]]["start"], S[names[-1]]["end"]


def test_section_render_nulls_against_full(workers):
    P = _project()
    workers(1)
    full, fm = _render(P, quick_master=False)
    names = ["verse1"]
    sec, sm = ST.render(copy.deepcopy(P), quiet=True, quick_master=False, section=names)
    t0, t1 = _sec_span(fm, names)
    a = int(round(t0 * ST.SR))
    ref = fm["_premaster"][:, a:a + sec.shape[1]] if "_premaster" in fm else full[:, a:a + sec.shape[1]]
    out = sm["_premaster"] if "_premaster" in sm else sec
    assert sm["section_render"]["sections"] == names
    assert abs(sm["section_render"]["span"][0] - t0) < 1e-9
    diff = float(np.max(np.abs(out - ref)))
    assert 20 * np.log10(max(diff, 1e-12)) < -90, diff


def test_section_files_never_the_latest(tmp_path, workers):
    """A section render's files: vNNN.sec-<names>, latest.json untouched, the checks' render listing skips them."""
    P = _project()
    proj = tmp_path / "s"
    (proj / "renders").mkdir(parents=True)
    with open(proj / "project.json", "w") as f:
        json.dump(P, f)
    env = dict(os.environ, SPECTRE_RENDER_WORKERS="2", SPECTRE_STEM_CACHE="0", BEAT_DIR=str(proj))
    r = subprocess.run([sys.executable, os.path.join(ROOT, "engine", "studio.py"), "render", str(proj / "project.json"),
                        "--section", "hook1"], env=env, capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stderr[-2000:]
    files = sorted(os.listdir(proj / "renders"))
    assert any(f.startswith("v001.sec-hook1") and f.endswith(".wav") for f in files), files
    assert "latest.json" not in files, files
    meta = json.load(open(proj / "renders" / "v001.sec-hook1.meta.json"))
    assert meta["section_render"]["sections"] == ["hook1"]
    import glob
    assert not glob.glob(str(proj / "renders" / "v[0-9][0-9][0-9].project.json"))


def test_patched_render_path_stays_serial(monkeypatch):
    """A caller that wraps the render path in-process (mix.aliasing's stage capture) must get a serial render: a
    forked worker's wrapper records into the worker's memory, never the caller's."""
    import instruments as I
    monkeypatch.setenv("SPECTRE_RENDER_WORKERS", "4")
    assert ST.render_workers(8) == 4
    orig = ST.apply_fx
    monkeypatch.setattr(ST, "apply_fx", lambda *a, **k: orig(*a, **k))
    assert ST.render_workers(8) == 1
    monkeypatch.setattr(ST, "apply_fx", orig)
    assert ST.render_workers(8) == 4
    monkeypatch.setitem(I.POST, "eguitar", lambda p, x: x)
    assert ST.render_workers(8) == 1


def test_disk_floor_eviction_is_reported(tmp_path):
    """A disk below the free floor (another cache or session filled it) makes evict() delete what the render just
    stored; the summary must say so, not show a silent "0 reused" on the next render (030 benchmark, 2026-12-03)."""
    C = SC.StemCache(str(tmp_path), min_sec=0, min_free_gb=1e9)  # a floor no disk meets
    C.put("ab" + "0" * 62, {"x": np.zeros(1000, np.float32)}, {"k": 1})
    assert C.evict() > 0 and C.floor_short
    assert "free floor" in C.summary() and "SPECTRE_STEM_CACHE_MIN_FREE_GB" in C.summary()
    ok = SC.StemCache(str(tmp_path), min_sec=0, min_free_gb=0)
    ok.put("ab" + "1" * 62, {"x": np.zeros(1000, np.float32)}, {"k": 1})
    ok.evict()
    assert not ok.floor_short and "free floor" not in ok.summary()
