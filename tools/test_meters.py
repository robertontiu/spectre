"""The meters (engine/meters.py, 2026-12-02): the step agents' hand measurements as listen flags. Each must read what
the check or ear it stands for reads: --levels the lead against the rest as mix.lead_level (checks/audio.py k_power,
gated_lufs), --ring-at the grid and quantities of listen --ring (tension.run_ring), --contour what mix.section_contour
compares (checks/audio.py _contour), --peak-bars the premaster's sample peaks. Kept per render: a second run reads the
result back from the session's .v2/checks/memo/meters/ and returns what a fresh run (SPECTRE_CHECK_CACHE=0) does.
Run: python3 tools/test_meters.py (or pytest)"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

import numpy as np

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


def listen(wav, out, *args, cache=True):
    os.makedirs(out, exist_ok=True)
    env = dict(os.environ, BEAT_DIR=out, SPECTRE_STEM_CACHE="0", SPECTRE_CHECK_CACHE="1" if cache else "0")
    r = subprocess.run([sys.executable, os.path.join(REPO, "engine", "studio.py"), "listen", "--wav", wav, *args],
                       env=env, cwd=out, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]
    return json.load(open(os.path.join(out, "meters.json"))), "read back" in r.stdout


def test_meters_read_what_their_checks_read_and_are_kept_per_render():
    import soundfile as sf
    import librosa
    import meters as MT
    import tension as TN
    from checks.audio import _contour, gated_lufs
    import seams as SM
    d = tempfile.mkdtemp(prefix="meters-")
    try:
        sdir = os.path.join(d, "sess")
        os.makedirs(os.path.join(sdir, ".v2"))
        P = project()
        wav = write_render(sdir, P, 1)
        P2 = project()
        P2["tracks"]["keys"]["gain_db"] = P2["tracks"]["keys"].get("gain_db", 0) - 6
        wav2 = write_render(sdir, P2, 2)
        meta = json.load(open(wav.replace(".wav", ".meta.json")))
        o = lambda n: os.path.join(d, n)  # noqa: E731

        # --levels: each signal's gated loudness from k_rms, and the lead against the rest as mix.lead_level
        lv, _ = listen(wav, o("lv"), "--levels", "--lead", "bells", cache=False)
        L, hop = lv["levels"], meta.get("rms_hop", 0.05)
        kr = meta["k_rms"]
        for lb, t0, t1 in L["spans"]:
            s = next(x for x in meta["sections"] if x["name"] == lb)
            want = gated_lufs(np.asarray(kr["tracks"]["keys"], float) ** 2, hop, s["start"], s["end"])
            assert L["lufs"]["keys"][lb] == (None if want is None else round(want, 1))
        rest = sum(np.asarray(v, float) ** 2 for n, v in kr["tracks"].items() if n != "bells")
        rest = rest + sum((np.asarray(v, float) ** 2 for v in (kr.get("returns") or {}).values()), 0)
        lead = np.asarray(kr["tracks"]["bells"], float) ** 2
        assert not kr.get("buses"), "the test project has no bus; a bus would change the sum above"
        for s in meta["sections"]:
            x, y = gated_lufs(lead, hop, s["start"], s["end"]), gated_lufs(rest, hop, s["start"], s["end"])
            if x is not None and y is not None:
                assert L["lead_vs_rest"][s["name"]]["diff"] == round(x - y, 1), s["name"]

        # --ring-at: run_ring's grid and quantities, at the bins of its own rows
        T = types.SimpleNamespace(mono=librosa.resample(SM.load_audio(wav.replace(".wav", ".premaster.wav"))
                                                        .mean(0).astype(np.float32), orig_sr=SM.SR, target_sr=TN.FSR),
                                  edges=SM.bar_edges(meta), events={}, project=None)
        T.nb = len(T.edges) - 1
        rg = TN.run_ring(T, stems_render=False)
        ks = [int(np.argmax(rg["share"]))] + [r["k"] for r in rg["rows"][:3]]
        hz = ",".join(f"{rg['lf'][k]:.4f}" for k in ks)
        ra, _ = listen(wav, o("ra"), "--ring-at", hz, cache=False)
        for k, row in zip(ks, ra["ring_at"]["rows"]):
            t = row["track"]
            assert t["share"] == round(float(rg["share"][k]), 2)
            assert t["prominence_db"] == round(float(np.median(rg["prom"][k, rg["sounding"]])), 1)
            mine = next((r for r in rg["rows"] if r["k"] == k), None)
            if mine:
                assert (t["excess_db"], t["rel_mix_dba"]) == (mine["excess_db"], mine["rel_mix_dba"])
        assert set(ra["ring_at"]["rows"][0]["sections"]) == {s["name"] for s in meta["sections"]}

        # --contour: against itself nothing; against another render what _contour gives on both premasters
        same, _ = listen(wav, o("c0"), "--contour", "--against", "v001", cache=False)
        assert all(r["diff"] in (0, None) for r in same["contour"]["sections"])
        ct, _ = listen(wav, o("c1"), "--contour", "--against", "v002", cache=False)
        sp = [(s["name"], s["start"], s["end"]) for s in meta["sections"]]
        x = _contour(SM.load_audio(wav.replace(".wav", ".premaster.wav")), sp)
        y = _contour(SM.load_audio(wav2.replace(".wav", ".premaster.wav")), sp)
        for r in ct["contour"]["sections"]:
            if r["section"] in x and r["section"] in y:
                assert r["diff"] == round(x[r["section"]] - y[r["section"]], 2)

        # --peak-bars: the premaster's highest sample peak is the first row
        pb, _ = listen(wav, o("pb"), "--peak-bars", "3", cache=False)
        pre, _ = sf.read(wav.replace(".wav", ".premaster.wav"), always_2d=True, dtype="float32")
        assert pb["peak_bars"]["bars"][0]["dbfs"] == round(float(20 * np.log10(np.abs(pre).max())), 2)
        assert len(pb["peak_bars"]["bars"]) == 3 and pb["peak_bars"]["file"] == "v001.premaster.wav"

        # kept per render: a second run reads back, and returns what the fresh one does
        args = ("--levels", "--lead", "bells", "--peak-bars", "3", "--contour", "--against", "v002", "--ring-at", hz)
        fresh, _ = listen(wav, o("f"), *args, cache=False)
        assert not os.path.isdir(os.path.join(sdir, ".v2", "checks", "memo", "meters")), "stored with the memo off"
        cold, h0 = listen(wav, o("m0"), *args)
        warm, h1 = listen(wav, o("m1"), *args)
        assert (h0, h1) == (False, True) and cold == fresh and warm == fresh
        other, h2 = listen(wav, o("m2"), "--levels", "--lead", "bells", "--per-bar")
        assert not h2 and other["levels"]["per_bar"] and len(other["levels"]["spans"]) == len(MT.bar_edges(meta)) - 1
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    test_meters_read_what_their_checks_read_and_are_kept_per_render()
    print("ok")
