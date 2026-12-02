"""Atomic JSON writes for the session's state files (v2.json, queue.json, scorecard.json, ledger.json): the file is
written beside its target and renamed over it, so a reader in another process never sees half a file. Concurrent
read-modify-write is serialized separately, by session.state_lock (tools/v2.py takes it per command)."""
import json
import os


def write_json(path, obj, **kw):
    tmp = f"{path}.tmp{os.getpid()}"
    with open(tmp, "w") as f:
        json.dump(obj, f, **kw)
        f.write("\n")
    os.replace(tmp, path)
