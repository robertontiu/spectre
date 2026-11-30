# Latvian folk for trap: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The heavy step of this genre**: the folk lead's ornaments, slides and time are where the idiom lives (loop-backs: [workflow.md](workflow.md)). The trap kit's feel was set in Groove and is not touched here. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The idiom's ornaments and inflections

The list performance.general.R13 checks against: grace notes and short slides, sparingly; on the kokle damped strums and struck low strings; on the taure a climb through the natural harmonics; on a drone a change of colour (the sung drone moves between vowels, "ē" to "ā" or "ī" to "o": on an instrument a slow tone change); a sharp, intense attack for the drone and the half part [R: reference.md "Per region" (drone vowel and timbre; the half part), "What session 006 learned", "The shared core" (kokle technique)]; the recited style is speech-like and syllabic [R: reference.md "The dimensions"].

## Free-rhythm forms

The tradition's free forms: the soloist's sections of recited songs (strict, loose or free metre: senza metro). A section in one of them is marked `rubato` in this layer (and `free` in the form): it sits over a drone or a held chord, the kit rests or holds, and the grid returns at a marked bar [R: reference.md]. Free timing is written as timing offsets and tempo ramps, not as a different metre.

## Lead modes (V2 section 9)

| Mode | What changes here |
|---|---|
| `instrument` (default) | The call goes to the lead (kokle, stabule, dūdas chanter), the repeat to a second instrument or the lead's lower octave, the drone to the dūdas, the kokle's low strings or a held tone. The half part becomes a high, penetrating instrument entering late in the phrase. v1 used the wordless `choir` and `vox2` for the drone and the group: whether those count as instruments or as voices under V2 section 9 is open ([README.md](README.md) "Open issues"); until decided they are used only when the prompt asks for voices. |
| `vocal_ready` | No lead. The guide melody is the caller's line in trochaic eight-syllable couplets, each repeatable; the repeat and the drone stay instrumental, low and out of 300 Hz-3 kHz. |
| `voice` (experimental, only if the prompt asks) | **No voicebank sings Latvian**, and no language profile exists in docs/voice/languages/. Words cannot be sung; the drone as a sung vowel is possible on `vox2` (vowel changes) and `choir`. No hard, penetrating high folk voice exists for the half part or the caller. The Lotte V voices forbid political use, which a "revolution" brief may touch. |

Source: [R: reference.md "Per region", "Current practice", "Missing for this tradition"; docs/voice/VOICES.md].

## Rules

- **performance.latvian.R1** [tool] Ornament density on the lead lies in the genre's band: 0-20% of lead notes; at most 2 of one kind in a row. *Check:* `performance.ornament_density`. *Source:* [R: reference.md "Per region" (drone vowel and timbre; the half part), "What session 006 learned", "The shared core" (kokle technique)]; the recited style is speech-like and syllabic [R: reference.md "The dimensions"]; the old layer is syllabic and restrained; hand-tuned; warn.
- **performance.latvian.R2** [tool] The folk lead is played, not gridded: its onset deviations have an SD of 4-25 ms or a declared constant placement of 5-30 ms behind the beat, no single unmarked onset beyond 60 ms, and where they vary they are structured (lag-1 autocorrelation at least 0.2). Notes inside a `rubato` section are exempt from the 60 ms limit. Voices the palette puts in a declared machine world are exempt. *Check:* `performance.timing_feel`. *Source:* shared defaults [R: docs/steps/performance.md]; human parts 20-30 ms behind the beat read as alive against a grid [R: LESSONS.md sessions 005, 008]; the rubato exemption follows the room rule "a given that sets off a check carries its exemption" [R: docs/steps/README.md].
- **performance.latvian.R3** [tool] Wind leads breathe (at most 10 s of continuous sound, gaps of at least 250 ms), except bag and wheel instruments: the dūdas (bagpipe) sounds continuously, and so does a drone. *Check:* `performance.breath`, with the exemption per instrument. *Source:* shared defaults, hand-tuned; the exemption is from how the instruments work [I].
- **performance.latvian.R4** [judge] A free-rhythm section is marked and bounded: it is marked `rubato`, it sits over a drone or held chord, and the bar where the grid returns is marked; outside marked sections the lead keeps to the locked tempo. *Source:* [R: reference.md, the free forms named above]; performance.general.R2 [R].
- **performance.latvian.R5** [judge] In `voice` mode the licence and language limits hold: no words in Latvian (no voicebank, no profile): wordless only; no words at all on a Lotte V voice if the brief's subject is political; the ledger names the voice and its credit line. In `instrument` and `vocal_ready` mode no sung voice sounds. *Source:* [R: reference.md "Per region", "Current practice", "Missing for this tradition"; docs/voice/VOICES.md]; V2 section 9 [R].
- **performance.latvian.R6** [guide] Strike the kokle; do not let it ripple. *Source:* [R: reference.md "What session 006 learned"].
- **performance.latvian.R7** [guide] Keep the communal sound from turning cosy: a dark register, a plain tone, little vibrato. *Source:* [R: LESSONS.md "Revolution doesn't have to be an attack (006)"].
- **performance.latvian.R8** [guide] The half part is "performed powerfully, at a slow tempo": give its instrument weight and time, not agility. *Source:* [R: reference.md "Per region", Latgale].
- **performance.latvian.R9** [guide] Placement and dynamics first, ornaments last; an ornament marks a note that matters (a phrase goal, a long note, a cadence), which is where the tradition puts it too. *Source:* performance.general.R19 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: an ornament band, played timing with a rubato exemption, breath for breathing instruments, bounded free sections, the voice limits. Free: which notes are ornamented and how, the phrasing, the dynamics, every timing choice inside the bounds. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| performance.general.R6 | 0-20% of lead notes; at most 2 of one kind in a row | the old layer is syllabic and restrained; hand-tuned |
| performance.general.R8 | 98% in composed sections (shared default); a given tune 100% | shared default |
| performance.general.R5 | vibrato, where used, 4.5-7 Hz with a delayed onset (the v1 wind and fiddle models use 4.6-5.8 Hz); a straight tone is in the idiom, and a long note may move by level or tone instead | engine/instruments.py (v1 values) [R]; reference.md [R] |
| performance.general.R13 | the ornament list above is the genre's list | as cited above |
| performance.general.R7 | lead loudness span at least 4 LU (shared default) | hand-tuned (shared) |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ornament_density` | ornamented lead notes over lead notes; longest run of one kind | 0-20% of lead notes; at most 2 of one kind in a row; warn | the old layer is syllabic and restrained; hand-tuned | R1 |
| `performance.timing_feel` | lead onsets minus nominal: SD, maximum, lag-1 autocorrelation; `rubato` notes exempt from the maximum | SD 4-25 ms or placement 5-30 ms late; maximum 60 ms; autocorrelation at least 0.2; error | shared defaults; LESSONS.md 005, 008 | R2 |
| `performance.breath` | longest continuous sound for wind leads; bag and wheel instruments exempt | at most 10 s; gap at least 250 ms; error | hand-tuned (shared) | R3 |
| `performance.melody_intact` | performed lead, ornaments stripped, against the melody layer | 98% in composed sections (shared default); a given tune 100%; error | V2 section 5; reference.md | performance.general.R8 |

## Sources

- [R] docs/LATVIAN.md in [reference.md](reference.md); docs/voice/VOICES.md; docs/LESSONS.md sessions 004-006, 008, 021; engine/instruments.py (vibrato values of the v1 wind and fiddle models).
