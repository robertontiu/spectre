#!/usr/bin/env python3
"""tools/game_loop.py: a game-music loop of a session's track, its layer stems, and the seam readout
(engine/gameloop.py; docs/MANUAL.md "Game loops").

  game_loop.py S [--render vNNN] [--layers MAP.json | --no-stems] [--loop-from SECTION] [--out DIR]
               [--genre G --strand X --lufs N --tp N ...] [--no-wait] [--no-cache]
        S is a v2 session (NNN-name or a path). The project is renders/vNNN.project.json of --render (default: the
        latest render; the merged layers when the session has none). The arrangement renders twice in a row, the
        two cycles are mastered whole with project/master.json's release settings (flags override), and cycle 2 is
        cut on its bar lines: one cycle that loops sample-exactly, its first samples holding cycle 1's tails, its
        last 30 ms cross-faded into the render's samples just before cycle 2 so the wrap is the render's own join.
        Writes to <session>/exports/loop/<vNNN>/ (or --out): loop.wav (24-bit), loop.ogg (Vorbis q8), loop.m4a (AAC;
        mind its priming, loop.json says how much), loop.json (sample rate, length in samples, bpm, bars, beats per
        bar, bar length and every bar line in samples, sections, layers, loudness and true peak as played on repeat,
        the seam report, the decoded files' lengths), and per layer stem_<layer>.wav + .ogg (the same length and
        phase as the loop). With --loop-from SECTION the sections before it are a one-shot intro (intro.wav/.ogg).
        Layers: --layers MAP.json ({"layer": [track or bus, ...]}, "(fx)" = the transition fx), else the session's
        mix.marks.loop_layers, else one layer per top-level bus and per role. Tracks no layer names go to "other".
  game_loop.py --project FILE.json --out DIR --genre G [...]   the same for a plain project file (tests)
  game_loop.py --seam DIR|loop.wav [--json loop.json] [--bpm N --bars N] [--param k=v ...]
        the seam readout only: the wrap against every other bar line (exit 1 on a failure). The same measurement as
        the check master.loop_seam (engine/checks/genre_loopseam.py)

Every render waits for a slot first (tools/remix/waitfree.sh render), the master for a master slot (AGENTS.md rule 7);
--no-wait skips it. Exit codes: 0 ok, 1 the seam check failed, 2 a usage or state error.
"""
import argparse
import json
import os
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
ENGINE = os.path.join(REPO, "engine")
sys.path.insert(0, ENGINE)

import gameloop as GL  # noqa: E402

MASTER_KEYS = ("genre", "strand", "target", "lufs", "tp", "eq", "translate", "mono_below", "dynamics")


def _wait_fn(no_wait):
    def wait(kind):
        if not no_wait:
            subprocess.run(["bash", os.path.join(TOOLS, "remix", "waitfree.sh"), kind], check=True)
    return wait


def _session_project(a):
    """(P, release, layers map or None, loop_from, out dir, source) of a v2 session."""
    from v2 import layers as LY
    from v2 import session as SS
    from v2 import workflow as W
    sdir = SS.resolve(a.session)
    pdir = SS.paths(sdir)["project"]
    layers = LY.read_layers(pdir)
    bad = GL.project_metre(layers)
    if bad:
        raise GL.LoopError(f"the loop's bar table counts 4/4 engine bars; this session declares {bad}")
    rdir = os.path.join(sdir, "renders")
    ver = a.render
    if ver is None and os.path.exists(os.path.join(rdir, "latest.json")):
        with open(os.path.join(rdir, "latest.json")) as f:
            ver = os.path.basename(json.load(f)["wav"]).split(".")[0]
    if ver:
        pj = os.path.join(rdir, f"{ver}.project.json")
        if not os.path.exists(pj):
            raise GL.LoopError(f"no {pj}")
        with open(pj) as f:
            P = json.load(f)
    else:
        wf = SS.workflow_of(SS.load_state(sdir))
        P, _ = LY.merge(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
        ver = "layers"
    release = ((layers.get("master") or {}).get("release")) or {}
    lmap = ((layers.get("mix") or {}).get("marks") or {}).get("loop_layers")
    lf = (((layers.get("form") or {}).get("marks") or {}).get("game_loop") or {}).get("from")
    out = a.out or os.path.join(sdir, "exports", "loop", ver)
    return P, release, lmap, lf, out, {"session": os.path.basename(sdir), "render": ver}


def _seam(a):
    import soundfile as sf
    import numpy as np
    path = a.seam
    if os.path.isdir(path):
        path = os.path.join(path, "loop.wav")
    jp = a.json or os.path.join(os.path.dirname(path), "loop.json")
    y, sr = sf.read(path, always_2d=True)
    if sr != GL.SR:
        raise GL.LoopError(f"{path}: {sr} Hz; the engine's rate is {GL.SR}")
    y = y.T.astype(np.float64)
    if a.bpm and a.bars:
        bar = 240.0 / a.bpm * GL.SR
        bars = [int(round(j * bar)) for j in range(a.bars)]
    elif os.path.exists(jp):
        with open(jp) as f:
            bars = json.load(f)["bar_starts"]
    else:
        raise GL.LoopError("give --bpm and --bars, or a loop.json beside the WAV (--json)")
    params = {}
    for kv in a.param or []:
        k, v = kv.split("=", 1)
        params[k] = float(v)
    r = GL.seam_report(y, bars, params)
    if a.as_json:
        print(json.dumps(r, indent=1))
    else:
        print(_seam_lines(r, y.shape[1]))
    return 0 if r["ok"] else 1


def _seam_lines(r, L):
    s, b, o = r["seam"], r["bounds"], r.get("others") or {}
    lines = [f"seam {'PASS' if r['ok'] else 'FAIL'}  ({L} samples, {L / GL.SR:.3f} s; against {r['bar_lines']} other bar lines)"]
    for k, unit in (("click", "x local RMS"), ("step_lu", "LU (400 ms after - before)"), ("st_lufs", "LUFS short-term"),
                    ("flux_up_db", "dB flux up"), ("flux_down_db", "dB flux down")):
        lines.append(f"  {k:13s} {s[k]:+8.2f} {unit:28s} bar lines {o.get(k, ['-', '-'])}  bound {b.get(k, '-')}")
    for f in r["failures"]:
        lines.append("  FAIL " + f)
    j = r.get("intro_junction")
    if j:
        lines.append(f"  intro -> loop junction {'pass' if j['ok'] else 'FAIL: ' + '; '.join(j['failures'])}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("session", nargs="?")
    ap.add_argument("--render", help="the render version whose project to loop (default: the latest)")
    ap.add_argument("--project", help="a plain project.json instead of a session (needs --out and --genre)")
    ap.add_argument("--layers", help="the layer map JSON: {layer: [track or bus, ...]} or {\"layers\": {...}}")
    ap.add_argument("--no-stems", action="store_true")
    ap.add_argument("--loop-from", help="the section the loop starts at (the ones before are a one-shot intro)")
    ap.add_argument("--out")
    for k in MASTER_KEYS:
        ap.add_argument("--" + k.replace("_", "-"), dest=k, type=str if k in ("genre", "strand", "target", "dynamics")
                        else float)
    ap.add_argument("--no-wait", action="store_true")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--seam", help="the seam readout of a loop (a folder holding loop.wav and loop.json, or a WAV)")
    ap.add_argument("--json", help="with --seam: the loop.json with the bar lines")
    ap.add_argument("--bpm", type=float)
    ap.add_argument("--bars", type=int)
    ap.add_argument("--param", action="append", help="with --seam: a threshold, e.g. click_abs=8")
    ap.add_argument("--as-json", action="store_true", help="with --seam: print the report as JSON")
    a = ap.parse_args(argv)
    try:
        if a.seam:
            return _seam(a)
        if a.project:
            if not a.out:
                raise GL.LoopError("--project needs --out")
            with open(a.project) as f:
                P = json.load(f)
            release, lmap, lf, out = {}, None, None, a.out
            source = {"project": os.path.relpath(os.path.abspath(a.project), REPO)}
        elif a.session:
            P, release, lmap, lf, out, source = _session_project(a)
        else:
            ap.error("give a session, --project or --seam")
        if a.layers:
            with open(a.layers) as f:
                lmap = json.load(f)
            lmap = lmap.get("layers", lmap)
        J = GL.export(P, out, release, {k: getattr(a, k) for k in MASTER_KEYS}, None if a.no_stems else lmap,
                      a.loop_from or lf, stems=not a.no_stems, wait=_wait_fn(a.no_wait), cache=not a.no_cache,
                      source=source)
    except (GL.LoopError, FileNotFoundError, KeyError) as e:
        print(f"game_loop: {e}", file=sys.stderr)
        return 2
    except SystemExit as e:  # master.resolve_settings explains an unknown genre, strand or target
        print(e, file=sys.stderr)
        return 2
    L = J["length_samples"]
    print(f"wrote {out}")
    print(f"loop {L} samples ({J['length_seconds']:.3f} s; musical {J['musical_length_seconds']:.6f} s, rounding "
          f"{J['rounding']['error_samples']:+.3f} samples), {J['bars']} bars at {J['bpm']} bpm, bar "
          f"{J['bar_samples'] or J['bar_samples_exact']} samples")
    ld = J["loudness"]
    print(f"on repeat: {ld['integrated_lufs']} LUFS, true peak {ld['true_peak_dbtp']} dBTP, short-term "
          f"{ld['short_term_min_lufs']}..{ld['short_term_max_lufs']} LUFS")
    for k in ("loop.ogg", "loop.m4a"):
        v = J["files"][k]
        print(f"{k}: decoded {v['decoded_samples']} samples, lag {v['lag_samples']}, error {v['error_db']} dB, "
              f"TP {v['true_peak_dbtp']} dBTP, encoder trim {v.get('encoder_trim_db', 0)} dB"
              + (f", {v['priming_samples']} samples before the loop without the edit list"
                                                   if v.get("priming_samples") is not None else ""))
    print(_seam_lines(J["seam"], L))
    if J.get("stems"):
        st = J["stems"]
        sv = st["sum_vs_loop"]
        print(f"stems: {', '.join(f'{k} ({len(v['tracks'])})' for k, v in st['layers'].items())}; trim {st['trim_db']} dB; "
              f"sum vs loop: residual {sv['residual_db']} dB, loudness {sv['loudness_lu']:+} LU (untrimmed "
              f"{sv['untrimmed_residual_db']} dB, {sv['untrimmed_loudness_lu']:+} LU), sum TP "
              f"{sv['sum_true_peak_dbtp']} dBTP, bands within {sv['untrimmed_band_dev_db_max']} dB untrimmed; layer renders vs the full "
              f"premaster {st['render_linearity_db']} dB")
    for w in J["warnings"]:
        print("WARN:", w)
    return 0 if J["seam"]["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
