"""The game-loop seam check (docs/MANUAL.md "Game loops"; engine/gameloop.py measures, tools/game_loop.py exports).
Off in the base (base.d/loopseam.json); a genre whose tracks are game loops switches it on in
engine/genres/<genre>/checks.json, at the master step.

It reads the loop export of the render that matches the layers: <session>/exports/loop/<vNNN>/loop.json and loop.wav
(tools/game_loop.py <session> --render vNNN writes them), and recomputes the seam with this check's parameters:
the wrap (last sample -> first) held against the loop's other bar lines (click, 400 ms loudness step, 3 s
short-term loudness, spectral flux up and down). It also fails when the loop's length is not round(musical length x
sample rate) or the Ogg does not decode sample-exactly.
"""
import json
import os

from .registry import check
from .music import R, skip


@check("master.loop_seam", needs=("master",))
def loop_seam(ctx, step, p):
    import soundfile as sf
    import gameloop as GL
    ctx.dep("nocache")  # reads the export folder, which no cache key covers
    r = ctx.render
    if r is None:
        return skip("no render matches the layers")
    d = os.path.join(ctx.sdir, "exports", "loop", r["ver"])
    jp = os.path.join(d, "loop.json")
    if not os.path.exists(jp) or not os.path.exists(os.path.join(d, "loop.wav")):
        return R(None, None, fail=True, note=f"no loop export for {r['ver']}: run tools/game_loop.py "
                                             f"{os.path.basename(ctx.sdir)} --render {r['ver']}")
    J = json.load(open(jp))
    y, sr = sf.read(os.path.join(d, "loop.wav"), dtype="float64", always_2d=True)
    y = y.T
    items = []
    if sr != GL.SR:
        items.append(f"sample rate {sr}, not {GL.SR}")
    L = y.shape[1]
    want = int(round(J.get("musical_length_seconds", 0) * GL.SR))
    if L != J.get("length_samples") or abs(L - want) > 1:  # loop.json rounds the musical length to 1 us
        items.append(f"length {L} samples; loop.json {J.get('length_samples')}, musical length {want}")
    ogg = (J.get("files") or {}).get("loop.ogg") or {}
    if ogg and not ogg.get("exact_length"):
        items.append(f"the Ogg decodes to {ogg.get('decoded_samples')} samples, lag {ogg.get('lag_samples')}")
    params = {k: p[k] for k in GL.SEAM_DEFAULTS if k in p}
    s = GL.seam_report(y, J.get("bar_starts") or [0], params)
    items += [f"seam {f}" for f in s["failures"]]
    return R(s["seam"], s["bounds"], fail=bool(items), items=items,
             note=f"against {s['bar_lines']} other bar lines; bar lines' ranges {s['others']}")
