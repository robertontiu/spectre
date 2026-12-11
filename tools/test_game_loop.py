"""Game loops (engine/gameloop.py, tools/game_loop.py, the check master.loop_seam):
  - the seam measurement passes a loop built cyclically and fails a wrap with a click, and a one-shot render cut
    without its tails (the start lacks the end's tails, the end's tails are cut off);
  - the splice gains keep the power for identical and unrelated ends;
  - loop_project doubles the body, renames cycle 2, refuses reserved names and unknown sections; a declared
    non-4/4 metre is refused;
  - studio.render(keep=...) renders the whole mix when every track is kept, and the layer renders sum to the full
    premaster;
  - the check reads an export, passes a good one, fails a bad one and a missing one;
  - end to end on a small project: the loop's length is the musical length in samples, the seam passes, the Ogg is
    sample-exact, the stems have the loop's length;
  - the Ogg lag is measured from a stem's first sound: a stem silent for its first 10 s (a late melody) reads
    lag 0, not the search edge.
Run: python3 tools/test_game_loop.py [--quick: without the renders] (or pytest)"""
import copy
import json
import os
import shutil
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
import gameloop as GL  # noqa: E402

SR = GL.SR
BPM = 120
BARS = 8
BAR = int(240 / BPM * SR)
L = BAR * BARS


def _note(n, f, decay, amp):
    t = np.arange(n) / SR
    return amp * np.exp(-t / decay) * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t))


def music(cyclic=True, seed=1):
    """A bar of four beats repeated: a kick-like thump per beat, a long chord on each downbeat (3 s decay, longer
    than a bar), quiet noise. cyclic=True wraps every tail around the end (a true loop); False drops what rings past
    the end and starts from silence (a one-shot render cut naively)."""
    rng = np.random.default_rng(seed)
    y = np.zeros(L + 8 * SR)
    beat = BAR // 4
    for b in range(BARS):
        for k in range(4):
            p = b * BAR + k * beat
            y[p:p + SR // 4] += _note(SR // 4, 55, 0.05, 0.5)
        p = b * BAR
        for f in (220, 277.18, 329.63):
            y[p:p + 6 * SR] += _note(6 * SR, f, 3.0, 0.08)
    y = np.pad(y, (0, max(0, 3 * L - len(y))))
    out = y[:L].copy()
    if cyclic:
        out += y[L:2 * L] + y[2 * L:3 * L]
    out += 0.002 * rng.standard_normal(L)
    return np.stack([out, out * 0.95])


def bars():
    return [b * BAR for b in range(BARS)]


def test_seam_good():
    s = GL.seam_report(music(), bars())
    assert s["ok"], s


def test_seam_click():
    y = music()
    t = np.arange(L) / SR
    y = y + 0.2 * np.sin(2 * np.pi * 61.7 * t)  # 61.7 Hz does not fit the loop: the wrap jumps
    s = GL.seam_report(y, bars())
    assert not s["ok"] and any(f.startswith("click") for f in s["failures"]), s


def test_seam_cut_tails():
    s = GL.seam_report(music(cyclic=False), bars())
    assert not s["ok"], s


def test_seam_step():
    y = music()
    y[:, L - BAR // 2:] *= 0.3  # the last half bar drops away: a loudness step at the wrap
    s = GL.seam_report(y, bars())
    assert not s["ok"], s


def test_splice_gains():
    a = np.random.default_rng(2).standard_normal((2, 2000))
    wa, wb, rho = GL.splice_gains(a, a, 2000)
    assert rho > 0.999 and np.allclose(wa + wb, 1, atol=1e-3)
    b = np.random.default_rng(3).standard_normal((2, 2000))
    wa, wb, rho = GL.splice_gains(a, b, 2000)
    assert rho < 0.1 and np.allclose(wa ** 2 + wb ** 2 + 2 * rho * wa * wb, 1, atol=1e-6)
    x = np.random.default_rng(4).standard_normal((2, 10000))
    seg = GL.splice(x, 3000, 5000, wa, wb)
    assert seg.shape == (2, 5000) and np.allclose(seg[:, -1], wa[-1] * x[:, 7999] + wb[-1] * x[:, 2999])


def small_project():
    P = json.load(open(os.path.join(REPO, "examples", "engine-test.json")))
    P["arrangement"] = [dict(s, bars=2) for s in P["arrangement"][:2]]
    P["bpm"] = 105
    P["seeds"] = "per-track"
    return P


def test_loop_project():
    P = small_project()
    P["arrangement"].insert(0, dict(P["arrangement"][1], name="pre", bars=1))
    P2, info = GL.loop_project(P, loop_from=P["arrangement"][1]["name"])
    names = [s["name"] for s in P2["arrangement"]]
    body = [s["name"] for s in P["arrangement"][1:]]
    assert names == ["pre"] + body + [n + GL.CYCLE_SUFFIX for n in body], names
    assert info["intro_bars"] == 1 and info["body_bars"] == 4
    for bad in ("nope",):
        try:
            GL.loop_project(P, loop_from=bad)
            raise AssertionError("an unknown loop_from passed")
        except GL.LoopError:
            pass
    Q = copy.deepcopy(P)
    Q["arrangement"][1]["name"] = "a" + GL.CYCLE_SUFFIX
    try:
        GL.loop_project(Q)
        raise AssertionError("a reserved section name passed")
    except GL.LoopError:
        pass
    assert GL.project_metre({"form": {"marks": {"metre": "3/4"}}})
    assert GL.project_metre({"form": {"marks": {"metre": "4/4"}}}) is None


def _write_export(d, y, bar_starts, ogg_exact=True):
    os.makedirs(d, exist_ok=True)
    GL.write_wav(os.path.join(d, "loop.wav"), y)
    J = {"length_samples": y.shape[1], "musical_length_seconds": y.shape[1] / SR, "bar_starts": bar_starts,
         "files": {"loop.ogg": {"exact_length": ogg_exact, "decoded_samples": y.shape[1], "lag_samples": 0}}}
    json.dump(J, open(os.path.join(d, "loop.json"), "w"))


def test_check():
    from checks import genre_loopseam as LS
    from checks import config as CF  # noqa: F401
    p = dict(GL.SEAM_DEFAULTS)
    tmp = tempfile.mkdtemp(prefix="gameloop-check-")
    try:
        class Ctx:
            sdir = tmp
            render = {"ver": "v001"}

            def dep(self, *a):
                pass
        d = os.path.join(tmp, "exports", "loop", "v001")
        r = LS.loop_seam(Ctx(), "master", p)
        assert r["fail"] and "run tools/game_loop.py" in r["note"], r
        _write_export(d, music(), bars())
        r = LS.loop_seam(Ctx(), "master", p)
        assert not r["fail"], r
        _write_export(d, music(cyclic=False), bars())
        assert LS.loop_seam(Ctx(), "master", p)["fail"]
        _write_export(d, music(), bars(), ogg_exact=False)
        assert LS.loop_seam(Ctx(), "master", p)["fail"]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_keep():
    import studio as ST
    P = small_project()
    full, _ = GL.render_premaster(P)
    tracks = list(P["tracks"])
    allk, _ = GL.render_premaster(P, keep=set(tracks) | {"(fx)"})
    assert np.array_equal(full, allk), "keep=every track changed the render"
    lm = GL.layer_tracks(P, {"a": tracks[: len(tracks) // 2]})
    tot = sum(GL.render_premaster(P, keep=set(m))[0] for m in lm.values())
    err = 10 * np.log10(np.mean((tot - full) ** 2) / np.mean(full ** 2) + 1e-30)
    assert err < -90, f"layer renders sum to the premaster within {err:.1f} dB"
    assert ST is not None


def test_end_to_end():
    P = small_project()
    tmp = tempfile.mkdtemp(prefix="gameloop-e2e-")
    try:
        lay = {"drums": [t for t in P["tracks"] if t in ("kick", "snare", "clap", "hat", "ohat")]}
        J = GL.export(P, tmp, release={"genre": "trap"}, layers=lay, cache=False, log=lambda *a: None)
        want = int(round(4 * 240 / P["bpm"] * SR))
        assert J["length_samples"] == want, (J["length_samples"], want)
        assert J["bar_samples"] == want // 4
        assert J["seam"]["ok"], J["seam"]
        assert J["files"]["loop.ogg"]["exact_length"] and J["files"]["loop.ogg"]["lag_samples"] == 0
        import soundfile as sf
        for f in ("loop.wav", "stem_drums.wav", "stem_other.wav", "loop.ogg", "loop.m4a", "stem_drums.ogg"):
            assert os.path.exists(os.path.join(tmp, f)), f
        for f in ("loop.wav", "stem_drums.wav", "stem_other.wav"):
            info = sf.info(os.path.join(tmp, f))
            assert info.frames == want and info.samplerate == SR and info.subtype == "PCM_24", (f, info)
        assert J["stems"]["render_linearity_db"] < -90
        assert J["stems"]["sum_vs_loop"]["untrimmed_loudness_lu"] < 1.0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_lag_late_entry():
    rng = np.random.default_rng(3)
    ref = np.zeros((2, 40 * SR))
    ref[:, 20 * SR:] = rng.standard_normal((2, 20 * SR)) * 0.1
    assert GL._lag(ref, ref.copy()) == 0, "silent first 10 s: lag must be 0"
    late = np.concatenate([np.zeros((2, 100)), ref[:, :-100]], axis=1)
    assert GL._lag(ref, late) == 100, "a 100-sample delay after a silent start is found"


def _window_premaster(cut_db, bump_db, dur=16, seed=5, target="gameloop_ref"):
    """A tone complex on `target` (12 partials per third octave), its 2-5 kHz third octaves `cut_db` under the curve and
    its 630-800 Hz ones `bump_db` over it, with a slow swell (as tools/test_checks.py _window_premaster)."""
    import master as MA
    n = dur * SR
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    body = np.zeros(n)
    for f, g in zip(MA.THIRD, MA.target_curve(MA.THIRD, target)):
        if f < 30 or f > 14000:
            continue
        d = (-cut_db if 2000 <= f <= 5000 else 0) + (bump_db if 600 <= f <= 850 else 0)
        a = 10 ** ((g + d) / 20) / np.sqrt(12)
        for fr in f * 2 ** rng.uniform(-1 / 6, 1 / 6, 12):
            body += a * np.sin(2 * np.pi * fr * t + rng.uniform(0, 6.3))
    x = body * (1 + 0.5 * np.sin(2 * np.pi * 0.25 * t))
    x = x / np.abs(x).max() * 0.3
    return np.stack([x, x * 0.9])


def test_master_leaves_the_sfx_window():
    """032 retro G7: mix.game_loop.R2 lets the premaster sit up to 6 dB under the target at 2-5 kHz (room for the
    effects); the master's closed loop boosted it back, up to its +4 dB limit (v021 4 kHz +4.0). The genre's master
    setting no_boost_hz (engine/genres.json) keeps the EQ from boosting there; it is R2's window. A premaster 4 dB
    under the target at 2-5 kHz (630-800 Hz 6 dB over it, as 032) masters with no boost in the window and no band at
    its limit."""
    import master as MA
    G = MA.load_genres()["game_loop"]["master"]
    cfg = json.load(open(os.path.join(REPO, "engine", "genres", "game_loop", "checks.json")))
    td = cfg["checks"]["spectrum.target_dev"][1]
    assert G["no_boost_hz"] == td["window_hz"], (G["no_boost_hz"], td["window_hz"])  # agreed with mix.md R2
    g, s = MA.resolve_settings("game_loop", strand="folk_orchestral")
    t = MA.trial(_window_premaster(4, 6), g, "folk_orchestral")
    lo, hi = s["no_boost_hz"]
    win = {k: v for k, v in t["eq_db"].items() if lo <= float(k) <= hi}
    assert all(v <= 0 for v in win.values()), t["eq_db"]
    assert not t["eq_at_limit"], t["eq_db"]
    assert t["settings"]["no_boost_hz"] == [lo, hi]
    # the master step's top-end reading (spectrum.target_dev master_top) does not count the window's deficit
    from checks import audio as AU

    class C:
        genre_cfg = {"master": G}

        def master_report(self):
            return {"top_end_max_abs_dev_db": 4.1, "settings": {"no_boost_hz": [lo, hi]},
                    "top_end": {"1000": 0.3, "2500": -3.9, "4000": -4.1, "8000": 1.0}}
    from checks import music as MU
    saved = MU.release_settings
    MU.release_settings = lambda ctx: ("game_loop", {"target": "gameloop_ref"})  # noqa: E731 (no layers here)
    try:
        r = AU.target_dev(C(), "master", {"master_top": True, "top_db": 2})
    finally:
        MU.release_settings = saved
    assert not r["fail"] and r["value"] == 1.0, r


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            if quick and name in ("test_keep", "test_end_to_end"):
                continue
            try:
                fn()
                print("PASS", name)
            except Exception as e:  # noqa: BLE001
                fails += 1
                print("FAIL", name, repr(e)[:600])
    sys.exit(1 if fails else 0)
