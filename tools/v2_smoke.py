#!/usr/bin/env python3
"""tools/v2_smoke.py: the smoke test of the v2 layered project and step tooling (engine/v2/, tools/v2.py).

It proves four things, in a temporary folder it deletes at the end (--keep keeps it):

  1. v1 unchanged: examples/engine-test.json renders through today's studio.py exactly as through the engine before
     v2 (`git archive <base> engine`; base = the newest commit in SOUND_CHANGES, else the parent of the commit that taught studio.py to load a v2 session, or
     --base REV).
     The premasters must be bit-identical (or within float noise, --tol, default 1e-6 peak difference).
  2. v2 = v1: a layered project renders the same audio as the equivalent single project.json. Three cases:
     examples/jazz-test.json (shared seeds) as a v2 session of jazz_swing_combo, rendered through `studio.py render
     <session>`; examples/trance-modern-test.json (per-track seeds, section automation, a fill: groove and detail
     overlays) as a bare layer folder; and a variant of trance-modern with two patterns combined into one mixed
     pattern, which the splitter cuts per layer (per-track seeds keep it exact). For each, the merged project must
     also equal the original (cases 1 and 2) and the premasters must match.
  3. The ownership diff: a palette step that also writes mix.json fails step-end and mix.json is reverted; the
     holistic pass may write every layer; a machine lock (tempo) is flagged when a later step changes it, and passes
     with --allow (a queued request); a ruling lock with a higher priority supersedes it.
  4. The ledger cap: a block over the cap is refused by `ledger add`, and one written into ledger.json by hand fails
     step-end's ledger.block_shape; an edited earlier block is restored (append-only).

Also: every examples/**/*.json project splits into layers and merges back (the ownership map covers every key).

Every render waits for a slot first (tools/remix/waitfree.sh render, AGENTS.md rule 7).

  python3 tools/v2_smoke.py [--base REV] [--keep] [--no-render]
Exit 0 when everything passes; prints one line per check with its numbers.
"""
import argparse
import copy
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
ENGINE = os.path.join(REPO, "engine")
sys.path.insert(0, ENGINE)

from v2 import layers as LY  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import scorecard as SC  # noqa: E402
from v2 import session as SS  # noqa: E402

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""), flush=True)
    return ok


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def base_rev(given):
    if given:
        return given
    for rev in reversed(SOUND_CHANGES):  # the newest intentional sound change wins: older engines sound different on purpose
        if subprocess.run(["git", "-C", REPO, "merge-base", "--is-ancestor", rev, "HEAD"]).returncode == 0:
            return rev
    first = subprocess.run(["git", "-C", REPO, "log", "--reverse", "--format=%H", "-S", "def load_project(path):",
                            "HEAD", "--", "engine/studio.py"], capture_output=True, text=True).stdout.split()
    return f"{first[0]}^" if first else "HEAD"


# Commits that changed the engine's sound on purpose, oldest first. Check 1 compares against the newest one in HEAD's
# history, so it catches unintended changes since then. Add a commit here only when the change is meant.
SOUND_CHANGES = [
    "c91c8462a2e0d9d7b653e841a6f8bee900c9d035",  # oversample every waveshaper (8x/16x cascade + ADAA1)
]


def render(studio, project, workdir):
    """Render `project` with `studio` (a studio.py path) in workdir; returns the premaster path."""
    os.makedirs(workdir, exist_ok=True)
    subprocess.run(["bash", os.path.join(TOOLS, "remix", "waitfree.sh"), "render"], check=True,
                   stdout=subprocess.DEVNULL)
    env = dict(os.environ, BEAT_DIR=workdir)
    r = subprocess.run([sys.executable, studio, "render", project], env=env, cwd=workdir, capture_output=True,
                       text=True)
    if r.returncode:
        raise RuntimeError(f"render of {project} failed:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")
    latest = json.load(open(os.path.join(workdir, "renders", "latest.json")))["wav"]
    return latest.replace(".wav", ".premaster.wav")


def compare(a, b, tol):
    import numpy as np
    import soundfile as sf
    x, _ = sf.read(a, dtype="float64")
    y, _ = sf.read(b, dtype="float64")
    if x.shape != y.shape:
        return False, f"shapes differ {x.shape} vs {y.shape}"
    d = float(np.max(np.abs(x - y))) if x.size else 0.0
    same = sha(a) == sha(b)
    return same or d <= tol, f"{'bit-identical' if same else f'max abs diff {d:.3g}'}; {x.shape[0] / 44100:.1f} s; sha {sha(a)[:12]}"


def canon(P):
    return json.dumps(P, sort_keys=True)


def test_v1(tmp, rev, tol):
    old = os.path.join(tmp, "engine-base")
    os.makedirs(old)
    tar = subprocess.run(["git", "-C", REPO, "archive", rev, "engine"], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", old], input=tar, check=True)
    proj = os.path.join(tmp, "v1", "project.json")
    os.makedirs(os.path.dirname(proj))
    shutil.copy(os.path.join(REPO, "examples", "engine-test.json"), proj)
    a = render(os.path.join(old, "engine", "studio.py"), proj, os.path.join(tmp, "v1", "base"))
    b = render(os.path.join(ENGINE, "studio.py"), proj, os.path.join(tmp, "v1", "now"))
    ok, why = compare(a, b, tol)
    check(f"1. v1 engine-test renders as before v2 (base {rev})", ok, why)


def v2_case(tmp, name, P, genre=None, tol=1e-6, expect_same_dict=True):
    d = os.path.join(tmp, name)
    os.makedirs(d)
    v1 = os.path.join(d, "project.json")
    json.dump(P, open(v1, "w"), indent=1)
    if genre:
        sdir = SS.init(f"900-{name}", genre, root=d)
        from v2 import workflow as W
        wf = W.load(genre)
        layers, notes = LY.split(P, bass=wf["bass"], skip=wf["skip"], tempo_layer=W.tempo_layer(wf))
        layers["brief"].update(genre=genre, lead_mode="instrument")
        target = sdir
        pdir = os.path.join(sdir, "project")
        tempo, bass = W.tempo_layer(wf), wf["bass"]
    else:
        layers, notes = LY.split(P, bass="groove", tempo_layer="groove")
        pdir = os.path.join(d, "layers", "project")
        target = pdir
        tempo, bass = None, None
    LY.write_layers(pdir, layers)
    M, mnotes = LY.merge(LY.read_layers(pdir), tempo_layer=tempo, bass=bass)
    if expect_same_dict:
        check(f"2. {name}: merged layers == the single project.json", canon(M) == canon(P),
              f"{len(layers)} layer files, {len(notes)} split notices, {len(mnotes)} merge notices")
    else:
        check(f"2. {name}: split into per-layer patterns", canon(M) != canon(P) and not notes,
              f"{sum(len(v.get('patterns', {})) for v in layers.values())} patterns from {len(P['patterns'])}; "
              "no shared-seed notice (per-track seeds)")
    a = render(os.path.join(ENGINE, "studio.py"), v1, os.path.join(d, "r1"))
    b = render(os.path.join(ENGINE, "studio.py"), target, os.path.join(d, "r2"))
    ok, why = compare(a, b, tol)
    check(f"2. {name}: v2 layered render == v1 render", ok, why)


def test_v2(tmp, tol):
    jazz = json.load(open(os.path.join(REPO, "examples", "jazz-test.json")))
    v2_case(tmp, "jazz", jazz, genre="jazz_swing_combo", tol=tol)
    tm = json.load(open(os.path.join(REPO, "examples", "trance-modern-test.json")))
    v2_case(tmp, "trance-modern", tm, tol=tol)
    mixed = copy.deepcopy(tm)
    combo = dict(mixed["patterns"]["drums"])
    combo.update({k: v for k, v in mixed["patterns"]["acidA"].items() if k != "bars"})
    mixed["patterns"]["drumsAcid"] = combo
    for s in mixed["arrangement"]:
        if "drums" in s["play"] and "acidA" in s["play"]:
            s["play"] = ["drumsAcid"] + [p for p in s["play"] if p not in ("drums", "acidA")]
    del mixed["patterns"]["drums"], mixed["patterns"]["acidA"]
    v2_case(tmp, "trance-mixed", mixed, tol=tol, expect_same_dict=False)


def test_coverage():
    n, bad = 0, []
    for f in sorted(glob.glob(os.path.join(REPO, "examples", "**", "*.json"), recursive=True)):
        try:
            P = json.load(open(f))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if not (isinstance(P, dict) and "tracks" in P and "patterns" in P):
            continue
        n += 1
        try:
            layers, _ = LY.split(P)
            M, _ = LY.merge(layers)
            if any(k not in M for k in P):
                bad.append(f"{f}: keys lost")
        except (LY.LayerError, LY.SplitError) as e:
            bad.append(f"{os.path.relpath(f, REPO)}: {e}")
    check("coverage: every example project splits into layers and merges back", not bad and n > 0,
          f"{n} projects" + ("; " + "; ".join(bad[:3]) if bad else ""))


def v2cli(*args):
    r = subprocess.run([sys.executable, os.path.join(TOOLS, "v2.py")] + list(args), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def test_ownership_and_ledger(tmp):
    root = os.path.join(tmp, "sessions")
    os.makedirs(root)
    sdir = SS.init("901-own", "jazz_swing_combo", root=root)
    split = LY.split(json.load(open(os.path.join(REPO, "examples", "jazz-test.json"))), bass="parts",
                     skip=["detail"], tempo_layer="harmony")[0]
    pdir = os.path.join(sdir, "project")
    R = ["--root", root]
    RE = R + ["--no-checks"]  # the registry checks are tested in tools/test_checks.py

    def put(ly):
        LY.write_layers(pdir, {ly: split[ly]})

    def block(*extra):
        return v2cli("ledger", "add", "901-own", *R, "--render", "none", "--readout", "-", *extra)

    # brief
    v2cli("step-begin", "901-own", *R, "brief")
    put("brief")
    block("--decision", "swing at 120")
    rc, out = v2cli("step-end", "901-own", *RE)
    check("3. brief step passes", rc == 0, out.strip().splitlines()[-1])
    # palette writes mix.json too: a violation, reverted
    v2cli("step-begin", "901-own", *R, "palette")
    put("palette")
    put("mix")
    rc_own, out_own = v2cli("own-check", "901-own", *R)
    block("--decision", "the quintet")
    rc, out = v2cli("step-end", "901-own", *RE)
    reverted = not os.path.exists(os.path.join(pdir, "mix.json"))
    check("3. ownership diff: palette writing mix.json fails step-end", rc_own == 1 and rc == 1 and
          "scope.layer_ownership" in out, "own-check exit 1, step-end exit 1")
    check("3. ownership diff: the non-owned change is reverted, the owned one kept", reverted and
          os.path.exists(os.path.join(pdir, "palette.json")), "mix.json removed, palette.json kept")
    rc, out = v2cli("step-end", "901-own", *RE)
    check("3. palette passes once the violation is gone", rc == 0, out.strip().splitlines()[-1])
    # harmony locks the tempo
    v2cli("step-begin", "901-own", *R, "harmony")
    put("harmony")
    rc, out = block("--decision", "rhythm changes in Bb", "--lock", "tempo 120@harmony:/bpm")
    rc, out = v2cli("step-end", "901-own", *RE)
    check("3. harmony passes and locks the tempo", rc == 0 and "L1" in v2cli("ledger", "show", "901-own", *R)[1], "")
    # melody may not touch harmony; skipping ahead to holistic needs --out-of-order
    rc, out = v2cli("step-begin", "901-own", *R, "holistic")
    check("3. order enforced: holistic before melody is refused", rc == 2, out.strip()[:90])
    v2cli("step-begin", "901-own", *R, "holistic", "--out-of-order")
    for ly in ("form", "groove", "parts", "performance", "mix", "master"):
        put(ly)
    H = json.load(open(os.path.join(pdir, "harmony.json")))
    H["bpm"] = 132
    json.dump(H, open(os.path.join(pdir, "harmony.json"), "w"))
    block("--decision", "everything at once, tempo up")
    rc, out = v2cli("step-end", "901-own", *RE)
    check("3. holistic owns every layer: no ownership violation", "scope.layer_ownership" not in out, "")
    check("3. lock check: the holistic pass changing the locked tempo fails", rc == 1 and "lock L1 broken" in out,
          [x for x in out.splitlines() if "L1" in x][0][:100] if "L1" in out else out[-200:])
    rc, out = v2cli("step-end", "901-own", *RE, "--allow", "L1")
    check("3. lock check: --allow L1 (a queued request) passes", rc == 0, out.strip().splitlines()[-1])
    # a ruling at priority 1 locks 132; a later ordinary lock at 120 on the same path does not supersede it
    rc, out = v2cli("ledger", "add", "901-own", *R, "--ruling", "R1", "--priority", "1", "--decision",
                    "melody wins: tempo stays 132", "--lock", "tempo 132 (ruling R1)@harmony:/bpm", "--render", "none",
                    "--readout", "-")
    L = LG.load(os.path.join(sdir, "ledger.json"))
    m, _ = LG.effective_locks(L)
    lk = m[("harmony", "/bpm")]
    check("3. a ruling lock carries the ruling's priority and supersedes", rc == 0 and lk.get("priority") == 1 and
          lk.get("value") == 132 and lk.get("ruling") == "R1", f"{lk['id']} priority {lk.get('priority')} value {lk.get('value')}")
    # 4. the ledger cap
    rc, out = v2cli("step-begin", "901-own", *R, "master", "--out-of-order")
    assert rc == 0, out
    long = "a decision that runs on and on " * 60
    rc, out = block("--decision", long)
    nb = len(LG.load(os.path.join(sdir, "ledger.json"))["blocks"])
    check("4. ledger cap: `ledger add` refuses a block over the cap", rc == 2 and "over the cap" in out,
          [x for x in out.splitlines() if "over the cap" in x][0].strip()[:100] if "over the cap" in out else out[-200:])
    L = LG.load(os.path.join(sdir, "ledger.json"))
    big = LG.new_block(L, "master", "master", "opus", 1, [long], [], [], {"version": None, "readout": "-"})
    L["blocks"].append(big)
    L["blocks"][0]["decisions"] = ["rewritten history"]
    LG.save(os.path.join(sdir, "ledger.json"), L)
    rc, out = v2cli("step-end", "901-own", *RE)
    L2 = LG.load(os.path.join(sdir, "ledger.json"))
    check("4. ledger cap: a hand-written oversize block fails step-end", rc == 1 and "over the cap" in out,
          f"block ~{LG.tokens(big)} tokens vs cap {LG.CAP}")
    check("4. ledger append-only: the edited earlier block is restored", L2["blocks"][0]["decisions"] == ["swing at 120"]
          and len(L2["blocks"]) == nb + 1, "")
    L2["blocks"].pop()
    LG.save(os.path.join(sdir, "ledger.json"), L2)
    rc, out = block("--decision", "release master for the combo")
    rc, out = v2cli("step-end", "901-own", *RE)
    check("4. a block under the cap passes", rc == 0, out.strip().splitlines()[-1])
    S = SC.load(os.path.join(sdir, "scorecard.json"))
    sm = SC.summary(S)
    check("scorecard: per step and per model", "palette" in sm["by_step"] and "opus" in sm["by_model"]
          and sm["by_step"]["palette"]["checks_fail"] >= 1 and sm["total"]["rulings"] == 1,
          f"{len(S['entries'])} entries; palette checks failed {sm['by_step']['palette']['checks_fail']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", help="the engine revision for the v1 comparison")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--no-render", action="store_true", help="skip the render comparisons (1 and 2)")
    ap.add_argument("--tol", type=float, default=1e-6)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix="v2smoke-")
    try:
        test_coverage()
        test_ownership_and_ledger(tmp)
        if not a.no_render:
            test_v1(tmp, base_rev(a.base), a.tol)
            test_v2(tmp, a.tol)
    finally:
        if a.keep:
            print(f"kept {tmp}")
        else:
            shutil.rmtree(tmp, ignore_errors=True)
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)}/{len(RESULTS)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
