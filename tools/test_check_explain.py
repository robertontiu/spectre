"""Every registered check explains itself (`tools/v2.py check <session> --explain <id>`, engine/checks/explain.py):
a line of what it measures and a threshold source (base.json or a base.d fragment), a `how`, what it reads, and its
settings at every step it runs, for the base and every genre; every check that reads audio has a docstring of its
own (an agent cannot see how a measure on audio is taken from its `what` alone).
Run: python3 tools/test_check_explain.py (or pytest)"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
import checks as CK  # noqa: E402
from checks import config as CF  # noqa: E402
from checks import explain as EX  # noqa: E402

AUDIO = {"render", "premaster", "master", "listen", "stems"}


def genres():
    return sorted(g for g in os.listdir(CF.GENRES) if os.path.exists(CF.genre_path(g)))


def test_every_check_explains_itself():
    bad = []
    for cid in CK.ids():
        for g in [None] + genres():
            d = EX.explain(cid, g)
            if not d["what"].strip():
                bad.append(f"{cid}: no `what`")
            if not d["source"]:
                bad.append(f"{cid}: no threshold source")
            if not d["how"].strip() or not d["reads"]:
                bad.append(f"{cid}: no how or reads")
            for s in d["steps"]:
                if s["severity"] not in CF.SEVERITIES or not isinstance(s["params"], dict):
                    bad.append(f"{cid} {g} {s['step']}: bad setting {s}")
            assert EX.text(d).startswith(cid)
            json.dumps(d, default=str)
            if g is None and not d["steps"][0]["step"] and not CF.base()["checks"].get(cid, {}).get("builtin"):
                # a genre-only check: some genre must run it
                if not any(EX.explain(cid, h)["steps"][0]["step"] for h in genres()):
                    bad.append(f"{cid}: runs at no step of the base or any genre")
    assert not bad, "\n".join(sorted(set(bad))[:40])


def test_audio_checks_have_docstrings():
    miss = [cid for cid in CK.ids() if set(CK.get(cid).needs) & AUDIO and not CK.get(cid).doc]
    assert not miss, f"audio checks without a docstring (the `how` of --explain): {miss}"


def test_cli():
    r = subprocess.run([sys.executable, os.path.join(HERE, "v2.py"), "check", "--explain", "clarity.masked_share",
                        "--genre", "pop_rock", "--json"], capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stderr
    d = json.loads(r.stdout)
    assert d["id"] == "clarity.masked_share" and d["how_from_docstring"]
    assert {s["step"] for s in d["steps"]} >= {"parts", "mix"}
    r = subprocess.run([sys.executable, os.path.join(HERE, "v2.py"), "check", "--explain", "no.such_check"],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode != 0


def test_a_docstring_is_no_change_of_the_check(tmp_path):
    """The check version hashes code, not docstrings: filling a docstring for --explain moves no version."""
    import importlib.util
    from checks import version as V
    body = "    x = 1  # a comment\n    return x + {}\n"
    fs = []
    for i, (doc, add) in enumerate([("", 1), ('    """How it measures."""\n', 1), ("", 2)]):
        p = tmp_path / f"m{i}.py"
        p.write_text(f"def f():\n{doc}{body.format(add)}")
        spec = importlib.util.spec_from_file_location(f"m{i}", p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        fs.append(V._code_text(m.f))
    assert fs[0] == fs[1] and fs[0] != fs[2]


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            import inspect
            import tempfile
            import pathlib
            f(*([pathlib.Path(tempfile.mkdtemp())] if inspect.signature(f).parameters else []))
            print("ok", n)
