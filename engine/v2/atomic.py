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


class kept_on_error:
    """`with kept_on_error(paths):` a group of writes that lands whole or not at all. The files' bytes (or their
    absence) are read on entry; if the block raises, each is put back as it was (a file the block created is
    removed) and the exception goes on. For a command that writes several state files in turn, where a later step
    can fail after an earlier one wrote (remix.reopen after port.declare_given). Not a lock: run it under
    session.state_lock as the command does."""

    def __init__(self, paths):
        self.paths = list(dict.fromkeys(paths))
        self.saved = {}

    def __enter__(self):
        for p in self.paths:
            try:
                with open(p, "rb") as f:
                    self.saved[p] = f.read()
            except FileNotFoundError:
                self.saved[p] = None
        return self

    def __exit__(self, et, ev, tb):
        if et is None:
            return False
        for p, data in self.saved.items():
            if data is None:
                if os.path.exists(p):
                    os.remove(p)
                continue
            tmp = f"{p}.tmp{os.getpid()}"
            with open(tmp, "wb") as f:
                f.write(data)
            os.replace(tmp, p)
        return False
