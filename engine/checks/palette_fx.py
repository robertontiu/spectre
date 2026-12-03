"""Palette checks on a track's effect settings, read from the layers (no render needed).

palette.chorus_swing: a chorus is a delay line swept by an LFO; the swept copy is pitch-shifted by the delay's rate
of change, 1 - d'(t), so a sine sweep of amplitude D seconds at r Hz bends the wet copy by up to
1200 log2(1 + 2 pi r D) cents. Retro 030 G9: the owner heard 030's clean guitars as out of tune for the whole song;
their solo stems read within 3 cents, and their chorus (depth 0.45-0.5 at 0.6-0.8 Hz) swung the wet copy by
+-33 to 40 cents (measured on a 440 Hz sine through the engine's chain).
"""
import math

from .registry import check
from .music import R, skip

# pedalboard's Chorus (JUCE dsp::Chorus) sweeps its delay by depth x 10 ms: fitted to the wet pitch of a 440 Hz sine
# through studio.fx_chain's chorus at 0.8 Hz, depth 0.05 / 0.1 / 0.25 / 0.45 -> +-4.4 / 8.7 / 22 / 39 cents measured,
# 4.3 / 8.7 / 21.6 / 38.8 by the formula; at 0.6 Hz depth 0.5 -> +-33 measured, 32.6 by the formula (2026-12-02).
PB_DEPTH_MS = 10.0
SYNTH_CHORUS = ("cleanguitar",)   # engine/instruments.py clean_amp: a stereo chorus of 2.5 x chorus + 0.5 ms


def swing_cents(rate_hz, depth_ms):
    """The wet copy's largest pitch bend (cents) for a sine-swept delay of +-depth_ms at rate_hz."""
    x = 2 * math.pi * float(rate_hz) * float(depth_ms) / 1000.0
    return 1200 * math.log2(1 + x) if x > 0 else 0.0


def _fx_lists(tr):
    """(where, fx list) of a track: its own fx, its instrument's, and each layer's and layer instrument's."""
    out = [("fx", tr.get("fx")), ("inst.fx", (tr.get("inst") or {}).get("fx"))]
    for i, ly in enumerate(tr.get("layers") or []):
        out += [(f"layers[{i}].fx", ly.get("fx")), (f"layers[{i}].inst.fx", (ly.get("inst") or {}).get("fx"))]
    return [(w, f) for w, f in out if isinstance(f, list)]


def choruses(tr):
    """Every chorus a track runs: [(where, rate Hz, sweep ms, swing cents)]."""
    out = []
    for w, fl in _fx_lists(tr):
        for i, fx in enumerate(fl):
            if isinstance(fx, dict) and fx.get("type") == "chorus" and float(fx.get("mix", 0.5)) > 0:
                rate, ms = float(fx.get("rate", 0.8)), PB_DEPTH_MS * float(fx.get("depth", 0.25))
                out.append((f"{w}[{i}]", rate, ms, swing_cents(rate, ms)))
    insts = [("inst", tr.get("inst"))] + [(f"layers[{i}].inst", ly.get("inst"))
                                          for i, ly in enumerate(tr.get("layers") or [])]
    for w, inst in insts:
        if isinstance(inst, dict) and inst.get("type") in SYNTH_CHORUS and float(inst.get("chorus", 0.5)) > 0:
            rate, ms = float(inst.get("chorus_rate", 0.8)), 2.5 * float(inst.get("chorus", 0.5)) + 0.5
            out.append((f"{w}.chorus", rate, ms, swing_cents(rate, ms)))
    return out


@check("palette.chorus_swing")
def chorus_swing(ctx, step, p):
    """Per track whose role is in `roles`: every chorus's wet pitch swing, at most `max_cents`."""
    roles = set(p.get("roles") or [])
    lim = float(p.get("max_cents", 15))
    bad, worst, n = [], 0.0, 0
    for t, tr in ctx.tracks.items():
        if roles and ctx.role(t) not in roles and ctx.canon_role(t) not in roles:
            continue
        for w, rate, ms, c in choruses(tr):
            n += 1
            worst = max(worst, c)
            if c > lim + 0.05:
                bad.append(f"{t}: {w} swings the wet copy +-{c:.0f} cents ({rate:g} Hz over +-{ms:.2g} ms; "
                           f"at most +-{lim:g}: lower the depth or the rate, or the mix toward a doubling)")
    if not n:
        return skip("no chorus on a track of the checked roles")
    return R(round(worst, 1), lim, fail=bool(bad), items=bad)
