"""Read and write engine/third_party.json, with the bank libraries' file lists kept beside it.

A bank library pins every sample file (path, size, sha256, link). Kept inline, those lists made third_party.json
megabytes long and a file every librarian edits at once. So each bank library's list lives in its own file,
engine/bank_files/<id>.json, and the library's entry names it: `"files": "bank_files/<id>.json"` (relative to the
manifest's folder). `load` puts the lists back inline, so every reader sees `lib["files"]` as a list either way;
`save` writes them back to their own files (`split` moves inline lists out the first time). Other resources keep their files inline (they are short).

    python3 engine/manifest.py split   # move inline bank file lists out (idempotent)
"""
import contextlib
import fcntl
import hashlib
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(HERE, "third_party.json")
FILES_DIR = "bank_files"


def _external(r):
    return r.get("kind") == "files" and "bank" in r


@contextlib.contextmanager
def locked(path=MANIFEST):
    """Hold this around a load-change-save, so two agents writing at once cannot drop each other's change."""
    tag = hashlib.sha1(os.path.abspath(path).encode()).hexdigest()[:12]
    with open(os.path.join(tempfile.gettempdir(), f"spectre-manifest-{tag}.lock"), "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def _write(p, text):
    """Atomic: a reader never sees half a file."""
    tmp = f"{p}.{os.getpid()}.tmp"
    open(tmp, "w", encoding="utf-8").write(text)
    os.replace(tmp, p)


def load(path=MANIFEST):
    m = json.load(open(path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(path))
    for r in m.get("resources") or []:
        f = r.get("files")
        if isinstance(f, str):
            r["files"] = json.load(open(os.path.join(base, f), encoding="utf-8"))["files"]
    return m


def _dump_files(lid, rows):
    """One file row per line: small diffs when a librarian adds or re-pins files."""
    body = ",\n".join(" " + json.dumps(x, ensure_ascii=False) for x in rows)
    return '{"id": ' + json.dumps(lid) + ', "files": [\n' + body + "\n]}\n"


def save(m, path=MANIFEST, split=False):
    """Write the manifest. A bank library's list goes to its own file when it already has one, or with split=True
    (the one-off migration); otherwise the entry keeps its layout, so a write never reshapes other entries."""
    base = os.path.dirname(os.path.abspath(path))
    out = dict(m)
    out["resources"] = []
    for r in m.get("resources") or []:
        rel = f"{FILES_DIR}/{r.get('id')}.json"
        p = os.path.join(base, rel)
        if _external(r) and isinstance(r.get("files"), list) and (split or os.path.exists(p)):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            text = _dump_files(r["id"], r["files"])
            if not (os.path.exists(p) and open(p, encoding="utf-8").read() == text):
                _write(p, text)
            r = dict(r, files=rel)
        out["resources"].append(r)
    _write(path, json.dumps(out, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    if sys.argv[1:] != ["split"]:
        sys.exit(__doc__)
    with locked():
        save(load(), split=True)
    print(f"bank file lists in engine/{FILES_DIR}/")
