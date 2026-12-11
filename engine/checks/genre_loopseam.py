"""The game-loop seam check (docs/MANUAL.md "Game loops"; engine/gameloop.py measures, tools/game_loop.py exports).
Off in the base (base.d/loopseam.json); a genre whose tracks are game loops switches it on in
engine/genres/<genre>/checks.json, at the master step.

It reads the loop export of the render that matches the layers: <session>/exports/loop/<vNNN>/loop.json and loop.wav
(tools/game_loop.py <session> --render vNNN writes them), and recomputes the seam with this check's parameters:
the wrap (last sample -> first) held against the loop's other bar lines (click, 400 ms loudness step, 3 s
short-term loudness, spectral flux up and down). It also fails when the loop's length is not round(musical length x
sample rate), when loop.ogg or loop.m4a does not decode sample-exactly or decodes over the ceiling (loop.json
"codec", engine/gameloop.py encode_loop), and (since 2026-12-11, retro 032 G8: a stem's Ogg was marked not exact in
loop.json and the check passed) when a stem's WAV is missing or not the loop's length or its Ogg is missing, not
sample-exact or over the ceiling, naming the stem. It reports the stems' sum against the loop (stems.sum_vs_loop).
"""
import json
import os

from .registry import check
from .music import R, skip


@check("master.loop_seam", needs=("master",))
def loop_seam(ctx, step, p):
    """Reads the loop export of the render (exports/loop/<vNNN>/loop.json and loop.wav; tools/game_loop.py) and
    recomputes the seam: the wrap against the loop's other bar lines (click score, 400 ms loudness step, 3 s
    short-term loudness, spectral flux up and down). Fails on a missing export, a length that is not the musical
    length in samples, loop.ogg or loop.m4a not sample-exact or over the ceiling (loop.json "codec"), and any stem
    whose WAV is not the loop's length or whose Ogg is missing, not exact or over the ceiling (named). Reports the
    stems' sum against the loop (stems.sum_vs_loop)."""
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
    ceiling = (J.get("codec") or {}).get("ceiling_dbtp")
    if ceiling is None:
        ceiling = ((J.get("master") or {}).get("settings") or {}).get("tp")
    items += encoded_items(J.get("files") or {}, ceiling)
    sv, st_items = stem_items(J, d, L, ceiling)
    items += st_items
    params = {k: p[k] for k in GL.SEAM_DEFAULTS if k in p}
    s = GL.seam_report(y, J.get("bar_starts") or [0], params)
    items += [f"seam {f}" for f in s["failures"]]
    note = f"against {s['bar_lines']} other bar lines; bar lines' ranges {s['others']}"
    if sv:
        note += (f"; stems' sum vs the loop: residual {sv.get('residual_db')} dB, loudness {sv.get('loudness_lu')} LU, "
                 f"sum true peak {sv.get('sum_true_peak_dbtp')} dBTP (untrimmed residual "
                 f"{sv.get('untrimmed_residual_db')} dB)")
    elif J.get("stems") is None:
        note += "; no stems exported"
    return R(s["seam"], s["bounds"], fail=bool(items), items=items, note=note, stems_sum_vs_loop=sv)


def _tp_over(v, ceiling):
    tp = v.get("true_peak_dbtp")
    return ceiling is not None and tp is not None and tp > ceiling + 1e-9


def encoded_items(files, ceiling):
    """The loop's Ogg and M4A: sample-exact after decoding, true peak at or under the ceiling."""
    items = []
    for k in ("loop.ogg", "loop.m4a"):
        v = files.get(k)
        if not v:
            items.append(f"{k}: not in loop.json")
            continue
        if not v.get("exact_length"):
            items.append(f"{k} decodes to {v.get('decoded_samples')} samples, lag {v.get('lag_samples')}")
        if _tp_over(v, ceiling):
            items.append(f"{k} decodes at {v.get('true_peak_dbtp')} dBTP, over the {ceiling} dBTP ceiling")
    return items


def stem_items(J, d, L, ceiling):
    """Every stem: its WAV on disk with the loop's length, its Ogg on disk, sample-exact and under the ceiling
    (loop.json stems.layers.<name>); returns (stems.sum_vs_loop, failures naming the stem)."""
    import soundfile as sf
    st = J.get("stems")
    if not st:
        return None, []
    items = []
    for name, lay in sorted((st.get("layers") or {}).items()):
        fs = lay.get("files") or []
        wav = next((f for f in fs if f.endswith(".wav")), None)
        ogg = next((f for f in fs if f.endswith(".ogg")), None)
        if wav is None or not os.path.exists(os.path.join(d, wav)):
            items.append(f"stem {name}: no WAV ({wav or 'none listed'})")
        else:
            n = sf.info(os.path.join(d, wav)).frames
            if n != L:
                items.append(f"stem {name}: {wav} is {n} samples, the loop {L}")
        if ogg is None or not os.path.exists(os.path.join(d, ogg)):
            items.append(f"stem {name}: no Ogg ({ogg or 'none listed'})")
            continue
        v = lay.get("ogg")
        if v is None:  # a silent stem: export does not verify it (nothing to align)
            continue
        if not v.get("exact_length"):
            items.append(f"stem {name}: {ogg} decodes to {v.get('decoded_samples')} samples, lag {v.get('lag_samples')}")
        if _tp_over(v, ceiling):
            items.append(f"stem {name}: {ogg} decodes at {v.get('true_peak_dbtp')} dBTP, over the {ceiling} dBTP ceiling")
    return st.get("sum_vs_loop"), items
