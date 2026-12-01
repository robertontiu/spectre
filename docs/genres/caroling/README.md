# Caroling (`caroling`): the v2 genre

American Christmas caroling: the carol at the door and in the street, close four-part harmony, handbells, a brass quartet on the corner, an organ behind the door. Converted to v2 on 2026-11-30 from [docs/CAROLING.md](../../CAROLING.md) (v1, researched 2026-11-24/25 for session 012), which stays in place until v2 is merged. A flat genre: it inherits from no other ([V2.md](../../V2.md) 2.3).

**The default sings no words** (owner, 2026-11-30 and 2026-12-01; V2 2.2, section 9): instruments play the four choir parts and the melody is an instrument lead. A wordless synthesized voice is an instrument (`vox: "instrument"`), allowed in every mode and never the lead; sung words are used only when the prompt asks (voice mode).

## Index

| Step | Knowledge | Reviewer | Notes |
|---|---|---|---|
| Workflow | [workflow.md](workflow.md) | | order, verification of the V2 row, priority, bass, lead modes |
| 1 Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | strands and their instrumental ensembles; ranges |
| 2 Palette (light) | [palette.md](palette.md) | [review/palette.md](review/palette.md) | casting the four parts on instruments |
| 3 Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | first musical step; given, original, or original with a quote |
| 4 Harmony | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | the chart **and the bass voice** |
| 5 Form | [form.md](form.md) | [review/form.md](review/form.md) | the verse plan |
| 6 Parts | [parts.md](parts.md) | [review/parts.md](review/parts.md) | the instrumental choir; voice mode kept |
| 7 Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | played as if sung |
| Groove | [groove.md](groove.md) (skipped) | | |
| Detail | [detail.md](detail.md) (skipped) | | |
| 10 Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | |
| 11 Holistic | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | nothing genre-specific |
| 12 Master | [master.md](master.md) | [review/master.md](review/master.md) | settings per strand |

Reference files (the v1 knowledge, carried verbatim; evidence and long tables, not read whole by step agents):

| File | Holds |
|---|---|
| [reference/tradition.md](reference/tradition.md) | what American caroling is; instruments and roles; harmony, rhythm, form; nearest wrong feelings |
| [reference/carols.md](reference/carols.md) | the public-domain list; the two verified melodies with notes, phrase tables, sources and checks |
| [reference/strands-and-masters.md](reference/strands-and-masters.md) | configuration; the mastering decision; catalogue measurements; era assessment; the six strands, four periods, per-strand curves and masters; current practice; engine gaps; what could not be measured |
| [reference/mixing-and-layering.md](reference/mixing-and-layering.md) | recording practice; layering; the EQ map; glue |
| [reference/voice-mode.md](reference/voice-mode.md) | voices; mixing the voice; the session 012 diagnosis |
| [reference/engine-mapping.md](reference/engine-mapping.md) | the v1 engine table (partly superseded) |

## Granularity: why this is its own genre

Both tests of V2 2.3 hold.
- **Workflow:** the only genre where a melody comes first and is usually fixed, Harmony owns the bass, and Groove is skipped while Parts is four-part vocal-style writing. Chamber score is the nearest (score-first, no Groove) but writes its own themes with harmony in one Song step.
- **Measured targets:** its own curves (`caroling_ref`, `caroling_choir`, `caroling_acappella`), loudness from -12 to -18 by strand (the default at -18, measured on instrumental records), LRA 6-8 LU, and the darkest top of any Spectre genre in its church strands (27-30 dB under 1 kHz at 6-10 kHz) [R: reference/strands-and-masters.md].

**The strands are not split into genres.** Their masters differ strongly (choir against a cappella: 9-10 dB in loudness, 20-25 dB at 50-100 Hz), which passes the "measured targets" test, but the workflow is the same in all of them, v1 handled them as `master_by_strand`, and four of the six have thin or no data. They stay strands of one genre. A strand that gets its own workflow is the moment to split, and that has happened once: **the crooner record with a rhythm section is its own genre since 2026-12-01, [`caroling_crooner`](../caroling_crooner/README.md)** (owner decision: a Groove step, the bass in Parts, an orchestra around one lead, and its own measured targets). What stays here as strand `crooner` is the mid-century studio-chorus and orchestra record without a rhythm section (v1's "choral pop").

## What came from the v1 doc, and where it went

| v1 section (CAROLING.md) | v2 place | Verbatim copy |
|---|---|---|
| Intro; "What American caroling is" | brief.md | reference/tradition.md |
| Configuration table | brief.md (length, tempo), melody.md (keys, grid), form.md (form, rate of change), mix.md and master.md (loudness, dynamics, low end) | reference/strands-and-masters.md |
| "The mastering decision" | master.md | reference/strands-and-masters.md |
| "Instruments and roles" | palette.md, parts.md | reference/tradition.md |
| "Harmony, rhythm, form" | melody.md, harmony.md, form.md | reference/tradition.md |
| "Voices" | parts.md and performance.md "Voice mode"; palette.caroling.R3 | reference/voice-mode.md |
| "Mixing and recording practice" | mix.md | reference/mixing-and-layering.md |
| "Mixing the voice", the 012 diagnosis | mix.md (R4, R5, R7, R8), performance.caroling.R3, parts.caroling.R6, palette.caroling.R3 | reference/voice-mode.md |
| "Catalogue measurements" | master.md | reference/strands-and-masters.md |
| "Layering and EQ carving" | parts.md (layer roles), mix.md (EQ map, glue) | reference/mixing-and-layering.md |
| "Era assessment" | master.md, mix.caroling.R1 | reference/strands-and-masters.md |
| "Granularity" (strands, eras, shared core, per-strand elements, masters, current practice, engine gaps, method, limits) | brief.md (strands), form.md (last-verse devices), master.md (settings), this README | reference/strands-and-masters.md |
| "Public-domain carols", "Verified melodies" | melody.md, brief.caroling.R4 | reference/carols.md |
| "Nearest wrong feelings" | brief.caroling.R7, palette.md (nearest wrong sounds) | reference/tradition.md |
| "Engine mapping" | palette.md, this README | reference/engine-mapping.md |
| LESSONS.md, session 012 and "Across genres" (012) | brief.caroling.R6, form.caroling.R8-R10, palette.caroling.R7, R9 | (stays in LESSONS.md) |
| MASTERING.md, caroling rows | master.md | (stays in MASTERING.md) |
| voice/MIXING.md section 3 (choir research) | cited from parts.md, performance.md, mix.md | (stays in docs/voice/) |

Every line of CAROLING.md is in one of the reference files (checked mechanically when they were written). Nothing was left unplaced.

**What was changed, and why**

| Change | Reason |
|---|---|
| The carolers are instruments by default; "the carolers carry the tune as a choir texture (voices as instruments)" becomes the voice mode only | owner, 2026-11-30 |
| v1 "never a sung carol carried by a lead vocal" is advice in voice mode, not a rule | V2 section 9: a voice asked for by the prompt replaces the lead. The voice limits (range, words, intelligibility) stay rules |
| The church reverb is allowed throughout an instrumental track (v1: wordless lines or a closing chord only) | the limit protected the words; there are none |
| "Lower parts on instruments" (v1: because the voices were female only) is now the whole texture | owner decision; `brass` exists in the engine since v1 was written, and the bank adds sampled brass, organ, bells, harp |
| Strand `acappella` only in voice mode | its identity is "no instruments" |
| Tune-range limits (D4-E5) apply to `vocal_ready` and `voice`; an instrument lead keeps the span, not the octave | the range was a singers' limit |
| Phrase rests moved from Melody to Performance (the lift) | carol tunes have no written rests; the shared melody check would reject a verified carol |

## Instrument roles and the librarian's candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 ("caroling").

**What the pool plays** (`engine/genres/caroling/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `trumpet` (`trumpet.vsco.open`), `horn` (`horn.vsco.sus`), `tuba` (`tuba.wartuba`), `strings` (`strings.ensemble.vsco`), `organ` (`organ.pipe.vcsl`), `glockenspiel` (`glockenspiel.vcsl`), `sleigh_bells` (`perc.sleighbells.vcsl`), `piano` (`piano.grand.headroom`), `lead_flute` (`flute.vsco`), `lead_oboe` (`oboe.vsco`), `harp` (`harp.vcsl`). Measured response: `church_reverb` (`ir.church.air.aula`). Own synths: `trombone`, `violin`, `viola`, `cello`, `handbells`, `tubular_bells`, `celesta`, `guitar`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The church is the measured Aula Carolina response (`church_reverb`, Aachen AIR, T20 3.37 s): mix.md. The VSCO solo violin was rated negative and the solo trombone and VCSL hand chimes weak, so those parts stay own synths; cornet and euphonium have no library.

| Role | Ranked candidates | Note |
|---|---|---|
| brass choir: trumpets, cornets | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` | no cornet sample: trumpet stands in |
| brass choir: horn | `vsco2ce` > `iowa_mis` > `own_synth` | |
| brass choir: trombones | `vsco2ce` > `iowa_mis` > `own_synth` | |
| brass choir: euphonium | `vsco2ce` > `iowa_mis` > `musescore_general` | no euphonium sample: trombone or tuba stands in |
| brass choir: tuba | `war_tuba` > `vsco2ce` > `iowa_mis` | "good for ... carol bass" |
| strings, four parts | `vsco2ce` > `own_synth` | no sampled bass section |
| organ, pipe | `vcsl` > `vsco2ce` > `own_synth` > `freepats_organs` | the own `organ` is Hammond-like |
| handbells, hand chimes | `vcsl` > `own_synth` | own `bell` is an FM approximation (`ratio` 3) |
| tubular bells | `vcsl` > `freepats_misc` > `vsco2ce` | |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` | the last is CC BY 4.0 (credit) |
| celesta | `own_synth` > `musescore_general` | |
| glockenspiel | `vcsl` > `vsco2ce` > `own_synth` | |
| sleigh bells | `vcsl` > `vsco2ce` | missing in v1 |
| piano | `salamander_grand` > `headroom_piano` | |
| lead melody instrument | `vsco2ce` > `own_synth` | no legato samples: for an exposed slow lead the own synths (`violin`, `brass`) may phrase better; to be A/B-tested |
| church reverb | `voxengo_ir` > `aachen_air` > `own_synth` | |
| choir (voice mode) | `own_synth` (svs voices; `choir`, `vox2` pads) | no acceptable third-party choir |

## Lead modes (V2 section 9)

- **`instrument` (default):** the tune on a lead instrument over the four parts. No sung words; a wordless voice only as an instrument (palette.caroling.R1).
- **`vocal_ready`:** no soprano line is played; alto, tenor and bass leave the tune's octave open; the guide melody is exported in D4-E5 with its phrase breaks. A carol is an unusually good fit for this mode: the lower three parts are a complete accompaniment.
- **`voice` (experimental, opt-in):** the sung tune replaces the instrument lead; upper parts may be sung, lower parts on `hanami-male` or instruments. All of reference/voice-mode.md applies, and the checks marked "voice mode" switch on (`palette.voice_for_words`, `performance.voice_word_alignment`, `voice.words_heard`).

## Open issues

1. **No instrumental-carol curve is adopted as a target.** Loudness is measured since 2026-12-01 (49 instrumental Christmas records, 622 tracks: issue 3). The same tracks give a curve (fit residual at most 0.9 dB) that `caroling_ref` matches within 5.7 dB (mean 2.0; the instrumental records have 2-4.5 dB more at 100-400 Hz and 5-6 dB less at 6.4-12 kHz); it was not added to engine/targets.json, so the default still masters toward a curve of mostly sung albums at `eq` 0.3. Still unmeasured: handbell Christmas records (none has open data), anything brass or organ after 2003, and per-ensemble curves (the organ set is four albums of one organist and two others). Measuring 20-30 files per ensemble with `tools/refcurve.py measure` would replace the strand mapping of brief.md, which is inference.
2. **The strand-to-ensemble mapping** (`street` as kettle quartet or handbells, `choir` as organ or strings) is inference; the owner may want it differently.
3. **Closed 2026-12-01: the loudness of the default is -18, measured** (owner's decision "measure first"; it was -14, a choice, with "-19" as the other candidate). 49 instrumental Christmas records (brass, organ, piano, small ensembles, three orchestral), 622 tracks with data: median -18.3 LUFS (middle half -21.1 to -15.6); brass -19.3, organ -21.1, piano -18.9, small ensembles -16.9. The set contradicts -14 and does not land on -19 either (that is the level of the records until 2008: -19.2). **Left for the owner:** the nine albums of 2009-2019 measure -11.6, but eight of them are solo or duo guitar, cello and harp releases and none is a brass, organ or mixed-ensemble record, so the default did not follow them; a strand for that close-miked contemporary record (about -12) does not exist. The strands `street` and `handbells` stay hand-tuned at -16, now 2 dB over the default, with no data. The dynamics path of the default stays normal (the set's dynamic complexity, 5.3, lies between the normal and the `keep` strands). [reference/strands-and-masters.md](reference/strands-and-masters.md) "Instrumental carol records"; released track 012 keeps its -14 master (`master --published`).
4. **A rhythm section for the `crooner` strand:** resolved 2026-12-01 by the split. A brief that wants a lead in front of a rhythm section (brushes, upright bass, piano or guitar) belongs to [`caroling_crooner`](../caroling_crooner/README.md), which has the Groove config; this genre keeps no drum kit.
5. **Only two carols are verified.** Every other public-domain carol needs the verification procedure before it may be quoted.
6. **Closed 2026-12-01: the grid for triple and compound metres.** The shared checks read each section's metre (`music.parse_metre` / `metre_of`: form or harmony `marks.sections[...].metre`, the locked metre, `brief.metre`): `form.bar_counts`, `harmony.phrase_grid`, `harmony.rhythm` (its `strong_by_metre`: 3/4 on every beat, 6/8 on the dotted beats) and `melody.chord_fit` count in the metre's bars, and this genre's `melody.syncopation` and `form.final_rit` take the beat and the bar from the same reading. A carol bar in 3/4 or 6/8 is 12 steps.
7. **Instrument gaps:** cornet, euphonium; a handbell model with LV, damping, martellato and shake; legato samples for the lead; no outdoor ambience.
8. **Voice mode:** an SATB svs choir with `hanami-male` has still not been tried; no de-esser; no vocal percussion; choir-versus-accompaniment level unsourced (all from v1).
9. **Thresholds new here are hand-tuned** (phrase lift 150 ms, ensemble spread 5-25 ms, the words-heard share of 75%, the part ranges). None has been run on a track: session 012 is voiced and predates the layers.
10. **Sources read only as search-result summaries** (not opened): the *New Christmas Praise* layout, the BYU organ pages, the brass manual on stagger breathing, Wikipedia "Last verse harmonisation". They support guides and casting, not thresholds.
