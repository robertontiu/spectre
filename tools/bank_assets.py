#!/usr/bin/env python3
"""The instrument bank's storage (docs/V2.md 8.6 and section 12): install, verify, trim and credit the sampled
libraries of engine/bank.py. Reached as `python3 tools/engine_assets.py bank <command>` (or this file directly).

    bank status [--verify]            the active genres, each pooled library (installed, partial, missing), the
                                      bank's size against its budget, the players, librarian flags
    bank check                        validate libraries, definitions and pools (licences, files, roles); exit 1 on errors
    bank activate <genre>... [--add]  set (or extend) the active genre list; the orchestrator does this before a session.
                                      Without --add it is new work: the libraries no active pool uses are trimmed
                                      (never set on a machine: engine/bank.json "default_active")
    bank active                       print it
    bank install [lib...] [--genre G] [--def D] [--all]
                                      no argument: what the active pools use. Every file is checked against its pinned
                                      sha256; a mismatch fails the install. On a dead link or a mismatch the private
                                      mirror is tried, only where the licence allows redistribution; otherwise the
                                      library is flagged for the librarian (`bank flags`)
    bank trim [--dry-run]             delete every bank file no active pool uses
    bank budget [--gb N] [--dry-run]  over the budget (SPECTRE_BANK_BUDGET_GB, default 20): delete least recently used
                                      libraries outside the active pools until under it (also run after every install)
    bank players [--force] [--needed] build sfizz into <cache>/tools/sfizz; report FluidSynth. --needed: only the players
                                      the active pools use, failing only when one of those is missing (tools/setup.sh)
    bank credits <project.json> [--json]   the credits a track's bank instruments need (tracks.json "credits" shape)
    bank credits --site [--check]     write (or check) site/data/credits.json for the site's credits page
    bank push [lib...] [--dry-run]    copy installed, verified library files to the private mirror (redistributable only)
    bank flags [--clear LIB]          what needs the librarian (dead links, changed files, unclear licences)

A trimmed instrument comes back by itself: a render that needs it installs it on demand (engine/bank.py ensure).
Paths: $SPECTRE_BANK (default <$SPECTRE_CACHE>/bank). The active list, the flags and a lock file live there; a
library's least-recently-used time is its `.last_used` marker, touched by every render that plays it.
The private mirror is configured only through environment variables (see tools/engine_assets.py); its objects for the
bank are `bank/<file path>`.
"""
import argparse
import contextlib
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
sys.path.insert(0, HERE)
import bank as B  # noqa: E402
import engine_assets as EA  # noqa: E402

SITE_CREDITS = os.path.join(REPO, "site", "data", "credits.json")
DEFAULT_BUDGET_GB = 20.0  # docs/V2.md section 12 (owner-accepted default)


def root():
    return B.bank_root()


def _p(*a):
    return os.path.join(root(), *a)


@contextlib.contextmanager
def locked():
    """One installer or trimmer at a time (renders may install on demand while another agent trims)."""
    import fcntl
    os.makedirs(root(), exist_ok=True)
    with open(_p(".lock"), "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


# ------------------------------------------------------------------ active genres

def active():
    try:
        return list(json.load(open(_p("active.json")))["genres"])
    except (OSError, ValueError, KeyError):
        # never set on this machine: the genres engine/bank.json names as active by default (the genres in work
        # whose pools play sampled instruments), so a fresh machine's setup installs their libraries and players
        return [g for g in B.load_catalogue().get("default_active") or [] if g in B.pool_genres()]


def set_active(genres, add=False):
    known = B.pool_genres()
    bad = [g for g in genres if g not in known]
    if bad:
        sys.exit(f"no pool for {', '.join(bad)} (pools: {', '.join(known) or 'none yet'} in {B.genres_root()})")
    gs = sorted(set(active()) | set(genres)) if add else sorted(set(genres))
    os.makedirs(root(), exist_ok=True)
    tmp = _p("active.json.part")
    json.dump({"genres": gs, "set": time.strftime("%Y-%m-%d %H:%M:%S")}, open(tmp, "w"), indent=1)
    os.replace(tmp, _p("active.json"))
    print(f"active genres: {', '.join(gs) or 'none'}")
    return gs


def pool_defs(genres):
    """{definition id: set of genres} for the sampled definitions these genres' pools use."""
    defs = B.definitions()
    out = {}
    for g in genres:
        for e in B.load_pool(g).get("instruments") or []:
            d = defs.get(e.get("def"))
            if d and "library" in d:
                out.setdefault(e["def"], set()).add(g)
    return out


def needed_files(dids):
    """{library id: set of file paths (relative to the bank root)} the definitions need (archives: None = all)."""
    libs, defs = B.libraries(), B.definitions()
    out = {}
    for did in dids:
        d = defs[did]
        lib = libs[d["library"]]
        if lib["kind"] == "files":
            out.setdefault(lib["id"], set()).update(f["path"] for f in B.files_needed(d, lib))
        else:
            out[lib["id"]] = None
    return out


def players_needed(dids):
    libs, defs = B.libraries(), B.definitions()
    return sorted({defs[d].get("player") or B.FORMATS[libs[defs[d]["library"]]["bank"]["format"]] for d in dids
                   if defs[d].get("kind") != "ir"})  # an impulse response needs no player


# ------------------------------------------------------------------ flags for the librarian

def flags():
    try:
        return json.load(open(_p("flags.json")))
    except (OSError, ValueError):
        return []


def flag(lib_id, why, file=None):
    fs = [f for f in flags() if not (f["library"] == lib_id and f.get("file") == file)]
    fs.append({"library": lib_id, "file": file, "why": why, "when": time.strftime("%Y-%m-%d %H:%M:%S")})
    os.makedirs(root(), exist_ok=True)
    json.dump(fs, open(_p("flags.json"), "w"), indent=1, ensure_ascii=False)
    print(f"flag  {lib_id}: {why} (for the librarian: `engine_assets.py bank flags`)")


def unflag(lib_id):
    fs = [f for f in flags() if f["library"] != lib_id]
    if os.path.exists(_p("flags.json")):
        json.dump(fs, open(_p("flags.json"), "w"), indent=1, ensure_ascii=False)


# ------------------------------------------------------------------ install

def _mirror_get(lib, rel, spec):
    """A file from the private mirror, verified against the same pinned sha256. -> True if it was there."""
    if not B.may_mirror(lib):
        return False
    conn, missing = EA.mirror_client()
    if not conn:
        print(f"      mirror not configured ({', '.join(missing)} not set)")
        return False
    s3, cfg = conn
    key = "bank/" + rel
    try:
        if not EA.head(s3, cfg, key):
            print(f"      not in the mirror: {key}")
            return False
        dst = os.path.join(root(), rel)
        part = dst + ".part"
        s3.download_file(cfg["bucket"], key, part)
        if os.path.getsize(part) != spec["size"] or EA.sha256(part) != spec["sha256"]:
            os.remove(part)
            print(f"      the mirror's {key} does not match the pinned sha256")
            return False
        os.replace(part, dst)
        print(f"ok    {rel} (from the private mirror)")
        return True
    except Exception as e:  # the mirror is only a fail-safe
        print(f"      mirror: {e}")
        return False


def _fetch_file(lib, spec):
    """-> None on success, else the reason. Order: the official link(s), then the mirror (redistributable only)."""
    dst = os.path.join(root(), spec["path"])
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    why, dead = None, False
    for url in [spec["url"]] + spec.get("urls", []):
        try:
            EA.fetch(url, dst, spec["size"], spec["sha256"])
            return None
        except EA.Transient as e:
            why = f"download interrupted ({e}): the link is not known to be broken, try again later"
        except EA.DeadLink as e:
            why, dead = f"dead link {url} ({e})", True
        except IOError as e:  # size or sha256 mismatch: the file at the official source changed
            why, dead = f"{spec['path']}: {e}: the install fails rather than use an unverified file", True
    if dead:
        if _mirror_get(lib, spec["path"], spec):
            return None
        if not B.may_mirror(lib):
            why += "; its licence does not allow a mirror copy"
    return why


def _safe_extract(archive, kind, top, dst):
    """Unpack the archive's top folder (name starting with `top`) into dst, refusing unsafe paths."""
    parent = os.path.dirname(dst)
    os.makedirs(parent, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        real = os.path.realpath(tmp)
        if kind == "zip":
            with zipfile.ZipFile(archive) as z:
                names = z.namelist()
                for n in names:
                    if not os.path.realpath(os.path.join(tmp, n)).startswith(real + os.sep):
                        raise IOError(f"unsafe path {n!r}")
                z.extractall(tmp)
        else:
            with tarfile.open(archive) as t:
                t.extractall(tmp, filter="data")
        tops = [t for t in os.listdir(tmp) if t.startswith(top)]
        if len(tops) != 1:
            raise IOError(f"expected one top folder starting with {top!r}, found {sorted(os.listdir(tmp))[:5]}")
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        shutil.move(os.path.join(tmp, tops[0]), dst)


def _install_archive(lib):
    dst = B.library_dir(lib)
    if os.path.isdir(dst) and os.path.exists(os.path.join(dst, ".complete")):
        return None
    os.makedirs(root(), exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root()) as tmp:
        a = os.path.join(tmp, "archive")
        spec = {"path": os.path.relpath(a, root()), "url": lib["url"], "urls": lib.get("urls", []),
                "size": lib["size"], "sha256": lib["sha256"]}
        why = None
        try:
            EA.fetch(lib["url"], a, lib["size"], lib["sha256"])
        except EA.Transient as e:
            return f"download interrupted ({e})"
        except (EA.DeadLink, IOError) as e:
            why = f"{lib['url']}: {e}"
            spec["path"] = "archives/" + lib["id"] + "." + lib["kind"]
            os.makedirs(_p("archives"), exist_ok=True)
            if not _mirror_get(lib, spec["path"], spec):
                return why + ("" if B.may_mirror(lib) else "; its licence does not allow a mirror copy")
            shutil.move(_p(spec["path"]), a)
        _safe_extract(a, lib["kind"], lib["unpack"]["top"], dst)
        open(os.path.join(dst, ".complete"), "w").write(lib["sha256"])
    return None


def install_libraries(want):
    """want: {library id: set of file paths or None (all)} -> list of libraries that failed."""
    libs = B.libraries()
    failed = []
    for lid, paths in sorted(want.items()):
        lib = libs[lid]
        ok, why, _ = B.licence_verdict(lib)
        if not ok:
            print(f"skip  {lid}: {why}")
            flag(lid, why)
            failed.append(lid)
            continue
        if lib["kind"] == "files":
            todo = [f for f in lib["files"] if (paths is None or f["path"] in paths)
                    and not EA.file_ok(os.path.join(root(), f["path"]), f, False)]
            if not todo:
                print(f"have  {lid}")
                continue
            need = sum(f["size"] for f in todo)
            free = shutil.disk_usage(os.path.dirname(root()) if not os.path.isdir(root()) else root()).free
            if free < need + (1 << 30):
                print(f"fail  {lid}: needs {need / 1e9:.2f} GB and only {free / 1e9:.2f} GB is free (1 GB kept spare)")
                failed.append(lid)
                continue
            errs = [w for w in (_fetch_file(lib, f) for f in todo) if w]
            if errs:
                for w in errs[:3]:
                    print(f"fail  {lid}: {w}")
                if not all("interrupted" in w for w in errs):
                    flag(lid, errs[0])
                failed.append(lid)
                continue
            print(f"ok    {lid} ({len(todo)} files in {B.library_dir(lib)})")
        else:
            w = _install_archive(lib)
            if w:
                print(f"fail  {lid}: {w}")
                if "interrupted" not in w:
                    flag(lid, w)
                failed.append(lid)
                continue
            print(f"ok    {lid} -> {B.library_dir(lib)}")
        unflag(lid)
        B.touch(lib)
    return failed


def install(libs=(), genres=(), dids=(), everything=False):
    allp = B.libraries()
    want = {}
    if everything:
        want = {lid: None for lid, lib in allp.items() if not lib["bank"].get("test")}
    for lid in libs:
        if lid not in allp:
            sys.exit(f"unknown bank library {lid} (known: {', '.join(sorted(allp))})")
        want[lid] = None
    gs = list(genres) or ([] if (libs or dids or everything) else active())
    ds = set(dids) | set(pool_defs(gs))
    for did in dids:
        if did not in B.definitions() or "library" not in B.definitions()[did]:
            sys.exit(f"{did} is not a sampled bank definition")
    for lid, paths in needed_files(ds).items():
        if lid in want and want[lid] is None:
            continue
        want[lid] = None if paths is None else (want.get(lid) or set()) | paths
    if not want:
        print(f"bank: nothing to install (active genres: {', '.join(active()) or 'none'}; "
              "`engine_assets.py bank activate <genre>...` sets them)")
        return 0
    with locked():
        failed = install_libraries(want)
        budget(protect=set(want))
    if failed:
        print(f"\nnot installed: {', '.join(failed)}. Dead links and changed files are flagged for the librarian; "
              "an interrupted download only needs another run.")
        return 1
    return 0


def install_definition(did):
    """On demand from a render (engine/bank.py ensure): one definition's files. -> True when installed."""
    want = needed_files([did])
    with locked():
        failed = install_libraries(want)
        budget(protect=set(want), quiet=True)
    return not failed


# ------------------------------------------------------------------ trim and budget

def _du(path):
    n = 0
    for dp, _, fs in os.walk(path):
        for f in fs:
            try:
                n += os.path.getsize(os.path.join(dp, f))
            except OSError:
                pass
    return n


def _last_used(path):
    for p in (os.path.join(path, ".last_used"), path):
        try:
            return os.path.getmtime(p)
        except OSError:
            pass
    return 0.0


def _rm(path):
    if os.path.isdir(path):
        shutil.rmtree(path)
    elif os.path.exists(path):
        os.remove(path)


def _prune_empty(top):
    for dp, dns, fns in sorted(os.walk(top), key=lambda x: -len(x[0])):
        if dp != top and not os.listdir(dp):
            os.rmdir(dp)


def keep_set(genres=None):
    """{library id: set of paths or None} the active pools need."""
    gs = active() if genres is None else genres
    return needed_files(pool_defs(gs))


def trim(dry_run=False):
    """Delete every bank file no active pool uses (whole libraries, or the unused files of a pooled library)."""
    libs = B.libraries()
    keep = keep_set()
    freed = 0
    with locked():
        for lid, lib in sorted(libs.items()):
            d = B.library_dir(lib)
            if not os.path.isdir(d):
                continue
            if lid not in keep:
                n = _du(d)
                freed += n
                print(f"{'would trim' if dry_run else 'trim '} {lid} ({n / 1e6:.0f} MB): no active pool uses it")
                if not dry_run:
                    _rm(d)
                continue
            paths = keep[lid]
            if paths is None or lib["kind"] != "files":
                continue
            for f in lib["files"]:
                p = os.path.join(root(), f["path"])
                if f["path"] not in paths and os.path.isfile(p):
                    freed += os.path.getsize(p)
                    print(f"{'would trim' if dry_run else 'trim '} {f['path']} (no active definition uses it)")
                    if not dry_run:
                        os.remove(p)
            if not dry_run:
                _prune_empty(d)
        unknown = [n for n in os.listdir(root()) if os.path.isdir(_p(n)) and n not in
                   {lib["path"] for lib in libs.values()} | {"archives"}] if os.path.isdir(root()) else []
        for n in unknown:
            print(f"note  {_p(n)} is not a bank library in engine/third_party.json: left alone")
    print(f"{'would free' if dry_run else 'freed'} {freed / 1e9:.2f} GB")
    return 0


def budget_bytes(gb=None):
    if gb is None:
        gb = float(os.environ.get("SPECTRE_BANK_BUDGET_GB", DEFAULT_BUDGET_GB))
    return int(gb * 1e9)


def budget(gb=None, dry_run=False, protect=(), quiet=False):
    """Least-recently-used trimming outside the active pools until the bank fits its budget. -> 0, or 1 when the
    active pools alone exceed it. Called under the lock by install, or by itself."""
    libs = B.libraries()
    limit = budget_bytes(gb)
    if not os.path.isdir(root()):
        return 0
    sizes = {lid: _du(B.library_dir(lib)) for lid, lib in libs.items() if os.path.isdir(B.library_dir(lib))}
    total = sum(sizes.values())
    if total <= limit:
        if not quiet:
            print(f"bank {total / 1e9:.2f} GB of a {limit / 1e9:g} GB budget")
        return 0
    keep = set(keep_set()) | set(protect)
    cands = sorted((lid for lid in sizes if lid not in keep), key=lambda lid: _last_used(B.library_dir(libs[lid])))
    for lid in cands:
        if total <= limit:
            break
        print(f"{'would trim' if dry_run else 'trim '} {lid} ({sizes[lid] / 1e6:.0f} MB, least recently used, "
              f"outside the active pools): bank over its {limit / 1e9:g} GB budget")
        if not dry_run:
            _rm(B.library_dir(libs[lid]))
        total -= sizes[lid]
    if total > limit:
        print(f"warning: the active pools alone need {total / 1e9:.2f} GB, over the {limit / 1e9:g} GB budget "
              "(SPECTRE_BANK_BUDGET_GB): fewer active genres, or a larger budget")
        return 1
    return 0


# ------------------------------------------------------------------ status, check

def status(verify=False):
    libs = B.libraries()
    gs = active()
    print(f"bank {root()}   active genres: {', '.join(gs) or 'none (bank activate <genre>...)'}")
    dids = pool_defs(gs)
    want = needed_files(dids)
    missing = []
    for lid in sorted(set(want) | {l for l in libs if os.path.isdir(B.library_dir(libs[l]))}):
        lib = libs[lid]
        paths = want.get(lid, "unused")
        if lib["kind"] == "files":
            fs = [f for f in lib["files"] if paths in (None, "unused") or f["path"] in paths]
            have = [EA.file_ok(os.path.join(root(), f["path"]), f, verify) for f in fs]
            st = "ok" if all(have) else "partial" if any(have) else "missing"
        else:
            st = "ok" if os.path.exists(os.path.join(B.library_dir(lib), ".complete")) else "missing"
        tag = "pooled" if lid in want else "unused (bank trim)"
        flag_ = {"ok": "ok     "}.get(st, "MISSING" if lid in want else "missing")
        size = lib["size"]
        if isinstance(size, (int, float)) or str(size).isdigit():   # some catalogue entries give bytes
            size = f"{int(size) / 1e6:.1f} MB"
        print(f"{flag_} {lid:28} {tag:18} {size}")
        if st != "ok" and lid in want:
            missing.append(lid)
    total = sum(_du(B.library_dir(lib)) for lib in libs.values() if os.path.isdir(B.library_dir(lib)))
    print(f"size  {total / 1e9:.2f} GB of a {budget_bytes() / 1e9:g} GB budget")
    need = players_needed(dids)
    for name, path in B.players_status().items():
        req = "required" if name in need else "optional"
        print(f"{'ok     ' if path else ('MISSING' if name in need else 'missing')} {name:28} {req:18} "
              f"{path or ('engine_assets.py bank players' if name == 'sfizz' else 'apt-get install -y libfluidsynth3')}")
        if not path and name in need:
            missing.append(name)
    if flags():
        print(f"flags {len(flags())} for the librarian (`engine_assets.py bank flags`)")
    return missing


def check():
    err, warn = B.validate()
    for w in warn:
        print(f"warn  {w}")
    for e in err:
        print(f"ERROR {e}")
    print(f"bank check: {len(err)} errors, {len(warn)} warnings "
          f"({len(B.libraries())} libraries, {len(B.definitions())} definitions, {len(B.pool_genres())} pools)")
    return 1 if err else 0


# ------------------------------------------------------------------ players

def players(force=False, needed=False):
    """Install the players (sfizz is built from its pinned source tarball; FluidSynth comes from the system's
    package manager). needed=True: only what the active genres' pools use, and fail only when one of those is
    missing (tools/setup.sh runs it this way)."""
    m = EA.load()
    sf = next(s for s in m["system"] if s["id"] == "sfizz")
    prefix = os.path.join(EA.ROOTS["cache"], "tools", "sfizz")
    want = set(players_needed(pool_defs(active()))) if needed else {"sfizz", "fluidsynth"}
    if needed:
        print(f"players the active pools need: {', '.join(sorted(want)) or 'none'} "
              f"(active genres: {', '.join(active()) or 'none'})")
    have = B.find_sfizz()
    rc = 0
    if "sfizz" not in want:
        print(f"{'have ' if have else 'skip '} sfizz{f' ({have})' if have else ': no active pool uses SFZ'}")
    elif have and not force:
        print(f"have  sfizz ({have})")
    else:
        missing = [t for t in ("cmake", "c++") if not shutil.which(t)]
        if missing:
            print(f"fail  sfizz: build tools missing ({', '.join(missing)}): apt-get install -y cmake g++ ninja-build "
                  "(or brew install cmake ninja)")
            rc = 1
        else:
            dl = os.path.join(EA.ROOTS["cache"], "tools", "dl")
            os.makedirs(dl, exist_ok=True)
            tgz = os.path.join(dl, os.path.basename(sf["url"]))
            if not EA.file_ok(tgz, sf, True):
                EA.fetch(sf["url"], tgz, sf["size"], sf["sha256"])
            with tempfile.TemporaryDirectory(dir=dl) as tmp:
                with tarfile.open(tgz) as t:
                    t.extractall(tmp, filter="data")
                src = os.path.join(tmp, os.listdir(tmp)[0])
                gen = ["-G", "Ninja"] if shutil.which("ninja") else []
                print("build sfizz (cmake, about a minute on 4 cores)")
                for cmd in (["cmake", "-S", src, "-B", os.path.join(tmp, "build"), *gen, *sf["build"],
                             f"-DCMAKE_INSTALL_PREFIX={prefix}"],
                            ["cmake", "--build", os.path.join(tmp, "build"), "--parallel", str(os.cpu_count() or 2)],
                            ["cmake", "--install", os.path.join(tmp, "build")]):
                    r = subprocess.run(cmd, capture_output=True, text=True)
                    if r.returncode:
                        print(r.stdout[-3000:], r.stderr[-3000:])
                        print(f"fail  sfizz: {' '.join(cmd[:2])} failed")
                        return 1
            print(f"ok    sfizz -> {B.find_sfizz()}")
    fl = B.find_fluidsynth()
    print(f"{'have ' if fl else 'todo '} fluidsynth ({fl or 'apt-get install -y libfluidsynth3, or brew install fluid-synth'})")
    return rc if (fl or "fluidsynth" not in want) else 1


# ------------------------------------------------------------------ credits, mirror

def credits(project=None, as_json=False, site=False, check_only=False):
    if site:
        data = B.site_credits()
        text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
        cur = open(SITE_CREDITS, encoding="utf-8").read() if os.path.exists(SITE_CREDITS) else None
        if check_only:
            if cur != text:
                print(f"{os.path.relpath(SITE_CREDITS, REPO)} is out of date: run `engine_assets.py bank credits --site`")
                return 1
            print("site credits up to date")
            return 0
        if cur != text:
            open(SITE_CREDITS, "w", encoding="utf-8").write(text)
        print(f"wrote {os.path.relpath(SITE_CREDITS, REPO)} ({len(data['libraries'])} libraries)")
        return 0
    if not project:
        sys.exit("credits needs a project.json, or --site")
    P = json.load(open(project, encoding="utf-8"))
    cr = B.project_credits(P)
    if as_json:
        print(json.dumps(cr, indent=2, ensure_ascii=False))
    else:
        for c in cr:
            print(c["text"] + (f"  <{c['url']}>" if c.get("url") else ""))
        if not cr:
            print("(no bank instruments in this project)")
    return 0


def push(ids=(), dry_run=False):
    libs = B.libraries()
    conn, missing = EA.mirror_client()
    if not conn:
        print(f"push: no mirror configured ({', '.join(missing)} not set)")
        return 2
    s3, cfg = conn
    for lid in ids or sorted(libs):
        lib = libs[lid]
        if not B.may_mirror(lib):
            print(f"skip  {lid}: its licence does not allow redistribution")
            continue
        if lib["kind"] != "files":
            print(f"skip  {lid}: archives are mirrored from <bank>/archives when kept there")
            continue
        for f in lib["files"]:
            p = os.path.join(root(), f["path"])
            if not EA.file_ok(p, f, True):
                continue
            key = "bank/" + f["path"]
            h = EA.head(s3, cfg, key)
            if h and h.get("Metadata", {}).get("sha256") == f["sha256"]:
                continue
            print(f"{'would put' if dry_run else 'put  '} {key}")
            if not dry_run:
                s3.upload_file(p, cfg["bucket"], key, ExtraArgs={"Metadata": {"sha256": f["sha256"]}})
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="engine_assets.py bank", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["status", "check", "activate", "active", "install", "trim", "budget", "players",
                                    "credits", "push", "flags"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--add", action="store_true")
    ap.add_argument("--genre", action="append", default=[])
    ap.add_argument("--def", dest="defs", action="append", default=[])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--gb", type=float)
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--site", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--clear")
    ap.add_argument("--needed", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "status":
        return 1 if status(a.verify) else 0
    if a.cmd == "check":
        return check()
    if a.cmd == "activate":
        if not a.args:
            ap.error("activate needs genres")
        set_active(a.args, a.add)
        # new work replaces the genres in work: the old ones' libraries go (owner's rule, V2 8.6). --add extends the
        # list for work running side by side and trims nothing; --dry-run only lists what would go
        if not a.add:
            trim(a.dry_run)
        return 0
    if a.cmd == "active":
        print(" ".join(active()))
        return 0
    if a.cmd == "install":
        return install(a.args, a.genre, a.defs, a.all)
    if a.cmd == "trim":
        return trim(a.dry_run)
    if a.cmd == "budget":
        with locked():
            return budget(a.gb, a.dry_run)
    if a.cmd == "players":
        return players(a.force, a.needed)
    if a.cmd == "credits":
        return credits(a.args[0] if a.args else None, a.json, a.site, a.check)
    if a.cmd == "push":
        return push(a.args, a.dry_run)
    if a.clear:
        unflag(a.clear)
    for f in flags():
        print(f"{f['when']}  {f['library']}: {f['why']}")
    if not flags():
        print("no flags")
    return 0


if __name__ == "__main__":
    sys.exit(main())
