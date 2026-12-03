# `jazz_contemporary`: contemporary small-group jazz composition

Pieces built on a composed rhythmic cycle: odd and layered meters, ostinati for bass and piano, straight eighths, a drum part written against the cell, and improvisation inside that design. Two strands: `acoustic` (default) and `groove`. A flat v2 genre ([V2.md](../../V2.md) 2.3): its own workflow, step configs, reviewer docs and targets. Written 2026-11-30 by the genre research pass; no track has been made with it.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the step order (drafted here: the genre has no row in V2 2.2), the `cycle` merge, skips, loop-backs, priority, where the bass lives, lead modes |
| [brief.md](brief.md), [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [parts.md](parts.md), [performance.md](performance.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step that runs, in workflow order (Groove and Harmony are one merged step, `cycle`) |
| [detail.md](detail.md) | a stub: the step is skipped |
| [review/](review/) | the reviewer doc of each step that runs (two say only that the genre adds no goal) |

Order of work: **B → (P) → [G+H] ⇄ M → F → A → X → Mix → Holistic → Master.**

## Why this is its own genre (granularity basis, V2 2.3)

1. **Workflow** (the basis V2 2.3 names): the rhythmic design is composed first, with the harmony, in one step; the bass lives in Groove, not in Parts; Melody may start; the form is built from cycles, not from a chorus. This is a different order of work from every other jazz genre here. Sourced in [workflow.md](workflow.md) (two scholarly analyses read in full; where the solos fall and how the chords work are not covered by them and are marked as inference).
2. **Measured targets** (new, 2026-11-30): V2 2.3 said the genre "needs its own catalogue measurement before it has targets". It now has one (the background in the README):
   - two tonal curves of its own: 6-9 dB more at 63-100 Hz than `jazz_combo`; the `groove` strand a further 3-5.5 dB brighter from 2 kHz up and 3-6.5 dB deeper below 50 Hz than the `acoustic` strand;
   - about 2 dB quieter than the vocal swing combo (-15.5 against -13.8 est. LUFS), the same in both strands;
   - tracks 1 to 1.5 minutes longer (5:42 and 5:00 against 4:03);
   - about three fifths of the tracks minor-coloured (36% in the vocal combo set).

Both of V2's tests are met.

## Instruments

Roles, the librarian's ranked candidates and the gaps are in [palette.md](palette.md) "Roles and the pool" (from [instrument-research.md](../../v2/instrument-research.md) section 3, `jazz_contemporary`). The JSON pool is `pool.json` (librarian, 2026-12-01). In short: piano, basses, sticks kit, electric piano, guitars, shaker and cowbell play sampled bank instruments rated positive, with the own synths as fallback; the saxophone lead, the synth pad and the brushes stay on the engine's own synths; trumpet and vibraphone leads are not in the librarian's table for this genre.

## Lead modes (V2 section 9)

- **Instrument lead (default).** Piano, a horn, guitar or vibraphone plays the theme.
- **Vocal-ready.** No lead; `exports/guide_melody.mid`; the vocal window kept open (parts.general.R8). Odd groupings make this harder for a singer: the guide melody rides the grouping and rests before each phrase (melody.md).
- **No voice mode** (removed 2026-12-01 with voice work: Spectre makes instrumentals only).

## New check ids this genre asks for

`palette.cast`, `groove.meter_grouping`, `groove.grouping_cued`, `groove.cycle_alignment`, `harmony.cycle_fit`, `harmony.modal_clean`, `melody.matches_form`, `parts.doubling_exact`, `parts.low_register_clear`, `performance.swing_recipe`, `performance.solo_density`, `mix.bus_dynamics`, `mix.timing_untouched`. Each is specified in the "Checks needed" table of its step config. Six of them have the same id and meaning as in `jazz_cool` (`palette.cast`, `melody.matches_form`, `performance.swing_recipe`, `performance.solo_density`, `mix.bus_dynamics`, `mix.timing_untouched`), with this genre's thresholds.

## Engine wiring (2026-12-01)

`engine/genres/jazz_contemporary/` holds `workflow.json`, `checks.json` (every rule's check at the threshold of its step config; `engine_genre: jazz`) and `pool.json` (sampled definitions rated positive with own-synth fallbacks; the rest own synths, the measured reasons under `wanted`). The new check ids live in `engine/checks/genre_jazz.py` (tests: `tools/test_checks_jazz.py`). The master is the `jazz` genre's strands `contemporary` and `contemporary_groove` in `engine/genres.json`.

**Strands and the integration pass (2026-12-01).** The genre-level values in `checks.json` are the `acoustic` strand's (the default); a `strands.groove` block carries the `groove` strand's values for the low-end mono line, width, crest, EQ moves, PLR, the low-end owner and the master's dynamics lock. `feel` and `meter_idea` are workflow.json `brief_keys`. Rules wired to their own checks: `brief.ensemble` (brief R1), `performance.ornament_kinds` (performance.general.R6 kinds), `mix.return_count` (mix.general.R10), `spectrum.strand_target_dev` in place of `spectrum.target_dev`, `master.locked_settings` (master R1) and `holistic.genre_locks` (holistic R1).

**Declarations the checks read.** Where a step config names a field such as `function: comp`, `counter`, `harmonised` or a section `texture`, the producer writes it as a mark of the owning layer, not as a track key (a track key outside the layer's own keys is refused by the layer split):

- Palette: `palette.marks.function` and `palette.marks.chordal` as in `jazz_cool`; the `strand` in the brief.
- Groove: `groove.marks.meter` (`{section, pattern, chart or "*": {"meter": "7/8", "grouping": [2, 2, 3], "layers", "realign", "phrase", "incomplete"}}` or `"7/8 2+2+3"`); pulses are counted from the section's start, since an engine bar is always four beats.
- Harmony and form: `modal: true` on a section form in `harmony.marks.sections` (or on the form section), and `feel` (`straight` or `swing`) per section in `form.marks.sections`.
- Melody: `melody.marks.form` (`{pattern: chart}`) and `melody.marks.pickup`.
- Parts: `parts.marks.doubles` (`{track: source track}`).
The full list, with formats, is the docstring of `engine/checks/genre_jazz.py`.

## Open issues

1. **The workflow is drafted, not run.** The `cycle` merge and the bass in Groove are inferences from sourced facts. Where solos fall and what they run over is not in the sources read.
2. **The engine has no meter.** A pattern bar is four beats; odd meters and layered cycles are written on step grids across bars, and every check that counts bars (`form.bar_counts`, `harmony.phrase_grid`, `events.*`, `loops.run_bars`) counts engine bars today. This genre needs a meter and grouping field in the groove and form layers, and checks that count in pulses. Until then it is the genre most likely to fail mechanically for reasons that are not musical.
3. **The targets are in the engine, untested on a track.** `jazz_contemporary_acoustic` and `jazz_contemporary_groove` are in `engine/targets.json` (2026-12-01) and the masters are the `jazz` genre's strands `contemporary` and `contemporary_groove` in `engine/genres.json` ([master.md](master.md)): `checks.json` keeps `engine_genre: jazz`, so there is no separate `jazz_contemporary` engine genre. No width, PLR, LRA or true-peak measurement exists: those thresholds are hand-tuned. Nothing after 2020 is measured.
4. **EQ-map roles** `lead`, `ep`, `pad`, `perc` and the electric bass have hand-tuned rows; `engine/eqmaps.json` now has a `jazz_contemporary` map (inherits `jazz`; the kick owns 50-80 Hz and its beater; the new rows hand-tuned); `eq: auto` reads it when the mix layer's `genre` is `jazz_contemporary`, but the clarity checks still read the `jazz` map (docs/agents/known-limits.md).
5. **No timing data for the straight feel.** v1's swing numbers rest on published measurements; for straight-eighth jazz time-keeping none was found, so every placement value for straight sections is hand-tuned.
6. **The chord language rests on one book cited from memory** (Levine 1995). A sourced pass on modal and non-functional harmony in this repertoire is owed.
7. **Detail in the `groove` strand.** Produced transitions have no owner (detail.md).
8. **The reference lists are a selection of this research**, and the `groove` strand is a broad church (an electronica-informed acoustic trio, a large fusion band, hip-hop-informed live drumming). If tracks in it come out too different from each other, it wants splitting, with a measurement per part.
9. **Thresholds of the new checks** are hand-tuned and need a calibration run before they are set to `error`.
10. **Sources seen only as search-result text** (the two on GoGo Penguin, the McGill thesis) carry small claims and should be opened; one found analysis (Boyle on Craig Taborn) was not read.

## Background (research behind the step configs)

Not read by step agents: each step config carries the rules and numbers it needs. Labels inside carried text are the research labels: **[M]** measured, **[S]** a named source, **[H]** hand-tuned.

### The idiom

- **What it is.** Small-group jazz composition since about 2000 (with roots in the 1970s): pieces built on odd and layered meters, ostinati and straight eighths, with the rhythm section's figures written as part of the composition, and improvisation inside it. "The techniques previously employed by soloists have now become part of compositional structures" [V: Orco 2025, from interviews with 15 professional musicians, among them Kate Gentile, Miles Okazaki, John Hollenbeck, Anna Webber, Patrick Zimmerli, Miguel Zenón, Ches Smith, Vardan Ovsepian, Bobby Avey and Matt Mitchell].
- **Its rhythmic language** [V: Orco 2025; Schumann]: meters stated as groupings of twos and threes; ostinati of long cycles; a second, symmetrical layer (most often a backbeat) against an asymmetrical one; cycles that realign after a countable number of bars, or are cut ("incomplete") to keep a four-bar phrase; an early ostinato returning later, reduced (5 to 4, 7 to 5); metric modulation by regrouping a subdivision or by making a tuplet the new pulse. Roots named by the sources: folk dance meters (Armenian, in Hamasyan's case), progressive and math rock.
- **Its time feel.** Straight ("even") eighths; a "light, airy, ride cymbal based feel", broken and non-repetitive, with "a possible suggestion of a backbeat" and a Brazilian influence, which "evolved in the late 1960s and 70s" from the work of Tony Williams, Roy Haynes, Paul Motian and Barry Altschul and is now one of the major time feels of modern jazz; associated with the ECM label because most of its early practitioners recorded there (Jon Christensen, Jack DeJohnette) [V: Cruise Ship Drummer 2012; a drum educator's blog, tutorial-level].
- **Its place in v1.** the v1 jazz brief set this music aside as strand E, "Contemporary vocal jazz beyond swing: neo-soul and R&B-coloured, straight-eighth and Brazilian feels, chamber jazz; as A, plus Rhodes, electric bass", with the verdict "no: the brief says swing". v1's timeline row for 1965-2000 ("fusion, the 'neo-classical' return, the CD": electric jazz and its reaction; "the CD-era sound: close, clean, wide") is this genre's prehistory [S: Wikipedia "Neotraditionalist jazz", via v1].
- **Not this genre.** Swing-idiom small groups (`jazz_swing_combo`, `jazz_cool`); the big band; "jazz-hop" with programmed drums and trap hats (v1: "a different genre"); smooth jazz; free improvisation without a composed cycle.

### Strands

| `strand` | What it is | Measured | When |
|---|---|---|---|
| `acoustic` (default; also when `null`) | piano trios and acoustic small groups: piano, upright bass, drums, sometimes a horn or a guitar; close and clear | 12 albums of 1999-2018, 122 tracks | always, unless the brief asks for the other |
| `groove` | beat-driven groups: electric or electronica-informed, a backbeat, electric bass or a big acoustic low end, electric piano, pads | 9 albums of 2007-2020, 99 tracks | when the brief asks for a beat, electric colours or weight below 50 Hz |

The strands were separated before measuring, by instrumentation and feel; the measurement then showed different tonal balance (below) and the same loudness. One trio of the `groove` list is all-acoustic and is placed there for its electronica-derived writing and production.

### Catalogue measurements

**Method** (2026-11-30, the repo's route: [data/README.md](../../../data/README.md)). Album lists by strand in `data/catalogue_references.json` (`albums.jazz_contemporary`; identifiers only), MusicBrainz releases, AcousticBrainz low-level data (Bark bands, ReplayGain, tempo, key, dynamic complexity; CC0; no audio is downloaded), `python3 tools/catalogue_stats.py albums jazz_contemporary` for the table and `tools/refcurve.py catalogue` for the curves (`targets.jazz_contemporary_acoustic`, `targets.jazz_contemporary_groove`; `python3 tools/catalogue_stats.py targets` prints the commands). Est. LUFS = -23.7 - ReplayGain (±1-2 dB). Tempo is Essentia's beat estimate folded into 80-240: on odd meters and broken time it is close to meaningless and is given only for completeness. Dynamic complexity was read from AcousticBrainz for the same recordings with a short script (tracks of 90 s and longer).

**Limits.**
- AcousticBrainz stopped taking submissions in 2022: nothing after 2020 is in the lists, so the last five years (the v1 production guide section 5, item 4) are not measured.
- **The lists are this research's selection**: records widely named for this kind of writing, limited to those with AcousticBrainz data. Two of the composers whose pieces the workflow sources analyse are in them (Hamasyan, Iyer); the 15 interviewed musicians' own records were not checked for data.
- Three of the 12 acoustic albums are led by bassists. A second run without them moved the curve by at most 0.5 dB from 50 Hz to 8 kHz (2 dB at 31.5 Hz, 1-1.5 dB above 10 kHz): the low end is not their doing.
- One `groove` album reads 8 dB quieter than the others (-23.9), probably a file taken from a film of the session.
- **The big low end is partly a matter of reference.** The curves are in dB relative to each track's level at 510 Hz-2 kHz. v1's `jazz_combo` was measured on *vocal* records, whose voice fills that band; an instrumental record reads higher everywhere else. `jazz_cool_modern` (mostly instrumental, measured the same day) reads +3 at 80 Hz against this genre's +9.5 to +10, so most of the difference is real.

| strand | album (release year of the MusicBrainz release measured, release id) | tracks (with AcousticBrainz data) | median length (middle half) | tempo median (range), folded | est. LUFS median (range) | minor keys | dynamic complexity |
|---|---|---|---|---|---|---|---|
| acoustic | Dave Holland Quintet, *Prime Directive* (1999, f2bc541f) | 9 (9) | 7:46 (6:25 to 11:21) | 126 (99 to 178) | -18.0 (-20.1 to -17.5) | 0/9 | 5.4 |
| acoustic | Esbjörn Svensson Trio, *Seven Days of Falling* (2003, 061b5766) | 10 (10) | 6:16 (5:01 to 6:40) | 113 (83 to 163) | -22.9 (-27.0 to -12.8) | 8/10 | 8.2 |
| acoustic | Aaron Parks, *Invisible Cinema* (2008, 3d541921) | 10 (10) | 5:09 (2:47 to 7:38) | 130 (89 to 165) | -16.6 (-22.3 to -14.3) | 8/10 | 6.0 |
| acoustic | Avishai Cohen, *Gently Disturbed* (2008, 9e32663e) | 11 (11) | 5:25 (4:32 to 5:59) | 120 (101 to 165) | -13.6 (-15.4 to -11.8) | 9/11 | 4.1 |
| acoustic | Vijay Iyer Trio, *Accelerando* (2012, 5b0dd9f6) | 11 (11) | 5:17 (4:22 to 6:32) | 128 (93 to 185) | -14.8 (-16.9 to -13.8) | 7/11 | 5.3 |
| acoustic | Phronesis, *Life to Everything* (2014, 662fe033) | 9 (9) | 7:01 (6:33 to 7:52) | 154 (101 to 185) | -15.1 (-16.3 to -14.4) | 6/9 | 4.9 |
| acoustic | Vijay Iyer Trio, *Break Stuff* (2015, 1495ccd5) | 12 (12) | 6:12 (5:13 to 6:40) | 132 (80 to 178) | -20.8 (-25.3 to -18.9) | 6/12 | 7.2 |
| acoustic | Tigran Hamasyan, *Mockroot* (2015, 7bb35ff9) | 12 (12) | 4:50 (3:58 to 5:37) | 94 (83 to 144) | -14.4 (-20.0 to -12.9) | 9/12 | 6.0 |
| acoustic | Robert Glasper, *Covered* (2015, bc0bc4a0) | 12 (12) | 5:16 (4:38 to 7:40) | 108 (84 to 164) | -14.7 (-20.5 to -13.8) | 5/12 | 6.1 |
| acoustic | Brad Mehldau Trio, *Blues and Ballads* (2016, 5a26d068) | 7 (7) | 7:43 (6:44 to 9:51) | 133 (90 to 155) | -15.2 (-17.9 to -14.5) | 1/7 | 8.0 |
| acoustic | Julian Lage, *Arclight* (2016, db4bdc93) | 11 (11) | 3:27 (3:06 to 3:46) | 123 (81 to 164) | -11.3 (-12.9 to -10.0) | 0/0 | 4.1 |
| acoustic | Brad Mehldau Trio, *Seymour Reads the Constitution!* (2018, 4b1a212f) | 8 (8) | 8:25 (7:33 to 8:49) | 116 (93 to 164) | -15.6 (-16.2 to -14.1) | 5/8 | 4.5 |
| groove | Portico Quartet, *Knee-Deep in the North Sea* (2007, 0ce0a8f1) | 9 (9) | 4:47 (4:24 to 5:32) | 123 (89 to 164) | -18.4 (-20.5 to -17.0) | 7/9 | 7.1 |
| groove | GoGo Penguin, *v2.0* (2014, 5422a5bb) | 10 (10) | 4:47 (3:47 to 5:32) | 113 (96 to 136) | -15.9 (-18.6 to -13.9) | 8/10 | 6.0 |
| groove | Snarky Puppy, *We Like It Here* (2014, 054cd01d) | 8 (8) | 6:38 (6:05 to 6:46) | 133 (126 to 166) | -23.9 (-24.1 to -12.9) | 4/8 | 4.7 |
| groove | GoGo Penguin, *Man Made Object* (2016, ae4b56d5) | 13 (13) | 4:44 (4:23 to 5:16) | 135 (88 to 178) | -14.7 (-16.6 to -11.7) | 8/13 | 5.2 |
| groove | Donny McCaslin, *Beyond Now* (2016, a27b803c) | 9 (9) | 7:14 (6:24 to 8:11) | 133 (111 to 165) | -15.5 (-16.1 to -15.2) | 6/9 | 4.5 |
| groove | Yussef Kamaal, *Black Focus* (2016, 2667e8dd) | 10 (10) | 4:14 (1:29 to 7:23) | 135 (94 to 149) | -12.5 (-26.0 to -11.6) | 5/10 | 4.7 |
| groove | GoGo Penguin, *A Humdrum Star* (2018, 90fe08ef) | 9 (9) | 5:23 (4:58 to 6:17) | 134 (96 to 163) | -13.7 (-16.0 to -12.3) | 6/9 | 4.9 |
| groove | Makaya McCraven, *Universal Beings* (2018, e1ef2638) | 22 (22) | 3:59 (2:45 to 5:13) | 133 (83 to 163) | -15.9 (-19.9 to -14.7) | 12/22 | 4.2 |
| groove | Nubya Garcia, *Source* (2020, 22acfba8) | 9 (9) | 7:36 (4:15 to 7:53) | 118 (81 to 172) | -13.4 (-14.6 to -12.3) | 3/9 | 4.0 |
**By strand** (median, middle half):

| strand | tracks | length | tempo estimate (folded; unreliable here) | est. LUFS | minor keys | dynamic complexity |
|---|---|---|---|---|---|---|
| acoustic (default) | 122 | **5:42** (4:13 to 7:22) | 123 (102 to 144) | **-15.4** (-18.1 to -14.3) | 58% (64 of 111 with a key) | **5.5** (4.5 to 6.9) |
| groove | 99 | **5:00** (3:59 to 6:32) | 130 (114 to 143) | **-15.7** (-16.7 to -13.9) | 60% | **4.9** (3.8 to 6.0) |
| both | 221 | 5:25 (4:09 to 6:51) | 126 (106 to 144) | -15.5 (-17.8 to -14.2) | 59% | |
| for comparison: the v1 vocal swing combo (the v1 jazz brief) | 181 | 4:03 (3:20 to 5:15) | 123 (106 to 143) | -13.8 (-17.2 to -11.4) | 36% | 6.1 (5.2 to 7.9) |

**Reading.**
- **Loudness.** Both strands sit near -15.5, about 2 dB under the vocal swing combo records, and the produced strand is **not** louder than the acoustic one. By album the range is -22.9 to -11.3 (leaving out one album at -23.9: see "Limits").
- **Length.** Tracks run 1 to 1.5 minutes longer than the vocal combo's; a quarter of the acoustic tracks are over 7:20.
- **Minor.** About three fifths of the tracks read as minor (36% in the vocal combo set). Essentia's key estimate forces modal music into major or minor, so read it as "mostly minor-coloured modes".
- **Dynamics.** The acoustic strand's dynamic complexity (5.5) is in the acoustic jazz range (5.2-6.1); the groove strand's (4.9) is at the upper edge of the pop-dynamic strands of other genres (3.3-4.8) [R: the v1 jazz brief "Dynamics"]. Both take the `keep` path by default; the groove strand may leave it with a measured reason ([master.md](master.md) R3).

**Tonal balance** (`tools/refcurve.py catalogue`, dB re 1 kHz, 1/3-octave curve fitted to the medians of Essentia's Bark bands; fit residual at most 1.0 dB, mean 0.2-0.3 dB):

| band (Hz) | 31.5 | 40 | 50 | 63 | 80 | 100 | 125 | 160 | 200 | 250 | 315 | 400 | 500 | 630 | 800 | 1k | 1.25k | 1.6k | 2k | 2.5k | 3.15k | 4k | 5k | 6.3k | 8k | 10k | 12.5k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `jazz_contemporary_acoustic` (12 albums, 122 tracks, 1999-2018) | -7 | -1 | +4.5 | +8 | +9.5 | +8.5 | +6 | +4 | +3.5 | +4 | +4 | +3.5 | +3.5 | +3 | +1.5 | 0 | -2.5 | -4.5 | -7 | -9 | -10 | -11 | -12 | -13.5 | -15 | -17 | -19.5 | -23 |
| `jazz_contemporary_groove` (9 albums, 99 tracks, 2007-2020) | -0.5 | +3.5 | +7.5 | +9.5 | +10 | +8.5 | +7 | +5.5 | +4.5 | +4 | +4 | +3.5 | +3 | +2.5 | +1.5 | 0 | -1.5 | -3 | -4 | -5 | -5.5 | -7 | -8.5 | -10 | -11.5 | -13.5 | -15 | -17.5 |
| `jazz_combo` (v1: 14 vocal combo albums, 172 tracks, 2013-2021) | -21 | -14 | -7 | -1 | +2 | +2.5 | +1 | -0.5 | -0.5 | +0.5 | +1.5 | +1.5 | +1.5 | +1.5 | +1 | 0 | -2 | -3.5 | -5 | -7 | -9 | -12.5 | -15 | -15.5 | -15 | -16.5 | -20 | -24.5 |

- **Both strands carry far more low end than the swing records**: 6 to 9 dB more at 63-100 Hz than `jazz_combo` (see the caveat on the reference band above), with real energy at 40-50 Hz. The bass and the kick are large.
- **The acoustic strand's top** is like the vocal combo's (within 3 dB from 4 to 16 kHz) with 2 dB less at 2-2.5 kHz.
- **The groove strand is brighter and deeper than the acoustic one**: 3 to 5.5 dB more from 2 kHz to 16 kHz, 3 to 6.5 dB more below 50 Hz. Against existing targets it lies between `rock_2015` (1.5-3.5 dB brighter than it at 2-10 kHz, 5-8.5 dB less below 100 Hz) and `hiphop_2015` (2-6.5 dB brighter at 2-10 kHz; lows within 3 dB from 50 Hz up).
- **No existing target fits either strand.**
- The two curves are in `engine/targets.json` (added 2026-12-01 by the engineering pass; rebuilt from the committed lists they match this table band for band). `python3 tools/catalogue_stats.py targets` prints the commands that build them from the committed lists.

### Mastering per strand

AcousticBrainz has no true peak, LRA or stereo data. The values below are the measured loudness and tonal balance plus sourced practice.

| `strand` | Target | LUFS | TP | Dynamics | How loudness is reached | Mono point, width, top | Label |
|---|---|---|---|---|---|---|---|
| `acoustic` (default) | **`jazz_contemporary_acoustic`** | **-15.5** | -1 | `keep` | not at all in mastering: "the mix is the master", mastering limited to level matching between pieces [V: Tape Op 91, Kongshaug]; compression used sparingly | mono below 80 Hz; a designed space, wider than a club room; a natural top | measured curve and loudness; `eq` 0.4, `translate` 0.2 and the mono point are v1's hand-tuned jazz values |
| `groove` | **`jazz_contemporary_groove`** | **-15.5** | -1 | `keep` by default | a mix bus compressor and EQ; a limiter on the bus while mixing, removed before mastering [V: SonicScoop, Nic Hard] | mono below 100 Hz (hand-tuned); a brighter top | measured curve and loudness; the rest hand-tuned |

Why these choices:
- **-15.5 LUFS** is the pooled median; the strands differ by 0.3 LU. Streaming normalises to -14 (Spotify, YouTube), -16 (Apple), -15 (Deezer) [R: the v1 mastering guide]. v1's -14 for the vocal combo came from that set's own median (-13.8); the same reasoning gives -15.5 here. Untested in the engine.
- **`dynamics: keep`** follows the measured dynamic complexity, as in v1.

### Measured on the Weimar Jazz Database

**What it is.** The Weimar Jazz Database (Jazzomat Research Project, Hochschule für Musik Franz Liszt Weimar; version 2.1, 2018) holds 456 transcribed solos from recordings, note by note, with onsets, pitches, a beat track, the tempo, the rhythmic feel and a style label per solo. It is published under the Open Database License (contents under the Database Contents License). It contains transcriptions and metadata, no audio.

**Method** (2026-11-30). The database file was downloaded, read with a short script and deleted; nothing from it is in the repository except the aggregates below. Per solo: notes per second (number of notes over the time from the first onset to the last note's end), the solo's length, its pitch span, the 10th and 90th percentile of its pitches, the median note length, and a swing ratio (for every eighth-note pair on a beat divided in two that is followed by a note on the next beat: the first interval over the second; the solo's median, solos with fewer than 10 such pairs left out). Then medians and middle halves per style label.

**Limits.** The labels are the database's. The solos were chosen by its editors as notable ones and are almost all by horn players, so they describe soloists, not records, rhythm sections or compositions. The swing ratio computed here is crude (it uses every divided beat, including straight passages) and comes out lower than the published analyses of the same database (Nelias et al. 2022: mostly under 1.5:1; Corcoran & Frieler 2021); it is given only to compare styles with one method, and the published values stay the reference.

| Style label (solos) | Tempo, quarter (middle half) | Notes per second (middle half) | Notes per beat | Length (middle half); choruses | Pitch span, semitones | Swing ratio, this method (solos in a swing feel) | Meters |
|---|---|---|---|---|---|---|---|
| SWING (66) | 177 (107-241) | 4.0 (3.5-4.9) | 1.35 | 62 s (34-89); 1 | 26 (23-30) | 1.22 (1.08-1.29) | 4/4 only |
| BEBOP (56) | 179 (133-227) | 5.1 (4.2-5.7) | 1.71 | 53 s (40-93); 2 | 26 (24-28) | 1.15 (1.08-1.31) | 4/4 only |
| **COOL (54)** | **174 (139-226)** | **3.7 (3.1-5.0)** | **1.33** | **67 s (51-144); 2 (1-3)** | **25 (23-30)** | **1.15 (1.09-1.23)** | 4/4 only; 8 solos in a Latin feel, 2 ballads |
| HARDBOP (76) | 164 (132-237) | 4.3 (3.5-5.6) | 1.51 | 101 s (78-131); 3 (2-5) | 28 (25-31) | 1.08 (1.03-1.14) | 4/4; one in 3/4 |
| POSTBOP (147) | 172 (129-252) | 4.8 (3.8-5.7) | 1.52 | 112 s (79-157); 2 (1-5) | 32 (29-37) | 1.10 (1.04-1.17) | 4/4 135; 3/4 7; 5/4, 6/4, 6/8 one each |
| POSTBOP recorded 1990 and later (45) | 162 (116-247) | 4.9 (3.9-6.0) | | 109 s (72-154); 2 (1-4) | 36 (32-39) | 1.10 (1.06-1.19) | 4/4 43; 6/8 1 |
| FUSION (20; all in a funk feel) | 118 (106-145) | 4.1 (2.9-5.0) | 2.11 | 101 s (71-167); 1 | 35 (28-42) | 1.01 (0.99-1.07), straight | 4/4 18; 9/4 2 |

The COOL solos are by Chet Baker, Lee Konitz and Paul Desmond (8 each), Art Pepper, Gerry Mulligan, Stan Getz and Zoot Sims (6 each), Milt Jackson and Warne Marsh (3 each). Lowest and highest tenth of their density: 2.5 and 5.8 notes per second.

**Register** (10th to 90th percentile of the pitches of a solo, median over solos, sounding pitch):

| Instrument | COOL | BEBOP | HARDBOP |
|---|---|---|---|
| trumpet | D4-D5 (8 solos) | F4-G5 (14) | D#4-E5 (27) |
| alto saxophone | C4-C#5 (20) | A#3-C5 (26) | too few |
| tenor saxophone | G3-A#4 (15) | G3-A4 (5) | G#3-A#4 (30) |
| baritone saxophone | D#3-E4 (6) | none | C3-D4 (5) |

**Reading for this genre.**
- The database is the nearest measured neighbour, not a measurement of this genre: it ends about 2009, its solos are by horn players, and 43 of the 45 post-bop solos recorded from 1990 on are in 4/4 and 37 of them in a swing feel.
- **Post-bop solos use a wider span** than older styles (32 semitones; 36 for those recorded from 1990 on; 25-28 for swing, bebop, cool and hard bop) at 4.8-4.9 notes per second.
- **Solos in a funk feel are played with straight eighths** (1.01) and at slower tempi (118, middle half 106-145) with more notes per beat (2.11): sixteenth-note language over a slower pulse.
- Odd meters are almost absent from the database (two solos in 9/4, one each in 5/4, 6/4 and 6/8 among 456): it cannot say anything about soloing in the meters this genre is built on.

### The straight-eighth feel

What this research could establish, and what it could not:
- **Sourced:** even eighths; ride-based, broken, non-repetitive time; a suggested backbeat; samba or baião figures in the feet as one option [V: Cruise Ship Drummer 2012]. A drum layer that is most often a 2/4 or 4/4 backbeat against an asymmetrical ostinato in one composer's work [V: Schumann 2.8].
- **Measured here:** solos in a funk feel are played straight: long : short 1.01 (middle half 0.99-1.07, 12 solos); solos in a Latin or other non-swing feel inside the cool and post-bop sets read 1.07-1.10 (medians of 6 and 10 solos) [the Weimar Jazz Database: the section above].
- **Not found:** any measurement of microtiming (placement per instrument, drift) in straight-eighth jazz, the counterpart of the swing studies v1 rests on. Every placement value in [groove.md](groove.md) and [performance.md](performance.md) for straight sections is hand-tuned.

The swing numbers of the next section apply to the swing passages of a piece, unchanged.

### The swing feel in numbers

Carried whole from the v1 jazz brief (researched 2026-11-28). Labels there: [M] measured in a published study, [S] a named source, [H] hand-tuned.

**The swing ratio** (Benadon 2006's beat-upbeat ratio) is the long eighth over the short one. In engine terms the off-beat eighth falls at `swing8` = r/(1+r) of the beat:

| r | 1.0 | 1.3 | 1.5 | 1.6 | 2.0 (triplet) | 2.2 | 2.5 | 3.0 | 3.5 |
|---|---|---|---|---|---|---|---|---|---|
| `swing8` | 0.50 | 0.565 | 0.60 | 0.615 | 0.667 | 0.69 | 0.714 | 0.75 | 0.78 |

What the studies measured [M]:
- **The ride cymbal's ratio falls as the tempo rises.** Friberg & Sundström (2002), drummers on records at about 110-330 bpm: from about 3.5:1 at slow tempi to about 1:1 at the fastest. The short note stays near **100 ms** at medium and fast tempi. The "triplet" 2:1 is crossed at only one tempo.
- **It does not keep rising at slow tempi.** Honing & de Haas (2008), three drummers at beats of 250-580 ms (about 100-240 bpm): the ratio follows the tempo linearly only between 250 and 350 ms beats (170-240 bpm); at slower tempi it levels off at about **2.2:1**. Drummers control it to the millisecond.
- **Soloists swing less than the drums.** Friberg & Sundström: soloists below 2:1 at medium tempi. Nelias et al. (2022), 456 solos of the Weimar Jazz Database: mostly **under 1.5:1**, rising with tempo up to about 160 bpm and falling above it.
- **The soloist's downbeats are late; the offbeats are on time.** Friberg & Sundström found it first. Nelias et al.: the downbeat delay is about **30 ms at 150 bpm** (about 9% of a quarter), shrinking at faster tempi, in swing, bebop and hard bop alike; the offbeats stay with the rhythm section. Expert listeners rated versions with the delay as swinging more (about 7.5 times the odds). It is not "laid-back" playing, whose delays are larger and audible as such. Corcoran & Frieler (2021) found the same pattern.
- **Singers too.** Collier & Collier (2002): Louis Armstrong's singing close to the beat at about 1.6:1. Ashley (2002): ballad singers float in rubato against a steady section.

#### Per player

At a medium swing (quarter = 120-160). The `swing8` values are from the studies above; the ms values from Hofmann et al. (2017, 168 and 208 bpm) [M]; the rounding is [H].

| Player | Ratio | `swing8` | Placement (`push_ms`) | Pattern |
|---|---|---|---|---|
| ride cymbal | 2.0-2.3:1 (2.2 default) | 0.67-0.70 | 0 to +5 | "ding, ding-a ding, ding-a": quarters with the swung eighth before 2 and 4; the bell for accents |
| hi-hat (foot) | n/a | n/a | **-10** (2-26 ms early) | closed with the foot on **2 and 4** |
| bass drum | n/a | n/a | 0 | **feathered**: all four quarters very soft (felt more than heard; Riley), plus accents ("bombs") that set up ensemble kicks |
| snare | 1.6-2.2:1 | 0.62-0.69 | 0 | comping: sparse swung accents and ghost notes, a rim click on 4 in a ballad or two-feel |
| brushes | as the ride | 0.67-0.70 | 0 | a sweep (a continuous circle, one per beat or per two beats) in one hand, swung taps on 2 and 4 in the other (Thigpen) |
| upright bass | quarters (walking) | n/a | -2 (with the ride) | walking quarters, chord tones on 1 and 3, approach notes on 4; a two-feel (half notes, a skip on the and of 2 or 4) in the first head |
| guitar comping | as the ride | 0.67-0.69 | 0 | Freddie Green: four short chords to the bar, 2 and 4 a little heavier, 3-note shells. Bop comping: the Charleston (1 and the and of 2), anticipations on the and of 4, short stabs |
| the lead (voice or soloist) | **1.3-1.6:1** | the ride's `swing8` minus the delay over the beat | **+25 to +30** at 150; +30 to +40 at 120 [H]; +15 to +20 at 200 and over | the melody, phrased late on the downbeats, on time on the offbeats |

Placement around the beat [M]: the hi-hat a little early (2-26 ms), the ride on or slightly late, the bass within about 2 ms of the ride (Hofmann, Wesolowski & Goebl 2017); listeners reject bass-drum discrepancies over about 20-30 ms (Butterfield 2010; Kilchenmann & Senn 2015).

**The engine recipe for a late downbeat with an on-time offbeat.** Delay the whole line by d (`push_ms` = d). Its offbeat then lands at (s_v · beat + d); the ride's at (s_d · beat). For the two to meet, set **s_v = s_d - d / beat**. At 140 bpm (beat 429 ms), with s_d 0.69 and d 30 ms: s_v = 0.62, which is 1.63:1 and matches the measured soloist ratio, so one rule gives both measured facts. At 120 (500 ms): 0.63. At 200 (300 ms), with s_d 0.59 and d 15 ms: 0.54.

**Ballads (quarter 60-90).** The ride plays at 2.5-3:1, or brushes sweep in a slow "two" or a 12/8 feel. The lead floats (Ashley 2002): phrases start and end freely around the beat, and the band holds the time. The engine cannot float a line yet; delays of 40-80 ms on chosen phrases are the nearest approximation [H].

**Up-tempo (200 and over).** The ride is nearly even (1.3-1.5:1), the short note about 100 ms. The lead is close to straight. The bass is a two-feel or walks very evenly.

#### Fills, kicks and trading

- **Set-ups:** the drummer marks the band's accents ("kicks") with a short fill or a snare and bass-drum hit just before them, at the ends of 4- and 8-bar phrases and before each new chorus (Riley; Rayburn Wright 1982) [S].
- **Ensemble kicks:** the comper and the drums hit the anticipation together (the and of 4 into the next bar), mostly in the last head.
- **Trading fours:** the soloist and the drums alternate 4-bar phrases over the form, usually for one chorus after the solos (Wikipedia "Trading (jazz)") [S].

#### Ghost notes

The snare keeps a soft swung chatter under the ride, the left-hand "comping" (Riley). In the engine this is velocity 0.15-0.3 (`g` in step strings, vel 0.3) [H]. The bass gets dead notes and rakes on the and of 4 (a muted grace into the next downbeat).

#### Tempo and a given song

- If the song's own recording sits at quarter = 110-170, keep that tempo and swing it.
- A fast 2/4 dance at 180-260: keep the melody's speed and count it in 4/4 at the half note, or slow it to a medium swing at 130-160, which changes the song's energy.
- A slow song (under 90) is a ballad, or takes the "double-time feel": the band at twice the speed under the slow melody.

### Harmony

For swing passages and for given tunes, v1's vocabulary is carried whole from the v1 jazz brief "Harmony: keeping the chords and re-voicing them" [S: Levine 1995, chapters on chord voicing and reharmonisation; H: where the line between "keeping" and "changing" is drawn]:

"Keeping the harmony" means the **roots and functions on their bars**: the same tonic, subdominant and dominant arrive where the song puts them. Everything else is the arranger's:
- **Colour the chords (always allowed).** A major triad becomes a 6, maj7 or 6/9. A minor triad becomes m7, m6, m9 or m(maj7); m6 is the classic minor tonic in swing. A dominant becomes 7, 9 or 13; on the way to a minor chord, 7b9 or 7b13. Engine qualities exist for all of these: `6/9`, `maj7`, `m7`, `mmaj7`, `13`, `7b9`, `7b13`, `m7b5`, `dim7`.
- **Approaches (allowed, short).** Precede a target chord with its own ii-V in the last half-bar or bar before it: ii-V-I in major (Dm7-G7-C), iiø-V7b9-i in minor (Eø7-A7b9-Dm6). A secondary dominant on the last beats works the same way.
- **The tritone substitute (allowed on dominants).** Replace V7 with the dominant a tritone away (G7 → Db7); the bass then moves down by a half step into the target. Once or twice a chorus, not everywhere.
- **Passing chords.** A diminished seventh between two diatonic chords (C - C#dim7 - Dm7), or a chromatic chord a half step above the target.
- **Turnarounds.** In a bar that holds the tonic for two bars, and at an ending: I-vi-ii-V (C6 Am7 Dm7 G7), or its substitute form (C Eb7 Ab7 Db7).
- **Not "keeping".** A new key for a section, a modal re-harmonisation that changes the tonic's function, or a melody note that no longer fits the chord under it. Each of those is a new arrangement, not the song's chords.

Minor-key folk songs often sit on i, iv and V (sometimes VII and III). In swing, i becomes m6 or m(maj7), iv becomes m7 or m6, V becomes 7b9; a ii-V into the relative major (III) is the most idiomatic single colour [S: Levine].

The chord language of the genre's own (non-swing) writing is in [harmony.md](harmony.md) and is marked there as [B] and [I]: the sources read for this genre describe its rhythm, not its harmony.

### Form

v1's head arrangement (the v1 jazz brief "Form and arrangement": intro of 4-8 bars; the head; 1-2 solo choruses; optional trading fours; the out head with ensemble kicks; a tag ending; "something changes every chorus") [S: Berliner; Riley; Rayburn Wright 1982; H: the bar counts] is one of the plans available to this genre and is not its default. What the sources show for this genre's own forms is in [form.md](form.md).

### Bleeding edge and current practice

v1's checklist (the v1 jazz brief) was written for 2024-2026 vocal swing records. What transfers:
- **Recorded live, little editing; no tuning or quantising audible** [S, v1: the records' notes and press]. Holds for the `acoustic` strand. The line in v1, "not hip-hop drums or a trap hat (that is strand E or 'jazz-hop', a different genre)", is kept as a nearest wrong sound: a live drummer playing a hip-hop-informed backbeat is inside the `groove` strand, a programmed kit is not.
- **Mastered for dynamics, -1 dBTP, no clipper.** Holds; the level is this genre's own (-15.5).
- **Not researched:** what is newest in this genre in 2023-2026. AcousticBrainz ends in 2022 and the newest album measured is from 2020. Marked as an open issue in the [README](README.md).

### EQ map

Carried from the v1 jazz brief "Layer roles and the EQ map" (the v1 production guide section 5, items 1-3 and 5). The v1 map was made for a vocal swing combo; `engine/eqmaps.json` carries it as the `jazz` map (tolerance 9 dB, the acoustic-genre value) for `clarity.py` and `"eq": "auto"`.

| Role | High-pass | Cut | Owns | Source |
|---|---|---|---|---|
| voice (voice mode only) | 100-140 Hz | 200-400 Hz (box), a small dip at 800 Hz on the engine voice | 1-4 kHz (a broad +3 dB at 1 kHz for projection in a live recording), air at 8 kHz | White, SOS 2019 (HPF 140, +3 dB at 1 kHz); MANUAL blend-d chain (HPF 100, -2.5 dB 800 Hz, +3 dB shelf 8 kHz) [S] |
| upright bass | 35-40 Hz | -1 to -2 dB at 300-400 Hz (mud), a dip near 2 kHz | 60-200 Hz (the body resonance about 60-70 Hz; little below it), 800 Hz-1.5 kHz (the finger and string) | Senior, SOS 2008 (+1 dB shelf 81 Hz, -2 dB at 105 Hz, -1 dB at 360 Hz); White 2019 (boost about 50 Hz, a dip near 2 kHz, highs rolled back over 7 kHz); SOS on double bass [S] |
| kick (jazz 18") | 40 Hz | a notch around 100 Hz if it booms against the bass | 60-80 Hz (soft), the beater 2-4 kHz quietly | Senior 2008 (kick notch -8 dB at 100 Hz) [S]; the bands [H] |
| snare (brushes / sticks) | 100 Hz | 300-500 Hz | 150-250 Hz body, 2-5 kHz the brush | Senior 2008; [H] |
| ride, hi-hat (overheads) | 150-200 Hz | around 175 Hz (overheads), a gentle shelf -2.5 dB from 2.5 kHz if harsh | 3-12 kHz, the ride's "ping" 3-5 kHz and its wash | Senior 2008 (notch 175 Hz, high shelf -2.5 dB at 2.5 kHz) [S] |
| archtop guitar | 75-100 Hz | over 2.6 kHz rolled off (a dark jazz tone), 200-300 Hz if boomy | 200 Hz-2 kHz | White 2019 (low cut below 75 Hz, roll-off above 2.6 kHz) [S] |
| piano | 60-80 Hz | 200-400 Hz under the lead | 500 Hz-4 kHz | iZotope "9 tips"; [H] |
| reverb return | 200 Hz | -2 dB at 4.8 kHz | n/a | Senior 2008; White 2019 (lows rolled off below 200 Hz) [S] |

Cross-check (the v1 production guide item 2): the three sources agree on a dark guitar, a high-passed reverb return and a bass whose weight is 50-110 Hz. The kick notch at 100 Hz and the bass shelf at 81 Hz are one engineer's moves on one recording.

#### Why one comper

Two chordal instruments comping at once clash: when a piano joins a guitar, one of them lays out in each chorus (Levine; a common rule of combo practice) [S, from the v1 jazz brief "Why A, and which A"].

#### Glue

No sidechain and no pumping. Light bus compression only: 1.1:1 on the mix (Senior), or 2:1 with 3-4 dB on the loud sections (White). Parallel compression (an 1176-style unit) on the drums, if anything, for density (iZotope) [S].

#### Low end and top end

In an acoustic swing group the bass is the only low source. Its body resonance is about 60-70 Hz with little energy below (SOS); the kick stays soft and above or under it, never a sub. Mono below about 80 Hz (the acoustic genres' value [H]). The top is cymbals and brushes: modern records sound brighter and closer than vintage ones, which are midrange-heavy and often mono (iZotope "9 tips") [S].

#### Characteristic imperfection

The players are not quantised and not aligned. The hi-hat is early and the ride late. The bass drifts within a few ms of the ride. The lead is late on downbeats. Ghost notes and dead notes vary in level. Microphone bleed between the instruments in one room makes them one sound; a little shared room reverb on everything stands in for it [S/H, from the v1 jazz brief].

#### Nearest wrong sounds (v1 list)

- Straight eighths in a swing passage, or the engine's 16th swing on 8th-note material (it swings nothing in jazz: see "Engine mapping").
- One swing ratio for everyone (a lead as swung as the ride sounds corny, the "dotted-eighth" bounce).
- A loud, pop-compressed kick, or a snare backbeat on 2 and 4 in a swing passage (that is rock or shuffle, not swing: in swing 2 and 4 are the hi-hat).
- A bright modern pop vocal chain with a clipped master.
- An electric bass sound, or a sustained bass synth, in an acoustic swing group.
- Reverb as a big hall: a jazz combo is a room.

### Mixing

Carried from the v1 jazz brief "Mixing (acoustic space, stereo, levels)".

- **Space.** A swing group is recorded live in one room, and the mix keeps that: one shared room reverb, with every instrument sending a little to it. The return is high-passed at 200 Hz (Senior used one "empty club" convolution of about 3 s, as a mono send). A lead voice has its own plate: 2.8 s decay, 50 ms pre-delay, lows rolled off under 200 Hz (White 2019), close to the engine's standing voice chain (pre-delay 60 ms). Early reflections (`room`) on the voice smeared the words in the engine's test (MANUAL), so keep a voice dry of `room` and send it only to the reverb.
- **Stereo placement** (audience view): drums centre, overheads narrowed to about 50% L/R (Senior); bass centre or slightly off (about 20% right in Senior's mix); guitar to one side, about 30-40% [H]; piano the other side or spread narrow; the lead centre. Width comes from the room and the reverb, not from doubling.
- **Time alignment.** iZotope suggests delaying the drum bus about 10 ms when the bass sat about 10 ft closer to its microphone. In the engine that is the hi-hat's and ride's `push_ms`. Do not "fix" the hi-hat's early placement.
- **Levels.** A lead voice about +1 to +3 dB over the accompaniment (records: Gerdes & Siedenburg 2023, docs/voice/GENERAL.md); a combo that hears its voice "in the band" sits nearer +1. Guitar comping 6-10 dB under the lead, up 3-6 dB for its solo (White automated the guitar up for the solo). The bass is felt as loud as the guitar in the low mids. The ride is clearly audible, because it is the time. The kick is barely there. [H] for the numbers except the voice.
- **Compression** [S]: the voice 3:1-4:1 with up to about 4 dB of gain reduction (White: 1176 at 4:1); the bass 2:1-4:1, about 3 dB (Senior: 2:1 with a 65 ms release; White: 4:1, 3 dB); the drums light, about 2 dB (White); piano parallel 1.7:1 (Senior).
- **How loudness is reached: barely.** Light bus compression (about 1.1-2:1, 2-4 dB on peaks), a limiter that only catches peaks; dynamics are kept (Senior 2008: mix bus 1.1:1 plus a slow limiter; White 2019: bus 2:1, "only to catch occasional peaks", about -13 LUFS; iZotope) [S].
- **Census of a reference arrangement** (the v1 production guide item 8; from the sound and the credits of a guitar-trio vocal track, not a transcription [H]): 4 sources (lead, archtop guitar, upright bass, drums: 18-20" kick, snare with brushes, hi-hat, a 20-22" ride); no overdubs, no doubles; one reverb (a room or a plate).

### Engine mapping

From the v1 jazz brief "Engine mapping" (2026-11-28), brought up to docs/MANUAL.md "Jazz, fitted" as it stands on 2026-11-30. The instrument bank (V2 section 8) will replace or join several of these; see the pool in [palette.md](palette.md).

**What the engine has:**
- **Fitted jazz instruments** (engine/jazz.py, engine/sax.py): `upright` (pizzicato double bass), `jazzride`, `jazzhat` (`foot` or `stick`), `jazzsnare` (`stick`, `rimshot`, cross-stick; ghost notes by velocity), `brushes` (`sweep`, `tap`, `slap`; hand-tuned, no published brush spectrum was found), `jazzkick` (18" or 20"; feathered as `"g.g.g.g."`), `jazztom`, `archtop`, `jazzpiano` (stereo, fitted to the Iowa piano), `sax` (`tenor`, sounding Ab2-E5, or `alto`, Db3-Ab5; slurs, tongued notes, scoops, falls, growl, subtone, late vibrato; no altissimo).
- **Other instruments:** `piano` (older; `jazzpiano` is preferred), `ep`, `organ`, `vibraphone`, `cleanguitar` (set chorus 0 for jazz), `acguitar`, `ebass`, `bass`, `brass` (sections), `woodwind`, the older kit (`kitkick`, `kitsnare`, `kithat`, `kitride`, `kitcrash`).
- **Chords:** the jazz chord qualities (`6/9`, `13`, `7b9`, `m7b5`, `mmaj7`, `7b13`, `dim7`, ...); chord styles `sustain`, `strum`, `stabs`, `arp`.
- **Time:** per-track **`swing8`** (the off-beat eighth's place in the beat, 0.5-0.75), `push_ms`, `humanize`; section `bpm` ramps (a ritardando). MANUAL's starting values at 120 bpm: ride and hi-hat `swing8` 0.68, soloists 0.58-0.62.
- **Voice:** `singer` (see "Voice mode").

**The engine's own `swing` does not swing jazz.** It moves only the odd 16ths, so eighth-note offbeats are never moved. Use `swing8` per track; `arp` chords do not read it.

**Meters.** A pattern bar is always four beats of the project `bpm` (MANUAL "Other meters"). 3/4, 5/4, 7/8 and the like are written on step grids inside or across those bars, and the ears count engine bars, so every step counts phrases in the piece's own bars and pulses, never in engine bars (the same care the carol grid needs: the background in the README "The grid").

**Gaps** (v1's list, with what has changed):
1. Per-track eighth-note swing: **done** (`swing8`).
2. Upright bass: **done** (`upright`); dead notes and rakes are written as grace notes.
3. Jazz ride and hi-hat: **done**; the ride is noisier than its reference above about 5 kHz and the foot hi-hat lacks its thud below 100 Hz.
4. Brushes: **done, hand-tuned**; a sweep reads the tempo through `_bpm`, which section automation does not pass.
5. Archtop comping guitar: **done** (`archtop`; body hand-tuned).
6. Tempo-dependent swing: open. `swing8` is fixed per track; set it per section when the tempo ramps.
7. Downbeat-only delay for a lead: by the recipe (`push_ms` plus a lower `swing8`); a dedicated key would be clearer. Open.
8. Rubato lead in ballads and intros: no way to float a phrase except a section with its own `bpm` or per-phrase offsets. Open.
9. Voice expression: no scoop, fall, late vibrato or breath control in `svs`. Open.
10. Walking-bass and comping generators: none; every note is written by hand, which is how Spectre works.

### Sources carried with this research

**Read in this research session [V]** (2026-11-30)
- Orco, A., "Meter in Contemporary Jazz. A Practitioner-Based Approach", *Revue musicale OICRM* 12 (2025): https://revuemusicaleoicrm.org/rmo-vol12-n1/meter-contemporary-jazz/ (the v2 workflow research cites the author as "Orcos"; the page gives "Orco").
- Schumann, S., "Asymmetrical Meter, Ostinati, and Cycles in the Music of Tigran Hamasyan", *Music Theory Online*: https://mtosmt.org/ojs/index.php/mto/article/view/688/152 (paragraph numbers as given by the summarising fetch).
- "A crash course in the ECM feel", Cruise Ship Drummer! (a drum educator's blog), 2012: https://cruiseshipdrummer.com/2012/02/22/a-crash-course-in-the-ecm-feel/ (tutorial-level).
- Tape Op 91, interview with Jan Erik Kongshaug: https://tapeop.com/interviews/91/jan-erik-kongshaug
- SonicScoop, "Mix Analysis: How Nic Hard Mixed 'Shofukan' by Snarky Puppy": https://sonicscoop.com/?p=59449
- The Weimar Jazz Database, version 2.1 (Jazzomat Research Project; Open Database License): https://jazzomat.hfm-weimar.de/dbformat/dbcontent.html ; the database file: https://jazzomat.hfm-weimar.de/download/downloads/wjazzd.db
- MusicBrainz (CC0 metadata) and AcousticBrainz (CC0 low-level data), via `tools/catalogue_stats.py` and `tools/refcurve.py`; lists in `data/catalogue_references.json` (`albums.jazz_contemporary`).

**Seen only as search-result text; the pages were not opened**
- Relix, "Swing Time: GoGo Penguin": https://relix.com/features/detail/swing-time-gogo-penguin ; Electronic Sound, a review of the same band: https://www.electronicsound.co.uk/?p=11375
- Fillion, M., a McGill University thesis on Brad Mehldau's rock covers: https://escholarship.mcgill.ca/downloads/mw22v991h.pdf
- Boyle, A., "Flexible Ostinati, Groove, and Formal Process in Craig Taborn's Avenging Angel", *Music Theory Online*: https://mtosmt.org/ojs/index.php/mto/article/view/700/153 (found, not read: a candidate for the next pass).

**Could not be read:** Tape Op 114, interview with James Farber (behind a paywall after the introduction).

**Carried from the v1 jazz brief (its sources; not re-opened in this session)**
- Timing and swing: Friberg & Sundström (2002), *Music Perception* 19(3), 333-349, doi:10.1525/mp.2002.19.3.333; Honing & de Haas (2008), *Music Perception* 25(5), 471-476; Nelias, Sturm, Albrecht, Hagmayer & Geisel (2022), *Communications Physics* 5, 237, doi:10.1038/s42005-022-00995-z; Corcoran & Frieler (2021), *Music Perception* 38(4), 372-385; Hofmann, Wesolowski & Goebl (2017), *Journal of New Music Research* 46(4), 329-341 (PMC5706983); Butterfield (2010), *Music Perception* 27(3), 157-176; Kilchenmann & Senn (2015), *Frontiers in Psychology* 6, 1232; Collier & Collier (1996, 2002); Benadon (2006), *Ethnomusicology* 50(1), 73-98; Ashley (2002), *Music Perception* 19(3), 311-332.
- Practice: Riley, *The Art of Bop Drumming* (1994); Thigpen, *The Sound of Brushes* (1981); Levine, *The Jazz Theory Book* (1995); Berliner, *Thinking in Jazz* (1994); Rayburn Wright, *Inside the Score* (1982); Wikipedia "Swing (jazz performance style)", "Walking bass", "Comping (jazz)", "Trading (jazz)", "Head arrangement", "Neotraditionalist jazz".
- Mixing and mastering: Senior, Mix Rescue: jazz trio, *Sound On Sound* (2008); White, Mix Rescue: The Yavuz Akyazici Project, *Sound On Sound* (May 2019); iZotope, "9 tips for mixing jazz"; Gerdes & Siedenburg (2023) via docs/voice/GENERAL.md; streaming normalisation as in the v1 mastering guide.

**Not verified:** every [B] item (Levine on modal harmony and voicings above all: the chord language of this genre rests on it); the late-vibrato and scoop descriptions (pedagogy, as in v1).

## Sources

The step configs and reviewer docs cite sources by evidence label and id (for example `[V S3]`); this table resolves the ids for this genre. Labels as in docs/steps/README.md.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

| Id | Label | What it stands for (as cited in the step configs) |
|---|---|---|
| S1 | V | Schumann, fn. 25 / the catalogue estimates (123 and 130, middle halves 102-144 and 114-143) are Essentia's beat estimates folded into 80-240 and are unreliable on odd meters: a rough range only. A marking of 200 is documented for one piece / Schumann / Schumann 1.2 / Schumann 2.5-2.7 / Schumann, fn. 24 / Schumann 2.3 / Schumann 2.7 / Schumann 2.8, 3.1, 3.2, 5.1 / Schumann, abstract, 1.2, 2.3 / Schumann 5.1 / Schumann 1.2, 2.3 / Schumann 2.8 / Schumann 3.1 / Schumann 5.1 (cymbals and snare on the backbeat, kick with the ostinato) / Schumann 2.2, Armenian folk music |
| S2 | V | Orco / Orco, on "Poles" and "Pendulum" / Orco 2025 / Orco, paraphrased / Orco, quoting a musician / "displacing things within the context of standard forms" / Orco, on Vardan Ovsepian |
| S3 | V | a drum educator's account of the "ECM feel": "Even 8th notes" |
| S4 | V | the v1 reference notes / the v1 reference notes "Bleeding edge" / v1 names the line to "jazz-hop" ("hip-hop drums or a trap hat ... a different genre") / the v1 reference notes "Tonal balance" / the v1 reference notes "Engine mapping", meters / the v1 reference notes "Engine mapping" / the v1 reference notes "Measured on the Weimar Jazz Database" / the v1 reference notes "The swing feel in numbers" / Hofmann et al. 2017 / the v1 reference notes "Ghost notes" / the v1 reference notes "Per player" (Riley 1994 / the v1 reference notes "Harmony" (the v1 jazz brief, from Levine 1995 / the v1 reference notes "Voice mode" / the v1 reference notes "Mixing", from Senior 2008 / the v1 reference notes "EQ map", with a source per row / the v1 reference notes "Glue" / Senior 2008 and White 2019 . groove: a mix bus compressor, EQ and limiter, the limiter removed before mastering / the v1 reference notes "Mixing", time alignment / "do not 'fix'" placements / the v1 reference notes "EQ map" |
| S5 | R | the v1 lessons log "Each genre has its own trap" / the v1 lessons log "What transfers everywhere" / the v1 lessons log 021 |
| S6 | R | groove.general.R19 / "look for the rhythm that carries the subject" . A floor against an odd meter chosen as decoration |
| S7 | R | the v1 lessons log sessions 004, 009 |
| S8 | R | [workflow.md](workflow.md) / [workflow.md](workflow.md), "Groove and Harmony as one step" |
| S9 | I | producer-workflow.md 3 and 6, "in jazz, folk and chamber it is not separate" / producer-workflow.md 8, from Orco / producer-workflow.md 4 |
| S10 | V | Electronic Sound (search result text only) |
| S11 | V | workflow.md (search result text only) / workflow.md |
| S12 | V | SonicScoop, on Nic Hard and Snarky Puppy / SonicScoop |
| S13 | R | the v1 production guide 4b / the v1 production guide 4c / the v1 production guide section 5, item 4 / the v1 production guide section 5, item 5 / the v1 production guide 2 / the v1 production guide 2, point 1 |
| S14 | V | Cruise Ship Drummer 2012 / "even 8th notes" / a "light, airy, ride cymbal based feel" with "a possible suggestion of a backbeat" |
| S15 | V | tutorial-level source |
| S16 | R | straight: Weimar funk-feel solos 1.01 |
| S17 | B | the 0.. Swing: Friberg & Sundström 2002 |
| S18 | B | Honing & de Haas 2008 |
| S19 | R | the index and its band were measured on funk and rock breaks in 4/4 (Witek et al. 2014) |
| S20 | R | Wikipedia "Walking bass" |
| S21 | R | Friberg & Sundström 2002) |
| S22 | B | Levine 1995, chapters on modal harmony, slash chords and sus chords / Levine 1995 / harmony.general.R18 ("keep out the chords that would turn the mode into a key") |
| S23 | V | Fillion, McGill University (search result text only) |
| S24 | R | the v1 reference notes "Harmony" keeps v1's vocabulary for that case / the v1 reference notes "EQ map", "Mixing" |
| S25 | I | from the idiom (the analyses read do not cover solo sections: [workflow.md](workflow.md)) |
| S26 | R | the boundary hand-tuned in v1) |
| S27 | R | the v1 lessons log session 018 / the v1 lessons log session 021 ("parsed, never retyped"; "when the notes are wrong the melody is lost") / the v1 lessons log session 021 |
| S28 | R | control-run1-analysis.md 7, Harmony row |
| S29 | B | Levine via the shared doc |
| S30 | R | built 2026-12-01 with `tools/refcurve.py catalogue` from `data/catalogue_references.json`, the commands `python3 tools/catalogue_stats.py targets` prints; they reproduce the tables in the v1 reference notes band for band |
| S31 | R | the v1 mastering guide / the v1 mastering guide "Stereo width" for the scale |
| S32 | R | v1 jazz setting |
| S33 | R | no PLR is measurable from the catalogue data |
| S34 | R | AcousticBrainz has no LRA |
| S35 | V | Tape Op 91 / "the mix is the master": mastering limited to level matching / Tape Op 91, interview with Jan Erik Kongshaug / acoustic: compression used sparingly, "the mix is the master" |
| S36 | R | the v1 jazz brief "Dynamics" |
| S37 | R | v1 |
| S38 | R | song.general.R7 |
| S39 | I | "floating" is |
| S40 | V | one mixer, one live project |
| S41 | M | 2026-12-01 |
| S42 | R | K-weighted, gated; converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders, +1.7 LU on the combo's sessions 022-028 [M S41]; v1's measured figure is for a lead voice: +1 to +3 dB, Gerdes & Siedenburg 2023 |
| S43 | V | Senior 2008 / Senior, White |
| S44 | R | White 2019 |
| S45 | R | a fuller kick than v1's is supported by the measured low end |
| S46 | V | iZotope |
| S47 | R | v1 sources' moves are 1-3 dB except two notches |
| S48 | R | sessions 022-028 |
| S49 | R | docs/MANUAL.md "Bank instruments" |
| S50 | V | Relix and Electronic Sound on GoGo Penguin (search result text only) |
| S51 | R | sus, open-fifth and modal harmony [harmony.md] |
| S52 | R | parts.general.R14 / "arrangement before EQ" |
| S53 | R | detail.md |
| S54 | R | docs/steps/performance.md |
| S55 | R | Weimar measurement of neighbouring styles |

### Per step config

**brief.md**: [V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)); "A crash course in the ECM feel", Cruise Ship Drummer! (a drum educator's blog), 2012. [R] the v1 reference notes; the v1 lessons log; docs/steps/groove.md.

**form.md**: [V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)); SonicScoop, "Mix Analysis: How Nic Hard Mixed 'Shofukan' by Snarky Puppy": https://sonicscoop.com/?p=59449 . [R] the v1 reference notes; the v1 production guide 4b, 4c; the v1 lessons log.

**groove.md**: [V] Orco 2025; Schumann; "A crash course in the ECM feel", Cruise Ship Drummer! 2012: https://cruiseshipdrummer.com/2012/02/22/a-crash-course-in-the-ecm-feel/ (a drum educator's blog: tutorial-level). [R] the v1 reference notes; the v1 production guide 4c; docs/steps/groove.md.

**harmony.md**: [V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)). [V, search result text only] Fillion, M., a McGill University thesis on Brad Mehldau's rock covers: https://escholarship.mcgill.ca/downloads/mw22v991h.pdf (not opened). [B] Levine, *The Jazz Theory Book* (1995). [R] the v1 reference notes "Harmony"; the v1 lessons log; docs/steps/harmony.md, song.md.

**holistic.md**: [R] [workflow.md](workflow.md); docs/steps/holistic.md.

**master.md**: [V] Tape Op 91, "Jan Erik Kongshaug" (URL in [mix.md](mix.md)). [R] the v1 reference notes; the v1 mastering guide "Era targets", "dynamics"; the v1 production guide section 5; the v1 jazz brief "Dynamics".

**melody.md**: [V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)). [R] the v1 reference notes; the v1 lessons log session 021; docs/steps/song.md, melody.md.

**mix.md**: [V] Tape Op 91, "Jan Erik Kongshaug": https://tapeop.com/interviews/91/jan-erik-kongshaug ; SonicScoop, "Mix Analysis: How Nic Hard Mixed 'Shofukan' by Snarky Puppy": https://sonicscoop.com/?p=59449 . [R] the v1 reference notes "EQ map", "Glue", "Mixing", "Tonal balance"; the v1 production guide 2; the v1 mastering guide "Stereo width".

**palette.md**: [V] Orco 2025; Schumann; Cruise Ship Drummer 2012 (URLs in [workflow.md](workflow.md) and the v1 reference notes). [R] docs/v2/instrument-research.md sections 3-5; the v1 reference notes; the v1 production guide 2.

**parts.md**: [V] Orco 2025 (URL in [workflow.md](workflow.md)). [B] Levine, *The Jazz Theory Book* (1995). [R] docs/v2/producer-workflow.md 4, 8; the v1 production guide 2; docs/steps/parts.md.

**performance.md**: [V] Orco 2025; "A crash course in the ECM feel", Cruise Ship Drummer! 2012; SonicScoop on Nic Hard (URLs in [workflow.md](workflow.md), [groove.md](groove.md), [form.md](form.md)). [R] the v1 reference notes; the v1 lessons log session 021; docs/steps/performance.md.

### Provenance

The step configs were converted on 2026-11-30 from the v1 jazz brief (researched 2026-11-28), with a new measurement of this genre. The background above was the genre's reference file until 2026-12-01, when it and the v1 brief were folded into the step configs and this README and deleted (both in git history).
