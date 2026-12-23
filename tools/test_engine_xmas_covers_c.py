"""Engine gaps from sessions 039-041, part c.

040 G1  clarity.kick_under_bass over every section renders the project once, with only the kick and the bass, and
        cuts the stems at the sections (engine/checks/stem_spans.py); it rendered the whole band once per section.
        parts.drop_clearance over two drops does the same.
Run: python3 -m pytest -q tools/test_engine_xmas_covers_c.py"""
import json
import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import studio as ST  # noqa: E402
from test_engine_dinner_jazz import _ctx  # noqa: E402
from checks import audio as A, registry as RG, stem_spans as SS  # noqa: E402

PARAMS = {"sub_hz": 120, "lo_hz": 40, "min_db": 6, "sections": "all"}
# The bass ducks under the snare (a track the check does not read), one section turns the kick down, one ramps it up,
# one holds only its tail. The first section has neither: a window render drops a hit humanized to before 0:00, which
# the mix plays, so there the two methods differ by that hit.
PROJECT = {
    "bpm": 120, "seed": 5, "seeds": "per-track", "engine": 3,
    "tracks": {"kick": {"inst": {"type": "kick"}, "role": "kick", "bus": "drums", "send_reverb": 0.2},
               "snare": {"inst": {"type": "snare"}, "role": "snare", "bus": "drums"},
               "bass": {"inst": {"type": "sub"}, "role": "bass", "gain_db": 3,
                        "sidechain": {"source": "snare", "depth": 0.7}},
               "keys": {"inst": {"type": "ep"}, "role": "keys", "send_reverb": 0.3}},
    "buses": {"drums": {"gain_db": -2}},
    "patterns": {"dr": {"bars": 1, "kick": "x.......x.......", "snare": "....x.......x..."},
                 "sn": {"bars": 1, "snare": "....x.......x..."},
                 "b": {"bars": 1, "bass": "0:A1:4 4:C2:4 8:E2:4 12:G1:4"},
                 "k": {"bars": 1, "keys": "0:C4:8 8:E4:8"}},
    "arrangement": [{"name": "in", "bars": 1, "play": ["k"]},
                    {"name": "a", "bars": 2, "play": ["dr", "b", "k"]},
                    {"name": "b", "bars": 2, "play": ["dr", "b"], "auto": {"kick": {"gain_db": -9}}},
                    {"name": "c", "bars": 2, "play": ["sn", "b", "k"]},
                    {"name": "d", "bars": 2, "play": ["dr", "b", "k"], "auto": {"kick": {"gain_db": [-12, 0]}}}]}


@pytest.fixture
def song(tmp_path, monkeypatch):
    """(a ctx whose render is PROJECT's, the list of the keyword arguments of every render made after it)."""
    monkeypatch.setenv("SPECTRE_STEM_CACHE", "0")
    meta = A.ctx_quiet(lambda: ST.render(PROJECT, quiet=True))[1]
    meta.pop("_premaster", None)
    pj = tmp_path / "v001.project.json"
    pj.write_text(json.dumps(PROJECT))
    tracks = {t: {k: tr[k] for k in ("inst", "role")} for t, tr in PROJECT["tracks"].items()}
    c = _ctx({"palette": {"tracks": tracks}, "groove": {"patterns": PROJECT["patterns"]},
              "form": {"arrangement": [{k: s[k] for k in ("name", "bars", "play")} for s in PROJECT["arrangement"]]}})
    c.c["render"], c.c["meta"] = {"ver": "v001", "project": str(pj)}, meta
    calls, real = [], ST.render

    def counted(P, **kw):
        calls.append(dict(kw, sounding={t for t, tr in P["tracks"].items() if not tr.get("mute")}))
        return real(P, **kw)
    monkeypatch.setattr(ST, "render", counted)
    return c, calls


def _kub(c, **p):
    return RG.get("clarity.kick_under_bass").fn(c, "mix", dict(PARAMS, **p))


def test_040_g1_every_section_from_one_render_of_kick_and_bass(song):
    c, calls = song
    r = _kub(c)
    assert list(r["value"]) == ["a", "b", "c", "d"], r          # "in" has neither
    assert len(calls) == 1 and calls[0]["sounding"] == {"kick", "bass"}, calls
    _kub(c)
    assert len(calls) == 1


def test_040_g1_same_numbers_and_verdict_as_a_window_per_section(song):
    c, calls = song
    TH = A.third()
    sel = (TH >= PARAMS["lo_hz"]) & (TH < PARAMS["sub_hz"])
    old = {}
    for s in ("a", "b", "c", "d"):
        b = A.stem_bands(c, s)["bands"]
        old[s] = float(10 * np.log10(b["bass"][sel].sum() / b["kick"][sel].sum()))
    assert len(calls) == 4
    assert max(old.values()) - min(old.values()) > 3, old   # the sections differ: a wrong cut would show
    for lim in (min(old.values()) - 1, sum(old.values()) / 4):
        r = _kub(c, min_db=lim)
        assert all(abs(r["value"][s] - old[s]) <= 0.1 for s in old), (r, old)
        assert r["fail"] == any(v < lim for v in old.values())


def test_040_g1_isolated_stems_are_the_full_mix_stems(song):
    """The tracks left out still key the ducking: the stems are the full render's, sample for sample."""
    def stems(P):
        out = {}
        A.ctx_quiet(lambda: ST.render(P, stem_hook=lambda n, st: out.__setitem__(n, st.copy()), quick_master=False,
                                      quiet=True))
        return out
    full, alone = stems(PROJECT), stems(SS.only_tracks(PROJECT, {"kick", "bass"}))
    assert not {"snare", "keys"} & set(alone)
    for t in ("kick", "bass"):
        assert np.array_equal(full[t], alone[t]), t
    free = json.loads(json.dumps(PROJECT))
    del free["tracks"]["bass"]["sidechain"]
    assert not np.array_equal(full["bass"], stems(free)["bass"])   # the ducking is really heard


def test_040_g1_shared_seeds_keep_the_whole_band():
    P = dict(PROJECT, seeds="shared")
    assert SS.only_tracks(P, {"kick"}) is P


def test_040_g1_peak_keeps_the_shared_window(song):
    c, calls = song
    r = _kub(c, sections="peak")
    assert len(r["value"]) == 1 and len(calls) == 1 and calls[0]["window"], (r, calls)


def test_040_g1_drop_clearance_reads_two_drops_from_one_render(song, monkeypatch):
    from checks import genre_electronic as GE
    c, calls = song
    monkeypatch.setattr(GE, "layer_tracks", lambda ctx, ly: {"keys"})
    monkeypatch.setattr(GE, "midbass_tracks", lambda ctx: ["bass"])
    monkeypatch.setattr(GE, "sec_type", lambda ctx, s: "drop" if s["name"] in ("a", "d") else "intro")
    p = {"band_hz": [40, 1000], "min_db": -60, "max_drops": 2}
    r = RG.get("parts.drop_clearance").fn(c, "parts", p)
    assert len(calls) == 1 and calls[0]["sounding"] == {"keys", "bass"}, calls
    TH = A.third()
    m = (TH >= 40) & (TH <= 1000)
    old = [A.stem_bands(c, s)["bands"] for s in ("a", "d")]
    old = min(10 * np.log10(b["bass"][m].sum() / b["keys"][m].sum()) for b in old)
    assert abs(r["value"] - old) <= 0.15, (r, old)
