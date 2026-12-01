# `jazz_cool`: cool jazz

The arranged, contrapuntal small group: a quartet to a nonet, a light tone without vibrato, a quiet rhythm section, short solos inside a written arrangement. A flat v2 genre ([V2.md](../../V2.md) 2.3): its own workflow, step configs, reviewer docs and targets. Written 2026-11-30 by the genre research pass; no track has been made with it.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the step order (drafted here: the genre has no row in V2 2.2), merges, skips, loop-backs, priority, where the bass lives, lead modes |
| [brief.md](brief.md), [palette.md](palette.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [groove.md](groove.md), [parts.md](parts.md), [performance.md](performance.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step that runs, in workflow order |
| [detail.md](detail.md) | a stub: the step is skipped |
| [review/](review/) | the reviewer doc of each step that runs (two say only that the genre adds no goal) |

Order of work: **B → P → H → M → F → (G) → A → X → Mix → Holistic → Master.**

## Why this is its own genre (granularity basis, V2 2.3)

1. **Workflow** (the basis V2 2.3 names): the arrangement is written before the solos and carries the identity; Palette is a full step; Groove is light; the tie-breaker puts the written parts above the solos. Sourced in [workflow.md](workflow.md). Honest size of the difference: the order of the steps is the swing combo's; the weights, loop-backs and priority differ.
2. **Measured targets** (new, 2026-11-30): V2 2.3 said the genre "needs its own catalogue measurement before it has targets". It now has one (the background in the README):
   - a tonal curve of its own: 3.5-5 dB darker at 6.3-10 kHz than `jazz_combo`;
   - about 2 dB quieter (-15.7 against -13.8 est. LUFS);
   - tracks about a minute longer (5:08 against 4:03);
   - solos sparser than bebop's (3.7 against 5.1 notes per second) and shorter than hard bop's (2 choruses against 3), trumpet solos a third lower.
   - **Not** different: tempo, and the swing ratio as far as it was measured.

So the split now stands on both of V2's tests, with the workflow test the weaker of the two.

## Instruments

Roles, the librarian's ranked candidates and the gaps are in [palette.md](palette.md) "Roles and the pool" (from [instrument-research.md](../../v2/instrument-research.md) section 3, `jazz_cool`). The JSON pool is `pool.json` (librarian, 2026-12-01). In short: piano, upright bass, sticks kit, archtop, open trumpet, French horn, tuba, flute and baritone sax play sampled bank instruments rated positive, with the own synths as fallback; the lead saxophones, trombone, vibraphone and brushes stay on the engine's own synths (brushes and vibraphone rated weak); the flugelhorn has no library.

## Lead modes (V2 section 9)

- **Instrument lead (default).** A horn, the vibraphone, piano or guitar plays the head; a second voice plays the counter-line.
- **Vocal-ready.** No lead; `exports/guide_melody.mid`; the counter-line and backgrounds keep 300 Hz-3 kHz open (parts.general.R8); fills between the guide melody's phrases.
- **No voice mode** (removed 2026-12-01 with voice work: Spectre makes instrumentals only).

## New check ids this genre asks for

`palette.cast`, `harmony.chorus_form`, `melody.tessitura`, `melody.matches_form`, `groove.swing_kit_roles`, `groove.accent_density`, `form.section_share`, `parts.bass_style`, `parts.counter_independence`, `parts.block_voicing`, `performance.swing_recipe`, `performance.solo_density`, `mix.bus_dynamics`, `mix.timing_untouched`. Each is specified in the "Checks needed" table of its step config. All other checks are shared ids with genre thresholds.

## Engine wiring (2026-12-01)

`engine/genres/jazz_cool/` holds `workflow.json`, `checks.json` (every rule's check at the threshold of its step config; `engine_genre: jazz`) and `pool.json` (sampled definitions rated positive with own-synth fallbacks; the rest own synths, the measured reasons under `wanted`). The new check ids live in `engine/checks/genre_jazz.py` (tests: `tools/test_checks_jazz.py`). The master is the `jazz` genre's strands `cool` and `cool_classic` in `engine/genres.json`.

**Rules the integration pass (2026-12-01) wired to their own checks**, where the shared check named first did not measure them: `brief.ensemble` (brief R1), `harmony.tension_limit` (harmony R3), `form.head_statements` (form R2), `parts.chart_fidelity_by_chordal` and `bass.chart_by_chordal` in place of `parts.chart_fidelity` and `bass.follows_chart` (the 70% and 75% shares with `chordal: none`), `performance.ornament_kinds` (performance.general.R6 kinds), `mix.space_count` (mix R2), `clarity.kick_under_bass` (mix R3), `spectrum.strand_target_dev` in place of `spectrum.target_dev` (the strand's own curve), `master.locked_settings` (master R1) and `holistic.genre_locks` (holistic R1).

**Declarations the checks read.** Where a step config names a field such as `function: comp`, `counter`, `harmonised` or a section `texture`, the producer writes it as a mark of the owning layer, not as a track key (a track key outside the layer's own keys is refused by the layer split):

- Palette: `palette.marks.function` (`{track: "comp" | "line"}`), `palette.marks.chordal` (`piano`, `guitar`, `vibraphone` or `none`), optionally `palette.marks.instrument` (`{track: "alto_sax" | "trumpet" | ...}`) for the tessitura bands.
- Form: per section in `form.marks.sections`, the shared `type`/`chorus` fields plus `bass_feel` (`walking` or `two_feel`) and `feel`.
- Melody: `melody.marks.head` (the head's patterns) and `melody.marks.pickup`.
- Parts: `parts.marks.counter` and `parts.marks.harmonised` (`[{"sec", "tracks", "crossing"}]`).
The full list, with formats, is the docstring of `engine/checks/genre_jazz.py`.

## Open issues

1. **The workflow is drafted, not run.** The row is this research's; the middle of the priority order is inference. For a quartet with one horn, most of this genre reduces to a config of the swing combo (the research's own caveat).
2. **The modern reference list is a selection of this research** (the background in the README "Limits"). A second opinion on which records count as modern cool jazz would move the default curve by 1-1.5 dB at most, by the sensitivity run made.
3. **The targets are in the engine, untested on a track.** `jazz_cool_modern` and `jazz_cool_classic` are in `engine/targets.json` (2026-12-01) and the masters are the `jazz` genre's strands `cool` and `cool_classic` in `engine/genres.json` ([master.md](master.md)): `checks.json` keeps `engine_genre: jazz` like the swing combo, so there is no separate `jazz_cool` engine genre. No width, PLR, LRA or true-peak measurement exists (the catalogue data has none): those thresholds are hand-tuned.
4. **New EQ-map roles `lead` and `horn`** have hand-tuned rows; no engineer's source for horn EQ in a small group was read. `engine/eqmaps.json` now has a `jazz_cool` map (inherits `jazz`; these two rows hand-tuned); `eq: auto` reads it when the mix layer's `genre` is `jazz_cool`, but the clarity checks still read the `jazz` map (docs/agents/known-limits.md).
5. **Tempo.** Sources call the style relaxed in tempo; neither measurement shows it. The brief's range is the swing combo's.
6. **Thresholds of the new note-level checks** (counter-line independence, block voicing, solo density as a limit, kit roles) are hand-tuned and need a calibration run before they are set to `error`.
7. **Odd meters** are written on step grids across 4/4 engine bars (the background in the README "Engine mapping"); the ears count engine bars. Until the layered project has a meter field, bar counts in 3/4 or 5/4 are error-prone.
8. **Current practice (2023-2026)** in this idiom was not researched; AcousticBrainz ends in 2022.
9. **The Columbia glossary page** was read through a summarising fetch that would not return the full text; the quoted phrase is the only part relied on.

## Background (research behind the step configs)

Not read by step agents: each step config carries the rules and numbers it needs. Labels inside carried text are the research labels: **[M]** measured, **[S]** a named source, **[H]** hand-tuned.

### The idiom

- **What it is.** A way of playing and writing modern jazz that grew out of bebop in the late 1940s: "relaxed tempos and a lighter tone", formal arrangements, elements of classical music [V: Wikipedia "Cool jazz"]; "a lyrical melodic shape, softer tonal colors, sparse harmonies, and rhythmic restraint", meant for the concert hall more than the dance hall; ensembles of three to eight players, often with flute, French horn, oboe, cello, flugelhorn or vibraphone; little or no vibrato; middle registers; meters of 3/4, 5/4 and 9/4 beside 4/4; rondos and fugues [V: Carnegie Hall "Cool Jazz"]. "Moderate volume, quiet rhythm sections, low vibrato", sometimes improvised counterpoint [V: Columbia Jazz Glossary].
- **Where it comes from.** Lester Young, who by the same source prefigured and influenced cool jazz more than any other musician: a light sound, behind the beat. Claude Thornhill's orchestra (French horns, tuba, no vibrato) and its arrangers Gil Evans and Gerry Mulligan; the Miles Davis nonet of 1948-1950 (*Birth of the Cool*, compiled 1957), with arrangements by Mulligan, Evans, John Lewis and John Carisi; Lennie Tristano and Lee Konitz's "linear improvisation"; the West Coast (Mulligan and Chet Baker's pianoless quartet of 1952, Shorty Rogers, Jimmy Giuffre, Chico Hamilton's quintet with a cello, Dave Brubeck with Paul Desmond); the Modern Jazz Quartet's classical forms [V: Wikipedia "Cool jazz", "Birth of the Cool", "West Coast jazz", "Gerry Mulligan"].
- **Its place in the v1 timeline** (the v1 jazz brief "The tradition and the timeline"): the period 1945-1965, "bebop to hard bop", the small combo, the LP and magnetic tape, the ride-cymbal time and comping, the studios of Rudy Van Gelder and Capitol [S: Wikipedia "Bebop", "Hard bop"]. The nonet recorded for Capitol in 1949 and 1950 [V].
- **Not this genre.** The hot small combo on standards (`jazz_swing_combo`); the big band with shout choruses (`jazz_bigband`); post-2000 composition in odd meters and straight eighths (`jazz_contemporary`); "smooth jazz" (a pop-production genre, not researched here).

### Strands

| `strand` | What it is | Measured | When |
|---|---|---|---|
| `null` (default, modern) | a modern recording of the cool idiom: a quartet to an octet, recorded close and clean in one room | 13 albums of 1990-2018, 134 tracks | always, unless the brief asks otherwise (no era named means the modern era: ORCHESTRATION.md standing rule 20) |
| `classic` | the sound of the 1949-1963 records: mono or narrow, midrange-heavy, a rolled-off top | 13 albums recorded 1949-1963, measured in reissues, 113 tracks | only when the brief asks for the period sound |

Ensemble size (a pianoless quartet, a quintet, a nonet) is a brief and palette decision, not a strand: no measurement separates them (the list has too few of each).

### Catalogue measurements

**Method** (2026-11-30, the repo's route: [data/README.md](../../../data/README.md)). Album lists by strand in `data/catalogue_references.json` (`albums.jazz_cool`; identifiers only), MusicBrainz releases, AcousticBrainz low-level data (Bark bands, ReplayGain, tempo, key, dynamic complexity; CC0; no audio is downloaded), `python3 tools/catalogue_stats.py albums jazz_cool` for the table and `tools/refcurve.py catalogue` for the curves (`targets.jazz_cool_modern`, `targets.jazz_cool_classic` in the same file; `python3 tools/catalogue_stats.py targets` prints the commands). Est. LUFS = -23.7 - ReplayGain (±1-2 dB). Tempo is Essentia's estimate folded into 80-240; it halves and doubles on swing and is a rough range only. Dynamic complexity was read from AcousticBrainz for the same recordings with a short script (tracks of 90 s and longer).

**Limits.**
- AcousticBrainz stopped taking submissions in 2022 and holds users' own files: a mix of CD rips and lossy files (28% lossless in the modern set).
- **The classic strand is measured on reissues.** The loudness, the top end and the low end are those of the reissue masters (1954 to 2018), not of the original pressings.
- **The modern list is this research's selection** and the weakest part of the measurement: late records by the idiom's own players (Mulligan, Konitz, Charlie Haden's Quartet West), tributes (Eliane Elias, a Mulligan re-recording of the nonet's book), cool-toned ballad records (Scott Hamilton, Till Brönner) and the lyrical trumpet school on ECM (Enrico Rava, Tomasz Stańko, Avishai Cohen). Nobody publishes a list of "modern cool jazz" records. Without the four ECM records the curve moves by 1-1.5 dB (more below 400 Hz and at 2.5-6.3 kHz), the loudness median from -15.7 to -14.9 and the dynamic complexity from 5.6 to 5.1.
- Two of the 26 albums are sung (Chet Baker, Eliane Elias); the default lead here is an instrument.

| strand | album (release year of the MusicBrainz release measured, release id) | tracks (with AcousticBrainz data) | median length (middle half) | tempo median (range), folded | est. LUFS median (range) | minor keys | dynamic complexity |
|---|---|---|---|---|---|---|---|
| classic | Miles Davis, *Birth of the Cool* (2003, 124c6019) | 11 (11) | 3:03 (2:38 to 3:10) | 140 (101 to 178) | -15.0 (-17.1 to -11.6) | 1/11 | 3.8 |
| classic | Gerry Mulligan, *Night Lights* (2016, 94b29281) | 7 (6) | 5:00 (4:16 to 5:38) | 136 (114 to 153) | -18.9 (-19.6 to -17.0) | 3/6 | 5.3 |
| classic | Gerry Mulligan, *What Is There to Say?* (1959, 564bad26) | 8 (8) | 4:19 (4:10 to 5:25) | 129 (101 to 153) | -18.8 (-25.4 to -15.7) | 3/8 | 5.3 |
| classic | Chet Baker, *Chet* (2000, aa98e696) | 9 (9) | 4:34 (4:05 to 5:17) | 115 (92 to 144) | -23.3 (-27.6 to -12.5) | 7/9 | 7.5 |
| classic | Chet Baker, *Chet Baker Sings* (1954, dc0bbfac) | 8 (7) | 2:56 (2:45 to 3:02) | 117 (80 to 172) | -16.0 (-17.1 to -13.2) | 2/7 | 5.6 |
| classic | The Dave Brubeck Quartet, *Time Out* (1997, 283e6240) | 7 (7) | 5:26 (4:40 to 6:08) | 137 (94 to 172) | -21.3 (-23.3 to -20.2) | 5/7 | 5.7 |
| classic | Paul Desmond, *Desmond Blue* (2001, 603f3931) | 12 (12) | 4:06 (3:52 to 4:20) | 120 (88 to 178) | -14.0 (-16.7 to -11.3) | 5/12 | 6.4 |
| classic | The Modern Jazz Quartet, *Django* (2004, 0f585598) | 8 (8) | 3:54 (3:36 to 5:04) | 164 (110 to 172) | -15.6 (-21.8 to -11.3) | 3/8 | 5.2 |
| classic | Art Pepper, *Art Pepper Meets the Rhythm Section* (2018, 77d86bdc) | 9 (9) | 4:50 (4:01 to 5:28) | 109 (82 to 166) | -24.7 (-25.7 to -23.8) | 4/9 | 6.2 |
| classic | Lee Konitz, *Subconscious-Lee* (1996, 747e07eb) | 12 (12) | 2:58 (2:48 to 3:05) | 126 (101 to 191) | -14.7 (-15.6 to -12.8) | 4/12 | 4.8 |
| classic | Lennie Tristano, *Lennie Tristano* (1998, d3fcfcbf) | 9 (9) | 5:20 (4:33 to 6:07) | 129 (84 to 153) | -19.0 (-21.6 to -9.9) | 4/9 | 5.9 |
| classic | Stan Getz, *West Coast Jazz* (2007, 5cdc7a39) | 6 (6) | 6:41 (6:15 to 7:27) | 129 (96 to 155) | -16.0 (-18.1 to -14.7) | 4/6 | 4.0 |
| classic | Jimmy Giuffre, *The Jimmy Giuffre 3* (1957, d45c3e2d) | 9 (9) | 3:59 (3:36 to 4:20) | 108 (90 to 178) | -17.1 (-19.4 to -16.2) | 5/9 | 4.9 |
| modern | Gerry Mulligan, *Lonesome Boulevard* (1990, 18cf3505) | 10 (10) | 4:54 (4:22 to 5:27) | 123 (95 to 164) | -22.7 (-25.6 to -21.5) | 4/10 | 3.8 |
| modern | Gerry Mulligan, *Re-Birth of the Cool* (1992, 9d6369e5) | 12 (12) | 4:17 (3:50 to 4:29) | 120 (80 to 178) | -16.2 (-19.8 to -15.0) | 1/12 | 5.3 |
| modern | Charlie Haden Quartet West, *Haunted Heart* (1992, 11b27168) | 12 (12) | 5:52 (4:14 to 6:23) | 116 (95 to 137) | -14.1 (-16.4 to -11.6) | 6/12 | 4.9 |
| modern | Lee Konitz, *Alone Together* (1997, 34a022ca) | 6 (6) | 12:13 (11:34 to 12:54) | 150 (120 to 172) | -17.3 (-18.0 to -15.9) | 4/6 | 6.4 |
| modern | Enrico Rava, *Easy Living* (2004, 4743841e) | 9 (9) | 6:47 (4:14 to 7:12) | 140 (99 to 178) | -15.8 (-16.9 to -14.8) | 3/9 | 8.5 |
| modern | Enrico Rava, *Tati* (2005, 16eccb8d) | 12 (12) | 4:17 (3:55 to 5:45) | 129 (91 to 164) | -15.7 (-25.8 to -13.7) | 6/12 | 8.7 |
| modern | Till Brönner, *Oceana* (2006, 165cd218) | 12 (12) | 5:22 (4:52 to 5:43) | 111 (82 to 156) | -18.0 (-18.6 to -13.4) | 6/12 | 5.1 |
| modern | Joe Lovano, *Streams of Expression* (2006, 962f12ad) | 11 (11) | 6:41 (5:10 to 7:34) | 126 (88 to 185) | -13.5 (-16.2 to -12.7) | 6/11 | 5.0 |
| modern | Scott Hamilton, *Nocturnes & Serenades* (2006, 9ddbe61b) | 10 (10) | 5:06 (4:36 to 6:16) | 129 (84 to 154) | -10.5 (-12.3 to -9.9) | 0/10 | 5.5 |
| modern | Tomasz Stańko Quartet, *Lontano* (2006, 8500f16d) | 9 (9) | 7:08 (6:32 to 12:03) | 118 (104 to 185) | -16.1 (-18.7 to -14.9) | 5/9 | 8.2 |
| modern | Eliane Elias, *I Thought About You* (2013, d46121a2) | 14 (14) | 3:53 (3:32 to 4:37) | 133 (91 to 178) | -12.2 (-15.4 to -10.7) | 1/14 | 4.7 |
| modern | Avishai Cohen, *Into the Silence* (2016, 82710282) | 6 (6) | 8:46 (5:56 to 11:28) | 111 (98 to 185) | -19.5 (-24.3 to -17.5) | 4/6 | 6.8 |
| modern | Till Brönner, *Nightfall* (2018, 14648bd9) | 11 (11) | 4:41 (3:23 to 5:29) | 132 (111 to 156) | -14.7 (-17.6 to -11.4) | 6/11 | 6.0 |
**By strand** (median, middle half):

| strand | tracks | length | tempo (folded) | est. LUFS | minor keys | dynamic complexity |
|---|---|---|---|---|---|---|
| modern (default) | 134 | **5:08** (4:04 to 6:41) | 126 (111 to 143); tenths 97 and 165 | **-15.7** (-17.4 to -13.3) | 39% | **5.6** (4.7 to 6.9) |
| classic | 115 (113 with data) | 4:08 (3:06 to 5:18) | 129 (108 to 153); tenths 92 and 172 | -16.7 (-20.3 to -14.8) | 44% | 5.4 (4.7 to 6.2) |
| for comparison: the v1 vocal swing combo (the v1 jazz brief) | 181 | 4:03 (3:20 to 5:15) | 123 (106 to 143) | -13.8 (-17.2 to -11.4) | 36% | 6.1 (5.2 to 7.9) |

**Reading.**
- **Loudness.** The modern cool records are about 2 dB quieter than the vocal swing combo records (-15.7 against -13.8), with the same wide spread by album (-22.7 to -10.5): mastered by taste, not to a norm. The reissues of the classics are quieter still.
- **Length.** Modern cool tracks are about a minute longer than the vocal combo tracks. The 1949-1954 sides are about three minutes (78 rpm and 10-inch LP: *Birth of the Cool* 3:03, *Subconscious-Lee* 2:58, *Chet Baker Sings* 2:56); the LP-era records run 4-5.5 minutes.
- **Tempo.** The estimates do not show cool jazz as slower than the swing combo (126-129 against 123, same middle half), and the Weimar solos say the same (below). "Relaxed tempos" in the sources is not visible in either measurement; it may describe the feel rather than the metronome. The tempo range of this genre is therefore the swing combo's.
- **Dynamics.** Dynamic complexity 5.4-5.6, inside the range of the other acoustic jazz strands (5.2-6.1) and above the 3.3-4.8 of pop-dynamic strands of other genres [R: the v1 jazz brief "Dynamics"]: the `keep` path. The ECM records are the most dynamic (8.2-8.7).
- **Minor keys** in about two fifths of the tracks.

**Tonal balance** (`tools/refcurve.py catalogue`, dB re 1 kHz, 1/3-octave curve fitted to the medians of Essentia's Bark bands; fit residual at most 1.8 dB for the modern set and 0.9 dB for the classic set, mean 0.3-0.4 dB):

| band (Hz) | 31.5 | 40 | 50 | 63 | 80 | 100 | 125 | 160 | 200 | 250 | 315 | 400 | 500 | 630 | 800 | 1k | 1.25k | 1.6k | 2k | 2.5k | 3.15k | 4k | 5k | 6.3k | 8k | 10k | 12.5k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `jazz_cool_modern` (13 albums, 134 tracks, 1990-2018) | -16.5 | -10 | -4 | +1 | +3 | +2.5 | +0.5 | -1 | 0 | +1.5 | +3 | +3 | +3 | +2.5 | +1 | 0 | -1 | -2.5 | -5 | -8 | -11.5 | -14 | -17 | -19 | -20 | -20.5 | -22 | -26 |
| `jazz_cool_classic` (13 albums, 113 tracks, recorded 1949-1963) | -20.5 | -13.5 | -7.5 | -2 | +1 | +1.5 | 0 | -1.5 | -1 | +0.5 | +2.5 | +3.5 | +3.5 | +2.5 | +1.5 | 0 | -2 | -3.5 | -5 | -7.5 | -10 | -12 | -15 | -18.5 | -21 | -24.5 | -29 | -35 |
| `jazz_combo` (v1: 14 vocal combo albums, 172 tracks, 2013-2021) | -21 | -14 | -7 | -1 | +2 | +2.5 | +1 | -0.5 | -0.5 | +0.5 | +1.5 | +1.5 | +1.5 | +1.5 | +1 | 0 | -2 | -3.5 | -5 | -7 | -9 | -12.5 | -15 | -15.5 | -15 | -16.5 | -20 | -24.5 |

- **The modern cool curve is darker than the vocal combo's**: 1.5-2.5 dB less at 3-5 kHz and **3.5-5 dB less at 6.3-10 kHz**. It has 1.5 dB more at 315-500 Hz (the horns' body) and 1-3 dB more at 50-80 Hz.
- **The classic curve** has the same midrange and loses the extremes: 3-4 dB less below 63 Hz, and a top that falls away above 8 kHz (4 dB less at 10 kHz, 9 dB less at 16 kHz than the modern cool curve). At 4-5 kHz it is 2 dB brighter than the modern one: a forward upper midrange.
- **No existing target fits**: `jazz_combo` would ask a cool record for 4-5 dB more cymbal air than its records have.
- The two curves are in `engine/targets.json` (added 2026-12-01 by the engineering pass; rebuilt from the committed lists they match this table band for band). `python3 tools/catalogue_stats.py targets` prints the commands that build them from the committed lists.

### Mastering per strand

AcousticBrainz has no true peak, LRA or stereo data. The values below are the measured loudness and tonal balance plus the sourced practice carried from v1.

| `strand` | Target | LUFS | TP | Dynamics | How loudness is reached | Mono point, width, top | Label |
|---|---|---|---|---|---|---|---|
| `null` (default, modern) | **`jazz_cool_modern`** | **-16** | -1 | `keep` (no multiband, light glue, no clipper; a true-peak limiter only) | barely: 1.1-2:1 bus glue, a limiter catching peaks | mono below 80 Hz; the width of a room; a dark, natural top, no air boost | measured curve and loudness; Senior, White for the practice [S, v1]; -16 is the median rounded; `eq` 0.4, `translate` 0.2 and the mono point are v1's hand-tuned values |
| `classic` | `jazz_cool_classic` | -17 | -1 | `keep` | none | narrower: the period's records were mono or hard-panned; a rolled-off top | measured on reissues; width hand-tuned |

Why these choices:
- **-16 LUFS** is the measured median of the modern set (-15.7) rounded. Streaming normalises to -14 (Spotify, YouTube), -16 (Apple) and -15 (Deezer) [R: the v1 mastering guide]: a -16 master is played at its own level on Apple and is at most turned up 1-2 dB elsewhere where the peaks allow. v1 chose -14 for the vocal combo because *its* median was -13.8; the same reasoning gives -16 here. None of these levels has been tested in the engine.
- **`dynamics: keep`**, as for every acoustic jazz strand in v1 [R: the v1 jazz brief "Mastering per strand"].
- Guidance on the web puts jazz masters at -14 to -20 LUFS; iZotope notes some jazz CDs reach -9 [S, v1].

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

**Reading.**
- Cool solos are **sparser** than bebop solos (3.7 against 5.1 notes per second; 1.33 against 1.71 notes per beat) and **shorter** than hard bop solos (67 s and 2 choruses against 101 s and 3).
- Cool trumpet solos sit about a third **lower** than bebop trumpet solos. The saxophones show no such difference.
- Cool solos are **not slower in tempo**: the tempo spread is the same as bebop's and swing's.
- The swing ratio does not separate cool from bebop with this method.
- Post-bop solos use a wider span (32-36 semitones against 25-28) and are denser than cool solos; solos in a funk feel are played with straight eighths (1.01).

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

The content of the v1 jazz brief "Harmony: keeping the chords and re-voicing them" is carried whole into [harmony.md](harmony.md) "Keeping the chords and re-voicing them". Its sources: Levine 1995, chapters on chord voicing and reharmonisation [S]; where the line between "keeping" and "changing" is drawn is v1's judgement [H].

### Form and arrangement

v1's table for a vocal head arrangement (the v1 jazz brief "Form and arrangement"), kept here because [form.md](form.md) builds on it:

| Section | Length | What happens | Source |
|---|---|---|---|
| Intro | 4-8 bars, or a rubato verse | a chordal instrument alone plays the last 4 bars of the song or a ii-V vamp; or the lead states the first lines rubato, then the band counts off | [S] Berliner; [H] the bar count |
| Head (first time) | the whole song once | the lead plays the melody close to the written one; drums on brushes, bass in two, comping soft; from the second A or the bridge the bass walks and the brushes swing harder | [S] Riley; Wikipedia "Walking bass" |
| Solo choruses | 1-2 choruses | a soloist over the changes; the drums go to sticks on the ride, the bass walks | [S] Berliner |
| Trading fours (optional) | one chorus | the soloist and the drums alternate 4-bar phrases | [S] Wikipedia "Trading (jazz)" |
| Last head ("out chorus") | the song's last statement | the lead returns with more freedom (paraphrase, held notes, a key change only if the song bears it); ensemble kicks; optionally a shout section (the loudest point) | [S] Rayburn Wright 1982 |
| Tag ending | the last 2-4 bars three times, or a turnaround vamp, then a held final chord (6/9 or maj7, the drums on a soft cymbal roll) | | [S] Berliner; [H] |

Rate of change: something changes **every chorus** (texture, the drummer's tools, the bass feel, who leads). Inside a chorus, the comping answers the lead phrase by phrase. Arithmetic: at 140 bpm a 32-bar chorus lasts 55 s, so head, two solo choruses, an 8-bar interlude, out head, intro and ending come to about 4:15 [hand-tuned arithmetic]. Use a second soloist or an ensemble passage for a longer track.

What cool jazz changes in this plan is in [form.md](form.md): the written sections, the shorter solos, no shout.

### Bleeding edge and current practice: a checklist

v1's checklist (the v1 jazz brief, written for 2024-2026 vocal swing records), with what holds for this genre:
- [ ] **Recorded live in one room**, edits only between takes; no tuning or quantising audible [S: the records' notes and press]. Holds.
- [ ] **A small group**; here a quartet to an octet, with or without a chordal instrument.
- [ ] **The classic idioms played straight**, not modernised: no hip-hop drums or trap hats (v1 calls that "strand E or jazz-hop, a different genre"). Holds.
- [ ] **Swing by player**: ride about 2.2:1 at medium tempo, the lead about 1.5:1 with downbeats 25-30 ms late, the hi-hat early. Holds.
- [ ] **Brushes for the first head, sticks for the solos**: the drummer's dynamics are the arrangement's dynamics. Holds.
- [ ] **Bass in two, then walking.** Holds.
- [ ] **A solo over one chorus**; here also a written ensemble passage.
- [ ] **A written ending** (v1: a tag ending and a held final chord).
- [ ] **Mastered for dynamics**; here at about -16 LUFS, -1 dBTP; no clipper.
- [ ] **A natural, close, modern top**: brighter and closer than the 1950s records (iZotope), with no pop "air" shelf; darker than the vocal combo records (measured above).

Nothing in this research covers what is newest in cool-idiom records of 2023-2026: AcousticBrainz ends in 2022 and no source on current practice in this idiom was read. Marked as an open issue in the [README](README.md).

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
- Wikipedia, "Cool jazz": https://en.wikipedia.org/wiki/Cool_jazz ; "Birth of the Cool": https://en.wikipedia.org/wiki/Birth_of_the_Cool ; "West Coast jazz": https://en.wikipedia.org/wiki/West_Coast_jazz ; "Gerry Mulligan": https://en.wikipedia.org/wiki/Gerry_Mulligan
- Carnegie Hall, Timeline of African American Music, "Cool Jazz": https://timeline.carnegiehall.org/genres/cool-jazz
- Columbia University, Jazz Glossary, "cool jazz": https://ccnmtl.columbia.edu/projects/jazzglossary/c/cool_jazz.html (read through a summarising fetch; the key phrase quoted is "moderate volume, quiet rhythm sections, low vibrato")
- The Weimar Jazz Database, version 2.1 (Jazzomat Research Project; Open Database License): https://jazzomat.hfm-weimar.de/dbformat/dbcontent.html ; the database file: https://jazzomat.hfm-weimar.de/download/downloads/wjazzd.db
- MusicBrainz (CC0 metadata) and AcousticBrainz (CC0 low-level data), via `tools/catalogue_stats.py` and `tools/refcurve.py`; lists in `data/catalogue_references.json` (`albums.jazz_cool`).

**Carried from the v1 jazz brief (its sources; not re-opened in this session)**
- Timing and swing: Friberg & Sundström (2002), *Music Perception* 19(3), 333-349, doi:10.1525/mp.2002.19.3.333; Honing & de Haas (2008), *Music Perception* 25(5), 471-476; Nelias, Sturm, Albrecht, Hagmayer & Geisel (2022), *Communications Physics* 5, 237, doi:10.1038/s42005-022-00995-z; Corcoran & Frieler (2021), *Music Perception* 38(4), 372-385; Hofmann, Wesolowski & Goebl (2017), *Journal of New Music Research* 46(4), 329-341 (PMC5706983); Butterfield (2010), *Music Perception* 27(3), 157-176; Kilchenmann & Senn (2015), *Frontiers in Psychology* 6, 1232; Collier & Collier (1996, 2002); Benadon (2006), *Ethnomusicology* 50(1), 73-98; Ashley (2002), *Music Perception* 19(3), 311-332.
- Practice: Riley, *The Art of Bop Drumming* (1994); Thigpen, *The Sound of Brushes* (1981); Levine, *The Jazz Theory Book* (1995); Berliner, *Thinking in Jazz* (1994); Rayburn Wright, *Inside the Score* (1982); Wikipedia "Swing (jazz performance style)", "Walking bass", "Comping (jazz)", "Trading (jazz)", "Head arrangement", "Freddie Green", "Bebop", "Hard bop".
- Mixing and mastering: Senior, Mix Rescue: jazz trio, *Sound On Sound* (2008); White, Mix Rescue: The Yavuz Akyazici Project, *Sound On Sound* (May 2019); iZotope, "9 tips for mixing jazz"; Gerdes & Siedenburg (2023) via docs/voice/GENERAL.md; streaming normalisation as in the v1 mastering guide.

**Books cited from prior knowledge, not re-opened [B]:** Nestico, *The Complete Arranger*; Dobbins, *Jazz Arranging and Composing: A Linear Approach*; Adler, *The Study of Orchestration*; Gioia, *West Coast Jazz* (quoted only through Wikipedia).

**Not verified:** the late-vibrato and scoop descriptions (pedagogy, not measured, as in v1); the finding of Corcoran & Frieler 2021 beyond what v1 states; every [B] item.

## Sources

The step configs and reviewer docs cite sources by evidence label and id (for example `[V S3]`); this table resolves the ids for this genre. Labels as in docs/steps/README.md.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

| Id | Label | What it stands for (as cited in the step configs) |
|---|---|---|
| S1 | R | catalogue estimates 126-129 (middle half 108-153, unreliable on swing) |
| S2 | R | 54 cool solos in the Weimar Jazz Database: median 174, middle half 139-226, five under 100 |
| S3 | V | Carnegie Hall "Cool Jazz" |
| S4 | R | the v1 reference notes, "Reading" / the v1 reference notes "Form and arrangement" / the v1 reference notes / the v1 reference notes "Measured on the Weimar Jazz Database" / "something changes every chorus" / the v1 reference notes, "use a second solo chorus or trading fours for a longer track" / Friberg & Sundström 2002 (up to about 3.5:1 at slow tempi) / the v1 reference notes "Per player" / the v1 reference notes "Ghost notes" / the v1 reference notes "Per player", "Nearest wrong sounds" / Riley 1994 (feathering; hi-hat on 2 and 4), and "a snare backbeat on 2 and 4 is rock or shuffle, not swing" / the v1 reference notes "Bleeding edge and current practice" / the v1 reference notes "Fills, kicks and trading" / Rayburn Wright 1982 / the v1 reference notes "Ballads", "Up-tempo" / the v1 reference notes "Harmony", from Levine 1995 / the v1 reference notes "Harmony" (Levine 1995) / the v1 reference notes "Harmony" / the v1 reference notes "Mixing" / the v1 reference notes "Tonal balance" / loudness is reached "barely" (Senior 2008; White 2019) / the v1 reference notes "Voice mode" / the v1 reference notes, from Senior 2008 / the v1 reference notes "Glue" / the v1 reference notes, Senior and White / the v1 reference notes "Low end and top end" / the v1 reference notes "Mastering per strand", strand D / the v1 reference notes "EQ map", with its sources per row / the v1 reference notes "How loudness is reached", "Glue" / White 2019 (2:1, "only to catch occasional peaks") / the v1 reference notes "Characteristic imperfection" / "the kick is barely there" / the v1 reference notes "Mixing", time alignment / "do not 'fix' the hi-hat's early placement" / White 2019 / the v1 reference notes "EQ map" / the v1 reference notes "Nearest wrong sounds" / the v1 reference notes "Why one comper" (Levine) / the v1 reference notes "Per player", "Ghost notes" / the v1 reference notes "Per player", from Wikipedia "Walking bass" / the v1 reference notes "Placement around the beat" / the bass within about 2 ms of the ride (Hofmann et al. 2017) / the v1 reference notes "Why one comper" / the v1 reference notes "Voice mode", late vibrato: pedagogy, not measured / the v1 reference notes "The swing feel in numbers" / the v1 reference notes "Ballads" / paraphrase moves the tune in time more than in pitch (Berliner) / the v1 reference notes, the recipe / soloists under about 1.5-1.6:1 with late downbeats and on-time offbeats (Friberg & Sundström 2002; Nelias et al. 2022; Corcoran & Frieler 2021) / measured on 54 cool solos: median 3.7, middle half 3.1-5.0, lowest tenth about 2.5 / Berliner 1994 |
| S5 | R | ORCHESTRATION.md standing rule 20 / ORCHESTRATION.md standing rule 13 (no cover of a quoted piece) |
| S6 | R | the v1 lessons log 021 / the v1 lessons log / the v1 lessons log "The top end is where synthesized noise gives itself away" / the v1 lessons log, session 021 / "a solo on a song stays on the song" / the v1 lessons log 021 (subtone) |
| S7 | I | from the sources' own descriptions ("subdued", "rhythmic restraint", "concert hall") and the v1 lessons log "Each genre has its own trap" |
| S8 | V | Carnegie Hall / Carnegie Hall: middle registers, soft tone |
| S9 | V | Wikipedia "Birth of the Cool" / Wikipedia "Birth of the Cool" ("Move") / "Budo" bookends its solos like a bebop head arrangement / Wikipedia "Birth of the Cool", on "Move" / horn voices blended "like a choir" |
| S10 | V | Wikipedia "West Coast jazz" |
| S11 | R | producer-workflow.md 8 / the single-horn quartet "through feel alone" is the caveat / producer-workflow.md 3 and 6, "in jazz, folk and chamber it is not separate" / producer-workflow.md 6 / producer-workflow.md 8, "Modal" is a Harmony config / producer-workflow.md 5, counter-melodies "into its gaps" / producer-workflow.md 5 |
| S12 | R | arrangement and counterpoint are the genre's identity [V: the sources in [workflow.md](workflow.md)] |
| S13 | R | [workflow.md](workflow.md) |
| S14 | V | Columbia Jazz Glossary / "moderate volume" / "quiet rhythm sections" |
| S15 | R | measured (the v1 reference notes) / measured, see master.md |
| S16 | V | Wikipedia "Cool jazz" / "formal arrangements" / Wikipedia "Cool jazz", "Birth of the Cool" / Chico Hamilton's "subtle rhythmic control" in a chamber-like group / Wikipedia "Cool jazz" (Konitz / Wikipedia "Cool jazz" (linear improvisation |
| S17 | V | "Birth of the Cool" / "Budo" bookends its solos / horns blended "like a choir" / Gioia's description of the nonet blending horn voices "like a choir" rather than pitting them against each other / "Birth of the Cool" (unison harmonies) |
| S18 | B | Berliner / Berliner 1994 |
| S19 | V | "moderate volume" |
| S20 | R | the v1 production guide 4c ([docs/steps/SOURCES.md](../../steps/SOURCES.md) S23, "Production research" 4c) / the v1 production guide section 5, item 4 (a borrowed curve is labelled a stop-gap) / the v1 production guide 2, point 7 |
| S21 | B | Owsinski |
| S22 | V | "West Coast jazz" |
| S23 | V | Wikipedia "Gerry Mulligan" |
| S24 | B | Nestico |
| S25 | R | Weimar measurement |
| S26 | R | the v1 reference notes "The swing feel in numbers", with the studies / the v1 reference notes "EQ map", "Mixing" |
| S27 | R | Honing & de Haas 2008 (levels off near 2.2:1 below about 170) / Honing & de Haas: the short note stays near 100 ms |
| S28 | B | Friberg & Sundström |
| S29 | R | drummers control the ratio "to the millisecond" (Honing & de Haas) and discrepancies over 20-30 ms are rejected |
| S30 | R | Riley 1994 |
| S31 | I | `groove.syncopation_index` is `"off"` in this genre's checks |
| S32 | R | Riley via the v1 reference notes |
| S33 | B | Levine 1995 / Levine / Levine 1995, "available tensions" / Levine 1995 via the v1 reference notes |
| S34 | B | Wikipedia "Contrafact" |
| S35 | R | the boundary is hand-tuned in v1 |
| S36 | B | Adler |
| S37 | R | control-run1-analysis.md 7, Harmony row |
| S38 | R | workflow.md |
| S39 | R | built 2026-12-01 with `tools/refcurve.py catalogue` from `data/catalogue_references.json`, the commands `python3 tools/catalogue_stats.py targets` prints; they reproduce the tables in the v1 reference notes band for band |
| S40 | R | the v1 mastering guide / the v1 mastering guide "dynamics" / the v1 mastering guide "Stereo width" for the scale |
| S41 | R | v1 jazz setting |
| S42 | R | no PLR is measurable from the catalogue data |
| S43 | R | the v1 jazz brief "Dynamics" |
| S44 | R | AcousticBrainz has no LRA |
| S45 | R | v1 |
| S46 | R | Weimar Jazz Database measurement |
| S47 | M | 2026-12-01 |
| S48 | R | K-weighted, gated; converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders, +1.7 LU on the combo's sessions 022-028 [M S47]; v1 measured +1 to +3 dB for a lead *voice* from records, Gerdes & Siedenburg 2023 |
| S49 | R | iZotope via the v1 reference notes |
| S50 | V | Senior 2008 / Senior / Senior 2008 (1.1:1 plus a slow limiter) / Senior, White via the v1 reference notes |
| S51 | R | White 2019 |
| S52 | V | iZotope |
| S53 | R | Gerdes & Siedenburg via the v1 reference notes (a sung lead: +1 to +3 dB) |
| S54 | R | sessions 022-028 |
| S55 | R | "how light the moves are": the v1 sources' moves are 1-3 dB except two notches |
| S56 | B | "the kick is a feathered pulse, not a low-end source" |
| S57 | R | "Characteristic imperfection" / the players "are not quantised and not aligned" |
| S58 | R | docs/MANUAL.md "Bank instruments" |
| S59 | R | instrument-research.md section 4 |
| S60 | B | the Davis recordings of the 1950s |
| S61 | R | Levine via the v1 reference notes |
| S62 | B | Dobbins, *A Linear Approach* |
| S63 | B | species practice |
| S64 | B | Rayburn Wright 1982 / Rayburn Wright 1982 via the v1 reference notes |
| S65 | R | [V: the sources in [workflow.md](workflow.md), "Parts is written counterpoint"] |
| S66 | R | Hofmann et al. via the v1 reference notes |
| S67 | V | Benny Carter "underplayed his attacks"), "Birth of the Cool" (Mulligan on "the art of underblowing") |
| S68 | R | method and limits there |
| S69 | R | nearest wrong sounds [palette.md] |
| S70 | R | docs/steps/performance.md |
| S71 | V | Konitz) |
| S72 | R | Nelias et al. via the v1 reference notes |

### Per step config

**brief.md**: [V] Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary; Wikipedia "Birth of the Cool", "West Coast jazz". [R] the v1 reference notes; docs/v2/producer-workflow.md 8; the v1 lessons log; docs/ORCHESTRATION.md standing rule 20.

**form.md**: [V] Wikipedia "Cool jazz", "Birth of the Cool", "West Coast jazz", "Gerry Mulligan"; Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary. [B] Berliner 1994; Nestico. [R] the v1 reference notes; the v1 production guide 4c.

**groove.md**: [V] Columbia Jazz Glossary "cool jazz"; Carnegie Hall "Cool Jazz". [R] the v1 reference notes (Friberg & Sundström 2002; Honing & de Haas 2008; Hofmann, Wesolowski & Goebl 2017; Butterfield 2010; Kilchenmann & Senn 2015; Riley 1994; Thigpen 1981; Rayburn Wright 1982). [B] Witek et al. 2014 as cited in docs/steps/groove.md.

**harmony.md**: [V] Carnegie Hall "Cool Jazz"; Wikipedia "Cool jazz", "Birth of the Cool", "Gerry Mulligan" (URLs in [workflow.md](workflow.md)). [B] Levine, *The Jazz Theory Book* (1995); Berliner, *Thinking in Jazz* (1994); Adler, *The Study of Orchestration*; Wikipedia "Contrafact". [R] the v1 reference notes "Harmony"; docs/v2/producer-workflow.md 6, 8.

**holistic.md**: [R] [workflow.md](workflow.md); docs/steps/holistic.md.

**master.md**: [R] the v1 reference notes "Catalogue measurements", "Mastering per strand", "Mixing"; the v1 mastering guide "Era targets", "dynamics"; the v1 production guide section 5; the v1 jazz brief "Dynamics", "Mastering per strand".

**melody.md**: [V] Carnegie Hall "Cool Jazz"; Wikipedia "Cool jazz". [B] Berliner 1994; Levine 1995. [R] the v1 reference notes; docs/v2/producer-workflow.md 5.

**mix.md**: [R] the v1 reference notes "EQ map", "Glue", "Low end and top end", "Characteristic imperfection", "Mixing" (Senior, SOS Mix Rescue 2008; White, SOS Mix Rescue 2019; iZotope "9 tips for mixing jazz"; Gerdes & Siedenburg 2023); the v1 lessons log session 021; the v1 production guide 2; the v1 mastering guide "Stereo width".

**palette.md**: [V] Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary "cool jazz"; Wikipedia "Cool jazz", "Birth of the Cool", "West Coast jazz" (URLs in [workflow.md](workflow.md)). [R] docs/v2/instrument-research.md sections 3-5; the v1 reference notes; the v1 lessons log. [B] the recordings named.

**parts.md**: [V] Wikipedia "Birth of the Cool", "Gerry Mulligan"; Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary. [B] Dobbins, *Jazz Arranging and Composing: A Linear Approach*; Nestico, *The Complete Arranger*; Rayburn Wright, *Inside the Score* (1982); Levine 1995; Adler. [R] the v1 reference notes; the v1 lessons log session 021; docs/v2/producer-workflow.md 5.

**performance.md**: [V] Wikipedia "Cool jazz", "Birth of the Cool"; Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary. [R] the v1 reference notes (the swing studies; the Weimar measurement; the voice); the v1 lessons log session 021; docs/steps/performance.md.

### Provenance

The step configs were converted on 2026-11-30 from the v1 jazz brief (researched 2026-11-28), with a new measurement of this genre. The background above was the genre's reference file until 2026-12-01, when it and the v1 brief were folded into the step configs and this README and deleted (both in git history).
