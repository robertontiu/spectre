"""listen --clarity measures once per render (engine/clarity.py "Measured once per render", 2026-12-02): the analysis
of every span but its flags is kept in the session's .v2/checks/memo/clarity/, so a second run on the same render
(another --peaks, the masking view, a check on the snapshot layers, an agent's own listen) reads it back, and what it
writes is what a fresh run writes (SPECTRE_CHECK_CACHE=0), peaks and flags included; a changed project measures
again, and the window method (one span) is kept apart from the full one.
Run: python3 tools/test_clarity_memo.py (or pytest)"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
import studio as ST  # noqa: E402


def project():
    P = json.load(open(os.path.join(REPO, "examples", "engine-test.json")))
    P["arrangement"] = [dict(s, bars=2) for s in P["arrangement"]]
    P["seeds"] = "per-track"
    return P


def write_render(sdir, P, v):
    import soundfile as sf
    r = os.path.join(sdir, "renders")
    os.makedirs(r, exist_ok=True)
    ST.reset_render_state()
    mix, meta = ST.render(copy.deepcopy(P), quiet=True)
    base = os.path.join(r, f"v{v:03d}")
    json.dump(P, open(base + ".project.json", "w"), indent=1)
    sf.write(base + ".wav", mix.T, ST.SR, subtype="PCM_16")
    sf.write(base + ".premaster.wav", meta.pop("_premaster").T, ST.SR, subtype="FLOAT")
    json.dump(meta, open(base + ".meta.json", "w"))
    return base + ".wav"


def listen(wav, out, *extra, cache=True):
    os.makedirs(out, exist_ok=True)
    env = dict(os.environ, BEAT_DIR=out, SPECTRE_STEM_CACHE="0", SPECTRE_CHECK_CACHE="1" if cache else "0")
    r = subprocess.run([sys.executable, os.path.join(REPO, "engine", "studio.py"), "listen", "--wav", wav,
                        "--clarity", *extra], env=env, cwd=out, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(os.path.join(out, "clarity.json")))
    for s in d["sections"]:
        s.pop("seconds")           # timing
    return d, "read back" in r.stdout


def test_clarity_measures_once_per_render_and_returns_what_a_fresh_run_does():
    d = tempfile.mkdtemp(prefix="clarity-memo-")
    try:
        sdir = os.path.join(d, "sess")
        os.makedirs(os.path.join(sdir, ".v2"))
        P = project()
        wav = write_render(sdir, P, 1)
        o = lambda n: os.path.join(d, n)  # noqa: E731
        allv = ("--section", "all")
        fresh, _ = listen(wav, o("fresh"), *allv, cache=False)
        fresh_pk, _ = listen(wav, o("fresh_pk"), *allv, "--peaks", "intro,verse1", cache=False)
        assert fresh != fresh_pk and [s["peak"] for s in fresh_pk["sections"]] == [True, False, True, False, False]
        assert not os.path.isdir(os.path.join(sdir, ".v2", "checks", "memo", "clarity")), "stored with the memo off"
        cold, hit0 = listen(wav, o("cold"), *allv)
        warm, hit1 = listen(wav, o("warm"), *allv)
        warm_pk, hit2 = listen(wav, o("warm_pk"), *allv, "--peaks", "intro,verse1")
        assert (hit0, hit1, hit2) == (False, True, True)
        assert cold == fresh and warm == fresh and warm_pk == fresh_pk
        one, h = listen(wav, o("one"), "--section", "hook1")        # the window method: its own entry
        one_fresh, _ = listen(wav, o("one_fresh"), "--section", "hook1", cache=False)
        assert not h and one == one_fresh and one["method"] == "window"
        assert listen(wav, o("one2"), "--section", "hook1")[1]
        P2 = project()
        P2["tracks"]["keys"]["gain_db"] = P2["tracks"]["keys"].get("gain_db", 0) - 6
        wav2 = write_render(sdir, P2, 2)
        new, h = listen(wav2, o("new"), *allv)
        assert not h and new != warm
        assert new == listen(wav2, o("new_fresh"), *allv, cache=False)[0]
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    test_clarity_measures_once_per_render_and_returns_what_a_fresh_run_does()
    print("ok")
