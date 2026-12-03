"""The lean agent loop (docs/v2/speed-plan.md "Fewer agent calls at the same quality"): `ledger --dry-run` and the cap
message, `try` and `tries`, the packs that carry what agents re-read, `next --brief` and `advance`.

Run: python3 -m pytest -q tools/test_v2_loop.py
"""
import importlib.util
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from test_v2_flow import _Sess  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import loop as LP  # noqa: E402
from v2 import packs as PK  # noqa: E402
from v2 import queue as QU  # noqa: E402
from v2 import session as SS  # noqa: E402


def _cli():
    spec = importlib.util.spec_from_file_location("v2cli_loop", os.path.join(ROOT, "tools", "v2.py"))
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    return cli


def _blocks(sdir):
    return LG.load(os.path.join(sdir, "ledger.json"))["blocks"]


def test_ledger_dry_run_writes_nothing_and_the_cap_error_names_the_overage(capsys):
    cli = _cli()
    s = _Sess()
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        n0 = len(_blocks(s.sdir))
        assert cli.main(["ledger", "add", s.sdir, "--decision", "piano lead", "--render", "none", "--readout", "-",
                         "--dry-run"]) == 0
        out = capsys.readouterr().out
        assert "dry run, nothing written" in out and "fits" in out and f"of {LG.CAP} tokens" in out
        assert len(_blocks(s.sdir)) == n0
        long = "xyz " * 400
        rc = cli.main(["ledger", "add", s.sdir, "--decision", "short", "--decision", long, "--open", "y " * 100,
                       "--dry-run"])
        out = capsys.readouterr().out
        assert rc == 1 and "over the cap of" in out and " by " in out
        assert "Longest fields (tokens): decisions[1] ~" in out and "open[0]" in out
        assert len(_blocks(s.sdir)) == n0
        # without --dry-run the same refusal (exit 2) carries the same message
        assert cli.main(["ledger", "add", s.sdir, "--decision", long]) == 2
        assert "decisions[0] ~" in capsys.readouterr().err
    finally:
        s.close()


def test_field_tokens_longest_first():
    b = {"decisions": ["a", "b" * 80], "locked": [{"id": "L1", "text": "c" * 40}], "open": [],
         "render": {"version": None, "readout": "d" * 10}}
    f = LG.field_tokens(b)
    assert [w for w, _, _ in f] == ["decisions[1]", "lock L1", "readout", "decisions[0]"]


def _fake_checks(results):
    import checks as CK
    real = CK.run_unit
    calls = []

    def fake(sdir, unit, steps=None, ids=None, **kw):
        calls.append((unit, tuple(steps or ()), tuple(ids or ())))
        rs = results() if callable(results) else results
        if ids:
            return [dict(id=i, result="pass", severity="warn", value=1, threshold=None, message=f"{i}: pass")
                    for i in ids]
        return [dict(r) for r in rs]
    CK.run_unit = fake
    return real, calls


def test_try_records_layers_readout_and_what_moved(capsys):
    import checks as CK
    cli = _cli()
    s = _Sess()
    vals = {"v": 3.0}
    out_lines = {"lufs": "-14.2"}

    def results():
        return [{"id": "palette.a", "result": "pass", "severity": "error", "value": 1, "threshold": 1,
                 "message": "palette.a: pass"},
                {"id": "palette.b", "result": "warn", "severity": "warn", "value": vals["v"], "threshold": 2,
                 "message": f"palette.b: warn, {vals['v']} against 2"}]

    def fake_render(a, sdir):
        txt = (f"stem cache: 1 track(s) whole\nrendered v00{len(LP.list_tries(sdir)) + 1}.wav  1:00.0  (3s)\n"
               f"sections: A[bars 1-4]\nEAR: v001.wav  length 1:00.0  integrated {out_lines['lufs']} LUFS  peak -1.0 "
               "dBFS  L/R corr 0.80  key~C (conf 0.5)  tempo~120 (project 120)\nsections LUFS: A -14.0  B -12.5\n"
               "WARN: 'B' sounds almost identical to 'A' (no contrast)\nimage: /x/ear.png\n")
        return 0, LP.render_id(txt), txt, list(a.section or [])
    real, calls = _fake_checks(results)
    real_render = cli._try_render
    cli._try_render = fake_render
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        assert cli.main(["try", s.sdir, "--note", "first cast", "--no-wait"]) == 0
        out = capsys.readouterr().out
        assert "try 1 (palette" in out and "render v001" in out and "note: first cast" in out
        assert "sections LUFS: A -14.0  B -12.5" in out and "WARN: 'B'" in out
        assert "WARN [warn] palette.b: warn" in out and "palette.a" not in out   # passes are not listed
        assert "1 pass, 1 warn" in out and "key~" not in out and "image:" not in out
        d = os.path.join(s.sdir, ".v2", "tries", "palette", "1")
        assert os.path.exists(os.path.join(d, "layers", "palette.json"))
        assert not os.path.exists(os.path.join(d, "layers", "harmony.json"))   # only the agent's own layers
        # a change, a second try: the readout says what moved against try 1
        p = os.path.join(s.sdir, "project", "palette.json")
        pal = json.load(open(p))
        pal["tracks"]["tp"]["inst"]["type"] = "rhodes"
        json.dump(pal, open(p, "w"))
        vals["v"], out_lines["lufs"] = 1.5, "-13.0"
        assert cli.main(["try", s.sdir, "--id", "mix.extra", "--section", "A", "--no-wait"]) == 0
        out = capsys.readouterr().out
        assert "try 2" in out and "[sections A]" in out
        assert "vs try 1:" in out and "palette.b warn->" not in out and "palette.b 3->1.5 (-1.5)" in out
        assert "LUFS integrated -14.2->-13.0" in out
        assert calls[-1][2] == ("mix.extra",)                              # --id runs beside the unit's checks
        # tries: listed, and try 1's whole project can be written out to render again
        assert cli.main(["tries", s.sdir]) == 0
        lst = capsys.readouterr().out
        assert "try   1" in lst and "first cast" in lst and "try   2" in lst
        out_dir = os.path.join(s.tmp.name, "t1")
        assert cli.main(["tries", s.sdir, "--unit", "palette", "--project", "1", "-o", out_dir]) == 0
        assert json.load(open(os.path.join(out_dir, "palette.json")))["tracks"]["tp"]["inst"]["type"] == "piano"
        assert os.path.exists(os.path.join(out_dir, "harmony.json"))
        # the pack carries the latest readout; the times log counts the tries
        assert "try 2" in PK.step_md(PK.step_pack(s.sdir, "palette"))
        tl = [json.loads(x) for x in open(os.path.join(s.sdir, ".v2", "times.jsonl"))]
        assert [e["n"] for e in tl if e["kind"] == "try"] == [1, 2]
        assert any(e["kind"] == "cmd" and e.get("cmd") == "try-checks" for e in tl)
    finally:
        CK.run_unit = real
        cli._try_render = real_render
        s.close()


def test_try_needs_an_open_step(capsys):
    cli = _cli()
    s = _Sess()
    try:
        assert cli.main(["try", s.sdir, "--no-render"]) == 2
        assert "no step is open" in capsys.readouterr().err
    finally:
        s.close()


def test_try_section_falls_back_to_a_whole_render_without_the_flag():
    """Until render has --section, `try --section X` renders the whole track and says so."""
    cli = _cli()
    seen = []

    def fake_main(argv):
        seen.append(argv)
        if "--section" in argv:
            print("usage: ...\ntools/v2.py: error: unrecognized arguments: --section A", file=sys.stderr)
            raise SystemExit(2)
        print("rendered v007.wav  1:00.0  (2s)")
        return 0

    class A:
        session, root, section, no_wait = "x", None, ["A"], True
    real = cli.main
    cli.main = fake_main
    try:
        rc, rid, out, secs = cli._try_render(A, "x")
    finally:
        cli.main = real
    assert rc == 0 and rid == "v007" and secs == [] and "no --section" in out and len(seen) == 2


def test_current_blocks_keep_this_pass_and_the_units_it_does_not_rerun():
    def blk(n, unit, **kw):
        return dict({"n": n, "step": unit, "unit": unit, "decisions": [f"d{n}"], "locked": [], "open": [],
                     "render": {"version": None, "readout": "-"}}, **kw)
    L = {"blocks": [blk(1, "port"), blk(2, "palette"), blk(3, "mix"), blk(4, "mix"), blk(5, "master"),
                    blk(6, "pass:2", released=["L1"]), blk(7, "palette")]}
    st = {"passes": [{"n": 2, "units": ["palette", "mix", "master"]}]}
    assert [b["n"] for b in PK.current_blocks(L, st)] == [1, 6, 7]
    assert [b["n"] for b in PK.current_blocks(L, {})] == [1, 4, 5, 6, 7]    # no pass: the latest per unit
    L["blocks"].append(blk(8, "resolver:R1", step="resolver"))
    assert 8 in [b["n"] for b in PK.current_blocks(L, st)]


def test_step_pack_carries_docs_layers_and_points_to_the_history():
    s = _Sess()
    try:
        s.through("brief")
        p = PK.step_pack(s.sdir, "palette")
        md = PK.step_md(p)
        doc = p["docs"][0]
        first = [x for x in open(os.path.join(PK.REPO, doc)).read().splitlines() if x.strip()][1]
        assert first in md and f"#### {doc}" in md                         # the doc's text, not only its name
        assert "## Your layers now" in md and '"tp"' in md                 # its own layer, as it is
        assert "## The latest render" in md
        assert "(read it whole)" in PK.step_md(p, inline=False)          # --no-inline names them
        assert p["own_layers"] is not None and set(p["own_layers"]) == {"palette"}
        h = PK.holistic_pack(s.sdir)
        assert set(h["own_layers"]) >= {"palette", "harmony", "form"}      # small layers: all of them fit
        assert PK.own_layers(s.sdir, ["palette", "form"], budget=50) is None   # 030's 190k characters would not
        h["own_layers"] = None
        assert "Too large to paste" in PK.holistic_md(h)
    finally:
        s.close()


def test_next_brief_fills_the_template_and_advance_moves_on(capsys):
    cli = _cli()
    real = SS.run_checks
    SS.run_checks = lambda sdir, unit, wf, layers, S, base, rep, audio=True: {}
    s = _Sess()
    try:
        s.passes("brief")                                    # a pending review first
        assert cli.main(["next", s.sdir, "--brief"]) == 0
        out = capsys.readouterr().out
        head, _, body = out.partition("=" * 72 + "\n")
        assert "brief: review brief" in head and "model: sonnet" in head and "prompts/v2/reviewer.md" in head
        assert "Round 1 of 2" in body and "{PASTE" not in body and "# Review: brief" in body
        assert "The orchestrator runs the reviewer" not in body           # the orchestrator's notes stay out
        s.reviewed()
        bf = os.path.join(s.tmp.name, "brief.md")
        assert cli.main(["next", s.sdir, "--brief", "--out", bf]) == 0
        out = capsys.readouterr().out
        txt = open(bf).read()
        assert "brief: run_step palette" in out and "begin: python3 tools/v2.py step-begin" in out
        assert "You are **Spectre**" in txt and "**palette**" in txt and "{UNIT}" not in txt and "# Step: palette" in txt
        # advance: begin the step, then (once its block is in) step-end and the next brief, the review
        assert cli.main(["advance", s.sdir, "--begin", "--out", bf]) == 0
        assert SS.load_state(s.sdir)["current"]["unit"] == "palette"
        capsys.readouterr()
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, "palette", "palette", "opus", 1, ["piano lead"], [], [],
                                  {"version": None, "readout": "-"}, layers={}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        assert cli.main(["advance", s.sdir, "--no-audio"]) == 0
        out = capsys.readouterr().out
        assert "step palette: passed" in out and "brief: review palette" in out
        assert not SS.load_state(s.sdir).get("current")
        assert QU.next_action(s.sdir)["action"] == "review"
    finally:
        SS.run_checks = real
        s.close()


def test_advance_stops_on_a_failing_step_end(capsys):
    cli = _cli()
    real = SS.run_checks

    def failing(sdir, unit, wf, layers, S, base, rep, audio=True):
        rep["failures"].append("palette.x: fail")
        return {}
    SS.run_checks = failing
    s = _Sess()
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        L = LG.load(os.path.join(s.sdir, "ledger.json"))
        LG.append(L, LG.new_block(L, "palette", "palette", "opus", 1, ["x"], [], [], {"version": None, "readout": "-"},
                                  layers={}))
        LG.save(os.path.join(s.sdir, "ledger.json"), L)
        assert cli.main(["advance", s.sdir, "--no-audio"]) == 1
        out = capsys.readouterr().out
        assert "no brief follows" in out and "brief:" not in out
        assert SS.load_state(s.sdir)["current"]["unit"] == "palette"
    finally:
        SS.run_checks = real
        s.close()


def test_try_with_nothing_changed_reuses_the_render_unless_forced(capsys):
    """031 retro G9: two tries in a row with no layer change rendered twice. Now the second says 'nothing changed
    since vNNN' and keeps that render; --force, a section render or a layer change renders again."""
    import checks as CK
    cli = _cli()
    s = _Sess()
    renders = []

    def fake_render(a, sdir):
        renders.append(list(a.section or []))
        v = f"v{len(renders):03d}"
        txt = f"rendered {v}.wav  1:00.0  (3s)\nsections LUFS: A -14.0  B -12.5\n"
        return 0, v, txt, list(a.section or [])
    real, _calls = _fake_checks([])
    real_render = cli._try_render
    cli._try_render = fake_render
    try:
        s.through("brief")
        SS.step_begin(s.sdir, "palette")
        assert cli.main(["try", s.sdir, "--no-wait"]) == 0
        assert cli.main(["try", s.sdir, "--no-wait", "--note", "again"]) == 0
        out = capsys.readouterr().out
        assert len(renders) == 1 and "nothing changed since v001" in out
        assert "sections LUFS: A -14.0" in out.split("nothing changed")[1]   # the listen is repeated
        m = LP.list_tries(s.sdir, "palette")[-1]
        assert m["render"] == "v001" and m["reused"] is True
        assert cli.main(["try", s.sdir, "--no-wait", "--section", "A"]) == 0     # other sections: a render
        assert cli.main(["try", s.sdir, "--no-wait", "--section", "A", "--force"]) == 0
        assert len(renders) == 3
        p = os.path.join(s.sdir, "project", "palette.json")
        pal = json.load(open(p))
        pal["tracks"]["tp"]["inst"]["type"] = "rhodes"
        json.dump(pal, open(p, "w"))
        assert cli.main(["try", s.sdir, "--no-wait", "--section", "A"]) == 0
        assert len(renders) == 4 and "nothing changed" not in capsys.readouterr().out
    finally:
        CK.run_unit = real
        cli._try_render = real_render
        s.close()
