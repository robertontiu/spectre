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
