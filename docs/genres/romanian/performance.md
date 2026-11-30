# Romanian folk for trap: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The heavy step of this genre**: the folk lead's ornaments, slides and time are where the idiom lives (loop-backs: [workflow.md](workflow.md)). The trap kit's feel was set in Groove and is not touched here. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The idiom's ornaments and inflections

The list performance.general.R13 checks against: mordents, trills, glissandi and slides, grace notes; turns and slides falling to the tonic; the doina cascade (a held note, a cascade of ornaments, a fall); "knots" (noduri: throat sobs, as in the doina cu noduri and hore cu noduri) and the hăulit (the melody broken by vibrating cries high up) as short breaks in the tone; on pipes a sharp tonguing for dance tunes; on the violin glides between notes, a gritty edge, a bow dug in [R: reference.md "The shared core" (ornament is "an integral part of melodic development"), "Scales and modes", "Regions" (Oltenia, Maramureș), "Scenes and eras"].

## Free-rhythm forms

The tradition's free forms: doina (every region has one under a local name: hore lungă, cântec lung, de codru), taxîm. A section in one of them is marked `rubato` in this layer (and `free` in the form): it sits over a drone or a held chord, the kit rests or holds, and the grid returns at a marked bar [R: reference.md]. Free timing is written as timing offsets and tempo ramps, not as a different metre.

## Lead modes (V2 section 9)

| Mode | What changes here |
|---|---|
| `instrument` (default) | The violin, nai, pipe or reed plays the tune with the ornaments above. A doina is an instrumental form in its own right (flutes, violin); the "Bride's sorrow" is played on violin or trumpet. Shouted couplets become a rhythmic layer in Parts. |
| `vocal_ready` | No lead. The guide melody leaves the vocal range clear and follows eight-syllable lines where shouts or couplets are meant; stress and vowel rules for the later singer are in docs/voice/languages/ro.md. |
| `voice` (experimental, only if the prompt asks) | Romanian words may be sung with `hanami-ro` (Hanami steered into Romanian by a phoneme mapping: approved by the owner by ear on 2026-11-26 as "good enough", with a foreign accent and approximate ă and î). **Never in a track with a political subject** (Lotte V's terms; no sung voice exists for political Romanian content: use the wordless `vox`/`vox2` or none). A male Romanian voice was tried and abandoned in session 021. The language profile docs/voice/languages/ro.md and docs/voice/ plug in here. The mahala and manele vocal styles (developed melisma; a free-rhythm melismatic introduction) are documented and have no fitting voice. |

Source: [R: reference.md "Regions", "Current practice"; docs/voice/languages/ro.md; docs/voice/VOICES.md; LESSONS.md session 021].

## Rules

- **performance.romanian.R1** [tool] Ornament density on the lead lies in the genre's band: 15-50% of lead notes; at most 4 of one kind in a row; no limit inside a section marked `rubato`. *Check:* `performance.ornament_density`. *Source:* [R: reference.md "The shared core" (ornament is "an integral part of melodic development"), "Scales and modes", "Regions" (Oltenia, Maramureș), "Scenes and eras"]; ornament is the melody here, so the floor is above zero; the numbers are hand-tuned; warn.
- **performance.romanian.R2** [tool] The folk lead is played, not gridded: its onset deviations have an SD of 4-25 ms or a declared constant placement of 5-30 ms behind the beat, no single unmarked onset beyond 60 ms, and where they vary they are structured (lag-1 autocorrelation at least 0.2). Notes inside a `rubato` section are exempt from the 60 ms limit. Voices the palette puts in a declared machine world are exempt. *Check:* `performance.timing_feel`. *Source:* shared defaults [R: docs/steps/performance.md]; human parts 20-30 ms behind the beat read as alive against a grid [R: LESSONS.md sessions 005, 008]; the rubato exemption follows the room rule "a given that sets off a check carries its exemption" [R: docs/steps/README.md].
- **performance.romanian.R3** [tool] Wind leads breathe (at most 10 s of continuous sound, gaps of at least 250 ms), except bag and wheel instruments: the cimpoi (and its stand-in `dudas`) sounds continuously. *Check:* `performance.breath`, with the exemption per instrument. *Source:* shared defaults, hand-tuned; the exemption is from how the instruments work [I].
- **performance.romanian.R4** [judge] A free-rhythm section is marked and bounded: it is marked `rubato`, it sits over a drone or held chord, and the bar where the grid returns is marked; outside marked sections the lead keeps to the locked tempo. *Source:* [R: reference.md, the free forms named above]; performance.general.R2 [R].
- **performance.romanian.R5** [judge] In `voice` mode the licence and language limits hold: Romanian words: only `hanami-ro` (or `lang: ro` on a Hanami voice); no words at all on a Lotte V voice if the brief's subject is political or the anthem is quoted; the ledger names the voice and its credit line. In `instrument` and `vocal_ready` mode no sung voice sounds. *Source:* [R: reference.md "Regions", "Current practice"; docs/voice/languages/ro.md; docs/voice/VOICES.md; LESSONS.md session 021]; V2 section 9 [R].
- **performance.romanian.R6** [guide] Decide the story with the bow: dancing and bright reads as a wedding; dug in, sawing, long notes read as work. *Source:* [R: LESSONS.md "The same instrument can tell opposite stories (004)"].
- **performance.romanian.R7** [guide] Let a second instrument play the tune a little differently instead of doubling it exactly. *Source:* [R: reference.md "The shared core", Heterophony].
- **performance.romanian.R8** [guide] Lăutar timing leans and recovers: micro-rhythmic deviation with a shape, never jitter. *Source:* [R: reference.md "Regions", Muntenia]; performance.general.R18 [R].
- **performance.romanian.R9** [guide] Placement and dynamics first, ornaments last; an ornament marks a note that matters (a phrase goal, a long note, a cadence), which is where the tradition puts it too. *Source:* performance.general.R19 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: an ornament band, played timing with a rubato exemption, breath for breathing instruments, bounded free sections, the voice limits. Free: which notes are ornamented and how, the phrasing, the dynamics, every timing choice inside the bounds. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| performance.general.R6 | 15-50% of lead notes; at most 4 of one kind in a row; no limit inside a section marked `rubato` | ornament is the melody here, so the floor is above zero; the numbers are hand-tuned |
| performance.general.R8 | 95% in composed sections (lowered from 98%): the tune is re-made in performance and variation is the form; a given tune stays at 100% | reference.md (shared core) [R]; hand-tuned |
| performance.general.R5 | vibrato, where used, 4.5-7 Hz with a delayed onset (the v1 wind and fiddle models use 4.6-5.8 Hz); a straight tone is in the idiom, and a long note may move by level or tone instead | engine/instruments.py (v1 values) [R]; reference.md [R] |
| performance.general.R13 | the ornament list above is the genre's list | as cited above |
| performance.general.R7 | lead loudness span at least 4 LU (shared default) | hand-tuned (shared) |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ornament_density` | ornamented lead notes over lead notes; longest run of one kind | 15-50% of lead notes; at most 4 of one kind in a row; no limit inside a section marked `rubato`; warn | ornament is the melody here, so the floor is above zero; the numbers are hand-tuned | R1 |
| `performance.timing_feel` | lead onsets minus nominal: SD, maximum, lag-1 autocorrelation; `rubato` notes exempt from the maximum | SD 4-25 ms or placement 5-30 ms late; maximum 60 ms; autocorrelation at least 0.2; error | shared defaults; LESSONS.md 005, 008 | R2 |
| `performance.breath` | longest continuous sound for wind leads; bag and wheel instruments exempt | at most 10 s; gap at least 250 ms; error | hand-tuned (shared) | R3 |
| `performance.melody_intact` | performed lead, ornaments stripped, against the melody layer | 95% in composed sections (lowered from 98%): the tune is re-made in performance and variation is the form; a given tune stays at 100%; error | V2 section 5; reference.md | performance.general.R8 |

## Sources

- [R] docs/ROMANIAN.md in [reference.md](reference.md); docs/voice/VOICES.md, docs/voice/languages/ro.md; docs/LESSONS.md sessions 004-006, 008, 021; engine/instruments.py (vibrato values of the v1 wind and fiddle models).
