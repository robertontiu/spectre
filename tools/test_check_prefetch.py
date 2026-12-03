"""The unit run's prefetch (engine/checks/__init__.py run_many): the results come back in the asked order, the checks
that read a prefetched run measure after the others, a run in flight is waited for instead of started twice
(engine/checks/ctx.py disk_once, master_checks.run_trial, ctx.run_listen), and SPECTRE_CHECKS_PREFETCH=0 turns it
off. Equality on a real track (every check's value with and without the prefetch) was measured on a copy of 029.
Run: python3 tools/test_check_prefetch.py (or pytest)"""
import atexit
import json
import os
import shutil
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import checks as CK  # noqa: E402
from checks import ctx as CX, master_checks as MC  # noqa: E402

os.environ["SPECTRE_CHECKS_NO_WAIT"] = "1"


def _tmp():
    d = tempfile.mkdtemp(prefix="spectre-prefetch-test-")
    atexit.register(shutil.rmtree, d, True)
    return d


def test_disk_once_runs_once():
    d = _tmp()
    path, n = os.path.join(d, "out.json"), []

    def fn():
        if os.path.exists(path):
            return
        time.sleep(0.2)
        n.append(1)
        open(path, "w").write("{}")
    ts = [threading.Thread(target=CX.disk_once, args=(path, fn)) for _ in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert n == [1] and not CX._INFLIGHT


def _writer(out, log):
    code = (f"import time,sys; time.sleep(0.3); open({log!r},'a').write('x'); "
            f"open({out!r},'w').write('{{\"ok\": 1}}')")
    return [sys.executable, "-c", code]


def test_trial_run_shared_between_callers():
    d = _tmp()
    out, log = os.path.join(d, "t", "k.json"), os.path.join(d, "log")
    args = _writer(out, log)
    errs = []
    ts = [threading.Thread(target=lambda: errs.append(MC.run_trial(out, args))) for _ in range(3)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert errs == [None] * 3 and open(log).read() == "x"
    assert MC.run_trial(out, args) is None and open(log).read() == "x"     # on disk: not run again


def test_listen_run_shared_and_started():
    d = _tmp()
    out, log = os.path.join(d, "clarity"), os.path.join(d, "log")
    args = _writer(os.path.join(d, "unused"), log)
    started = threading.Event()
    t = threading.Thread(target=CX.run_listen, args=(out, args, started.set))
    t.start()
    assert started.wait(5)
    CX.run_listen(out, args)                    # waits for the run in flight
    t.join()
    assert open(log).read() == "x" and json.load(open(os.path.join(out, "done.json")))["rc"] == 0
    CX.run_listen(out, args)                    # a good done.json: nothing runs
    assert open(log).read() == "x"


def test_run_many_order_and_deferral():
    calls, ran = [], []
    orig_rc, orig_plan = CK.run_cached, CK._prefetch_plan

    def fake_rc(ctx, cid, step, audio=True):
        calls.append(cid)
        return {"id": cid, "step": step}

    def runner(started):
        started()
        time.sleep(0.1)
        ran.append(1)
    CK.run_cached = fake_rc
    CK._prefetch_plan = lambda ctx, pairs, audio: ([("x", runner), ("y", runner)], {"b", "d"})
    try:
        res = CK.run_many(None, [("a", "mix"), ("b", "mix"), ("c", "mix"), ("d", "mix"), ("e", "mix")])
    finally:
        CK.run_cached, CK._prefetch_plan = orig_rc, orig_plan
    assert [r["id"] for r in res] == ["a", "b", "c", "d", "e"]
    assert calls == ["a", "c", "e", "b", "d"] and ran == [1, 1]


def test_prefetch_off_and_registered():
    os.environ["SPECTRE_CHECKS_PREFETCH"] = "0"
    try:
        assert CK._prefetch_plan(None, [("clarity.role_empty", "mix")], True) == ([], set())
    finally:
        del os.environ["SPECTRE_CHECKS_PREFETCH"]
    assert CK._prefetch_plan(None, [("clarity.role_empty", "mix")], False) == ([], set())
    have = {c for c, v in CK.REGISTRY.items() if v.prefetch}
    assert {"clarity.role_empty", "detail.lead_mask_delta", "mix.trial_master", "ring.tone", "events.no_freeze",
            "seams.unprepared_swap"} <= have
    assert list(CK.PREFETCH)[-1] == "trial_master"     # the listens start before the master (waitfree)
    assert all(k in CK.PREFETCH for c in have for k in CK.REGISTRY[c].prefetch)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
