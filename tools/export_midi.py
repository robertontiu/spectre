#!/usr/bin/env python3
"""Export a Spectre project to a Standard MIDI File (format 1), from the notes the engine actually plays.

Usage:
    python3 tools/export_midi.py <project.json> [-o out.mid] [--ppq 960] [--quiet]

Default output: `<folder name>.mid` beside the project, without the session number (sessions/021-sculati -> sculati.mid).

Where the notes come from: `studio.performed(P)`, the first step of every render (presets, stacks, voice defaults
filled in, then the arrangement scheduled by the hand: patterns, fills, swing / swing8, humanizing, chords, voicing,
strums, arps, the tempo map). The same draws as a render, so the MIDI is the performance you hear, not the score.
After that the tool applies what the render applies on top of the events:
  - muted tracks (`"mute": true`) and muted stack layers are skipped; a section's `"auto": {track: {"mute": true}}`
    drops that track's notes in that section; an exit `cut` drops the notes starting inside the cut;
  - a stack track (`"layers"`) is written once, from its first unmuted layer (its octave / semi, notes selection,
    offset and velocity factor), named after the track; the other layers double the same notes and are not written;
  - `inst.transpose` is added: pitches are the sounding pitches;
  - monophonic voices (sax, violin, bass, lead...) are written legato as the engine plays them: a note ends at the
    next note's onset;
  - articulations that are pitches: grace notes (`g`, `g-1`, `g=C5`) become a short note (sax: at the onset, 55 ms,
    the main note after it; violin and others: before the onset, 45 ms, as `grace_at: "before"`), the violin's
    mordent (`m`) three notes, its double stop (`d`) a second note;
  - singer tracks carry their syllables as lyric meta events.

The file: one MIDI track per Spectre track (track 0 holds the tempo map, time signature 4/4 and the title), named
after it. Tempo from `bpm` (and the sections' `bpm`, a ramp as one tempo per beat). 960 ticks per quarter.
Velocity = vel x 127, clamped to 1-127. A General MIDI program per instrument type (GM_PROGRAM, fallback 0, piano;
tenor sax 66, alto 65), a channel per tonal track (10 skipped), pan as CC10. Drum tracks go on channel 10 with
the GM drum map (DRUM_NOTE: kick 36, snare 38, side stick 37, closed hat 42, pedal hat 44, open hat 46, ride 51,
crash 49, toms 41-50 ...; a track named "crash", "china" or "splash" plays that cymbal). More than 15 tonal tracks
share channels in turn.

What MIDI does not carry (and this file leaves out): glides and slides (`~`, sl, fall, doit, scoop: no pitch bend
is written), vibrato, growl, subtone, breath, trills and turns (written as the main note), the sound itself
(timbres, layers, fx, sends, the mix: `gain_db` and section gain automation are not written), textures (vinyl, tape,
rain: no notes). The brushes' sweep is a snare note at half velocity, as long as the sweep.

Pure Python: writes the SMF bytes itself (no dependency beyond the engine's own).
"""
import argparse
import json
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

# ------------------------------------------------------------------ General MIDI programs (0-based)
GM_PROGRAM = {
    # keys
    "piano": 0, "jazzpiano": 0, "ep": 4, "organ": 16, "accordion": 21, "celesta": 8, "glockenspiel": 9,
    "musicbox": 10, "vibraphone": 11, "bell": 14, "cimbalom": 15, "kokle": 15,
    # guitars, plucked
    "archtop": 26, "cleanguitar": 27, "eguitar": 29, "acguitar": 25, "oud": 105, "pluck": 45, "lira": 110,
    # bass
    "upright": 32, "ebass": 33, "bass": 38, "808": 38, "sub": 38, "trancebass": 39, "acid": 87, "fmgrowl": 39,
    "wavetable": 39, "sampler": 81,
    # strings
    "violin": 40, "fiddle": 40, "viola": 41, "cello": 42, "strings_section": 48, "strings": 48,
    # voices
    "choir": 52, "vox": 53, "vox2": 53, "vox2choir": 52, "singer": 53,
    # winds
    "brass": 61, "woodwind": 71, "ney": 77, "nai": 75, "dudas": 109, "trembita": 60,
    # synths
    "lead": 81, "supersaw": 81, "polysynth": 90, "pad": 89, "air": 91, "sine": 80,
    # orchestral percussion and fx (tonal types)
    "timpani": 47, "suscymbal": 119, "braam": 61, "whoosh": 122, "shepard": 99,
}
SAX_PROGRAM = {"soprano": 64, "alto": 65, "tenor": 66, "baritone": 67, "bari": 67}
FALLBACK_PROGRAM = 0

# ------------------------------------------------------------------ GM drum map (channel 10)
DRUM_NOTE = {
    "kick": 36, "clubkick": 36, "kitkick": 36, "kick909": 36, "jazzkick": 36, "kicksub": 36, "kickpunch": 36,
    "kickclick": 36, "bassdrum": 35, "toba": 35, "taiko": 41,
    "snare": 38, "kitsnare": 38, "snare909": 38, "jazzsnare": 38, "brushes": 38, "tridksnis": 38, "darbuka": 38,
    "rim": 37, "rim909": 37,
    "clap": 39, "clap909": 39, "handclap": 39, "snap": 39,
    "hat": 42, "kithat": 42, "hat909": 42, "metalhat": 42, "jazzhat": 42,
    "openhat": 46, "openhat909": 46,
    "ride909": 51, "kitride": 51, "jazzride": 51,
    "crash": 49, "kitcrash": 49,
    "tom": 45, "kittom": 45, "tom909": 45, "jazztom": 48,
    "conga": 63, "bongo": 60, "cowbell": 56, "shaker": 70, "sleighbells": 83,
    "impact": 57, "zap": 57,
}
DRUM_FALLBACK = 38
CYMBAL_BY_NAME = {"crash": 49, "china": 52, "splash": 55}


def drum_note(name, inst):
    """The GM drum note of a drum track (one kit piece per Spectre track)."""
    typ, stroke = inst["type"], inst.get("stroke")
    low = name.lower()
    if typ == "bankkit":  # a bank kit piece (engine/bank.py): the GM note of its piece name, else the kit's own key
        if inst.get("piece") in DRUM_NOTE:
            return DRUM_NOTE[inst["piece"]]
        import bank as BK
        return BK.note_number(BK.definitions()[inst["def"]]["pieces"][inst["piece"]]["note"])
    if typ in ("jazzride", "ride909", "kitride", "crash", "kitcrash"):
        for k, n in CYMBAL_BY_NAME.items():
            if k in low:
                return n
    if typ == "jazzhat":
        return 44 if stroke == "foot" else 42                     # pedal hi-hat / closed
    if typ == "jazzsnare":
        return {"xstick": 37, "rimshot": 40}.get(stroke, 38)     # side stick / (electric snare as rimshot) / snare
    if typ == "brushes":
        return 38                                                 # tap, slap, sweep: on the snare
    if typ in ("jazztom", "tom", "kittom", "tom909"):
        kind = inst.get("kind", "rack")
        return {"floor": 41, "low": 43, "mid": 47, "high": 50, "hi": 50}.get(kind, 48 if typ == "jazztom" else 45)
    if typ == "conga":
        return {"mute": 62, "slap": 62, "bass": 64}.get(stroke, 63)
    if typ == "bongo":
        return 61 if inst.get("kind") == "low" else 60
    return DRUM_NOTE.get(typ, DRUM_FALLBACK)


def program_of(inst):
    typ = inst["type"]
    if typ == "sax":
        return SAX_PROGRAM.get(inst.get("voice", "tenor"), 66)
    return GM_PROGRAM.get(typ, FALLBACK_PROGRAM)


# ------------------------------------------------------------------ the performance
GRACE = {"sax": (0.055, "onset")}          # (seconds, where): sax.py grace_ms 55 at the onset; violin grace_ms 45 before
GRACE_DEFAULT = (0.045, "before")


def _art_val(art, key):
    """The value of articulation `key` in a list like ["g=C5", "s"] -> "=C5" / "-1" / True / None."""
    for a in art or []:
        a = a.strip()
        if a == key:
            return True
        if a.startswith(key) and len(a) > len(key) and a[len(key)] in "+-=":
            return a[len(key):]
    return None


def _interval(v, default, base):
    from hand import note_to_midi
    if v is True:
        return default
    if v.startswith("="):
        return note_to_midi(v[1:]) - base
    return int(round(float(v)))


def expand_note(e, typ, inst):
    """One performed event -> MIDI notes [(t, dur, midi, vel)] with its pitch articulations."""
    import instruments as I
    m = int(round(e["midi"] + float(inst.get("transpose", 0))))
    t, dur, vel = e["t"], max(e.get("dur", 0.1), 0.01), e["vel"]
    art = e.get("art")
    out = []
    g = _art_val(art, "g")
    if g is not None and typ in I.MONO:
        gs, where = GRACE.get(typ, GRACE_DEFAULT)
        gs = float(inst.get("grace_ms", gs * 1000)) / 1000
        gi = _interval(g, -1, m)
        if typ == "violin":
            where = "before" if inst.get("grace_at", "before") == "before" else "onset"
        gs = min(gs, 0.5 * dur)
        if where == "before":
            out.append((max(t - gs, 0.0), gs, m + gi, vel))
        else:
            out.append((t, gs, m + gi, vel))
            t, dur = t + gs, dur - gs
    if typ == "violin" and _art_val(art, "m") is not None:
        mi = _interval(_art_val(art, "m"), 2, m)
        k = min(0.06, dur / 4)
        out += [(t, k, m, vel), (t + k, k, m + mi, vel)]
        t, dur = t + 2 * k, dur - 2 * k
    out.append((t, dur, m, vel))
    if typ == "violin" and _art_val(art, "d") is not None:
        out.append((e["t"], e.get("dur", dur), m + _interval(_art_val(art, "d"), -5, m), vel))
    return out


def performance(P):
    """-> (prepared project, sections, total seconds, [track dicts]) with every track's MIDI notes, or the reason it
    is skipped."""
    import studio as S
    import instruments as I
    P2, hand, (events, holds, sections, total) = S.performed(P)
    sec_by = {s["name"]: s for s in sections}
    out = []
    for name, tr in P2["tracks"].items():
        row = dict(name=name, notes=[], lyrics=[], skipped=None)
        out.append(row)
        if tr.get("mute"):
            row["skipped"] = "muted"
            continue
        inst, evs = tr.get("inst") or {}, events.get(name, [])
        if tr.get("layers"):
            live = [L for L in tr["layers"] if not L.get("mute")]
            if not live:
                row["skipped"] = "every layer muted"
                continue
            L = live[0]
            parent_drum = S.stack_type(tr) in S.DRUM_TYPES
            S._CTX["bpm"] = P2["bpm"]
            evs = S._layer_events(evs, L, parent_drum)
            inst = dict(L["inst"])
            semis = 12 * float(L.get("octave", 0)) + float(L.get("semi", 0))
            if semis:
                inst["transpose"] = inst.get("transpose", 0) + semis
            row["layer"] = L.get("name") or "layer1"
            row["layers_left_out"] = [x.get("name") or f"layer{i + 1}" for i, x in enumerate(tr["layers"])
                                      if x is not L and not x.get("mute")]
        typ = inst["type"]
        row["type"] = typ
        if typ in I.TEXTURES:
            row["skipped"] = "texture (no notes)"
            continue
        # silences the render applies on top of the events: section mutes and exit cuts
        gaps = []
        for sec in P2["arrangement"]:
            Sx = sec_by[sec["name"]]
            if ((sec.get("auto") or {}).get(name) or {}).get("mute"):
                gaps.append((Sx["start"], Sx["end"]))
            cut = (sec.get("exit") or {}).get("cut")
            if cut and (cut.get("tracks") == "all" or name in cut.get("tracks", [])):
                bt = Sx.get("beat_end", 60.0 / P2["bpm"])
                gaps.append((Sx["end"] - cut["beats"] * bt, Sx["end"]))
        evs = [e for e in evs if not any(a - 1e-6 <= e["t"] < b for a, b in gaps)]
        if not evs:
            row["skipped"] = "no notes"
            continue
        if typ in S.DRUM_TYPES and "midi" not in evs[0]:
            row["drum"] = True
            row["note"] = drum_note(name, inst)
            dur = 0.1
            vf = 1.0
            if typ == "brushes" and inst.get("stroke") == "sweep":
                dur, vf = float(inst.get("beats", 1)) * 60.0 / P2["bpm"], 0.5
            row["notes"] = [(e["t"], dur, row["note"], e["vel"] * vf) for e in evs]
        else:
            row["drum"] = False
            row["program"] = program_of(inst)
            notes = []
            for e in sorted(evs, key=lambda e: e["t"]):
                notes += expand_note(e, typ, inst)
                if "syl" in e and e["syl"]:
                    row["lyrics"].append((e["t"], str(e["syl"])))
            if typ in I.MONO:  # monophonic: a note ends where the next begins (sax.py, mono_voice)
                notes.sort(key=lambda n: n[0])
                for i in range(len(notes) - 1):
                    t, d, m, v = notes[i]
                    nxt = notes[i + 1][0]
                    if t + d > nxt:
                        notes[i] = (t, max(nxt - t, 0.005), m, v)
            row["notes"] = notes
        row["pan"] = float(tr.get("pan", 0))
    return P2, sections, total, out


# ------------------------------------------------------------------ the clock: seconds -> ticks
def tempo_knots(P, sections):
    """[(seconds, beats)] where the tempo changes; between knots the tempo is constant."""
    import studio as S
    knots = [(0.0, 0.0)]
    beats = 0.0
    if not any(sec.get("bpm") for sec in P["arrangement"]):
        return knots, [(0.0, float(P["bpm"]))]
    for sec, Sx in zip(P["arrangement"], sections):
        b = sec.get("bpm") or P["bpm"]
        b0, b1 = (float(b[0]), float(b[-1])) if isinstance(b, (list, tuple)) else (float(b), float(b))
        U = Sx["bars"] * 4
        if abs(b1 - b0) < 1e-9:
            beats += U
            knots.append((Sx["end"], beats))
        else:
            for u in range(1, U + 1):
                knots.append((Sx["start"] + S._ramp_time(u, b0, b1, U), beats + u))
            beats += U
    tempos = []
    for (s0, q0), (s1, q1) in zip(knots, knots[1:]):
        bpm = 60.0 * (q1 - q0) / (s1 - s0)
        if not tempos or abs(tempos[-1][1] - bpm) > 1e-6:
            tempos.append((q0, bpm))
    return knots, tempos


class Clock:
    def __init__(self, P, sections, ppq):
        self.ppq = ppq
        self.knots, self.tempos = tempo_knots(P, sections)
        self.bpm = float(P["bpm"])

    def beats(self, t):
        t = max(t, 0.0)  # notes pushed before 0:00 play at 0:00, as in the render
        k = self.knots
        for (s0, q0), (s1, q1) in zip(k, k[1:]):
            if t <= s1:
                return q0 + (t - s0) * (q1 - q0) / (s1 - s0)
        s0, q0 = k[-1]
        last = self.tempos[-1][1]
        return q0 + (t - s0) * last / 60.0

    def tick(self, t):
        return int(round(self.beats(t) * self.ppq))


# ------------------------------------------------------------------ SMF writing
def vlq(n):
    b = [n & 0x7F]
    n >>= 7
    while n:
        b.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(b))


def meta(kind, data):
    return b"\xff" + bytes([kind]) + vlq(len(data)) + data


def chunk(events, end=0):
    """events: [(tick, order, bytes)] -> an MTrk chunk (sorted; note-offs before note-ons at the same tick), ending
    at tick `end` or at its last event."""
    events = sorted(events, key=lambda e: (e[0], e[1]))
    body, last = b"", 0
    for tick, _, data in events:
        body += vlq(tick - last) + data
        last = tick
    body += vlq(max(end - last, 0)) + meta(0x2F, b"")
    return b"MTrk" + struct.pack(">I", len(body)) + body


def vel127(v):
    return max(1, min(127, int(round(float(v) * 127))))


def build(P, ppq=960):
    """-> (SMF bytes, summary rows, total seconds)"""
    P2, sections, total, rows = performance(P)
    clock = Clock(P2, sections, ppq)
    head = [(0, 0, meta(0x03, (P2.get("title") or "Spectre").encode("utf-8"))),
            (0, 0, meta(0x58, bytes([4, 2, 24, 8])))]
    for q, bpm in clock.tempos:
        head.append((int(round(q * ppq)), 0, meta(0x51, struct.pack(">I", int(round(60e6 / bpm)))[1:])))
    for sec in sections:  # section names as markers
        head.append((clock.tick(sec["start"]), 1, meta(0x06, sec["name"].encode("utf-8"))))
    chunks = [chunk(head, end=clock.tick(total))]  # the file lasts as long as the song (its last bar)
    channels = [c for c in range(16) if c != 9]
    ci = 0
    for row in rows:
        if row["skipped"]:
            continue
        if row["drum"]:
            ch = 9
        else:
            ch = channels[ci % len(channels)]
            ci += 1
        row["channel"] = ch + 1
        ev = [(0, 0, meta(0x03, row["name"].encode("utf-8")))]
        if not row["drum"]:
            ev.append((0, 0, bytes([0xC0 | ch, row["program"]])))
        ev.append((0, 0, bytes([0xB0 | ch, 10, max(0, min(127, int(round(64 + 63.5 * row["pan"]))))])))
        last_end, open_ = {}, {}
        notes = sorted(row["notes"], key=lambda n: (n[0], n[2]))
        rng = [127, 0]
        for t, d, m, v in notes:
            if not 0 <= m <= 127:
                continue
            a, b = clock.tick(t), clock.tick(t + d)
            b = max(b, a + 1)
            # the same pitch struck again while it sounds: end the earlier note there (MIDI cannot stack a pitch)
            if m in open_ and open_[m][1] > a:
                pa, pb, pi = open_[m]
                ev[pi] = (max(a, pa + 1), 2, bytes([0x80 | ch, m, 0]))
            ev.append((a, 3, bytes([0x90 | ch, m, vel127(v)])))
            ev.append((b, 2, bytes([0x80 | ch, m, 0])))
            open_[m] = (a, b, len(ev) - 1)
            rng = [min(rng[0], m), max(rng[1], m)]
        for t, syl in row["lyrics"]:
            ev.append((clock.tick(t), 1, meta(0x05, syl.encode("utf-8"))))
        row["range"] = rng
        row["count"] = sum(1 for n in notes if 0 <= n[2] <= 127)
        row["end_s"] = max(t + d for t, d, m, v in notes)
        chunks.append(chunk(ev))
    data = b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), ppq) + b"".join(chunks)
    return data, rows, total


def main():
    ap = argparse.ArgumentParser(description="Export a Spectre project to a Standard MIDI File (format 1).")
    ap.add_argument("project")
    ap.add_argument("-o", "--out")
    ap.add_argument("--ppq", type=int, default=960)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    with open(a.project) as f:
        P = json.load(f)
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.project)),
                                re.sub(r"^\d+-", "", os.path.basename(os.path.dirname(os.path.abspath(a.project))))
                                + ".mid")
    data, rows, total = build(P, a.ppq)
    with open(out, "wb") as f:
        f.write(data)
    if a.quiet:
        print(out)
        return
    names = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
    nm = lambda m: f"{names[m % 12]}{m // 12 - 1}"
    print(f"{out}: {len([r for r in rows if not r['skipped']]) + 1} MIDI tracks (tempo track + "
          f"{len([r for r in rows if not r['skipped']])}), {P['bpm']} bpm, song {total // 60:.0f}:{total % 60:04.1f}")
    for r in rows:
        if r["skipped"]:
            print(f"  skipped  {r['name']:<10} {r['skipped']}")
            continue
        what = (f"drums ch10 note {r['note']}" if r["drum"] else
                f"ch{r['channel']:<2} program {r['program']:<3} {nm(r['range'][0])}-{nm(r['range'][1])}")
        extra = f" (layer {r['layer']}; left out: {', '.join(r['layers_left_out'])})" if r.get("layer") else ""
        lyr = f", {len(r['lyrics'])} syllables" if r["lyrics"] else ""
        print(f"  {r['name']:<10} {r.get('type', ''):<11} {r['count']:>5} notes{lyr}  {what}{extra}")


if __name__ == "__main__":
    main()
