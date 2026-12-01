#!/usr/bin/env python3
"""The librarian's tools (docs/V2.md 8.4-8.5): stage a candidate library, write its catalogue entry, measure it
against reference recordings, run a blind A/B against the current instrument, and store the rating in the bank
catalogue (the library's "bank.ratings" in engine/third_party.json).

    librarian.py stage <id> --from-manifest            # download a recorded library's files into staging (verified)
    librarian.py stage <id> --urls list.tsv            # or: lines "relative/path<TAB>url" (a candidate not recorded yet)
    librarian.py stage <id> --dir <folder>             # or: files already downloaded by hand from the official page
    librarian.py entry <id> --spdx CC0-1.0 --checked-on <source page URL> --author .. --page .. --title ..
                            --format sfz [--attribution ".."] [--search-hint ..] [--terms ".."] [--write]
                                                       # the third_party.json entry from the staged files (sha256,
                                                       # size, links); --write records it after validation
    librarian.py promote <id>                          # staged files -> the bank, each checked against the entry
    librarian.py measure <def> --role R --refs <folder> [--against '{"type": "pluck"}'] [--notes A4,C5] [--write]
                                                       # spectrum (1/3-octave LTAS) and envelope (attack, decay)
                                                       # of the candidate and the current instrument against the refs
                                                       # a kit: --piece ride [--art bell] measures that piece's hits,
                                                       # --role "kit/ride" keeps one result per piece (ab takes them too)
    librarian.py ab <def> --role R --against '{"type": "pluck"}' [--phrase "0:A4:4 ..."] [--bpm 100]
                                                       # a blind pair A.wav / B.wav (order random, key kept apart)
    librarian.py verdict <ab folder> --pick A|B|same [--by who]   # record the blind pick and reveal it
    librarian.py rate <library> --role R               # combine measure + A/B into the rating: positive, weak or
                                                       # negative (or --verdict to set it by hand, with --note why)

Staging lives in $SPECTRE_BANK_STAGING (default <cache>/bank-staging), outside the repo, like the reference
recordings (analysis only, never in the repo or a track). The licence is verified by the librarian on the source page
itself (docs/V2.md 8.5 step 2): `entry` records where (checked_on) and when (checked) and refuses a licence that is
not on engine/bank.json's allowed list. Every rule below that turns numbers into a verdict is HAND-TUNED (marked [H]):
no source fixes how close to a reference "close enough" is.
"""
import argparse
import glob
import hashlib
import json
import os
import random
import shutil
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
sys.path.insert(0, HERE)
import bank as B  # noqa: E402

SR = B.SR
# 1/3-octave centres 63 Hz-12.5 kHz (ISO 266): the bands the spectrum comparison uses
THIRDS = [63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000,
          6300, 8000, 10000, 12500]
SPECTRUM_TOL_DB = 3.0  # [H] mean band distance a candidate may exceed the current instrument's before it counts worse
ATTACK_TOL = 1.5       # [H] attack-time ratio (either way) treated as "the same envelope"


def staging_root():
    return os.path.expanduser(os.environ.get("SPECTRE_BANK_STAGING", os.path.join(B.cache_root(), "bank-staging")))


def sdir(lid):
    return os.path.join(staging_root(), lid)


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _manifest_write(m):
    import manifest  # writes each bank library's file list to engine/bank_files/<id>.json
    manifest.save(m, B.MANIFEST)


# ------------------------------------------------------------------ stage, entry, promote

def stage(lid, from_manifest=False, urls=None, folder=None):
    import engine_assets as EA
    d = sdir(lid)
    os.makedirs(os.path.join(d, "files"), exist_ok=True)
    rows = []
    if from_manifest:
        lib = B.libraries().get(lid)
        if not lib or lib["kind"] != "files":
            sys.exit(f"{lid}: not a recorded bank library of kind files")
        items = [(f["path"][len(lib["path"]) + 1:], f["url"], f) for f in lib["files"]]
    elif urls:
        items = [(ln.split("\t")[0], ln.split("\t")[1].strip(), None)
                 for ln in open(urls, encoding="utf-8") if ln.strip() and not ln.startswith("#")]
    elif folder:
        items = [(os.path.relpath(p, folder), None, None) for p in sorted(glob.glob(os.path.join(folder, "**"), recursive=True))
                 if os.path.isfile(p)]
    else:
        sys.exit("stage needs --from-manifest, --urls or --dir")
    for rel, url, spec in items:
        dst = os.path.join(d, "files", rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if url:
            if not (spec and EA.file_ok(dst, spec, True)):
                EA.fetch(url, dst, spec and spec["size"], spec and spec["sha256"])  # a pinned file must match
        else:
            shutil.copy2(os.path.join(folder, rel), dst)
        rows.append({"path": rel, "url": url, "size": os.path.getsize(dst), "sha256": _sha(dst)})
    json.dump({"id": lid, "staged": time.strftime("%Y-%m-%d %H:%M:%S"), "files": rows},
              open(os.path.join(d, "staged.json"), "w"), indent=1)
    print(f"staged {len(rows)} files ({sum(r['size'] for r in rows) / 1e6:.1f} MB) in {d}")
    return 0


def entry(lid, a):
    st = json.load(open(os.path.join(sdir(lid), "staged.json")))
    missing = [r["path"] for r in st["files"] if not r.get("url")]
    lic = {"name": a.licence_name or a.spdx, "spdx": a.spdx, "checked_on": a.checked_on, "checked": time.strftime("%Y-%m-%d"),
           "terms": a.terms or ""}
    if a.attribution:
        lic["attribution"] = a.attribution
    if a.no_redistribute:
        lic["redistribute"] = False
    tot = sum(r["size"] for r in st["files"])
    r = {"id": lid, "kind": "files", "required": False, "for": a.purpose or "instrument bank library (engine/bank.py)",
         "licence": lic, "author": a.author, "page": a.page, "root": "bank", "path": lid,
         "size": f"{tot / 1e6:.1f} MB" if tot < 1e9 else f"{tot / 1e9:.2f} GB", "search_hint": a.search_hint or a.title,
         "files": [{"path": f"{lid}/{x['path']}", "size": x["size"], "sha256": x["sha256"], "url": x.get("url")}
                   for x in st["files"]],
         "bank": {"format": a.format, "title": a.title, "ratings": {}}}
    probs = B.library_problems(r)
    if missing:
        probs.append(f"{len(missing)} staged files have no direct link (e.g. {missing[0]}): record the official link "
                     "of each, or describe the manual steps")
    print(json.dumps(r, indent=1, ensure_ascii=False)[:3000])
    for p in probs:
        print(f"ERROR {p}")
    if probs:
        return 1
    if a.write:
        import manifest
        with manifest.locked(B.MANIFEST):
            m = B.load_manifest()
            old = next((x for x in m["resources"] if x["id"] == lid), None)
            if old:
                r["bank"]["ratings"] = (old.get("bank") or {}).get("ratings", {})
                m["resources"][m["resources"].index(old)] = r
            else:
                m["resources"].append(r)
            _manifest_write(m)
        print(f"recorded {lid} in engine/third_party.json")
    return 0


def promote(lid):
    lib = B.libraries().get(lid)
    if not lib:
        sys.exit(f"{lid} is not recorded yet (librarian.py entry {lid} ... --write)")
    ok, why, _ = B.licence_verdict(lib)
    if not ok:
        sys.exit(f"{lid}: {why}")
    src = os.path.join(sdir(lid), "files")
    n = 0
    for f in lib["files"]:
        s = os.path.join(src, f["path"][len(lib["path"]) + 1:])
        if not os.path.isfile(s):
            continue
        if os.path.getsize(s) != f["size"] or _sha(s) != f["sha256"]:
            sys.exit(f"{s}: differs from the pinned sha256 in engine/third_party.json: not promoted")
        dst = os.path.join(B.bank_root(), f["path"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(s, dst)
        n += 1
    shutil.rmtree(sdir(lid), ignore_errors=True)
    B.touch(lib)
    print(f"promoted {n} files of {lid} into {B.library_dir(lib)} (staging cleared)")
    return 0


# ------------------------------------------------------------------ measuring

def _note_project(inst, notes, bpm=120, gap_beats=4, dur_beats=2, vel=0.7):
    toks = " ".join(f"{i * gap_beats * 4}:{n}:{dur_beats * 4}:{vel}" for i, n in enumerate(notes))
    bars = int(np.ceil(len(notes) * gap_beats / 4)) + 1
    return {"title": "librarian", "bpm": bpm, "seed": 1, "tracks": {"x": {"inst": inst, "humanize_ms": 0}},
            "patterns": {"p": {"bars": bars, "x": toks}}, "arrangement": [{"name": "s", "bars": bars, "play": ["p"]}],
            "master": {"glue": False, "sat": 0}}


def render_notes(inst, notes, bpm=120, gap_beats=4, dur_beats=2):
    """Each note rendered alone through the real engine (premaster, no master chain) -> list of mono arrays."""
    import studio as S
    P = _note_project(inst, notes, bpm, gap_beats, dur_beats)
    _, meta = S.render(P, quiet=True)
    x = meta["_premaster"].mean(axis=0)
    step = gap_beats * 60.0 / bpm
    return [x[int(i * step * SR):int((i + 1) * step * SR)] for i in range(len(notes))]


def render_hits(inst, steps="X...............x...............x...............o...............", bpm=120):
    """A kit piece's hits rendered alone (one per bar by default: accent, two normal, a ghost) -> list of mono arrays."""
    import studio as S
    bars = max(1, len(steps) // 16)
    P = {"title": "librarian", "bpm": bpm, "seed": 1, "tracks": {"x": {"inst": inst, "humanize_ms": 0}},
         "patterns": {"p": {"bars": bars, "x": steps}, "q": {"bars": 1, "x": "." * 16}},
         "arrangement": [{"name": "s", "bars": bars, "play": ["p"]}, {"name": "t", "bars": 1, "play": ["q"]}],
         "master": {"glue": False, "sat": 0}}
    _, meta = S.render(P, quiet=True)
    x = meta["_premaster"].mean(axis=0)
    step = 240.0 / bpm / 16
    on = [i for i, c in enumerate(steps) if c != "."] + [len(steps) + 16]
    return [x[int(a * step * SR):int(b * step * SR)] for a, b in zip(on, on[1:])]


def ltas(x):
    """1/3-octave long-term average spectrum in dB, normalised to its mean over the bands."""
    x = np.asarray(x, dtype=np.float64)
    n = 4096
    if len(x) < n:
        x = np.pad(x, (0, n - len(x)))
    w = np.hanning(n)
    frames = [x[i:i + n] * w for i in range(0, len(x) - n + 1, n // 2)]
    ps = np.mean([np.abs(np.fft.rfft(f)) ** 2 for f in frames], axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)
    out = []
    for c in THIRDS:
        m = (f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))
        out.append(10 * np.log10(ps[m].mean() + 1e-20))
    out = np.array(out)
    return out - out.mean()


def envelope(x):
    """-> (attack seconds 10%->90% of peak, decay dB/s over the second after the peak)."""
    x = np.asarray(x, dtype=np.float64)
    hop = int(0.005 * SR)
    e = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, mode="same")[::hop] + 1e-20)
    pk = int(np.argmax(e))
    if e[pk] <= 1e-9:
        return None, None
    a10 = int(np.argmax(e >= 0.1 * e[pk]))
    a90 = int(np.argmax(e >= 0.9 * e[pk]))
    tail = 20 * np.log10(e[pk:pk + 200] / e[pk])
    k = np.arange(len(tail)) * 0.005
    slope = float(np.polyfit(k, tail, 1)[0]) if len(tail) > 10 else None
    return max(0.0, (a90 - a10) * 0.005), slope


def _load_refs(folder):
    import soundfile as sf
    xs = []
    for p in sorted(glob.glob(os.path.join(folder, "**", "*"), recursive=True)):
        if os.path.splitext(p)[1].lower() not in (".wav", ".aif", ".aiff", ".flac"):
            continue
        y, sr = sf.read(p, dtype="float32", always_2d=True)
        y = y.mean(axis=1)
        if sr != SR:
            from scipy.signal import resample_poly
            y = resample_poly(y, SR, sr).astype(np.float32)
        xs.append(y)
    if not xs:
        sys.exit(f"no reference recordings (wav/aif/flac) in {folder}")
    return xs


def _summary(xs):
    sp = np.mean([ltas(x) for x in xs], axis=0)
    env = [envelope(x) for x in xs]
    att = [a for a, _ in env if a is not None]
    dec = [d for _, d in env if d is not None]
    return sp, (float(np.median(att)) if att else None), (float(np.median(dec)) if dec else None)


def measure(did, role, refs, against=None, notes=None, write=False, piece=None, art=None):
    d = B.definitions()[did]
    if piece:
        ns = [piece + (f"/{art}" if art else "")]
    elif notes:
        ns = notes.split(",")
    else:
        lo, hi = (B.note_number(x) for x in d.get("range", ["C3", "C6"]))
        names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        ns = [f"{names[k % 12]}{k // 12 - 1}" for k in np.linspace(lo, hi, 5).round().astype(int)]
    ref = _summary(_load_refs(refs))
    out = {"refs": os.path.basename(os.path.normpath(refs)), "notes": ns, "when": time.strftime("%Y-%m-%d")}
    cand = dict({"type": "bankkit", "def": did, "piece": piece}, **({"art": art} if art else {})) if piece \
        else {"type": "bank", "def": did}
    cands = [("candidate", cand)] + ([("current", against)] if against else [])
    for label, inst in cands:
        sp, att, dec = _summary(render_hits(inst) if piece else render_notes(inst, ns))
        out[label] = {"spectrum_db": round(float(np.mean(np.abs(sp - ref[0]))), 2),
                      "attack_s": None if att is None else round(att, 4), "decay_db_s": None if dec is None else round(dec, 1)}
    out["ref"] = {"attack_s": None if ref[1] is None else round(ref[1], 4), "decay_db_s": None if ref[2] is None else round(ref[2], 1)}
    c = out["candidate"]
    ok_sp = not against or c["spectrum_db"] <= out["current"]["spectrum_db"] + SPECTRUM_TOL_DB  # [H]
    ok_env = True
    if ref[1] and c["attack_s"]:
        ok_env = 1 / ATTACK_TOL <= max(c["attack_s"], 0.001) / max(ref[1], 0.001) <= ATTACK_TOL or (
            against is not None and out["current"]["attack_s"] is not None
            and abs(np.log(max(c["attack_s"], 1e-3) / max(ref[1], 1e-3)))
            <= abs(np.log(max(out["current"]["attack_s"], 1e-3) / max(ref[1], 1e-3))))  # [H]
    out["pass"] = bool(ok_sp and ok_env)
    print(json.dumps(out, indent=1))
    if write:
        _store(d["library"], role, "measure", out)
    return 0


# ------------------------------------------------------------------ blind A/B

def ab(did, role, against, phrase=None, bpm=100, piece=None, art=None):
    import soundfile as sf
    import studio as S
    d = B.definitions()[did]
    lo, hi = (B.note_number(x) for x in d.get("range", ["C4", "C5"]))
    if piece and not phrase:
        phrase = "x..x.xx..x.x.xX." * 4  # a kit piece: step strings (four bars of 16ths)
    if not phrase:
        names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        ks = np.linspace(lo, min(hi, lo + 12), 6).round().astype(int)
        nm = [f"{names[k % 12]}{k // 12 - 1}" for k in ks]
        phrase = " ".join(f"{i * 4}:{n}:{3 if i % 2 else 4}" for i, n in enumerate(nm + nm[::-1][1:]))
    when = time.strftime("%Y%m%d-%H%M%S")
    out = os.path.join(staging_root(), "ab", f"{did}-{role}-{when}")
    os.makedirs(out, exist_ok=True)
    pair = {"candidate": dict({"type": "bankkit", "def": did, "piece": piece}, **({"art": art} if art else {}))
            if piece else {"type": "bank", "def": did}, "current": against}
    rng = random.Random()
    order = ["candidate", "current"]
    rng.shuffle(order)
    for slot, which in zip("AB", order):
        P = {"title": "ab", "bpm": bpm, "seed": 1, "tracks": {"x": {"inst": pair[which], "send_reverb": 0.12}},
             "patterns": {"p": {"bars": 4, "x": phrase}}, "arrangement": [{"name": "s", "bars": 4, "play": ["p"]}]}
        mix, _ = S.render(P, quiet=True)  # mastered to the same loudness: the pick is not about level
        sf.write(os.path.join(out, f"{slot}.wav"), mix.T, SR, subtype="PCM_24")
    key = {"A": order[0], "B": order[1], "def": did, "library": d["library"], "role": role, "against": against,
           "phrase": phrase}
    json.dump(key, open(os.path.join(out, ".key.json"), "w"), indent=1)
    print(f"blind pair in {out}: A.wav, B.wav (the key is in .key.json: do not open it before the pick)\n"
          f"then: librarian.py verdict {out} --pick A|B|same --by <who>")
    return 0


def verdict(folder, pick, by):
    key = json.load(open(os.path.join(folder, ".key.json")))
    won = {"A": key["A"], "B": key["B"], "same": "same"}[pick]
    res = {"picked": won, "by": by or "?", "when": time.strftime("%Y-%m-%d"), "against": key["against"],
           "phrase": key["phrase"]}
    print(f"picked {pick}: {won}")
    _store(key["library"], key["role"], "ab", res)
    return 0


# ------------------------------------------------------------------ ratings

def _store(lid, role, part, value):
    import manifest
    with manifest.locked(B.MANIFEST):
        m = B.load_manifest()
        lib = next(r for r in m["resources"] if r["id"] == lid)
        rt = lib["bank"].setdefault("ratings", {}).setdefault(role, {})
        rt[part] = value
        _manifest_write(m)
    print(f"stored {part} for {lid} / {role} in engine/third_party.json")


def rate(lid, role, verdict_=None, note=None):
    import manifest
    with manifest.locked(B.MANIFEST):
        return _rate(lid, role, verdict_, note)


def _rate(lid, role, verdict_=None, note=None):
    m = B.load_manifest()
    lib = next((r for r in m["resources"] if r["id"] == lid and r.get("bank")), None)
    if not lib:
        sys.exit(f"{lid} is not a bank library")
    rt = lib["bank"].setdefault("ratings", {}).setdefault(role, {})
    if verdict_ is None:  # [H] measured and preferred (or not distinguishable) -> positive; one of the two -> weak
        meas, abr = rt.get("measure"), rt.get("ab")
        if not meas or not abr:
            sys.exit(f"{lid} / {role}: needs both `measure --write` and an A/B verdict first (or --verdict by hand)")
        good = int(bool(meas.get("pass"))) + int(abr["picked"] in ("candidate", "same"))
        verdict_ = {2: "positive", 1: "weak", 0: "negative"}[good]
        note = note or f"measure {'pass' if meas.get('pass') else 'fail'}, blind A/B picked {abr['picked']}"
    rt.update(verdict=verdict_, note=note or "", rated=time.strftime("%Y-%m-%d"))
    _manifest_write(m)
    print(f"{lid} / {role}: {verdict_} ({rt['note']})")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stage")
    s.add_argument("id")
    s.add_argument("--from-manifest", action="store_true")
    s.add_argument("--urls")
    s.add_argument("--dir")
    e = sub.add_parser("entry")
    e.add_argument("id")
    for k in ("spdx", "checked_on", "author", "page", "title", "format"):
        e.add_argument("--" + k.replace("_", "-"), required=True)
    for k in ("attribution", "search_hint", "terms", "licence_name", "purpose"):
        e.add_argument("--" + k.replace("_", "-"))
    e.add_argument("--no-redistribute", action="store_true", help="the source page forbids repackaging")
    e.add_argument("--write", action="store_true")
    p = sub.add_parser("promote")
    p.add_argument("id")
    m = sub.add_parser("measure")
    m.add_argument("def_")
    m.add_argument("--role", required=True)
    m.add_argument("--refs", required=True)
    m.add_argument("--against", type=json.loads)
    m.add_argument("--notes")
    m.add_argument("--write", action="store_true")
    m.add_argument("--piece", help="a kit definition: the piece to measure (single hits: accent, normal, ghost)")
    m.add_argument("--art", help="with --piece: one of the piece's articulations")
    a = sub.add_parser("ab")
    a.add_argument("def_")
    a.add_argument("--role", required=True)
    a.add_argument("--against", type=json.loads, required=True)
    a.add_argument("--phrase")
    a.add_argument("--bpm", type=float, default=100)
    a.add_argument("--piece", help="a kit definition: the piece to compare (--phrase is then a step string)")
    a.add_argument("--art")
    v = sub.add_parser("verdict")
    v.add_argument("folder")
    v.add_argument("--pick", choices=["A", "B", "same"], required=True)
    v.add_argument("--by")
    r = sub.add_parser("rate")
    r.add_argument("id")
    r.add_argument("--role", required=True)
    r.add_argument("--verdict", choices=["positive", "weak", "negative"])
    r.add_argument("--note")
    x = ap.parse_args()
    if x.cmd == "stage":
        return stage(x.id, x.from_manifest, x.urls, x.dir)
    if x.cmd == "entry":
        return entry(x.id, x)
    if x.cmd == "promote":
        return promote(x.id)
    if x.cmd == "measure":
        return measure(x.def_, x.role, x.refs, x.against, x.notes, x.write, x.piece, x.art)
    if x.cmd == "ab":
        return ab(x.def_, x.role, x.against, x.phrase, x.bpm, x.piece, x.art)
    if x.cmd == "verdict":
        return verdict(x.folder, x.pick, x.by)
    return rate(x.id, x.role, x.verdict, x.note)


if __name__ == "__main__":
    sys.exit(main())
