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
    librarian.py tuning <def> [--write]                # every sample's intonation read from its file -> the tuning
                                                       # corrections in engine/bank_measured/<def>.json (engine 2)
    librarian.py levels <def> [--rr 4] [--write]       # the velocity layers' joins measured through the player ->
                                                       # the layer level steps in the same file (engine 2)
    librarian.py even <def> [--write]                  # a sampled keyboard's key zones levelled with each other (and
                                                       # its layers' joins), into the same `volume` map (engine 2)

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
import re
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


# ------------------------------------------------------------------ intonation and velocity layers (engine/bank_measured)
# What `tuning` and `levels` write is applied to projects on engine 2 only (engine/bank.py "measured corrections").
TUNE_TOL_CENTS = 1.0    # [H] a sample closer than this to equal temperament is left as it is
TUNE_MAX_CENTS = 60.0   # [H] a sample whose settled pitch (SETTLED_WINDOW) reads further off is taken as a misread or a
#                         mislabelled zone (a neighbouring key reads 100 off), never corrected; the Headroom piano's
#                         stretched top reads +50 on every partial (key 105) and is corrected. Until 2026-12-02 the cap
#                         applied to the attack-weighted reading, which left the Growlybass E1 ff plucks alone (they
#                         read +60 to +75 over their first half second, a real glide: every partial +80 at 0-0.12 s,
#                         +50 at 0.2-0.4, +25 at 1-2 s; settled +14 to +38)
SETTLED_WINDOW = (0.5, 1.5)  # [H] a sample's settled pitch, past a pluck's glide
PLUCK_WINDOW = (0.0, 0.5)  # [H] a plucked or struck sample is read from its onset to here (030's guitar notes: 0.24-0.96 s,
#                            10-90%, median 0.24-0.48 per track; G12)
HELD_WINDOW = (0.0, 1.0)   # [H] a held sample (a bowed section) likewise (030's viola notes: 0.49-1.23 s, 10-90%; G13)
ZONE_SPREAD_CENTS = 40.0  # [H] a key zone whose samples' settled pitches disagree by more is no stable pitch: left alone (the Headroom
#                           piano's top key 108 reads -36.9 to +21.5 over its layers and its rendered correction made
#                           it 51 cents worse; Meatbass pizz C4 -29.5 to +19.3). Real layer-to-layer spreads read up
#                           to 26 (Growlybass Db2), 17 (Shinyguitar Db2), 14 (Emily Db2): those zones are corrected
HELD_MAX_CENTS = 15.0   # [H] a held section's reading further off is left alone (a tremolo's bow strokes: VSCO cello
#                         trem B2 read +41 by YIN, -12 by the FFT peak; every VSCO sustain sample reads within 5)
SUSTAIN_DB = 12.0       # [H] a sample whose level 2-3 s in is within this of its level 0.4-1 s in is a held one
INHARMONIC_CENTS = 30.0  # [H] YIN and the lowest partial further apart than this over the window: no single pitch, left
#                          alone (a held section, or a sample with no settled stretch; the VSCO cello trem B1, D2)
INHARMONIC_SETTLED_CENTS = 20.0  # [H] a plucked or struck sample's guard, read where its pitch has settled
#                          (SETTLED_WINDOW; until 2026-12-02 over the window from the onset, where a pluck's fast glide
#                          set it off: Growlybass's fortissimo C3, c4_ff_rr1, read +40 by full-band YIN against its
#                          lowest partial's +6, left alone, played +16 heard as a 0.24 s note). Settled, the band YIN and the lowest partial agree within 13.3 cents on
#                          every Growlybass, Meatbass, Shinyguitar and Emily sample (5.6 on Emily) and differ by 29.5
#                          to 50.5 on the Headroom piano's A0-C1 (stretched strings, no single pitch); its D#1 by 17.9
#                          to 30.1, F#1 by 5.4 at most. 20 is the plucked samples' largest gap plus two limens (13.3 + 2 x 3.5)
PARTIAL_DB = 20.0       # [H] the lowest partial within this of the strongest gives the cross-check's pitch
SLOPE_VELS = 4          # [H] velocities under a layer's top over which its own rise is read (the step it continues)


def f0_cents(x, sr, f_exp, t0=PLUCK_WINDOW[0], t1=PLUCK_WINDOW[1], lim=None):
    """The pitch a note is heard at, cents off f_exp: the energy-weighted mean of its YIN track (engine/intonation.py,
    the refined YIN of the intonation ear, searched within 2 semitones) over t0-t1 s from the onset, the frames
    within intonation.FLOOR_DB of the loudest there and within half a semitone of f_exp (retro 030 G12, G13).
    The pitch listeners match to a changing tone is its mean (Brown & Vaughn, JASA 100, 1996), weighted towards its
    loud, stable part (Gockel, Moore & Carlyon, JASA 109, 2001): read over the length a note is played for, a plucked
    string's sharp start (tension modulation: 5-20 cents over its first quarter second on Emily) and a section's
    first bow strokes (the VSCO viola D3: -5 cents 0.2-0.6 s, -0.5 after) weigh in as they are heard. Until
    2026-12-02 the reading was the FFT peak over 0.4-1.4 s (plucked) and a librosa YIN trimmed mean over 0.3-3 s
    (held): short notes, which never reach that part, sounded off by what it missed (030's guitar 5-8 cents sharp,
    its violas' C#4 and D#4 4-5 flat). None when fewer than 5 frames read."""
    import intonation as IN
    x = np.asarray(x, dtype=np.float64)
    if x.ndim > 1:
        x = x.mean(axis=1 if x.shape[1] < x.shape[0] else 0)
    fl = IN.frame_len(f_exp, sr)
    t, c, pw = IN.yin_track(x[:int(t1 * sr) + fl], sr, f_exp, fl, onset=True)
    w = (t >= t0) & (t <= t1)
    if not w.any() or not np.any(pw[w] > 0):
        return None
    ok = w & np.isfinite(c) & (np.abs(c) <= (lim or IN.HEARD_MAX)) & (pw > pw[w].max() * 10 ** (-IN.FLOOR_DB / 10))
    if ok.sum() < 5:
        return None
    return float(np.sum(c[ok] * pw[ok]) / np.sum(pw[ok]))


def lowest_partial_cents(x, sr, f_exp, t0, t1):
    """The cross-check of f0_cents: the FFT peak of the lowest partial near n * f_exp within PARTIAL_DB of the
    strongest (Hann window over t0-t1 s, the peak placed by a parabola through its log magnitude); the reading
    until 2026-12-02. YIN finds the period of the whole waveform: on a strongly inharmonic tone (the piano's lowest
    strings, whose stretched partials have no common period) it reads 30-50 cents sharp of the fundamental even in
    the dominance band, so a sample where the two disagree has no single pitch to correct to: by more than
    INHARMONIC_SETTLED_CENTS over a plucked sample's settled span (read_sample), by more than INHARMONIC_CENTS over
    the window of a held sample or one with no settled stretch."""
    x = np.asarray(x, dtype=np.float64)
    return _f0_window(x, sr, f_exp, max(t0, 0.02), t1)


def _f0_window(x, sr, f_exp, t0, t1):
    a, b = int(t0 * sr), int(t1 * sr)
    if len(x) < a + int(0.1 * sr):
        a = min(int(0.02 * sr), len(x))
    seg = x[a:b]
    if len(seg) < int(0.05 * sr):
        return None
    n = 1 << int(np.ceil(np.log2(max(len(seg) * 8, 1 << 15))))
    mag = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n)) + 1e-12
    hz = sr / n
    peaks = []
    for h in range(1, 7):
        f = h * f_exp
        if f * 2 ** (60 / 1200) >= sr / 2:
            break
        lo, hi = int(f * 2 ** (-60 / 1200) / hz), int(np.ceil(f * 2 ** (60 / 1200) / hz))
        w0, w1 = int(f * 2 ** (-150 / 1200) / hz), int(np.ceil(f * 2 ** (150 / 1200) / hz))
        if hi - lo < 3:
            continue
        i = lo + int(np.argmax(mag[lo:hi]))
        if i <= lo or i >= hi - 1 or mag[i] < 10 * np.median(mag[w0:w1]):
            continue
        y0, y1, y2 = np.log(mag[i - 1:i + 2])
        d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2) if (y0 - 2 * y1 + y2) else 0.0
        peaks.append((h, 20 * np.log10(mag[i]), 1200 * np.log2((i + d) * hz / f)))
    if not peaks:
        return None
    top = max(p[1] for p in peaks)
    return float(next(c for h, m, c in peaks if m >= top - PARTIAL_DB))


# The drift curve (retro 030, after G12/G13): a fixed correction per sample holds one moment of a note in tune, never
# both a pluck's sharp start and its settled tail (Emily c5_mf: +15 cents at 20 ms, +7 at 0.1 s, +1 at 0.5 s, 0 at
# 1 s). The sample's pitch trend over its whole length is stored too, and the player follows it (engine/bank.py
# "measured corrections", "drift"), so a note of any length sits at the written pitch from its attack to its tail.
DRIFT_HOP_S = 0.01      # [H] the trend's frame step
DRIFT_MAX_S = 8.0       # [H] read at most this far into a sample; the last reading is held after it
DRIFT_SIGMA = (1.1, 0.004, 0.080)  # the trend's smoothing: a local linear fit (Cleveland, JASA 74, 1979) under a
#   Gaussian of sigma(t) = clip(1.1 t^2, 4 ms, 80 ms) [H, from the rates]. A pluck's start glides as a decaying
#   exponential with a 13-20 ms time constant (Growlybass's fortissimo C3: +43 cents at 40 ms, +32 at 50, +20 at 60, +13 at
#   70, +8 settled), and a smoother of width sigma reads such a curve high by about (sigma / tau)^2 / 2 of its excess:
#   sigma 4 ms at 60 ms in (under 1 cent), 11 ms at 0.1 s, 44 ms at 0.2 s. Until 2026-12-02 it was a weighted mean of
#   sigma clip(0.3 t, 10 ms, 80 ms) (18 ms at 60 ms in), which read that C3 +5 cents high there and over-corrected its
#   note flat; a weighted mean is also pulled towards the side with more frames (the attack's 2 ms steps meet the
#   regular 10 ms ones at DRIFT_ATTACK_S), a local linear fit is not. The floor is two of the attack's frame steps.
#   From 0.27 s on it is a low-pass whose -3 dB point is 1.66 Hz and which passes 7.7% (-22 dB) of a 4.5 Hz vibrato and
#   1.5% of a 6 Hz one, so a held string's vibrato (4.5-8 Hz in performance; Prame 1994, 5.5-6.5 Hz for singers; S55)
#   stays in the note while its slow drift (0.1-1 s time constants on the bank's samples) is followed
DRIFT_ATTACK_S = 0.1     # [H] the attack (a pluck's fastest glide: 30-40 cents over its first 60 ms on Growlybass's
#                          fortissimo C3) is read with the shortest frame YIN can use, 2.2 periods of the lowest pitch
#                          searched (19 ms at C3, 4 ms at E5; the regular frame rounds it up to a power of two, at
#                          least 23 ms), every DRIFT_ATTACK_HOP_S, up to here; the curve reaches back to the first
#                          frame that reads, whose centre is the frame's half length after the onset (a period cannot
#                          be read from less than two of them), and holds that value to the onset. Frames with no
#                          clear period (the pick's click, a bow's scratch: a YIN dip over YIN's own threshold) do
#                          not read, so the transient never sets the correction (intonation.ONSET_APERIODIC)
DRIFT_ATTACK_HOP_S = 0.002  # [H]
DRIFT_OUTLIER = 50.0    # [H] a frame further than this from the median of the 0.25 s around it is a misread, left out
DRIFT_COVER_S = 0.2     # [H] the curve ends where fewer than DRIFT_COVER of the frames within this window read
DRIFT_COVER = 0.5       # [H]
DRIFT_RDP = 0.25       # [H] the stored curve's points: dropped while the line through the rest stays within this
WIDE_CENTS = 100.0      # frames read up to a semitone off the sample's key (the Growlybass E1 ff plucks start +90)


def _jnd():
    import intonation as IN
    return IN.JND_CENTS


def pitch_trend(x, sr, f_exp, t1=DRIFT_MAX_S, floor_db=None):
    """A sample's pitch over its length, smoothed: (frame times s, cents off f_exp) over its readable frames (YIN
    of the intonation ear in its dominance band, within FLOOR_DB of the loudest frame, misreads dropped; the first
    DRIFT_ATTACK_S read with short attack frames, onset frames only where periodic), smoothed by a local linear fit
    under a Gaussian of sigma(t) (DRIFT_SIGMA), over the stretch where most frames read (DRIFT_COVER); None when
    fewer than 5 frames read."""
    import intonation as IN
    x = np.asarray(x, dtype=np.float64)
    fl = IN.frame_len(f_exp, sr)
    hop = max(int(DRIFT_HOP_S * sr), fl // 8)
    t, c, pw = IN.yin_track(x[:int(t1 * sr) + fl], sr, f_exp, fl, hop, onset=True)
    fa = attack_frame(f_exp, sr)
    ta, ca, pa = IN.yin_track(x[:int(DRIFT_ATTACK_S * sr) + fa], sr, f_exp, fa, max(1, int(DRIFT_ATTACK_HOP_S * sr)),
                              onset=True)
    a, b = ta < DRIFT_ATTACK_S, t >= DRIFT_ATTACK_S
    t, c, pw = np.concatenate([ta[a], t[b]]), np.concatenate([ca[a], c[b]]), np.concatenate([pa[a], pw[b]])
    if not len(t) or not np.any(pw > 0):
        return None
    ok = np.isfinite(c) & (np.abs(c) <= WIDE_CENTS) & (pw > pw.max() * 10 ** (-(floor_db or IN.FLOOR_DB) / 10))
    if ok.sum() < 5:
        return None
    half = 0.125
    cc = np.where(ok, c, np.nan)
    for i in np.flatnonzero(ok):
        w = ok & (np.abs(t - t[i]) <= half)
        if abs(c[i] - np.median(c[w])) > DRIFT_OUTLIER:
            cc[i] = np.nan
    # the curve covers the stretch where most frames read: from the first DRIFT_COVER_S window in which they do to
    # the first after it in which they don't (a high piano note's late frames, a few among noise, read 30-80 cents
    # apart); the player holds the last value after it
    good = np.isfinite(cc)
    cov = np.array([good[np.abs(t - tt) <= DRIFT_COVER_S / 2].mean() for tt in t])
    on = np.flatnonzero(cov >= DRIFT_COVER)
    if not len(on):
        return None
    off = np.flatnonzero((cov < DRIFT_COVER) & (np.arange(len(t)) > on[0]))
    span = (np.arange(len(t)) >= on[0]) & (np.arange(len(t)) < (off[0] if len(off) else len(t)))
    t, c = t[good & span], cc[good & span]
    if len(t) < 5:
        return None
    k, lo, hi = DRIFT_SIGMA
    sig = np.clip(k * t * t, lo, hi)
    out = np.empty_like(c)
    for i in range(len(t)):
        w = np.exp(-0.5 * ((t - t[i]) / sig[i]) ** 2)
        u = t - t[i]
        s0, s1, s2 = np.sum(w), np.sum(w * u), np.sum(w * u * u)
        y0, y1 = np.sum(w * c), np.sum(w * u * c)
        det = s0 * s2 - s1 * s1
        # the local line's value at t[i]; a lone frame (no spread to fit a slope on) keeps the weighted mean
        out[i] = (s2 * y0 - s1 * y1) / det if det > 1e-12 * s0 * s0 * sig[i] ** 2 else y0 / s0
    return t, out


def attack_frame(f_exp, sr):
    """The shortest YIN frame for a note: 2.2 periods of the lowest pitch searched (intonation.frame_len without its
    rounding up to a power of two and its 1024-sample floor)."""
    import intonation as IN
    return int(np.ceil(2.2 * sr / (f_exp * 2 ** (-IN.SEARCH_ST / 12))))


def _rdp(t, v, eps):
    """Ramer-Douglas-Peucker: the indices of the points kept so the polyline stays within eps of every point."""
    keep = np.zeros(len(t), bool)
    keep[0] = keep[-1] = True
    stack = [(0, len(t) - 1)]
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        line = v[a] + (v[b] - v[a]) * (t[a + 1:b] - t[a]) / (t[b] - t[a])
        err = np.abs(v[a + 1:b] - line)
        j = int(np.argmax(err))
        if err[j] > eps:
            keep[a + 1 + j] = True
            stack += [(a, a + 1 + j), (a + 1 + j, b)]
    return np.flatnonzero(keep)


def drift_curve(x, sr, f_exp, mean, offset_s=0.0):
    """The time-varying part of a sample's correction: [[t s, cents], ...] from the note's start, what the player
    adds to the fixed `tune` (which corrects `mean`, the window reading) so that the note follows its written pitch
    over its whole length; the first value holds before the first point, the last after the last. None for a
    sample whose trend stays within half the pitch difference limen (intonation.JND_CENTS / 2) of its mean: its
    fixed correction holds it within that everywhere, and two such notes within one limen of each other."""
    tr = pitch_trend(x, sr, f_exp)
    if tr is None:
        return None
    t, c = tr
    d = mean - c
    if np.max(np.abs(d)) <= _jnd() / 2:
        return None
    t = t - offset_s
    if not np.any(t > 0):
        return None
    t, d = np.concatenate([[0.0], t[t > 0]]), np.concatenate([[d[t > 0][0]], d[t > 0]])
    idx = _rdp(t, d, DRIFT_RDP)
    return [[round(float(t[i]), 3), round(float(d[i]), 2)] for i in idx]


def _held(x, sr):
    """A sample that keeps its level for seconds (its level 2-3 s in within SUSTAIN_DB of 0.4-1 s): of a definition
    marked `"intonation": "held"`, a sustained note; any other note of it (spiccato, pizzicato) is a short one."""
    def lv(a, b):
        seg = x[int(a * sr):int(b * sr)]
        return 10 * np.log10(np.mean(seg ** 2) + 1e-20) if len(seg) > sr // 10 else None
    a, b = lv(0.4, 1.0), lv(2.0, 3.0)
    return a is not None and b is not None and b > a - SUSTAIN_DB


def _def_sfz(did):
    d = B.definitions()[did]
    lib = B.libraries()[d["library"]]
    path = os.path.join(B.library_dir(lib), d["file"])
    if lib["bank"]["format"] != "sfz" or not os.path.exists(path):
        raise SystemExit(f"{did}: an installed SFZ program is needed ({path})")
    return d, path


def _played_regions(d, path, release=False):
    """The regions a note of the definition can play: attack-triggered (and release-triggered with `release`, each
    marked "release"), pitched, keycenter inside its range."""
    shift = int(round(float((d.get("preset") or {}).get("transpose", 0))))  # the range is in played notes
    lo, hi = (B.note_number(x) + shift for x in d.get("range") or ("C-1", "G9"))
    out = []
    for r in B.sfz_regions(B.sfz_inline(path), d.get("defines")):
        op = r["op"]
        trig = op.get("trigger", "attack")
        if trig not in (("attack", "release") if release else ("attack",)) or str(op.get("pitch_keytrack", "100")) == "0":
            continue
        k = B.note_number(_sfz_note(op.get("pitch_keycenter", op.get("key", 60))))
        if lo <= k <= hi:
            out.append(dict(r, key=k, sounds=k - shift, release=trig == "release", lovel=int(op.get("lovel", 0)), hivel=int(op.get("hivel", 127)),
                            lokey=B.note_number(_sfz_note(op.get("lokey", op.get("key", k)))),
                            hikey=B.note_number(_sfz_note(op.get("hikey", op.get("key", k))))))
    return out


def _sfz_note(v):
    v = str(v).strip()
    return int(v) if v.lstrip("-").isdigit() else v[0].upper() + v[1:]


def _write_measured(did, upd):
    os.makedirs(B.MEASURED_DIR, exist_ok=True)
    f = os.path.join(B.MEASURED_DIR, did + ".json")
    m = B.measured(did) or {"definition": did}
    m.update(upd)
    tmp = f + ".tmp"
    txt = json.dumps(m, indent=1, sort_keys=True)
    # a drift curve on one line: [[t, cents], ...] (a sample per line, not two lines per point)
    txt = re.sub(r"\[\s*(-?[\d.e+-]+),\s*(-?[\d.e+-]+)\s*\]", r"[\1,\2]", txt)
    txt = re.sub(r"\[\s*((?:\[[^\[\]]*\],?\s*)+)\]", lambda g: "[" + re.sub(r"\s+", "", g.group(1)) + "]", txt)
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(txt + "\n")
    os.replace(tmp, f)
    print(f"wrote {os.path.relpath(f, REPO)}")


def _settled_frames(t):
    m = (t >= SETTLED_WINDOW[0]) & (t <= SETTLED_WINDOW[1])
    return m if m.sum() >= 3 else t >= t[len(t) // 2]


def _settled(tr):
    """A pitch trend's settled reading: its median over SETTLED_WINDOW, else over the second half of what reads."""
    t, c = tr
    return float(np.median(c[_settled_frames(t)]))


def _settled_span(tr):
    """The stretch (t0, t1 s) _settled reads."""
    t = tr[0][_settled_frames(tr[0])]
    return float(t[0]), float(t[-1])


def read_sample(x, sr, f, held=False, offset_s=0.0):
    """One sample's reading at f Hz (mono, from its onset): {"c": the window reading (f0_cents over PLUCK_WINDOW, or
    HELD_WINDOW when held), "late": the settled reading, "drift": its drift curve or None, "why": None, or why it is
    left alone ("no pitch", "inharmonic", "too far")}."""
    w = HELD_WINDOW if held else PLUCK_WINDOW
    out = {"c": f0_cents(x, sr, f, *w, lim=WIDE_CENTS), "late": None, "drift": None, "why": None}
    c = out["c"]
    if c is None:
        out["why"] = "no pitch"
        return out
    tr = pitch_trend(x, sr, f)
    # no curve (fewer than half the frames read anywhere: a short pizzicato): its window reading stands for it
    out["late"] = _settled(tr) if tr is not None else c
    # the inharmonic guard compares YIN with the lowest partial, a plucked sample's where its pitch has settled: over
    # a pluck's fast start YIN follows the glide while an FFT over the window smears it, which is no inharmonicity (a
    # held section's partials under a chorus of players read no steadier settled: read over the window)
    settled = tr is not None and not held
    y, p, lim = (out["late"], lowest_partial_cents(x, sr, f, *_settled_span(tr)), INHARMONIC_SETTLED_CENTS) if \
        settled else (c, lowest_partial_cents(x, sr, f, *w), INHARMONIC_CENTS)
    if p is not None and abs(y - p) > lim:
        out["why"] = "inharmonic"
    elif abs(out["late"]) > TUNE_MAX_CENTS or (held and abs(c) > HELD_MAX_CENTS):
        out["why"] = "too far"
    elif tr is not None:
        out["drift"] = drift_curve(x, sr, f, c, offset_s)
    return out


def mic_groups(regions):
    """{sample: [the samples of the same strike, itself included]}: regions that always sound together (same keys,
    velocities, round robin and controllers, no crossfade) are one note under several microphones. They need one
    correction: read apart, the Headroom piano's close and Decca samples got curves up to 30 cents from each other,
    so in the player they slid in phase and partly cancelled (-5.4 to +5.7 dB on a note, F#4 beating; 038)."""
    by = {}
    for r in regions:
        op = r["op"]
        if any(k.startswith(("xf", "on_lo", "on_hi")) for k in op):
            continue
        key = (r["key"], r["lokey"], r["hikey"], r["lovel"], r["hivel"], r["release"]) + tuple(
            op.get(k) for k in ("seq_position", "seq_length", "lorand", "hirand", "sw_last", "offset", "tune", "transpose"))
        if r["sample"] not in by.setdefault(key, []):
            by[key].append(r["sample"])
    return {x: g for g in by.values() if len(g) > 1 for x in g}


def tuning(did, write=False, report=None):
    """Every played sample of an SFZ definition read for its intonation at its own key, with the region's tune and
    transpose -> the corrections for engine/bank_measured/<did>.json: {sample: cents} for `tune` (f0_cents over
    PLUCK_WINDOW, or HELD_WINDOW for a definition marked `"intonation": "held"`) and {sample: [[t, cents], ...]} for
    `drift` (drift_curve: what the player adds over the note's length on top of the fixed part)."""
    import soundfile as sf
    d, path = _def_sfz(did)
    base = os.path.dirname(path)
    held = d.get("intonation") == "held"
    seen, zone, short, late, drift, why = {}, {}, set(), {}, {}, {}
    # the release-triggered samples too: a note's release sample sounds under the next note (030's bass eighths:
    # Growlybass's release samples, where periodic, read +5 to +60 cents, and correcting them took the notes heard
    # over 3 cents from 19 of 494 to 7); one that is noise (no pitch) is left alone
    regs = _played_regions(d, path, release=True)
    mics = mic_groups(regs)
    if mics:
        print(f"{did}: {len(mics)} samples are one strike under several microphones: read as their sum, corrected alike")
    for r in regs:
        smp = r["sample"]
        if smp in seen:
            continue
        op = r["op"]
        zone.setdefault((r["key"], r["release"]), []).append(smp)
        try:
            x, sr = sf.read(os.path.join(base, smp), always_2d=True)
            x = x.mean(axis=1)
            for other in mics.get(smp, []):
                if other != smp:
                    y, sr2 = sf.read(os.path.join(base, other), always_2d=True)
                    y, n = y.mean(axis=1), max(len(x), len(y))
                    if sr2 == sr:
                        x = np.pad(x, (0, n - len(x))) + np.pad(y, (0, n - len(y)))
        except Exception:  # noqa: BLE001 - an unreadable sample is reported, never guessed
            seen[smp] = None
            continue
        if held and not _held(x, sr):
            # a section's short note (spiccato, pizzicato) has no pitch to hold to: its YIN track swings by 30-40
            # cents within 0.1 s (VSCO cello pizzT D4: +17, -20, +27, +35, -10 over its first 0.12 s); left alone
            seen[smp] = None
            short.add(smp)
            continue
        rd = read_sample(x, sr, 440.0 * 2 ** ((r["sounds"] - 69) / 12), held, float(op.get("offset", 0) or 0) / sr)
        if rd["late"] is not None:
            late[smp] = rd["late"]
        if rd["why"]:
            seen[smp], why[smp] = None, rd["why"]
            continue
        seen[smp] = rd["c"] + float(op.get("tune", 0) or 0) + 100 * float(op.get("transpose", 0) or 0)
        # a release sample gets its fixed part only: it rings a quarter second or less, too few frames for a trend
        # (Growlybass's, with their trends: gb2_rel_rr3 -4.8 heard as 0.3 s notes, db2_rel_rr1 +19.6; without, all 33
        # corrected within 2.8)
        if rd["drift"] and not r["release"]:
            drift[smp] = rd["drift"]
    # a key zone where fewer than half the samples give a pitch is a noise (a fret squeak): left alone; so is one
    # whose samples' settled pitches disagree by more than ZONE_SPREAD_CENTS (their attacks may differ by more: the
    # drift curve follows each). Release samples are not zoned: each round robin is its own damping of the string,
    # a noise (no pitch) or a short pitched ring that sounds under the next note whatever its siblings hold, and is
    # judged alone (Growlybass's A3 releases, an A2 note's: one has no pitch and three read -22.7, +8.6 and +24.4
    # settled; zoned, they were left alone and put an A2 eighth of 030's bass +5.9 cents off, corrected +2.8)
    for (k, rel), smps in zone.items():
        if rel:
            continue
        smps = [x for x in smps if x not in short]
        cs = [late[x] for x in smps if seen[x] is not None]
        if len(cs) * 2 < len(smps) or (cs and max(cs) - min(cs) > ZONE_SPREAD_CENTS):
            for x in smps:
                if seen[x] is not None:
                    why[x] = "zone"
                seen[x] = None
    if report is not None:  # per sample: (correction read, why left alone)
        report.update({x: (seen[x], why.get(x) or ('short' if x in short else None)) for x in seen})
    good = {x: c for x, c in seen.items() if c is not None}
    fix = {x: round(-c, 1) for x, c in sorted(good.items()) if abs(c) > TUNE_TOL_CENTS}
    drift = {x: v for x, v in sorted(drift.items()) if x in good}
    read, missed = len(good), len(seen) - len(good) - len(short)
    worst = max(((c, x) for x, c in good.items()), key=lambda t: abs(t[0]), default=(0.0, ""))
    span = max((max(abs(v) for _, v in dc) for dc in drift.values()), default=0.0)
    reasons = ", ".join(f"{n} {k}" for k, n in sorted(
        {k: sum(1 for x in seen if seen[x] is None and why.get(x) == k) for k in set(why.values())}.items()) if n)
    print(f"{did}: {read} samples read, {len(fix)} more than {TUNE_TOL_CENTS} cents off, worst {worst[0]:+.1f} "
          f"cents ({worst[1]}); {len(drift)} drift curves (largest {span:.1f} cents); {missed} not read" +
          (f" ({reasons})" if reasons else "") +
          (f"; {len(short)} short notes of a held definition left alone" if short else ""))
    if write:
        _write_measured(did, {"tune": fix, "drift": drift, "tuning_read": {
            "by": "tools/librarian.py tuning", "on": time.strftime("%Y-%m-%d"), "samples": read,
            "not_read": missed, "short_left": len(short), "worst_cents": round(worst[0], 1),
            "method": "YIN, energy-weighted mean %g-%g s from the onset" % (HELD_WINDOW if held else PLUCK_WINDOW),
            "drift_method": "YIN trend, local linear, Gaussian sigma clip(%g t^2, %g, %g) s, stored where it strays over %g cents, "
                            "RDP %g cents" % (
                *DRIFT_SIGMA, _jnd() / 2, DRIFT_RDP),
            "tolerance_cents": TUNE_TOL_CENTS}})
    return 0


def _vel_level(did, key, vels, rr, fix=None, weight=None, window=None, mono=False):
    """The player's level (dB, mean power over the first second, or over its loudest `window` s) of `key` at each MIDI
    velocity, rr hits each; `mono`: of the note folded to mono (its middle played on both sides)."""
    d, path = _def_sfz(did)
    step, note = int(1.4 * SR), int(1.0 * SR)
    msgs, at, t = [], [], 0
    for v in vels:
        for _ in range(rr):
            msgs += [[t, "on", key, v / 127], [t + note, "off", key, 0.0]]
            at.append((v, t))
            t += step
    msgs.sort(key=lambda m: (m[0], m[1] == "on"))
    job = dict(player="sfizz", path=path, sr=SR, total_n=t + SR, msgs=msgs, tune_hz=440.0, bank=0, program=0,
               defines=dict(d.get("defines") or {}), channel=0)
    if fix:
        job["fix"] = fix
    # the channels' power summed (BS.1770), not a mono fold: a sample with its sides out of phase (the Headroom piano's
    # C5 and F5, correlation -0.7 to -0.8) cancels in mono, read 4-7 dB low and was raised by as much (038)
    y = np.atleast_2d(B.run_player(job))
    if mono:
        y = np.repeat(y.mean(axis=0, keepdims=True), len(y), axis=0)
    pw2 = sum((weight(c) if weight else c) ** 2 for c in y)
    pw = {}
    for v, a in at:
        p = pw2[a:a + note]
        if window:
            n, c = int(window * SR), np.concatenate([[0.0], np.cumsum(p)])
            pw.setdefault(v, []).append(float((c[n:] - c[:-n]).max() / n))
        else:
            pw.setdefault(v, []).append(float(np.mean(p)))
    return {v: 10 * np.log10(np.mean(p) + 1e-20) for v, p in pw.items()}


def levels(did, write=False, rr=4):
    """The velocity layers of an SFZ definition measured through the player, key zone by key zone: where a layer
    starts quieter than the layer under it ends (a softer recording of a harder pick), the layers are moved apart by
    the least step that keeps the level from falling as the velocity rises (the layer's own rise just under its top,
    SLOPE_VELS, is the step it continues with). The top layer keeps its level (the preset's gain and the pick's peak
    were set on it); the layers under it go down. -> {sample: dB}."""
    d, path = _def_sfz(did)
    zones = {}
    for r in _played_regions(d, path):
        zones.setdefault(r["key"], []).append(r)
    old = (B.measured(did) or {}).get("volume") or {}
    tune = (B.measured(did) or {}).get("tune")
    vol, rows = {}, []
    for k in sorted(zones):
        layers = sorted({(r["lovel"], r["hivel"]) for r in zones[k]})
        if len(layers) < 2:
            continue
        vels = sorted({v for lo, hi in layers for v in (max(lo, 1), max(hi - SLOPE_VELS, lo, 1), hi)})
        lv = _vel_level(did, k, vels, rr, {"tune": tune} if tune else None)
        adds, row = [0.0], []
        for (alo, ahi), (blo, bhi) in zip(layers, layers[1:]):
            slope = max(0.0, (lv[ahi] - lv[max(ahi - SLOPE_VELS, alo, 1)]) / SLOPE_VELS)
            step = lv[max(blo, 1)] - lv[ahi]
            adds.append(max(0.0, adds[-1] + slope - step))  # the least raise that keeps the join from falling
            row.append(f"{ahi}|{blo} {step:+.1f}")
        top = adds[-1]
        for layer, a in zip(layers, adds):
            if abs(a - top) > 0.05:
                for r in zones[k]:
                    if (r["lovel"], r["hivel"]) == layer:
                        vol[r["sample"]] = round(a - top, 1)
        rows.append(f"  key {k}: joins {', '.join(row)} dB -> layers moved {' '.join(f'{a - top:+.1f}' for a in adds)}")
    print(f"{did}: {len(zones)} key zones")
    print("\n".join(rows))
    if old and old != vol:
        print(f"  (the stored map differs: {len(old)} samples stored, {len(vol)} measured now)")
    if write:
        _write_measured(did, {"volume": vol, "levels_read": {
            "by": "tools/librarian.py levels", "on": time.strftime("%Y-%m-%d"), "zones": len(zones),
            "round_robins_per_velocity": rr, "slope_vels": SLOPE_VELS}})
    return 0


EVEN_SPAN = 15           # [H] semitones each side of a key zone that its level's trend over the keyboard is fitted on
EVEN_WINDOW = 0.2        # [H] s: a note's level is its loudest stretch this long (the ear integrates a short sound's
#                          loudness over about 0.1-0.2 s; the mean of a whole second hid F#4's hard attack, 038)
EVEN_MONO_DB = 3.0       # [H] a zone may lose this much in a mono fold (an uncorrelated pair loses 3)
EVEN_TOL_DB = 0.3        # [H] a correction under this is left out


def _k_weight(y):
    import pyloudnorm as pyln
    for f in pyln.Meter(SR)._filters.values():
        y = f.apply_filter(y)
    return y


def _even_trend(keys, x, span=EVEN_SPAN):
    """A robust local linear trend of x (dB) over the keyboard (tricube weights over `span` semitones each side, three
    bisquare rounds: Cleveland 1979), so one odd key zone does not pull its neighbours' target."""
    keys, x = np.asarray(keys, float), np.asarray(x, float)
    rob, out = np.ones(len(x)), x.copy()
    for _ in range(4):
        for i, k in enumerate(keys):
            w = np.clip(1 - np.clip(np.abs(keys - k) / (span + 1e-9), 0, 1) ** 3, 0, 1) ** 3 * rob
            if (w > 1e-6).sum() < 3:
                continue
            A = np.stack([np.ones(len(keys)), keys - k], 1) * np.sqrt(w)[:, None]
            out[i] = np.linalg.lstsq(A, x * np.sqrt(w), rcond=None)[0][0]
        r = x - out
        rob = np.clip(1 - (r / (6 * max(np.median(np.abs(r)), 0.1))) ** 2, 0, 1) ** 2
    return out


def even_map(lv, layers):
    """{(key, layer): dB} that puts every key zone of every velocity layer on one level curve over the keyboard.
    lv: {key: {MIDI velocity: dB}} with each layer's bottom and top velocity. The curve is the trend of the zones'
    mean over the layers; the layers keep their own median distance from it, moved apart (the lower ones down) where
    that would let a layer start quieter than the one under it ends. The mean correction is zero: the instrument's
    overall level stays."""
    keys = sorted(lv)
    bot = np.array([[lv[k][lo] for lo, _ in layers] for k in keys])
    top = np.array([[lv[k][hi] for _, hi in layers] for k in keys])
    mid = (bot + top) / 2
    trend = _even_trend(keys, np.median(mid - np.median(mid, axis=0), axis=1))
    off = np.median(mid - trend[:, None], axis=0)
    half = np.median(top - bot, axis=0) / 2
    for j in range(len(layers) - 2, -1, -1):
        off[j] = min(off[j], off[j + 1] - half[j + 1] - half[j])
    add = trend[:, None] + off[None, :] - mid
    add -= np.median(add[:, len(layers) // 2])
    return {(k, layers[j]): float(add[i, j]) for i, k in enumerate(keys) for j in range(len(layers))}


def mono_trims(did, zones, layers, fx, base):
    """{sample: dB} that keeps each zone of a several-microphone instrument in a mono fold: where a zone loses more
    than EVEN_MONO_DB, its microphone with the worst left-right correlation goes down by 3 dB at a time, 12 at most
    (the Headroom piano's close pair at C5 and F#5 is out of phase and nearly as loud as the Decca pair; on the keys
    around it sits 8-9 dB lower: 038, C5-Db5 and F5 fell 7-9 dB on a mono speaker)."""
    import soundfile as sf
    from concurrent.futures import ThreadPoolExecutor
    mics = mic_groups([r for rs in zones.values() for r in rs])
    if not mics:
        return {}

    def corr(smp):
        x, sr = sf.read(os.path.join(base, smp), always_2d=True)
        x = x[:sr]
        return float(np.corrcoef(x.T)[0, 1]) if x.shape[1] == 2 else 1.0

    def zone(k):
        trim = {}
        mid = [(lo + hi) // 2 for lo, hi in layers]
        for _ in range(5):
            f = dict(fx or {}, volume=trim) if trim else fx
            a, b = (_vel_level(did, k, mid, 1, f, _k_weight, EVEN_WINDOW, m) for m in (False, True))
            bad = [ly for ly, v in zip(layers, mid) if a[v] - b[v] > EVEN_MONO_DB]
            moved = False
            for ly in bad:
                smps = [r["sample"] for r in zones[k] if (max(r["lovel"], 1), r["hivel"]) == ly and r["sample"] in mics]
                if smps:
                    w = min(smps, key=corr)
                    if trim.get(w, 0) > -12:
                        trim[w], moved = trim.get(w, 0) - 3.0, True
            if not moved:
                break
        return trim
    with ThreadPoolExecutor(2) as ex:
        return {x: c for t in ex.map(zone, sorted(zones)) for x, c in t.items()}


def even(did, write=False):
    """The key zones of a sampled keyboard levelled with each other, through the player: a library whose zones were
    recorded or trimmed at different levels plays one touch as loud and soft notes (038: the Headroom piano's F3-G3
    sample sat 14 dB under its G#3-A#3 one in the softest layer). K-weighted, over a note's loudest
    EVEN_WINDOW s, one hit per zone and layer edge. -> stored as `volume` {sample: dB}, in place of what `levels` stored."""
    from concurrent.futures import ThreadPoolExecutor
    d, path = _def_sfz(did)
    zones = {}
    for r in _played_regions(d, path):
        zones.setdefault(r["key"], []).append(r)
    layers = sorted({(max(r["lovel"], 1), r["hivel"]) for rs in zones.values() for r in rs})
    keys = [k for k in sorted(zones) if {(max(r["lovel"], 1), r["hivel"]) for r in zones[k]} == set(layers)]
    if len(keys) < 5:
        print(f"{did}: {len(keys)} key zones carry every velocity layer: too few for a trend, left alone")
        return 1
    # with everything the player plays: a correction that moves the level (mic_groups) must be in the reading
    fx = {k: v for k, v in (B.measured(did) or {}).items() if k in ("tune", "drift") and v} or None
    vels = sorted({v for ly in layers for v in ly})

    def read(fix):
        with ThreadPoolExecutor(2) as ex:
            return dict(zip(keys, ex.map(lambda k: _vel_level(did, k, vels, 1, fix, _k_weight, EVEN_WINDOW), keys)))
    before = read(fx)
    trims = mono_trims(did, {k: zones[k] for k in keys}, layers, fx, os.path.dirname(path))
    if trims:
        print(f"  mono: {len(trims)} microphone samples down by 3-12 dB ({', '.join(sorted({x.split('/')[-1] for x in trims}))})")
    add = even_map(read(dict(fx or {}, volume=trims)) if trims else before, layers)
    vol = {}
    for k in keys:
        for r in zones[k]:
            c = add[(k, (max(r["lovel"], 1), r["hivel"]))] + trims.get(r["sample"], 0.0)
            if abs(c) >= EVEN_TOL_DB:
                vol[r["sample"]] = round(c, 1)
    after = read(dict(fx or {}, volume=vol))

    def step(lv):  # the largest and the median jump between neighbouring zones at one velocity
        a = np.array([[lv[k][v] for v in vels] for k in keys])
        j = np.abs(np.diff(a, axis=0))
        return float(j.max()), float(np.median(j))
    drop = [min(after[k][b[0]] - after[k][a[1]] for k in keys) for a, b in zip(layers, layers[1:])]
    print(f"{did}: {len(keys)} key zones, {len(layers)} layers; neighbouring zones at one velocity differ by "
          "%.1f dB at most, %.1f median -> %.1f, %.1f" % (*step(before), *step(after)))
    print("  smallest step up into the next layer: " + ", ".join(f"{x:+.1f}" for x in drop) + " dB")
    print(f"  corrections {min(vol.values(), default=0):+.1f} to {max(vol.values(), default=0):+.1f} dB on "
          f"{len(vol)} samples")
    if write:
        _write_measured(did, {"volume": vol, "levels_read": {
            "by": "tools/librarian.py even", "on": time.strftime("%Y-%m-%d"), "zones": len(keys),
            "method": f"K-weighted, channel powers summed, loudest {EVEN_WINDOW} s, robust local linear trend over +-{EVEN_SPAN} semitones"}})
    return 0


def velocity_span(did, keys, vels=(0.3, 0.5, 0.7, 0.9, 1.0), engine=2, rr=3):
    """{key: [dB at each engine velocity]} of a definition played dry through bank.render_track, with the measured
    corrections when engine >= 2 (what tools/test_bank.py checks)."""
    import ctypes  # noqa: F401  (the player is a child process; nothing to load here)
    P = {"engine": engine, "tracks": {"x": {"inst": {"type": "bank", "def": did}}}}
    inst = B.prepare_project(P)["tracks"]["x"]["inst"]
    out = {}
    step, note = 1.4, 1.0
    for k in keys:
        evs, t = [], 0.0
        for v in vels:
            for _ in range(rr):
                evs.append(dict(t=t, dur=note, midi=k, vel=v, art=[]))
                t += step
        st, _ = B.render_track("x", inst, evs, int((t + 1) * SR), 120)
        y = st.mean(axis=0)
        out[k] = [10 * np.log10(np.mean([np.mean(y[int((i * rr + j) * step * SR):int(((i * rr + j) * step + note)
                                                                                         * SR)] ** 2)
                                         for j in range(rr)]) + 1e-20) for i in range(len(vels))]
    return out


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
    t = sub.add_parser("tuning")
    t.add_argument("def_")
    t.add_argument("--write", action="store_true")
    lv = sub.add_parser("levels")
    lv.add_argument("def_")
    lv.add_argument("--rr", type=int, default=4, help="hits per velocity (round robins are drawn at random)")
    lv.add_argument("--write", action="store_true")
    ev = sub.add_parser("even")
    ev.add_argument("def_")
    ev.add_argument("--write", action="store_true")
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
    if x.cmd == "tuning":
        return tuning(x.def_, x.write)
    if x.cmd == "levels":
        return levels(x.def_, x.write, x.rr)
    if x.cmd == "even":
        return even(x.def_, x.write)
    return rate(x.id, x.role, x.verdict, x.note)


if __name__ == "__main__":
    sys.exit(main())
