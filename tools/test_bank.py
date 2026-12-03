#!/usr/bin/env python3
"""Tests of the instrument bank (engine/bank.py, tools/bank_assets.py, tools/librarian.py).

    python3 tools/test_bank.py            # everything (downloads the 44 MB CC0 test instrument once, from GitHub)
    python3 tools/test_bank.py --offline  # skip the end-to-end test that downloads
    python3 tools/test_bank.py --offline --skip-missing-players   # CI: a test whose player is not built is skipped

Run `tools/remix/waitfree.sh render` first (it renders). Everything happens in a temporary bank, staging and cache
($SPECTRE_BANK, $SPECTRE_BANK_STAGING), never in ~/.cache/spectre/bank; the trim, budget, checksum and dead-link tests
use generated instruments served from a local HTTP server and a temporary copy of the catalogue. Needs the players
(sfizz: `engine_assets.py bank players`; FluidSynth: libfluidsynth3). Exit 1 on any failure.
"""
import http.server
import json
import re
import os
import shutil
import socketserver
import struct
import sys
import tempfile
import threading
import time
import traceback

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
sys.path.insert(0, HERE)
TMP = tempfile.mkdtemp(prefix="spectre-banktest-")
os.environ["SPECTRE_BANK"] = os.path.join(TMP, "bank")
os.environ["SPECTRE_BANK_STAGING"] = os.path.join(TMP, "staging")
os.environ["SPECTRE_DRIFT_DIR"] = os.path.join(TMP, "drift")
os.environ["SPECTRE_GENRES_DIR"] = os.path.join(TMP, "genres")
os.environ["NO_PROXY"] = os.environ["no_proxy"] = "127.0.0.1,localhost"
for v in ("SPECTRE_MIRROR_BUCKET",):  # never the real mirror
    os.environ.pop(v, None)
shutil.copytree(os.path.join(REPO, "examples", "bank-test", "genres"), os.environ["SPECTRE_GENRES_DIR"])

import bank as B  # noqa: E402
import bank_assets as BA  # noqa: E402
import engine_assets as EA  # noqa: E402

SR = B.SR
RESULTS = []
SKIP_MISSING = "--skip-missing-players" in sys.argv


class Skip(Exception):
    pass


def needs(player):
    """Skip (only with --skip-missing-players, as in CI) when this player is not installed; otherwise a test fails."""
    if SKIP_MISSING and not {"sfizz": B.find_sfizz, "fluidsynth": B.find_fluidsynth}[player]():
        raise Skip(f"{player} is not installed")


def test(fn):
    t = time.time()
    try:
        fn()
        RESULTS.append((fn.__name__, True, ""))
        print(f"PASS  {fn.__name__} ({time.time() - t:.1f} s)")
    except Skip as e:
        print(f"SKIP  {fn.__name__}: {e}")
    except Exception as e:
        RESULTS.append((fn.__name__, False, str(e)))
        print(f"FAIL  {fn.__name__}: {e}")
        traceback.print_exc()
    return fn


def f0(x, lo=50, hi=5000):
    """The strongest partial's frequency (parabolic interpolation on a 1 s Hann FFT)."""
    x = np.asarray(x, dtype=np.float64)[: SR]
    w = np.hanning(len(x))
    s = np.abs(np.fft.rfft(x * w, 8 * len(x)))
    f = np.fft.rfftfreq(8 * len(x), 1 / SR)
    m = (f > lo) & (f < hi)
    k = np.flatnonzero(m)[np.argmax(s[m])]
    a, b, c = np.log(s[k - 1:k + 2] + 1e-20)
    return f[k] + 0.5 * (a - c) / (a - 2 * b + c) * (f[1] - f[0])


def cents(a, b):
    return 1200 * np.log2(a / b)


# ------------------------------------------------------------------ generated instruments

def sine_wav(path, hz, secs=2.0, sr=SR):
    t = np.arange(int(secs * sr)) / sr
    y = (0.5 * np.sin(2 * np.pi * hz * t) * np.minimum(1, t / 0.005)).astype(np.float32)
    sf.write(path, y, sr, subtype="PCM_16")


def write_sf2(path):
    """A minimal SoundFont 2: one looped 440 Hz sine sample (44 kHz, 100 samples a period), one instrument, preset
    0:0 'Sine'."""
    sr, n = 44000, 4400
    smp = (np.sin(2 * np.pi * 440 * np.arange(n) / sr) * 16000).astype("<i2").tobytes() + b"\0" * 92

    def ck(tag, data):
        return tag + struct.pack("<I", len(data)) + data + (b"\0" if len(data) % 2 else b"")

    def lst(tag, *chunks):
        return ck(b"LIST", tag + b"".join(chunks))

    def name(s):
        return s.encode().ljust(20, b"\0")

    info = lst(b"INFO", ck(b"ifil", struct.pack("<HH", 2, 1)), ck(b"isng", b"EMU8000\0"), ck(b"INAM", b"Spectre test\0\0"))
    sdta = lst(b"sdta", ck(b"smpl", smp))
    phdr = (name("Sine") + struct.pack("<HHHIII", 0, 0, 0, 0, 0, 0)
            + name("EOP") + struct.pack("<HHHIII", 0, 0, 1, 0, 0, 0))
    pbag = struct.pack("<HH", 0, 0) + struct.pack("<HH", 1, 0)
    pmod = b"\0" * 10
    pgen = struct.pack("<HH", 41, 0) + struct.pack("<HH", 0, 0)       # instrument 0
    inst = name("Sine") + struct.pack("<H", 0) + name("EOI") + struct.pack("<H", 1)
    ibag = struct.pack("<HH", 0, 0) + struct.pack("<HH", 3, 0)
    imod = b"\0" * 10
    igen = (struct.pack("<Hh", 38, -2400)                              # releaseVolEnv about 0.25 s
            + struct.pack("<HH", 54, 1) + struct.pack("<HH", 53, 0) + struct.pack("<HH", 0, 0))  # loop; sample 0
    shdr = (name("sine") + struct.pack("<IIIIIBbHH", 0, n, 100, n - 100, sr, 69, 0, 0, 1)
            + name("EOS") + struct.pack("<IIIIIBbHH", 0, 0, 0, 0, 0, 0, 0, 0, 0))
    pdta = lst(b"pdta", ck(b"phdr", phdr), ck(b"pbag", pbag), ck(b"pmod", pmod), ck(b"pgen", pgen), ck(b"inst", inst),
               ck(b"ibag", ibag), ck(b"imod", imod), ck(b"igen", igen), ck(b"shdr", shdr))
    body = b"sfbk" + info + sdta + pdta
    open(path, "wb").write(b"RIFF" + struct.pack("<I", len(body)) + body)


SERVE = os.path.join(TMP, "serve")


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=SERVE, **k)

    def log_message(self, *a):
        pass


def start_server():
    os.makedirs(SERVE, exist_ok=True)
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), _Quiet)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_address[1]}"


def fake_library(base, lid, spdx="CC0-1.0", hz=440.0, extra_mb=0.0, redistribute=None):
    """A generated SFZ library served by the local server -> its third_party.json entry."""
    root = os.path.join(SERVE, lid)
    os.makedirs(root, exist_ok=True)
    sine_wav(os.path.join(root, "sine.wav"), hz)
    open(os.path.join(root, "inst.sfz"), "w").write(
        "<region> sample=sine.wav pitch_keycenter=69 lokey=0 hikey=127 ampeg_release=0.05\n"
        "<region> sample=sine.wav pitch_keycenter=48 key=36 ampeg_release=0.05\n")
    if extra_mb:
        open(os.path.join(root, "pad.bin"), "wb").write(os.urandom(int(extra_mb * 1e6)))
    files = []
    for f in sorted(os.listdir(root)):
        p = os.path.join(root, f)
        files.append({"path": f"{lid}/{f}", "size": os.path.getsize(p), "sha256": EA.sha256(p), "url": f"{base}/{lid}/{f}"})
    lic = {"name": spdx, "spdx": spdx, "checked_on": "https://example.org/licence", "checked": "2026-11-30", "terms": "test"}
    if spdx.startswith("CC-BY"):
        lic["attribution"] = f"Test {lid} by Tester, {spdx}"
    if redistribute is not None:
        lic["redistribute"] = redistribute
    return {"id": lid, "kind": "files", "required": False, "for": "test", "licence": lic, "author": "Tester",
            "page": "https://example.org", "root": "bank", "path": lid, "size": "1 MB", "search_hint": "test",
            "files": files, "bank": {"format": "sfz", "title": f"Test {lid}", "ratings": {}}}


def use_catalogue(libs, defs, pools):
    """A temporary engine/third_party.json and engine/bank.json with these libraries and definitions added."""
    m = B.load_manifest()
    m["resources"] = [r for r in m["resources"] if r["id"] not in {x["id"] for x in libs}] + libs
    c = B.load_catalogue()
    c["instruments"].update(defs)
    mp, cp = os.path.join(TMP, "third_party.json"), os.path.join(TMP, "bank.json")
    json.dump(m, open(mp, "w"), indent=1)
    json.dump(c, open(cp, "w"), indent=1)
    B.MANIFEST, B.CATALOGUE = mp, cp
    for g, entries in pools.items():
        os.makedirs(os.path.join(os.environ["SPECTRE_GENRES_DIR"], g), exist_ok=True)
        json.dump({"genre": g, "test": True, "instruments": entries},
                  open(os.path.join(os.environ["SPECTRE_GENRES_DIR"], g, "pool.json"), "w"))


def real_catalogue():
    B.MANIFEST = os.path.join(REPO, "engine", "third_party.json")
    B.CATALOGUE = os.path.join(REPO, "engine", "bank.json")


def render(P):
    import studio as S
    return S.render(P, quiet=True)


def render_stems(P, stems):
    """A render that keeps every stem the mix sums (tracks and returns) in `stems`."""
    import studio as S
    return S.render(P, quiet=True, stem_hook=lambda name, st: stems.__setitem__(name, np.array(st)))


def child_render(project, out):
    """A render in its own process (the engine's renders are reproducible process to process)."""
    import subprocess
    code = ("import sys, json, numpy as np; sys.path.insert(0, sys.argv[1]); import studio as S; "
            "m, _ = S.render(json.load(open(sys.argv[2])), quiet=True); np.save(sys.argv[3], m)")
    subprocess.run([sys.executable, "-c", code, os.path.join(REPO, "engine"), project, out], check=True,
                   capture_output=True)
    return np.load(out)


def one_track(inst, notes, bars=2, bpm=120, genre=None):
    P = {"title": "t", "bpm": bpm, "seed": 1, "tracks": {"x": {"inst": inst, "humanize_ms": 0}},
         "patterns": {"p": {"bars": bars, "x": notes}}, "arrangement": [{"name": "s", "bars": bars, "play": ["p"]}]}
    if genre:
        P["genre"] = genre
    return P


# ------------------------------------------------------------------ data model, validation

@test
def licences_and_validation():
    real_catalogue()
    lib = {"licence": {"spdx": "CC-BY-NC-4.0", "name": "CC BY-NC 4.0"}}
    ok, why, _ = B.licence_verdict(lib)
    assert not ok and "non-commercial" in why, why
    ok, why, _ = B.licence_verdict({"licence": {"spdx": "CC-BY-SA-4.0"}})
    assert not ok and "unclear" in why, why
    ok, why, _ = B.licence_verdict({"licence": {"name": "free for any use"}})
    assert not ok and "unclear" in why, why
    ok, _, t = B.licence_verdict({"licence": {"spdx": "CC-BY-4.0"}})
    assert ok and t["attribution"] and t["redistribute"]
    ok, _, t = B.licence_verdict({"licence": {"spdx": "CC0-1.0", "redistribute": False}})
    assert ok and not t["redistribute"]
    err, warn = B.validate()
    assert not err, err
    libs, defs = B.libraries(), B.definitions()
    e, _ = B.pool_problems("x", {"genre": "x", "instruments": [{"role": "a", "def": "nope"}]}, defs, libs)
    assert any("not a bank definition" in s for s in e), e
    e, _ = B.pool_problems("x", {"genre": "x", "instruments": [{"role": "a", "def": "test.ocarina.vcsl.small"}]}, defs, libs)
    assert any("test definition" in s for s in e), e
    bad = dict(libs["vcsl-ocarina-small"], licence={"spdx": "CC-BY-NC-3.0"})
    e, _ = B.pool_problems("x", {"genre": "x", "test": True, "instruments": [{"role": "a", "def": "t"}]},
                           {"t": dict(defs["test.ocarina.vcsl.small"], library="bad")}, {"bad": bad})
    assert any("non-commercial" in s for s in e), e
    e, _ = B.pool_problems("x", {"genre": "x", "instruments": [{"role": "a", "def": "synth.piano", "fallback": "test.ocarina.vcsl.small"}]}, defs, libs)
    assert any("must be an own-synth" in s for s in e), e


@test
def messages_keyswitches_legato():
    real_catalogue()
    d = B.definitions()["test.ocarina.vcsl.small"]
    inst = {"type": "bank", "def": "test.ocarina.vcsl.small", "_preset": dict(d["preset"])}
    evs = [dict(t=0.0, midi=81, dur=0.5, vel=0.8), dict(t=0.5, midi=84, dur=0.2, vel=0.8, art=["stac"]),
           dict(t=0.75, midi=86, dur=0.2, vel=0.8, art=["stac"]), dict(t=1.0, midi=88, dur=0.4, vel=0.8, glide=True),
           dict(t=1.2, midi=88, dur=0.5, vel=0.8)]
    ms = B.messages("x", inst, d, evs, 120, SR * 3)
    ks = [m for m in ms if m[1] == "ks_on"]
    assert [m[2] for m in ks] == [48, 49, 48], ks       # sustain at the start, stac once for two notes, back
    ons = [m for m in ms if m[1] == "on"]
    assert len(ons) == 5
    offs = {}
    for m in ms:
        if m[1] == "off":
            offs.setdefault(m[2], []).append(m[0])
    assert min(offs[88]) == int(round(1.2 * SR)), offs[88]   # same key again: the first note ends there
    assert max(offs[86]) >= int(round(1.0 * SR)), offs[86]   # the glided note: the one before overlaps it
    for i, m in enumerate(ms[:-1]):
        assert m[0] <= ms[i + 1][0]
    inst2 = dict(inst, _preset=dict(d["preset"], pedal="bar"))
    ped = [m for m in B.messages("x", inst2, d, evs, 120, SR * 3) if m[1] == "cc" and m[2] == 64]
    assert ped and ped[-1][3] == 0


@test
def pitch_articulations_on_the_wheel():
    """A sampled line can bend (session 028: the sampled archtop had no grace notes, bends or vibrato): `g-2`,
    `bend`, `scoop`, `fall`, `doit` and `vib` play on the pitch wheel, scaled to the program's bend_down / bend_up."""
    needs("sfizz")
    lib = os.path.join(TMP, "sfzbend")
    os.makedirs(lib, exist_ok=True)
    sine_wav(os.path.join(lib, "sine.wav"), 440.0, secs=3.0)
    open(os.path.join(lib, "inc.sfz"), "w").write("<global> bend_up=1200 bend_down=-1200\n")
    open(os.path.join(lib, "b.sfz"), "w").write('#include "inc.sfz"\n<region> sample=sine.wav pitch_keycenter=69 '
                                                "ampeg_release=0.05\n")
    open(os.path.join(lib, "plain.sfz"), "w").write("<region> sample=sine.wav pitch_keycenter=69\n")
    assert B.sfz_bend_cents(os.path.join(lib, "b.sfz")) == (-1200.0, 1200.0)
    assert B.sfz_bend_cents(os.path.join(lib, "plain.sfz")) == (-200.0, 200.0)
    d = {"kind": "tonal", "range": ["A0", "C8"]}
    inst = {"type": "bank", "def": "t", "_preset": {}}
    evs = [dict(t=0.0, midi=69, dur=1.0, vel=0.8, art=["g-2"]), dict(t=1.2, midi=69, dur=1.2, vel=0.8, art=["vib+50"]),
           dict(t=2.6, midi=69, dur=0.3, vel=0.8)]
    ms = B.messages("x", inst, d, evs, 120, SR * 4)
    assert [m for m in ms if m[1] == "pw"], "no pitch-wheel messages"
    assert B.pitch_arts(["stac", "g=C5", "fall-3"]) == {"g": "=C5", "fall": "-3"}
    y = B.run_player(dict(player="sfizz", path=os.path.join(lib, "b.sfz"), sr=SR, total_n=SR * 4, msgs=ms,
                          tune_hz=440.0, bank=0, program=0, channel=0))[0]

    def at(t0, t1):
        return f0(y[int(t0 * SR):int(t1 * SR)], 200, 1000)
    assert abs(cents(at(0.005, 0.055), 392.0)) < 30, at(0.005, 0.055)       # the grace: G4 on the same pluck
    assert abs(cents(at(0.2, 0.9), 440.0)) < 5, at(0.2, 0.9)                 # then the note
    vib = [cents(at(t, t + 0.04), 440.0) for t in np.arange(1.45, 2.3, 0.02)]
    assert max(vib) - min(vib) > 50 and abs(np.mean(vib)) < 15, [round(v) for v in vib]
    assert abs(cents(at(2.62, 2.88), 440.0)) < 5                              # the wheel is back at 0
    ms2 = B.messages("x", inst, d, [dict(t=0.0, midi=69, dur=1.0, vel=0.8, art=["fall-3"])], 120, SR * 2)
    y2 = B.run_player(dict(player="sfizz", path=os.path.join(lib, "b.sfz"), sr=SR, total_n=SR * 2, msgs=ms2,
                           tune_hz=440.0, bank=0, program=0, channel=0))[0]
    assert abs(cents(f0(y2[int(0.97 * SR):int(1.0 * SR)], 200, 1000), 440.0) + 300) < 40   # fallen 3 semitones



@test
def parts_split_by_key():
    """A definition of `parts` (an ensemble on one track): each note goes to the part whose key span holds it, with
    that part's own preset and gain; the ensemble's gain and fx act on the sum."""
    real_catalogue()
    defs = dict(B.definitions())
    base = defs["test.ocarina.vcsl.small"]
    defs["test.low"] = dict(base, preset=dict(base["preset"], gain_db=0))
    defs["test.high"] = dict(base, preset=dict(base["preset"], gain_db=0, fx=[{"type": "gain", "db": -3}]))
    ens = dict(base, parts=[{"def": "test.low", "range": ["A5", "B5"]}, {"def": "test.high", "range": ["C6", "C#7"], "gain_db": -6}])
    defs["test.ens"] = ens
    assert B.definition_problems("test.ens", dict(ens, parts=[{"def": "nope", "range": ["C4", "C5"]}]), B.libraries())
    jobs = []
    keep = (B.definitions, B.run_player, B.ensure)
    B.definitions = lambda cat=None: defs
    B.ensure = lambda *a: None

    def fake(job):
        jobs.append(job)
        return np.ones((2, job["total_n"]), dtype=np.float32)
    B.run_player = fake
    try:
        assert not B.definition_problems("test.ens", ens, B.libraries())
        evs = [dict(t=0.0, midi=81, dur=0.5, vel=0.8), dict(t=0.5, midi=84, dur=0.5, vel=0.8),
               dict(t=1.0, midi=90, dur=0.5, vel=0.8), dict(t=1.5, midi=60, dur=0.5, vel=0.8)]
        inst = {"type": "bank", "def": "test.ens", "_preset": {"gain_db": 6, "fx": [{"type": "gain", "db": 1}]}}
        st, fx = B.render_track("x", inst, evs, SR * 3, 120)
    finally:
        B.definitions, B.run_player, B.ensure = keep
    ons = [sorted(m[2] for m in j["msgs"] if m[1] == "on") for j in jobs]
    assert ons == [[81], [84, 90]], ons                 # the note at 60 is in no part: not played
    assert fx == [{"type": "gain", "db": 1}], fx        # one chain: the ensemble's, not the part's
    want = (1.0 + 10 ** (-6 / 20)) * 10 ** (6 / 20)
    assert abs(float(st[0, 0]) - want) < 1e-4, (float(st[0, 0]), want)

# ------------------------------------------------------------------ players

@test
def fluidsynth_player():
    needs("fluidsynth")
    sf2 = os.path.join(TMP, "sine.sf2")
    write_sf2(sf2)
    msgs = [[0, "on", 69, 0.8], [SR, "off", 69, 0], [int(1.5 * SR), "on", 81, 0.8], [int(2.5 * SR), "off", 81, 0]]
    job = dict(player="fluidsynth", path=sf2, sr=SR, total_n=3 * SR, msgs=msgs, tune_hz=440.0, bank=0, program=0, channel=0)
    y = B.run_player(job)
    assert y.shape == (2, 3 * SR) and np.abs(y).max() > 0.01
    a = f0(y[0, 2000:SR - 2000])
    assert abs(cents(a, 440)) < 3, a
    b = f0(y[0, int(1.5 * SR) + 2000:int(2.5 * SR)])
    assert abs(cents(b, 880)) < 3, b
    assert np.abs(y[0, int(1.4 * SR):int(1.5 * SR)]).max() < 1e-3   # released before the second note
    y2 = B.run_player(dict(job, tune_hz=432.0))
    c = f0(y2[0, 2000:SR - 2000])
    assert abs(cents(c, 432)) < 3, c
    y3 = B.run_player(job)
    assert np.array_equal(y, y3), "FluidSynth render not deterministic"


@test
def sfizz_player_and_tuning():
    needs("sfizz")
    lib = os.path.join(TMP, "sfz")
    os.makedirs(lib, exist_ok=True)
    sine_wav(os.path.join(lib, "sine.wav"), 440.0)
    open(os.path.join(lib, "a.sfz"), "w").write("<region> sample=sine.wav pitch_keycenter=69 ampeg_release=0.05\n")
    msgs = [[0, "on", 76, 0.8], [SR, "off", 76, 0]]
    job = dict(player="sfizz", path=os.path.join(lib, "a.sfz"), sr=SR, total_n=2 * SR, msgs=msgs, tune_hz=440.0,
               bank=0, program=0, channel=0)
    y = B.run_player(job)
    a = f0(y[0, 2000:SR - 2000])
    assert abs(cents(a, 440 * 2 ** (7 / 12))) < 3, a
    y2 = B.run_player(dict(job, tune_hz=415.3))
    b = f0(y2[0, 2000:SR - 2000])
    assert abs(cents(b, 415.3 * 2 ** (7 / 12))) < 3, b
    assert np.abs(y[:, int(1.2 * SR):]).max() < 1e-3, "no release"


@test
def measured_corrections_in_the_sfz_text():
    """The measured corrections (engine 2, engine/bank_measured): each region of a corrected sample gets its own
    tune= and volume= on top of what it inherits (group, #define), and sfizz plays them; with no fix the program
    is the file as written (engine 1)."""
    lib = os.path.join(TMP, "sfzfix")
    os.makedirs(os.path.join(lib, "s"), exist_ok=True)
    sine_wav(os.path.join(lib, "s", "a.wav"), 440.0)
    sine_wav(os.path.join(lib, "s", "b.wav"), 440.0)
    open(os.path.join(lib, "inc.sfz"), "w").write("<region> sample=b.wav key=81 // a comment: tune=99\n")
    open(os.path.join(lib, "p.sfz"), "w").write(
        "#define $T 10\n<control> default_path=s/\n<group> tune=$T ampeg_release=0.05\n"
        "<region> sample=a.wav key=69\n#include \"inc.sfz\"\n")
    path = os.path.join(lib, "p.sfz")
    rs = B.sfz_regions(B.sfz_inline(path))
    assert [(r["sample"], r["op"].get("tune")) for r in rs] == [("s/a.wav", "10"), ("s/b.wav", "10")], rs
    fix = {"tune": {"s/a.wav": 25.0}, "volume": {"s/b.wav": -6.0}}
    txt = B.sfz_fixed_text(path, None, fix)
    assert "tune=35.00" in txt and "volume=-6.00" in txt and "tune=99" in txt, txt   # the comment kept, inert
    needs("sfizz")
    msgs = [[0, "on", 69, 0.8], [SR, "off", 69, 0], [SR + SR // 2, "on", 81, 0.8], [2 * SR + SR // 2, "off", 81, 0]]
    job = dict(player="sfizz", path=path, sr=SR, total_n=3 * SR, msgs=msgs, tune_hz=440.0, bank=0, program=0,
               channel=0)
    y0, y1 = B.run_player(job), B.run_player(dict(job, fix=fix))
    a0, a1 = f0(y0[0, 2000:SR - 2000]), f0(y1[0, 2000:SR - 2000])
    assert abs(cents(a0, 440 * 2 ** (10 / 1200))) < 2 and abs(cents(a1, 440 * 2 ** (35 / 1200))) < 2, (a0, a1)
    seg = slice(SR + SR // 2 + 2000, 2 * SR + SR // 2 - 2000)
    lv = 20 * np.log10(np.sqrt((y1[0, seg] ** 2).mean()) / np.sqrt((y0[0, seg] ** 2).mean()))
    assert abs(lv + 6.0) < 0.3, lv


def glide_wav(path, start_c=24.0, tau=0.15, end_c=-6.0, vib_c=0.0, vib_from=1.0, hz=440.0, secs=3.0, sr=SR):
    """A decaying five-partial tone whose pitch glides from start_c cents to end_c (exponentially, time constant
    tau s; a plucked string's sharp start), with a vib_c-cent 6 Hz vibrato from vib_from s on."""
    t = np.arange(int(secs * sr)) / sr
    c = end_c + (start_c - end_c) * np.exp(-t / tau) + vib_c * np.sin(2 * np.pi * 6.0 * np.maximum(t - vib_from, 0))
    ph = 2 * np.pi * np.cumsum(hz * 2 ** (c / 1200)) / sr
    y = sum(np.sin(h * ph) / h for h in range(1, 6)) * np.exp(-t / 1.5) * np.minimum(1, t / 0.003)
    sf.write(path, (0.4 * y).astype(np.float32), sr, subtype="PCM_16")
    return t, c


def pitch_at(y, f_ref, spans):
    """The median YIN pitch (cents off f_ref, the intonation ear's) over each (t0, t1) of a mono signal."""
    import intonation as IN
    t, c, pw = IN.yin_track(np.asarray(y, np.float64), SR, f_ref)
    return [float(np.nanmedian(c[(t >= a) & (t < b)])) for a, b in spans]


@test
def drift_curves_follow_a_gliding_sample():
    """The drift curve (librarian `tuning`, engine 2): a sample whose pitch glides (sharp start, flat tail) gets a
    curve that holds the whole note at its written pitch, a steady sample none; the curve passes a 6 Hz vibrato
    (it is the sample's playing, kept); sfz_fixed_text writes it into a copy of the sample (resampled along the
    curve, cached under the drift dir) that the region plays, so it follows the material at any playback rate (a
    note an octave off its sample) and through a note-off, under the pitch wheel's articulations."""
    import librarian as LB
    lib = os.path.join(TMP, "sfzdrift")
    os.makedirs(lib, exist_ok=True)
    glide_wav(os.path.join(lib, "g.wav"), vib_c=15.0, vib_from=1.2)
    glide_wav(os.path.join(lib, "s.wav"), start_c=8.0, end_c=8.0)
    x, _ = sf.read(os.path.join(lib, "g.wav"))
    m = LB.f0_cents(x, SR, 440.0, *LB.PLUCK_WINDOW, lim=LB.WIDE_CENTS)
    dc = LB.drift_curve(x, SR, 440.0, m)
    assert dc and dc[0][0] == 0.0 and len(dc) < 60, dc
    at = lambda tt: float(np.interp(tt, [p[0] for p in dc], [p[1] for p in dc]))
    for tt in (0.03, 0.1, 0.3, 0.8):  # what the curve adds = the fixed reading minus the glide there, within 2 cents
        want = m - (-6.0 + 30.0 * np.exp(-tt / 0.15))
        assert abs(at(tt) - want) < 2.0, (tt, at(tt), want)
    late = [p[1] for p in dc if p[0] > 1.4]
    assert max(late) - min(late) < 4.0, late  # the 15-cent vibrato is not followed (it would swing by 30)
    xs, _ = sf.read(os.path.join(lib, "s.wav"))
    ms = LB.f0_cents(xs, SR, 440.0, lim=LB.WIDE_CENTS)
    assert abs(ms - 8.0) < 0.5 and LB.drift_curve(xs, SR, 440.0, ms) is None, ms
    open(os.path.join(lib, "p.sfz"), "w").write(
        "<group> ampeg_release=0.3 eg01_pitch=0 eg01_time0=0 eg01_level0=1 eg01_sustain=0\n"
        "<region> sample=g.wav key=69\n")
    path = os.path.join(lib, "p.sfz")
    fix = {"tune": {"g.wav": round(-m, 1)}, "drift": {"g.wav": dc}}
    txt = B.sfz_fixed_text(path, None, fix)
    copy = re.findall(r"sample=(\S+)", txt)[-1]                          # the last sample= wins: the copy
    assert os.path.realpath(os.path.join(lib, copy)).startswith(os.path.realpath(os.environ["SPECTRE_DRIFT_DIR"])), txt
    assert "eg02" not in txt and txt.count("eg01_pitch") == 1, txt  # no envelope added, the region's own untouched
    assert B.sfz_fixed_text(path, None, fix, keys={40}).count("sample=") == 1   # no note can sound it: left alone
    needs("sfizz")
    on = [[0, "on", 69, 0.8]]
    job = dict(player="sfizz", path=path, sr=SR, total_n=3 * SR, msgs=on + [[int(2.8 * SR), "off", 69, 0]],
               tune_hz=440.0, bank=0, program=0, channel=0)
    spans = [(0.02, 0.06), (0.08, 0.14), (0.25, 0.4), (0.6, 1.0), (1.4, 2.4)]
    raw = pitch_at(B.run_player(job).mean(axis=0), 440.0, spans)
    tuned = pitch_at(B.run_player(dict(job, fix={"tune": fix["tune"]})).mean(axis=0), 440.0, spans)
    fixed = pitch_at(B.run_player(dict(job, fix=fix)).mean(axis=0), 440.0, spans)
    assert raw[0] > 15 and raw[-1] < -4, raw                              # the sample as recorded
    assert max(abs(v) for v in tuned) > 6, tuned                          # a fixed correction holds one moment only
    assert max(abs(v) for v in fixed) < 1.75, fixed                       # the curve holds every one (JND / 2)
    y = B.run_player(dict(job, fix=fix)).mean(axis=0)
    import intonation as IN
    t, c, _ = IN.yin_track(np.asarray(y, np.float64), SR, 440.0)
    v = c[(t > 1.6) & (t < 2.4)]
    assert np.nanmax(v) - np.nanmin(v) > 0.85 * 30, (np.nanmin(v), np.nanmax(v))  # the vibrato is kept
    # a note-off at 0.25 s: the correction goes on through the release (an envelope would stop where it was and let
    # the sample's own glide through, 3.5 cents by 0.45 s here)
    rel = [[0, "on", 69, 0.8], [int(0.25 * SR), "off", 69, 0]]
    spans = [(0.1, 0.24), (0.27, 0.45)]
    short = pitch_at(B.run_player(dict(job, fix=fix, msgs=rel)).mean(axis=0), 440.0, spans)
    plain = pitch_at(B.run_player(dict(job, fix={"tune": fix["tune"]}, msgs=rel)).mean(axis=0), 440.0, spans)
    assert max(abs(v) for v in short) < 1.75 and abs(plain[1]) > 3, (short, plain)
    # a note an octave above its sample plays the material twice as fast: the curve follows it (an envelope in the
    # sample's own time reads 6 to 7.5 cents flat from 0.03 to 0.2 s here, on the steep start of the glide)
    sfz = open(path).read().replace("key=69", "lokey=60 hikey=84 pitch_keycenter=69")
    open(path, "w").write(sfz)
    up = dict(job, fix=fix, msgs=[[0, "on", 81, 0.8], [int(1.4 * SR), "off", 81, 0]])
    hi = pitch_at(B.run_player(up).mean(axis=0), 880.0, [(0.03, 0.06), (0.06, 0.1), (0.1, 0.2), (0.3, 0.6)])
    assert max(abs(v) for v in hi) < 1.75, hi
    # a written bend composes: the wheel's +100 cents ride on top of the corrected pitch
    bent = B.run_player(dict(job, fix=fix, msgs=on + [[int(0.2 * SR), "pw", 1.0, 0], [int(2.8 * SR), "off", 69, 0]]))
    b = pitch_at(bent.mean(axis=0), 440.0, [(0.3, 0.45), (0.6, 1.0)])
    assert all(abs(v - 100.0) < 1.75 for v in b), b


def stiff_wav(f, B_, secs=2.0, bright=0, glide=(0.0, 0.0, 0.02), h1=1.0, low=1, click=0.0, sr=SR):
    """A stiff string (partials n f sqrt(1 + B n^2), 1/n amplitudes, harmonics under `low` and h1 scaled by h1, a
    bright formant around harmonic `bright`) gliding from glide[0] cents to glide[1] (time constant glide[2] s),
    decaying, with a 3 ms noise click `click` times the tone's peak at its onset (a pick)."""
    t = np.arange(int(secs * sr)) / sr
    g = glide[1] + (glide[0] - glide[1]) * np.exp(-t / glide[2])
    ph = 2 * np.pi * np.cumsum(f * 2 ** (g / 1200)) / sr
    y = np.zeros_like(t)
    n = 1
    while n * f * np.sqrt(1 + B_ * n * n) < 0.45 * sr and n * f < 5000:
        a = (h1 if n == 1 or n < low else 1.0) / n + (0.5 * np.exp(-0.5 * ((n - bright) / 3) ** 2) if bright else 0)
        y += a * np.sin(n * np.sqrt(1 + B_ * n * n) * ph + n)
        n += 1
    y *= np.exp(-t / 1.0) * np.minimum(1, t / 0.002)
    y /= np.abs(y).max()
    if click:
        k = int(0.003 * sr)
        y[:k] += click * np.random.default_rng(1).standard_normal(k) * np.hanning(k)
    return (0.4 * y).astype(np.float64)


@test
def stiff_strings_are_read_in_their_dominance_band():
    """A bright stiff string (Growlybass's fortissimo C3: B about 1.1e-4, its strongest partials near h22, 45-60 cents
    stretched) is read by its lowest partials, which set its pitch (Moore, Glasberg & Peters 1985): the intonation
    ear's YIN reads the signal low-passed between its 6th and 7th harmonic, within 2 cents of h1-h6 (+0.1 to +3.4);
    the whole waveform's period reads 45 cents sharp."""
    import intonation as IN
    import librarian as LB
    f = 130.81
    x = stiff_wav(f, 1.1e-4, bright=22)
    _, c, _ = IN.yin_track(x, SR, f)
    assert abs(np.nanmedian(c) - 1.5) < 2.0, np.nanmedian(c)
    assert abs(LB.f0_cents(x, SR, f, lim=LB.WIDE_CENTS) - 1.5) < 2.0
    _, cf, _ = IN.yin_track(x, SR, f, band=False)
    assert np.nanmedian(cf) > 30, np.nanmedian(cf)                 # the whole band: the stretched top's period


@test
def fast_pluck_starts_are_followed_to_the_onset():
    """A forte pluck's start (Growlybass's C3: +50 cents falling to +6 with a 15 ms time constant, a pick's click
    over its first 3 ms) gets a drift curve that follows it from the first frame that reads, a frame 2.2 periods long
    every 2 ms, and holds that frame's value to the onset: the click does not read (a YIN dip over YIN's own 0.1 in
    the attack). Played through sfizz as a 0.24 s note, the ear reads it within 3 cents and its first 40 ms within
    7 (twice the limen: short tones' limens are larger, Moore 1973). Until 2026-12-02 (YIN over the whole band,
    10 ms frames, a smoothing never under 10 ms) this tone read +52 against its lowest partial's +6 and was left
    alone as inharmonic."""
    import intonation as IN
    import librarian as LB
    f = 130.81
    x = stiff_wav(f, 1.1e-4, bright=22, glide=(50.0, 6.0, 0.015), click=3.0)
    rd = LB.read_sample(x, SR, f)
    dc = rd["drift"]
    assert rd["why"] is None and dc and dc[0][0] == 0.0, rd
    at = lambda tt: rd["c"] - float(np.interp(tt, [p[0] for p in dc], [p[1] for p in dc]))  # the trend it follows
    for tt in (0.012, 0.02, 0.03, 0.05, 0.08, 0.3):
        want = 6.0 + 44.0 * np.exp(-tt / 0.015) + 1.5                 # + the band's stretch (h1-h6)
        assert abs(at(tt) - want) < 2.5, (tt, at(tt), want)
    assert abs(at(0.0) - at(0.011)) < 0.01, dc                       # held to the onset from the first frame that
    #                                                                  reads (11 ms: half its length), not the click's
    needs("sfizz")
    lib = os.path.join(TMP, "sfzpluck")
    os.makedirs(lib, exist_ok=True)
    sf.write(os.path.join(lib, "p.wav"), x.astype(np.float32), SR, subtype="FLOAT")
    open(os.path.join(lib, "p.sfz"), "w").write("<region> sample=p.wav key=48 ampeg_release=0.03\n")
    job = dict(player="sfizz", path=os.path.join(lib, "p.sfz"), sr=SR, total_n=SR,
               msgs=[[0, "on", 48, 0.8], [int(0.24 * SR), "off", 48, 0]], tune_hz=440.0, bank=0, program=0,
               channel=0)
    fix = {"tune": {"p.wav": round(-rd["c"], 1)}, "drift": {"p.wav": dc}}
    for lab, j in (("raw", job), ("fixed", dict(job, fix=fix))):
        y = B.run_player(j).mean(axis=0).astype(np.float64)
        heard = IN.read_note(y, SR, 48, 0.24)["heard"]
        fa = LB.attack_frame(f, SR)
        t, c, pw = IN.yin_track(y[:int(0.06 * SR) + fa], SR, f, fa, 88, onset=True)
        ok = (t <= 0.04) & np.isfinite(c) & (pw > pw.max() * 10 ** (-IN.FLOOR_DB / 10))
        first = float(np.median(c[ok]))
        if lab == "raw":
            assert heard > 6 and first > 10, (heard, first)              # the sample as recorded
        else:
            assert abs(heard) < 3.0 and abs(first) < 7.0, (heard, first)


@test
def the_inharmonic_guard_tells_stretched_strings_from_fast_glides():
    """librarian.read_sample leaves a sample with no single pitch alone and corrects one whose pitch only glides.
    A piano-like A0 (B = 3e-4, its lowest seven partials 20 dB under the rest) reads +34 cents in its dominance band
    against its lowest partial's +2: "inharmonic". A bright stiff bass pluck gliding from +60 cents to +6 (tau 30 ms,
    with a pick) and a harmonic tone with a weak fundamental gliding as fast are corrected to their settled pitch.
    Before 2026-12-02 the full-band reading put the bass pluck at +55 against its lowest partial's +6 and left it
    alone as "inharmonic" (as it did Growlybass's C4 ff rr1, +16 cents heard as a 0.24 s note)."""
    import librarian as LB
    rd = LB.read_sample(stiff_wav(27.5, 3e-4, secs=3.0, h1=0.1, low=8), SR, 27.5)
    assert rd["why"] == "inharmonic", rd
    for f, end, x in ((130.81, 6.0, stiff_wav(130.81, 1.1e-4, bright=22, glide=(60.0, 6.0, 0.03), click=3.0)),
                      (65.4, 5.0, stiff_wav(65.4, 0.0, glide=(60.0, 5.0, 0.03), h1=0.05, low=3))):
        rd = LB.read_sample(x, SR, f)
        assert rd["why"] is None and rd["drift"] and abs(rd["late"] - end) < 2.0, (f, rd["why"], rd["late"])


# ------------------------------------------------------------------ end to end with the CC0 test instrument

OFFLINE = "--offline" in sys.argv


def e2e():
    real_catalogue()
    import librarian as LB
    assert LB.stage("vcsl-ocarina-small", from_manifest=True) == 0       # official links -> staging, sha256 checked
    st = json.load(open(os.path.join(LB.sdir("vcsl-ocarina-small"), "staged.json")))
    lib = B.libraries()["vcsl-ocarina-small"]
    pinned = {f["path"][len(lib["path"]) + 1:]: f["sha256"] for f in lib["files"]}
    assert {r["path"]: r["sha256"] for r in st["files"]} == pinned
    assert LB.promote("vcsl-ocarina-small") == 0
    BA.set_active(["banktest"])
    assert BA.status(verify=True) == [], "the active pool is not complete"
    os.environ["SPECTRE_BANK_OFFLINE"] = "1"                              # from here on nothing may download
    P = json.load(open(os.path.join(REPO, "examples", "bank-test.json")))
    mix, meta = render(P)
    assert np.isfinite(mix).all() and np.abs(mix).max() > 0.1
    assert {u["track"] for u in meta["bank"]} == {"ocarina", "stac"}, meta["bank"]
    runs = [child_render(os.path.join(REPO, "examples", "bank-test.json"), os.path.join(TMP, f"run{i}.npy")) for i in (1, 2)]
    assert np.array_equal(runs[0], runs[1]), "two renders of the same project differ"
    # a sustained note sounds at its pitch; staccato is shorter than sustain; the keyswitch itself is silent
    y, _ = render(one_track({"type": "bank", "role": "lead"}, "0:A5:12 16:A5:12/stac", genre="banktest"))
    s = y.mean(axis=0)
    a = f0(s[int(0.05 * SR):int(1.4 * SR)])
    assert abs(cents(a, 880)) < 30, f"A5 played at {a:.1f} Hz"
    env = np.sqrt(np.convolve(s ** 2, np.ones(441) / 441, mode="same"))
    held = (env[:int(2 * SR)] > env.max() * 0.1).sum() / SR
    stac = (env[int(2 * SR):int(4 * SR)] > env.max() * 0.1).sum() / SR
    assert stac < held * 0.6, (held, stac)
    _, km = render(one_track({"type": "bank", "def": "test.ocarina.vcsl.small", "articulation": "stac"}, "0:C3:4"))
    assert np.abs(km["_premaster"]).max() < 1e-4, "a keyswitch key sounded"  # C3 only switches (range warning fires)
    cr = B.project_credits(P)
    assert cr and "Versilian" in cr[0]["text"], cr
    del os.environ["SPECTRE_BANK_OFFLINE"]


if not OFFLINE:
    test(e2e)


# ------------------------------------------------------------------ storage: trim, re-download, LRU, checksum, dead links

BASE = start_server()


@test
def trim_and_redownload():
    needs("sfizz")
    la = fake_library(BASE, "fake-a")
    lb = fake_library(BASE, "fake-b", hz=330.0)
    defs = {"t.a": {"library": "fake-a", "file": "inst.sfz", "range": [0, 127]},
            "t.b": {"library": "fake-b", "file": "inst.sfz", "range": [0, 127]}}
    use_catalogue([la, lb], defs, {"ga": [{"role": "lead", "def": "t.a"}], "gb": [{"role": "lead", "def": "t.b"}]})
    BA.set_active(["ga", "gb"])
    assert BA.install() == 0
    for lid in ("fake-a", "fake-b"):
        assert os.path.isfile(os.path.join(B.bank_root(), lid, "inst.sfz"))
    BA.set_active(["ga"])
    BA.trim(dry_run=True)
    assert os.path.isdir(os.path.join(B.bank_root(), "fake-b")), "dry run deleted"
    BA.trim()
    assert not os.path.isdir(os.path.join(B.bank_root(), "fake-b")), "trim kept an unused library"
    assert os.path.isfile(os.path.join(B.bank_root(), "fake-a", "inst.sfz")), "trim removed an active one"
    os.environ["SPECTRE_BANK_OFFLINE"] = "1"
    try:
        render(one_track({"type": "bank", "def": "t.b"}, "0:A4:8"))
        raise AssertionError("offline render of a trimmed instrument did not stop")
    except RuntimeError as e:
        assert "SPECTRE_BANK_OFFLINE" in str(e)
    del os.environ["SPECTRE_BANK_OFFLINE"]
    y, _ = render(one_track({"type": "bank", "def": "t.b"}, "0:A4:8"))   # needed again: downloaded on demand
    assert os.path.isfile(os.path.join(B.bank_root(), "fake-b", "inst.sfz"))
    a = f0(y.mean(axis=0)[2000:SR // 2])
    assert abs(cents(a, 330)) < 5, a


@test
def lru_budget():
    libs = [fake_library(BASE, f"lru-{k}", extra_mb=2.0) for k in "abc"]
    defs = {f"t.lru-{k}": {"library": f"lru-{k}", "file": "inst.sfz"} for k in "abc"}
    use_catalogue(libs, defs, {"gl": [{"role": "lead", "def": "t.lru-a"}]})
    BA.set_active(["gl"])
    assert BA.install(["lru-a", "lru-b", "lru-c"]) == 0
    now = time.time()
    for k, age in (("a", 9000), ("b", 5000), ("c", 100)):  # a is the oldest but active; b is older than c
        p = os.path.join(B.bank_root(), f"lru-{k}", ".last_used")
        os.utime(p, (now - age, now - age))
    sizes = {k: BA._du(os.path.join(B.bank_root(), f"lru-{k}")) for k in "abc"}
    keep_all = sum(BA._du(os.path.join(B.bank_root(), d)) for d in os.listdir(B.bank_root())
                   if os.path.isdir(os.path.join(B.bank_root(), d)) and d.startswith(("fake-", "vcsl-")))
    gb = (keep_all + sizes["a"] + sizes["c"] + 1000) / 1e9  # room for everything but one 2 MB library
    with BA.locked():
        assert BA.budget(gb) == 0
    have = {k: os.path.isdir(os.path.join(B.bank_root(), f"lru-{k}")) for k in "abc"}
    assert have == {"a": True, "b": False, "c": True}, have
    with BA.locked():
        rc = BA.budget(sizes["a"] / 2e9)  # smaller than the active pool alone: keeps it and says so
    assert rc == 1 and os.path.isdir(os.path.join(B.bank_root(), "lru-a"))


@test
def checksum_failure():
    lib = fake_library(BASE, "bad-sha")
    lib["files"][0]["sha256"] = "0" * 64   # what the server sends no longer matches the pin
    use_catalogue([lib], {"t.bad": {"library": "bad-sha", "file": "inst.sfz"}}, {})
    rc = BA.install(["bad-sha"])
    assert rc == 1
    p = os.path.join(B.bank_root(), lib["files"][0]["path"])
    assert not os.path.exists(p) and not os.path.exists(p + ".part"), "an unverified file was kept"
    assert any(f["library"] == "bad-sha" and "sha256" in f["why"] for f in BA.flags()), BA.flags()


@test
def dead_link_mirror_or_flag():
    """A dead link: the mirror only for a redistributable licence (a fake mirror client here), else a librarian flag."""
    ok_lib = fake_library(BASE, "dead-ok")
    no_lib = fake_library(BASE, "dead-no", redistribute=False)
    mirror = os.path.join(TMP, "mirror")
    for lib in (ok_lib, no_lib):
        for f in lib["files"]:
            src = os.path.join(SERVE, f["path"])
            dst = os.path.join(mirror, "bank", f["path"])
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy(src, dst)
            f["url"] = BASE + "/gone/" + f["path"]          # 404
    use_catalogue([ok_lib, no_lib], {"t.ok": {"library": "dead-ok", "file": "inst.sfz"},
                                     "t.no": {"library": "dead-no", "file": "inst.sfz"}}, {})
    calls = []

    class S3:
        class exceptions:
            ClientError = KeyError

        def head_object(self, Bucket, Key):
            calls.append(Key)
            p = os.path.join(mirror, Key)
            return {"ContentLength": os.path.getsize(p)} if os.path.exists(p) else None

        def download_file(self, bucket, key, dst):
            shutil.copy(os.path.join(mirror, key), dst)

    real = EA.mirror_client
    EA.mirror_client = lambda: ((S3(), {"bucket": "test"}), [])
    try:
        assert BA.install(["dead-ok"]) == 0
        assert os.path.isfile(os.path.join(B.bank_root(), "dead-ok", "inst.sfz"))
        n = len(calls)
        assert BA.install(["dead-no"]) == 1
        assert len(calls) == n, "the mirror was asked for a library whose licence forbids a copy"
        assert any(f["library"] == "dead-no" and "mirror copy" in f["why"] for f in BA.flags()), BA.flags()
    finally:
        EA.mirror_client = real


@test
def roles_fallbacks_and_kits():
    real_catalogue()
    P = {"genre": "banktest", "tracks": {"k": {"inst": {"type": "bank", "role": "keys"}},
                                         "d": {"inst": {"type": "bankkit", "role": "kit", "piece": "snare"}},
                                         "l": {"inst": {"type": "bank", "role": "lead"}}}}
    Q = B.prepare_project(P)
    assert Q["tracks"]["k"]["inst"] == {"type": "ep", "bright": 0.6}, Q["tracks"]["k"]["inst"]
    assert Q["tracks"]["d"]["inst"] == {"type": "kitsnare"}, Q["tracks"]["d"]["inst"]
    li = Q["tracks"]["l"]["inst"]
    assert li["type"] == "bank" and li["def"] == "test.ocarina.vcsl.small" and li["_preset"]["gain_db"] == -10
    for bad in ({"type": "bank", "role": "nope"}, {"type": "bankkit", "def": "test.ocarina.vcsl.small", "piece": "x"},
                {"type": "bank", "def": "synth.kit"}):
        try:
            B.prepare_project({"genre": "banktest", "tracks": {"x": {"inst": bad}}})
            raise AssertionError(f"accepted {bad}")
        except ValueError:
            pass


@test
def impulse_responses():
    """A definition of kind ir: validated, loaded (trimmed to the direct sound, unit energy), convolved by a return
    and by an fx of type "ir", listed in the render's bank uses; never playable as an instrument."""
    base = start_server()
    lid = "t-ir"
    root = os.path.join(SERVE, lid)
    os.makedirs(root, exist_ok=True)
    rng = np.random.default_rng(3)
    n = int(0.5 * SR)
    tail = rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / (0.25 * SR / 6.91))[:, None]   # RT60 0.25 s
    lead = np.zeros((int(0.02 * SR), 2))                                                       # 20 ms of silence first
    sf.write(os.path.join(root, "room.wav"), np.concatenate([lead, tail]) * 0.1, SR, subtype="FLOAT")
    click = np.zeros((int(0.1 * 48000), 1))
    click[480] = 0.5
    sf.write(os.path.join(root, "click48.wav"), click, 48000, subtype="FLOAT")                # mono, another rate
    files = [{"path": f"{lid}/{f}", "size": os.path.getsize(os.path.join(root, f)),
              "sha256": EA.sha256(os.path.join(root, f)), "url": f"{base}/{lid}/{f}"} for f in sorted(os.listdir(root))]
    lib = {"id": lid, "kind": "files", "required": False, "for": "test", "author": "Tester", "page": "https://example.org",
           "licence": {"name": "MIT", "spdx": "MIT", "checked_on": "https://example.org/licence", "checked": "2026-12-01",
                       "terms": "test", "attribution": "Test rooms by Tester, MIT"},
           "root": "bank", "path": lid, "size": "1 MB", "search_hint": "test", "files": files,
           "bank": {"format": "wav", "title": "Test rooms", "ratings": {}}}
    defs = {"t.ir.room": {"library": lid, "kind": "ir", "file": "room.wav", "roles": ["room_reverb"]},
            "t.ir.click": {"library": lid, "kind": "ir", "file": "click48.wav", "preset": {"fade_ms": 0}}}
    use_catalogue([lib], defs, {"t_ir": [{"role": "room_reverb", "def": "t.ir.room", "override": {"length_s": 0.3}}]})
    err, _ = B.validate()
    assert not [e for e in err if "t.ir" in e or lid in e or "t_ir" in e], err
    bad = dict(defs["t.ir.room"], file="room.sfz")
    assert B.definition_problems("x", bad, B.libraries()), "an .sfz accepted as an impulse response"
    assert B.definition_problems("x", dict(defs["t.ir.room"], preset={"pedal": 1}), B.libraries())
    h = B.load_ir("t.ir.room")
    assert h.shape[0] == 2 and abs(float((h[0] ** 2).sum()) - 1) < 1e-3, "not unit energy"
    assert int(np.argmax(np.abs(h[0]) > 0.1 * np.abs(h[0]).max())) < 0.003 * SR, "leading silence kept"
    c = B.load_ir("t.ir.click")
    assert c.shape[0] == 2 and np.allclose(c[0], c[1]) and abs(np.abs(c[0]).max() - 1) < 0.02, "mono click not unit"
    x = np.zeros((2, SR), np.float32)
    x[:, 1000] = 1.0
    y = B.convolve_ir(x, "t.ir.click")
    assert y.shape == x.shape and abs(int(np.argmax(np.abs(y[0]))) - 1000) <= 45, "click moved"   # 1 ms kept before it
    P = {"title": "t", "bpm": 120, "seed": 1, "genre": "t_ir",
         "tracks": {"k": {"inst": {"type": "kitsnare"}, "humanize_ms": 0, "sends": {"room": 1.0}}},
         "patterns": {"p": {"bars": 1, "k": "x..............."}}, "arrangement": [{"name": "s", "bars": 1, "play": ["p"]}],
         "mix": {"reverb": {"amount": 0}, "returns": {"room": {"type": "ir", "role": "room_reverb", "return_db": 0}}},
         "master": {"glue": False, "sat": 0}}
    stems = {}
    _, meta = render_stems(P, stems)
    wet = stems.get("(room)")
    assert wet is not None and np.abs(wet).max() > 1e-4, f"no wet signal ({sorted(stems)})"
    want = B.convolve_ir(stems["k"], "t.ir.room", preset={"length_s": 0.3})   # the pool's override cuts it to 0.3 s
    assert np.allclose(wet, want, atol=1e-4 * float(np.abs(want).max())), "the return is not the send convolved"
    full = B.convolve_ir(stems["k"], "t.ir.room")
    assert not np.allclose(want, full, atol=1e-4 * float(np.abs(want).max())), "the pool override did not reach the response"
    assert any(u["def"] == "t.ir.room" and u["library"] == lid for u in meta["bank"]), meta.get("bank")
    assert any("Test rooms" in c["text"] for c in B.project_credits(P)), "an ir return is not credited"
    assert np.array_equal(want, B.convolve_ir(stems["k"], "t.ir.room", preset={"length_s": 0.3})), "not deterministic"
    Q = json.loads(json.dumps(P))
    Q["mix"]["returns"] = {}
    Q["tracks"]["k"].pop("sends")
    dry, _ = render(Q)
    Q["tracks"]["k"]["fx"] = [{"type": "ir", "ir": "t.ir.room", "mix": 0.5}]
    wetfx, _ = render(Q)
    assert not np.allclose(dry, wetfx), "an ir fx changed nothing"
    for badp in ({"type": "bank", "def": "t.ir.room"},):
        try:
            B.prepare_project({"tracks": {"x": {"inst": badp}}})
            raise AssertionError("an impulse response accepted as an instrument")
        except ValueError:
            pass
    try:
        B.resolve_ir({"type": "ir", "ir": "test.ocarina.vcsl.small"})
        raise AssertionError("an instrument accepted as an impulse response")
    except ValueError:
        pass
    real_catalogue()


@test
def velocity_levels_monotone():
    """A definition's `velocity.levels` (the velocities where the library's level reaches a new maximum) makes level
    follow velocity where the library's layers overlap: Meatbass pizzicato fell 3 dB from MIDI 96 to 97 (vl3 to vl4),
    so 0.55-0.72 gave no level control (session 028)."""
    lv = {"velocity": {"levels": [[1, -40.0], [50, -30.0], [96, -20.0], [116, -19.5], [127, -18.0]]}}
    # the target runs linear in dB from the level at `min` (-40) to the level at `max` (-18)
    assert B.velocity(0.6, lv) == 50 / 127            # wants -26.8 dB: the loudest point at or under it is 50
    assert B.velocity(0.95, lv) == 116 / 127          # wants -19.1 dB: 116
    assert B.velocity(1.0, lv) == 1.0 and B.velocity(0.0, lv) == 1 / 127
    real_catalogue()
    d = B.definitions()["bass.upright.meatbass.pizz"]
    lib = B.libraries()[d["library"]]
    test_bank = os.environ["SPECTRE_BANK"]
    os.environ["SPECTRE_BANK"] = os.path.join(B.cache_root(), "bank")   # the machine's bank, read only
    try:
        if not B.installed(d, lib):
            raise Skip("Meatbass is not installed (engine_assets.py bank install meatbass)")
        needs("sfizz")
        path = os.path.join(B.library_dir(lib), d["file"])
    finally:
        os.environ["SPECTRE_BANK"] = test_bank
    vs = [0.55, 0.6, 0.65, 0.72, 0.85]
    hd = [B.velocity(v, d["preset"]) for v in vs]
    assert hd == sorted(hd), hd
    step, rr = int(0.7 * SR), 4
    msgs, t, at = [], 0, []
    for h in hd:
        for _ in range(rr):                       # every round robin of the layer, so the mean is the layer's level
            msgs += [[t, "on", 43, h], [t + int(0.6 * SR), "off", 43, 0.0]]
            at.append(t)
            t += step
    msgs.sort(key=lambda m: (m[0], m[1] == "on"))
    y = B.run_player(dict(player="sfizz", path=path, sr=SR, total_n=t + SR,
                          msgs=msgs, tune_hz=440.0, bank=0, program=0, defines={}, channel=0)).mean(0)
    db = [20 * np.log10(np.sqrt((y[a:a + int(0.3 * SR)] ** 2).mean()) + 1e-12) for a in at]
    lev = [float(np.mean(db[i * rr:(i + 1) * rr])) for i in range(len(vs))]
    assert all(b >= a - 0.3 for a, b in zip(lev, lev[1:])), [round(x, 1) for x in lev]
    assert lev[3] - lev[0] > 0.5 and lev[4] - lev[0] > 1.0, [round(x, 1) for x in lev]


@test
def measured_maps_correct_the_real_samples():
    """Retro 030 G9: the stored maps (engine/bank_measured) bring the worst samples of the installed instruments to
    pitch through the player, read as the bank reads them (librarian.f0_cents: YIN, energy-weighted from the onset;
    030 retro G12, G13). The Headroom piano's stretched top (A7, key 105: +49 cents), Emily's soft low C# (key 37)
    and Growlybass's E sample (key 40, the bass's E1 with its +12 transpose: +33 on its first forte round robin) each
    read off as measured without the fix (engine 1) and within 1 cent with it (engine 2); a held section over its
    first second (a viola A3, +4.5). An instrument that is not installed is skipped."""
    import librarian as LB
    real_catalogue()
    cases = [("piano.grand.headroom", "Samples/HEADROOM PIANO LEVEL1 CLOSE 105.flac"),
             ("guitar.electric.emily", "notes/db2_p_rr1.wav"),
             ("bass.electric.growlybass", "sustain/e2_f_rr1.wav"),
             ("strings.violas.vsco", "Strings/Viola Section/susvib/ViolaEns_susvib_A3_v2_1.wav")]
    test_bank = os.environ["SPECTRE_BANK"]
    os.environ["SPECTRE_BANK"] = os.path.join(B.cache_root(), "bank")   # the machine's bank, read only
    ran = 0
    try:
        for did, smp in cases:
            d = B.definitions()[did]
            if not B.installed(d, B.libraries()[d["library"]]):
                continue
            needs("sfizz")
            m = B.measured(did)
            assert m and smp in m["tune"], (did, smp)
            d, path = LB._def_sfz(did)
            r = next(r for r in LB._played_regions(d, path) if r["sample"] == smp)
            held = d.get("intonation") == "held"
            v = max(1, (r["lovel"] + r["hivel"]) // 2)
            msgs = [[0, "on", r["key"], v / 127], [int(3.4 * SR), "off", r["key"], 0.0]]
            job = dict(player="sfizz", path=path, sr=SR, total_n=4 * SR, msgs=msgs, tune_hz=440.0, bank=0,
                       program=0, defines=dict(d.get("defines") or {}), channel=0)
            fix = {k: m[k] for k in ("tune", "volume") if k in m}
            f = 440.0 * 2 ** ((r["sounds"] - 69) / 12)
            w = LB.HELD_WINDOW if held else LB.PLUCK_WINDOW
            raw, fixed = (LB.f0_cents(B.run_player(j).mean(axis=0).astype(np.float64), SR, f, *w)
                          for j in (job, dict(job, fix=fix)))
            assert raw is not None and abs(raw + m["tune"][smp]) < 6, (did, raw, m["tune"][smp])  # round robins
            assert fixed is not None and abs(fixed) < 1.0 + abs(raw + m["tune"][smp]), (did, raw, fixed)
            ran += 1
    finally:
        os.environ["SPECTRE_BANK"] = test_bank
    if not ran:
        raise Skip("none of the measured instruments is installed")
    # the key zone the piano's map leaves alone: its top key reads -37 to +22 over its layers (no stable pitch)
    assert not any(" 108." in s for s in B.measured("piano.grand.headroom")["tune"])


@test
def site_credits_shape():
    real_catalogue()
    d = B.site_credits()   # test pools and test definitions are never credited
    assert d["libraries"] == [] or all(r["licence"]["spdx"] for r in d["libraries"])
    assert not any(r["id"] == "vcsl-ocarina-small" for r in d["libraries"])


shutil.rmtree(TMP, ignore_errors=True)
bad = [r for r in RESULTS if not r[1]]
print(f"\n{len(RESULTS) - len(bad)} passed, {len(bad)} failed" + (" (end-to-end skipped: --offline)" if OFFLINE else ""))
sys.exit(1 if bad else 0)
