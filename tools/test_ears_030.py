"""Ears and checks fixed after track 030's pass 2 retro (gaps G3, G5, G6, G7, G10).

Each test fails on the code before its fix and passes with it."""
import json
import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))

import checks as CK  # noqa: E402,F401  (registers every check)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402


def _ctx(P, genre="hiphop", step="melody"):
    wf = W.load(genre)
    L = LY.split(P, bass=wf["bass"], tempo_layer=W.tempo_layer(wf))[0]
    return Ctx(None, unit=W.unit_of(wf, step), steps=[step], layers=L, genre=genre, wf=wf)


# ------------------------------------------------------------------ G3: melody.phrase_rests per lead track
def _eighths(bar_from, bars, note="C5"):
    s0 = (bar_from - 1) * 16
    return " ".join(f"{s0 + i * 2}:{note}:2" for i in range(bars * 8))


def _two_leads(a, b):
    P = {"title": "g3", "bpm": 120, "key": "C major",
         "tracks": {"leadA": {"inst": {"type": "pluck"}, "role": "lead"},
                    "leadB": {"inst": {"type": "pluck"}, "role": "lead"}},
         "patterns": {"tune": {"bars": 8}},
         "arrangement": [{"name": "outro", "bars": 8, "play": ["tune"]}]}
    if a:
        P["patterns"]["tune"]["leadA"] = a
    if b:
        P["patterns"]["tune"]["leadB"] = b
    return P


def _phrase(P):
    p = CF.effective("melody.phrase_rests", "melody", "hiphop")["params"]
    return RG.get("melody.phrase_rests").fn(_ctx(P), "melody", dict(p, given_exempt=False))


def test_phrase_rests_hand_over_is_two_phrases():
    r = _phrase(_two_leads(_eighths(1, 4), _eighths(5, 4, "E5")))
    assert abs(r["value"] - 4.0) < 1e-6, r
    assert "leadA" in r["items"][0] or "leadB" in r["items"][0], r


def test_phrase_rests_one_track_long_line_still_reads():
    r = _phrase(_two_leads(_eighths(1, 8), None))
    assert abs(r["value"] - 8.0) < 1e-6, r


# ------------------------------------------------------------------ G5: the seam ear's onset density in a dense section
def _wall_fixture(sr=44100, bpm=120.0):
    """8 bars of a sparse verse (kick and snare in quarters, a soft tone), then 8 bars of a full chorus: sustained
    distorted chords loud over kick, snare and hat in eighths, with one very loud hit at the chorus's start."""
    import seams as SE
    bar = 4 * 60 / bpm
    n = int(16 * bar * sr)
    t = np.arange(n) / sr
    rng = np.random.default_rng(7)
    y = np.zeros(n)

    def hit(t0, kind, amp):
        i0 = int(t0 * sr)
        k = np.arange(int(0.25 * sr))
        if kind == "kick":
            x = np.sin(2 * np.pi * (50 + 80 * np.exp(-k / sr * 30)) * k / sr) * np.exp(-k / sr * 12)
        elif kind == "snare":
            x = rng.standard_normal(len(k)) * np.exp(-k / sr * 25)
        else:
            x = np.diff(rng.standard_normal(len(k)) * np.exp(-k / sr * 60), prepend=0)
        m = min(len(x), n - i0)
        y[i0:i0 + m] += amp * x[:m]
    eighth = bar / 8
    for i in range(0, 64, 2):      # verse: quarters
        hit(i * eighth, "kick" if i % 4 == 0 else "snare", 0.3)
    v = t < 8 * bar
    y += v * 0.02 * np.sin(2 * np.pi * 220 * t)
    for i in range(64, 128):       # chorus: eighths
        hit(i * eighth, "kick" if i % 4 == 0 else "snare" if i % 4 == 2 else "hat", 1.0)
    saw = sum(((f * t) % 1.0) * 2 - 1 for f in (110.0, 164.8, 220.0, 277.2, 329.6))
    y += (~v) * 0.6 * np.tanh(4 * saw)
    hit(8 * bar, "snare", 6.0)     # one loud hit sets the track's maximum
    y = 0.5 * y / np.abs(y).max()
    return np.stack([y, y]).astype(np.float32), np.arange(17) * bar, SE


def test_seams_onsets_in_a_dense_chorus():
    y, edges, SE = _wall_fixture()
    F = SE.features(y, edges)
    assert F["rate_from"] == "audio"
    assert F["rate"][9:16].mean() >= 3.0, F["rate"]     # bars 10-16 (the loud hit's bar left out)


def test_seams_density_from_the_notes():
    y, edges, SE = _wall_fixture()
    ev = {"kit": [{"t": float(i * edges[1] / 8), "v": 0.8, "m": None} for i in range(128) if i >= 64 or i % 2 == 0]}
    F = SE.features(y, edges, {"events": ev})
    assert F["rate_from"] == "notes"
    assert abs(F["rate"][12] - 4.0) < 1e-6 and abs(F["rate"][2] - 2.0) < 1e-6, F["rate"]



# ------------------------------------------------------------------ G5b: the ride's tension reads the same onset density
def _wall_track(tmp_path, events=None):
    """The G5 fixture as a render the ride listens to: wav, a meta with a verse and a chorus (and `events`)."""
    import types
    import soundfile as sf
    import tension as TN
    y, edges, SE = _wall_fixture()
    bar = float(edges[1])
    wav, mp = tmp_path / "v001.wav", tmp_path / "v001.meta.json"
    sf.write(str(wav), y.T, 44100)
    meta = {"bpm": 120, "duration": 16 * bar, "rms_hop": 0.05, "stems_rms": {}, "events": events or {},
            "sections": [{"name": "verse", "start": 0.0, "end": 8 * bar, "bar0": 1, "bars": 8},
                         {"name": "chorus", "start": 8 * bar, "end": 16 * bar, "bar0": 9, "bars": 8}]}
    mp.write_text(json.dumps(meta))
    T = TN.Track(types.SimpleNamespace(map=str(mp), genre="pop_rock"), str(wav), meta, str(mp))
    return T, TN, SE


def _audio_rate(T):
    return np.array([((T.peaks >= T.edges[i]) & (T.peaks < T.edges[i + 1])).sum() / (T.edges[i + 1] - T.edges[i])
                     for i in range(T.nb)])


def test_tension_onsets_in_a_dense_chorus(tmp_path):
    """The ride's audio onsets are the seam ear's (seams.onset_times): the full chorus reads its eighths, and its onset
    component stands above the sparse verse's (the global-max picker read the chorus as nearly empty)."""
    T, TN, SE = _wall_track(tmp_path)
    assert np.array_equal(T.peaks, SE.onset_times(T.on))
    rate = _audio_rate(T)
    assert rate[9:16].mean() >= 3.0, rate
    _, comp = TN.tension_curve(T)
    assert comp["onsets"][9:16].mean() > comp["onsets"][1:8].mean(), comp["onsets"]


def test_tension_density_from_the_notes(tmp_path):
    """With the render's events, the notes half of the onset component is seams.event_rate (performed onsets merged
    within 40 ms): a verse played by two tracks in unison reads as many onsets as it has strokes, not twice as many."""
    edges = _wall_fixture()[1]
    e8 = float(edges[1]) / 8
    ev = {"kick": [{"t": i * e8, "v": 0.8, "m": None} for i in range(0, 128, 2)],
          "bass": [{"t": i * e8, "v": 0.8, "m": 40} for i in range(0, 64, 2)],
          "hat": [{"t": i * e8, "v": 0.8, "m": None} for i in range(65, 128, 2)]}
    T, TN, SE = _wall_track(tmp_path, ev)
    _, comp = TN.tension_curve(T)
    rev = SE.event_rate(T.meta, T.edges)
    assert abs(rev[2] - 2.0) < 1e-6 and abs(rev[12] - 4.0) < 1e-6, rev
    assert abs(T.rate(T.edges[12], T.edges[13]) - rev[12]) < 1e-9      # fills and approaches read the same density
    want = 0.5 * TN._z(np.log2(_audio_rate(T) + 0.5)) + 0.5 * TN._z(np.log2(rev + 0.5))
    assert np.allclose(comp["onsets"], want), (comp["onsets"], want)

# ------------------------------------------------------------------ G6: ring.tone reads the premaster
class _ListenCtx:
    """A context with one render on disk whose listen runs are recorded, not run."""
    def __init__(self, d, premaster=True):
        self.render = {"ver": "v001", "wav": str(d / "v001.wav"), "premaster": str(d / "v001.premaster.wav"),
                       "meta": str(d / "v001.meta.json"), "project": str(d / "v001.project.json")}
        for k in ("wav", "meta", "project") + (("premaster",) if premaster else ()):
            open(self.render[k], "w").close()
        self.calls = []

    def listen(self, mode, wav=None, extra=()):
        self.calls.append((mode, wav))
        return {"ride": {"ring": [{"hz": 659.5, "note": "E5", "excess_db": -2.9, "span": "x", "flag": True}]}}


def test_ring_tone_listens_to_the_premaster(tmp_path):
    c = _ListenCtx(tmp_path)
    r = RG.get("ring.tone").fn(c, "mix", {})
    assert c.calls == [("ring", c.render["premaster"])], c.calls
    assert r["fail"] and "premaster" in r["note"], r
    assert "ring" in RG.get("ring.tone").prefetch and "ring" in CK.PREFETCH


def test_ring_tone_without_a_premaster_reads_the_quick_master(tmp_path):
    c = _ListenCtx(tmp_path, premaster=False)
    r = RG.get("ring.tone").fn(c, "mix", {})
    assert c.calls == [("ring", None)], c.calls
    assert "quick master" in r["note"], r


# ------------------------------------------------------------------ G7: mix.section_contour's reference is this pass's
def _contour_session(rd, pass2_premix):
    from checks import audio as AU
    arr = [{"name": "verse", "bars": 4, "play": ["beat"]}, {"name": "chorus", "bars": 4, "play": ["beat", "tune"]}]

    def proj(mix):
        P = {"bpm": 120, "tracks": {"snare": {"inst": {"type": "snare"}}}, "patterns": {},
             "arrangement": [dict(a) for a in arr]}
        if mix:
            P["tracks"]["snare"]["gain_db"] = -8.5
        return P
    rd.mkdir()
    # pass 1: v001-v002 before the mix, v003 mixed (the published render); the reopen at v003; pass 2: v004-v006
    for ver, mix in (("v001", False), ("v002", False), ("v003", True), ("v004", True), ("v005", not pass2_premix),
                     ("v006", True)):
        (rd / f"{ver}.project.json").write_text(json.dumps(proj(mix)))
        (rd / f"{ver}.premaster.wav").write_bytes(b"")

    class C:
        P = proj(True)
        layers = {}                   # no layers to render a mix-less reference from (the real case: G7b below)
        wf = None
        render = {"ver": "v006"}
        state = {"passes": [{"n": 2, "kind": "new_version", "unit": "palette", "render": "v003", "ledger_block": 3}]}
        ledger = {"blocks": [{"n": 1, "render": {"version": "v002"}}, {"n": 2, "render": {"version": "v003"}},
                             {"n": 3, "render": {"version": "v003"}}, {"n": 4, "render": {"version": "v005"}}]}

        @staticmethod
        def renders_dir():
            return str(rd)
    return AU, C


def test_section_contour_never_reads_an_earlier_pass(tmp_path):
    AU, C = _contour_session(tmp_path / "renders", pass2_premix=False)
    assert AU._reference_render(C) is None          # v002 is pass 1's pre-mix render: another cast
    assert AU.mixless_project(C) is None


def test_section_contour_reads_this_pass_premix_render(tmp_path):
    AU, C = _contour_session(tmp_path / "renders", pass2_premix=True)
    assert os.path.basename(AU._reference_render(C)) == "v005.premaster.wav"
    assert AU.pass_floor(C) == (2, 3)


# ------------------------------------------------------------------ G7b: with no pre-mix render in the pass, a mix-less one
def _premix_session(sdir):
    """A reopened session whose every render carries the mix layer (pass 1's pre-mix render v001 is below the floor):
    a kit whose snare plays only in the chorus, mixed 9 dB down. -> (Ctx factory, the mixed project)."""
    import soundfile as sf
    import studio as ST
    wf = W.load("hiphop")
    P = {"title": "g7b", "bpm": 120, "seed": 3, "seeds": "per-track",
         "tracks": {"kick": {"inst": {"type": "kick"}}, "snare": {"inst": {"type": "snare"}}},
         "patterns": {"beat": {"bars": 1, "kick": "X.......X......."},
                      "back": {"bars": 1, "snare": "....X.......X..."}},
         "arrangement": [{"name": "verse", "bars": 2, "play": ["beat"]},
                         {"name": "chorus", "bars": 2, "play": ["beat", "back"]}]}
    L = LY.split(P, bass=wf["bass"], tempo_layer=W.tempo_layer(wf))[0]
    L.setdefault("mix", {}).setdefault("tracks", {})["snare"] = {"gain_db": -9.0}
    LY.write_layers(str(sdir / "project"), L)
    mixed = LY.merge(L, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])[0]
    rd = sdir / "renders"
    rd.mkdir()
    for ver, proj in (("v001", P), ("v002", mixed)):       # v001: pass 1 before its mix; v002: pass 2's render
        mix, meta = ST.render(json.loads(json.dumps(proj)), quiet=True)
        pre = meta.pop("_premaster")
        meta.pop("bank", None)
        (rd / f"{ver}.project.json").write_text(json.dumps(proj))
        sf.write(str(rd / f"{ver}.wav"), mix.T, 44100, subtype="PCM_16")
        sf.write(str(rd / f"{ver}.premaster.wav"), pre.T, 44100, subtype="FLOAT")
        (rd / f"{ver}.meta.json").write_text(json.dumps(meta, default=float))
    (sdir / "v2.json").write_text(json.dumps({"genre": "hiphop", "passes": [
        {"n": 2, "kind": "new_version", "unit": "palette", "render": "v001", "ledger_block": 1}]}))
    (sdir / "ledger.json").write_text(json.dumps({"blocks": [{"n": 1, "render": {"version": "v001"}}]}))
    return (lambda: Ctx(str(sdir), unit="mix", steps=["mix"], genre="hiphop", wf=wf)), mixed


def test_section_contour_renders_a_mixless_reference(tmp_path, monkeypatch):
    """A reopened pass with no pre-mix render of its own: the check reads a render of the current layers with the
    mix layer emptied (not v001, an earlier pass's), equal to the contour against that render made by hand; a second
    run reads it back from the check cache without rendering."""
    import studio as ST
    from checks import audio as AU
    monkeypatch.setenv("SPECTRE_STEM_CACHE", "0")
    mk, mixed = _premix_session(tmp_path / "s")
    c = mk()
    assert c.render and c.render["ver"] == "v002", c.render
    assert AU._reference_render(c) is None
    chk = RG.get("mix.section_contour")
    r = chk.fn(c, "mix", {"max_lu": 1.5})
    assert not r.get("skip") and isinstance(r["value"], dict), r
    assert "mix layer emptied" in r["note"] and "v001" not in r["note"].split(":")[0], r
    ref = AU.mixless_project(c)
    assert not AU.has_mix(ref) and AU.has_mix(mixed)
    pre, _ = ST.render(json.loads(json.dumps(ref)), quiet=True, quick_master=False)
    spans = AU.section_spans(c)
    a, b = AU._contour(AU.audio(c, "premaster"), spans), AU._contour(pre, spans)
    want = {k: round(a[k] - b[k], 2) for k in a}
    assert r["value"] == want, (r["value"], want)
    assert want["chorus"] < -0.5                          # the snare 9 dB down: the chorus fell against the verse

    def boom(*a, **k):
        raise AssertionError("rendered again")
    monkeypatch.setattr(ST, "render", boom)
    r2 = chk.fn(mk(), "mix", {"max_lu": 1.5})
    assert r2["value"] == r["value"] and "check cache" in r2["note"], r2


# ------------------------------------------------------------------ G10: mix.aliasing keyed per stage
def _aliasing_run(tmp_path, monkeypatch, bus_fx, amp_drive, tag):
    """mix.aliasing on a synthetic capture (a kit bus chain with a sat stage, a guitar amp) as the check runs it: a
    new project file each call (so the whole-result memo misses), the stage memo in the session folder. -> (result,
    {"chain": n, "post": n} measurements)."""
    import instruments as I
    from checks import audio as AU
    from checks import mix_space as MS
    sr = 44100
    t = np.arange(int(1.2 * sr)) / sr
    x = (np.sin(2 * np.pi * 1700 * t) * 0.6 + np.sin(2 * np.pi * 2300 * t) * 0.3).astype(np.float32)
    st = np.stack([x, x * 0.9])
    proj = tmp_path / f"{tag}.project.json"
    proj.write_text(json.dumps({"bus": bus_fx, "amp": amp_drive}))
    monkeypatch.setattr(MS, "capture_nl", lambda ctx, nl, posts: (
        {"bpm": 120}, "chorus", 4410, len(x),
        {"kit": (st.copy(), [dict(f) for f in bus_fx])},
        {"gtr": ("eguitar", {"drive": amp_drive}, x.copy(), [{"type": "eq", "hz": 900, "gain_db": 2}])}))
    monkeypatch.setattr(AU, "window_section", lambda ctx, s=None: {"name": "chorus", "start": 0.0, "end": 1.2})
    n = {"chain": 0, "post": 0}
    cp, pp = MS.chain_pair, MS.post_pair

    def cpw(*a, **kw):
        n["chain"] += 1
        return cp(*a, **kw)

    def ppw(*a, **kw):
        n["post"] += 1
        return pp(*a, **kw)
    monkeypatch.setattr(MS, "chain_pair", cpw)
    monkeypatch.setattr(MS, "post_pair", ppw)

    class C:
        sdir = str(tmp_path / "sess")
        render = {"ver": "v001", "project": str(proj)}

        @staticmethod
        def _once(key, fn):
            return fn()
    p = CF.effective("mix.aliasing", "mix", "pop_rock")["params"]
    assert "eguitar" in p["post_types"] and I.POST.get("eguitar")
    return RG.get("mix.aliasing").fn(C, "mix", p), n


def test_aliasing_stage_memo_hits_on_a_mix_change(tmp_path, monkeypatch):
    os.makedirs(tmp_path / "sess")
    bus = [{"type": "comp", "threshold_db": -20}, {"type": "sat", "amount": 0.6}, {"type": "eq", "hz": 3000,
                                                                                      "gain_db": -2},
           {"type": "gain", "db": -1.0}]
    r1, n1 = _aliasing_run(tmp_path, monkeypatch, bus, 4.0, "v1")
    assert n1 == {"chain": 1, "post": 1}, n1
    assert set(r1["value"]) == {"kit", "gtr (eguitar amp)"}, r1
    bus2 = [dict(f) for f in bus]
    bus2[-1]["db"] = -3.0                                 # the bus's trailing gain: a mix-only change
    r2, n2 = _aliasing_run(tmp_path, monkeypatch, bus2, 4.0, "v2")
    assert n2 == {"chain": 0, "post": 0}, n2              # nothing measured again
    os.environ["SPECTRE_CHECK_CACHE"] = "0"
    try:
        r2u, n2u = _aliasing_run(tmp_path, monkeypatch, bus2, 4.0, "v2u")
    finally:
        del os.environ["SPECTRE_CHECK_CACHE"]
    assert n2u == {"chain": 1, "post": 1} and r2["value"] == r2u["value"], (r2, r2u)   # the uncached run's values
    bus3 = [dict(f) for f in bus]
    bus3[1]["amount"] = 0.9                               # the sat's own amount: that stage again, the amp not
    r3, n3 = _aliasing_run(tmp_path, monkeypatch, bus3, 4.0, "v3")
    assert n3 == {"chain": 1, "post": 0}, n3
    r4, n4 = _aliasing_run(tmp_path, monkeypatch, bus, 6.0, "v4")   # the amp's drive: the amp again, the bus not
    assert n4 == {"chain": 0, "post": 1}, n4


def test_aliasing_head_then_tail_is_the_whole_chain():
    """The stage memo splits a chain after its last nonlinear stage; the samples equal the whole chain's own run."""
    from checks import mix_space as MS
    rng = np.random.default_rng(3)
    x = (rng.standard_normal((2, 22050)) * 0.3).astype(np.float32)
    fx = [{"type": "eq", "hz": 500, "gain_db": 3}, {"type": "drive", "db": 14}, {"type": "lowshelf", "hz": 200,
                                                                                    "gain_db": -2},
          {"type": "comp"}, {"type": "gain", "db": -4}]
    a, b = MS.chain_pair(x, fx, 120, {"drive"}, 32)
    h = MS.chain_pair(x, fx[:2], 120, {"drive"}, 32)
    a2, b2 = MS.chain_tail(h[0], fx[2:], 120, 32, False), MS.chain_tail(h[1], fx[2:], 120, 32, True)
    assert np.array_equal(a, a2) and np.array_equal(b, b2)
