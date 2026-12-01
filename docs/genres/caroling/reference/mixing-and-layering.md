# Caroling reference: recording practice, layering and the EQ map

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

**What v2 changes (owner, 2026-11-30; [V2.md](../../../V2.md) 2.2, section 9).** By default a caroling track has **no voices**: instruments play the four choir parts and the melody is an instrument lead. Wherever the text below says "the carolers' voices are an instrument", "the choir texture" or "the carol is sung", read it for the default mode as *the four parts, on instruments, played as if sung*. The voice material applies as written only in the opt-in `voice` lead mode. In the tables, the rows for bells, brass, organ, piano, sleigh bells and the reverb return apply to the default (instrumental) mode unchanged; the "choir, upper voices" rows apply to `voice` mode. For the instrumental choir the same principle holds: the four parts are one stack and are not carved apart.

Carried **verbatim** from `docs/CAROLING.md` (v1, lines 57-60, 140-173) on 2026-11-30, so that nothing is lost when the v1 doc is retired. Paths such as `docs/...` and `examples/...` are repository paths. Step agents do not read this file whole: the step configs cite the section they need.

---

## Mixing and recording practice
- **A choir is recorded as a group, at a distance:** a stereo pair (ORTF, or spaced cardioids about half the choir's width apart), one to two metres in front of the front row and a metre or more above it; the distance sets the balance of direct and reverberant sound; a spot mic for piano or organ, not too prominent; outriggers for a large choir; or close and "too dry", with reverb added in the mix ([Sound On Sound, Q&A](https://www.soundonsound.com/sound-advice/q-how-do-you-record-choir)). A live choral recording got convolution reverb on its close mics "to impose the acoustics of a real concert hall" and about 6 dB of compression on the vocal subgroup's peaks ([Sound On Sound, live choral](https://www.soundonsound.com/techniques/recording-live-choral-performance)).
- **Outdoors in winter the room is the street:** fresh snow is a strong absorber (a 4-inch layer has an NRC of 0.89, like acoustic panels); compacted snow and ice reflect far more ([Acentech](https://www.acentech.com/resources/the-quiet-snow/)). A carol at the door is dry and close, with short early reflections off the house fronts and no long tail; a church or hall carol (King's College) has a long reverb. Choose one space per moment and let a change of space mean something (the door opening, coming inside).
- **Tonal shape of holiday records:** sparkly top ends on modern productions, roll-off below about 80 Hz on Mariah Carey's single, mono mixes on the early-1960s classics ([iZotope 2025](https://www.izotope.com/community/blog/holiday-songs-lufs-2025)).

## Layering and EQ carving (researched 2026-11-25)
The cross-genre method is in [PRODUCTION.md](../../../PRODUCTION.md). Labels: **[M]** measured, **[S]** a named source, **[P]** carried over from a professional trance producer's EQ map (2026) where it applies, **[H]** hand-tuned.

**A choir is already a stack.** Several voices on each part are the unison layers; the parts are the registers; bells and organ are the doublings above and below. The mixing sources for acoustic ensembles are plain that this blend must not be carved apart: slot-by-slot EQ "breaks up the natural blend of sections", EQ should be "gentle and broad", and mud is usually balance or voicing (Thinkspace) [S]. A choir is recorded as one group at a distance and compressed, if at all, as a group ("Mixing and recording practice" above) [S].

**Layer roles:**
| Part | Layers and their jobs | Label |
|---|---|---|
| **The tune (sopranos)** | 2-4 voices in unison, slightly apart in time and pitch (the group), one of them nearer; at the last verse a descant above | [S] this brief; "Mixing the voice" |
| **Inner parts (alto; tenor on an instrument)** | fill the 250 Hz-1 kHz body under the tune; kept softer than the tune | [S] this brief |
| **Bass** | organ pedal (the "only real bass"), or cello | [S] this brief |
| **Bells** | double the tune at the octave or ring the harmony: fundamental plus a strong third harmonic; they are the "air" and the transient of the choir | [S] Rossing et al., this brief |
| **Brass, organ manuals, strings** | sustain the harmony in the middle; one of them at a time is enough | [H] |

**EQ map** (starting ranges; gentle, broad moves of 1-3 dB):
| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Choir, upper voices (svs voices: follow "Mixing the voice") | 100-250 Hz by voice | 200-400 Hz on the group if the organ is under it; nasal 500 Hz-1.2 kHz; 5-8 kHz harshness and sibilance | 2-5 kHz for words; air from 10 kHz for the *group* only (a shelf that suits five voices is hiss on one: docs/LESSONS.md, 012) | iZotope EQ cheat sheet (vocals); [P]; [M] this repo |
| Handbells, glockenspiel | 300-500 Hz [H] | harsh partials at 3-5 kHz | the fundamental and third harmonic; 8-12 kHz shimmer | [P] air layer; Rossing |
| Brass (chorale) | 150 Hz | 500-800 Hz boxiness; 1-5 kHz harshness | 5 kHz up only if it must speak | iZotope (brass) |
| Organ manuals | 100-150 Hz [H] | 200-500 Hz under the choir | reeds at 1-3 kHz to fill a presence gap (LESSONS, 012) | [P] pads; [M] this repo |
| Organ pedal, cello bass | 30-40 Hz | 200-400 Hz | 60-200 Hz body | iZotope (piano low end, strings) |
| Piano | 60 Hz | 200-500 Hz mud | 60-200 Hz body; 2-5 kHz only if masked | iZotope |
| Sleigh bells | 1-2 kHz [H] | 5-8 kHz | 8-12 kHz, quiet | [P] hats |
| Reverb return (the church or the street) | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | [P]; Houghton, Sound On Sound 2022 |

**Glue** [S]: one space for everything (a street's short reflections or a church's long tail, chosen per moment: this brief); the vocal group compressed together, about 6 dB on peaks in the Sound On Sound live recording; nothing on single voices that the others don't get.

**Where Spectre stands** [M] (session 012's project): eleven `singer` tracks as the choir, three organ tracks (door, manuals, pedal), strings as cello, piano, three bell tracks: the richest stack of any Spectre track, built from voices. Its known weak point is the low end against the borrowed curve (next section), not layering. No stem analysis was run on 012 for this brief.

**How to build it in Spectre** (engine since 2026-11-25; docs/MANUAL.md "Production"). Set `"genre": "caroling"`: light presets (-1.5 dB cuts, no boosts).
- *A section as a stack*: one choir part as several `singer` layers on the same notes, each its own voice, `seed` and a few ms apart: `{"layers": [{"name": "a", "inst": {"type": "singer", "voice": "hanami", "seed": 1, "svs_vibrato": 0.4}, "role": "choir"}, {"name": "b", "inst": {"type": "singer", "voice": "hanami-soft", "seed": 2, "svs_vibrato": 0.4}, "role": "choir", "offset_ms": 14, "pan": -0.4, "gain_db": -2}, {"name": "c", "inst": {"type": "singer", "voice": "leona-soft", "seed": 3, "svs_vibrato": 0.4}, "role": "choir", "offset_ms": -9, "pan": 0.4, "gain_db": -3}], "fx": [{"type": "comp", "threshold_db": -24, "ratio": 2}]}` (each layer sings its own take: render time grows with the layers).
- *Bells over the choir*: a `bell` (`"clean": true`) or `glockenspiel` layer an octave up on the tune's stack, `vel` 0.5-0.7: the choir's transient and air.
- *Spaces*: one church `hall` return (`mix.returns`, `predelay_ms` 20-30, `hpf` 250, `lpf` 7000); organ pedal and cello on a `low` bus.
