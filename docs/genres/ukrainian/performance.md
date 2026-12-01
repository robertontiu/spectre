# Ukrainian folk for trap: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The heavy step of this genre**: the folk lead's ornaments, slides and time are where the idiom lives (loop-backs: [workflow.md](workflow.md)). The trap kit's feel was set in Groove and is not touched here. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The idiom's ornaments and inflections

The list performance.general.R13 checks against: a glissando at the end of a stanza (the "gu" call of the spring songs; the Carpathian falling glissando); descending lines with small slides (the sources describe microtonal descents); an ornamented cadence at the end of each section of a duma; the zaplachka's falling exclamation; a long hold on the last stressed note with the last note cut short; yodel-like calls (hoekannia); in unison playing, slightly different ornament figures per player [R: reference.md "Per region" (Polissia, Podillia, Carpathians), "Kobzar and lirnyk tradition", "The shared core" (endings held: sourced for Polissia only)].

## Free-rhythm forms

The tradition's free forms: duma, lament (holosinnia), solo parlando rubato of the Carpathians. A section in one of them is marked `rubato` in this layer (and `free` in the form): it sits over a drone or a held chord, the kit rests or holds, and the grid returns at a marked bar [R: reference.md]. Free timing is written as timing offsets and tempo ramps, not as a different metre.

## Lead modes (V2 section 9)

| Mode | What changes here |
|---|---|
| `instrument` (default) | The sopilka or violin carries what v1 gave to the "white voice": a straight tone (no vibrato, or very little), loud, forward, in the instrument's strong register; the "thin voice" an octave above becomes a second instrument an octave up. Calls and glissandi stay as ornaments. A wordless `vox2` or `choir` line (calls, the group) is an instrument (`vox: "instrument"`, owner decision 2026-12-01), allowed but never the lead. |
| `vocal_ready` | No lead. The guide melody sits where the tradition's upper voice sits (the top of the chest register, a4-b4 for women, is the documented solo upper line), follows the syllable counts of the named genre, and leaves 300 Hz-3 kHz open. |
| `voice` (experimental, only if the prompt asks) | **No voicebank sings Ukrainian**, and no language profile exists in docs/voice/languages/. Words cannot be sung; a wordless line is possible on `vox2` (pressed: `rd` near 0.3, vibrato 0, "ee" and "ah" vowels, glides for calls) with `choir` for the group. No hard, shouting or "white" voice of either sex exists, and no male bass for Cossack songs. The Lotte V voices forbid political use: not for words in a statement track without the owner's decision. |

Source: [R: reference.md "Instruments" (white voice), "The shared core", "Per region" (Middle Dnipro), "Current practice", "Missing for this tradition"; docs/voice/VOICES.md].

## Rules

- **performance.ukrainian.R1** [tool] Ornament density on the lead lies in the genre's band: 10-40% of lead notes; at most 3 of one kind in a row; no limit inside a section marked `rubato`. *Check:* `performance.ornament_density`. *Source:* [R: reference.md "Per region" (Polissia, Podillia, Carpathians), "Kobzar and lirnyk tradition", "The shared core" (endings held: sourced for Polissia only)]; hand-tuned from the descriptions; no count exists in the sources; warn.
- **performance.ukrainian.R2** [tool] The folk lead is played, not gridded: its onset deviations have an SD of 4-25 ms or a declared constant placement of 5-30 ms behind the beat, no single unmarked onset beyond 60 ms, and where they vary they are structured (lag-1 autocorrelation at least 0.2). Notes inside a `rubato` section are exempt from the 60 ms limit. Voices the palette puts in a declared machine world are exempt. *Check:* `performance.timing_feel`. *Source:* shared defaults [R: docs/steps/performance.md]; human parts 20-30 ms behind the beat read as alive against a grid [R: LESSONS.md sessions 005, 008]; the rubato exemption follows the room rule "a given that sets off a check carries its exemption" [R: docs/steps/README.md].
- **performance.ukrainian.R3** [tool] Wind leads breathe (at most 10 s of continuous sound, gaps of at least 250 ms), except bag and wheel instruments: the lira (hurdy-gurdy) and the duda (bagpipe) sound continuously. *Check:* `performance.breath`, with the exemption per instrument. *Source:* shared defaults, hand-tuned; the exemption is from how the instruments work [I].
- **performance.ukrainian.R4** [judge] A free-rhythm section is marked and bounded: it is marked `rubato`, it sits over a drone or held chord, and the bar where the grid returns is marked; outside marked sections the lead keeps to the locked tempo. *Source:* [R: reference.md, the free forms named above]; performance.general.R2 [R].
- **performance.ukrainian.R5** [judge] In `voice` mode the licence and language limits hold: no words in Ukrainian (no voicebank, no profile): wordless only; no words at all on a Lotte V voice if the brief's subject is political; the ledger names the voice and its credit line. In `instrument` and `vocal_ready` mode no sung voice sounds. *Source:* [R: reference.md "Instruments" (white voice), "The shared core", "Per region" (Middle Dnipro), "Current practice", "Missing for this tradition"; docs/voice/VOICES.md]; V2 section 9 [R].
- **performance.ukrainian.R6** [guide] Carry the white voice's character on the lead: a straight, open tone and its energy at 2-5 kHz, not air on top. *Source:* [R: reference.md "The shared core", "Mastering per subdivision" (top end)].
- **performance.ukrainian.R7** [guide] The human side plays late, the machine on the grid. *Source:* [R: LESSONS.md "Two time feels as meaning (005)"].
- **performance.ukrainian.R8** [guide] Whatever the lines do, let the phrase end gather on one pitch. *Source:* [R: reference.md "The shared core"].
- **performance.ukrainian.R9** [guide] Placement and dynamics first, ornaments last; an ornament marks a note that matters (a phrase goal, a long note, a cadence), which is where the tradition puts it too. *Source:* performance.general.R19 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: an ornament band, played timing with a rubato exemption, breath for breathing instruments, bounded free sections, the voice limits. Free: which notes are ornamented and how, the phrasing, the dynamics, every timing choice inside the bounds. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| performance.general.R6 | 10-40% of lead notes; at most 3 of one kind in a row; no limit inside a section marked `rubato` | hand-tuned from the descriptions; no count exists in the sources |
| performance.general.R8 | 98% in composed sections (shared default); a given tune 100% | shared default |
| performance.general.R5 | vibrato, where used, 4.5-7 Hz with a delayed onset (the v1 wind and fiddle models use 4.6-5.8 Hz); a straight tone is in the idiom, and a long note may move by level or tone instead | engine/instruments.py (v1 values) [R]; reference.md [R] |
| performance.general.R13 | the ornament list above is the genre's list | as cited above |
| performance.general.R7 | lead loudness span at least 4 LU (shared default) | hand-tuned (shared) |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ornament_density` | ornamented lead notes over lead notes; longest run of one kind | 10-40% of lead notes; at most 3 of one kind in a row; no limit inside a section marked `rubato`; warn | hand-tuned from the descriptions; no count exists in the sources | R1 |
| `performance.timing_feel` | lead onsets minus nominal: SD, maximum, lag-1 autocorrelation; `rubato` notes exempt from the maximum | SD 4-25 ms or placement 5-30 ms late; maximum 60 ms; autocorrelation at least 0.2; error | shared defaults; LESSONS.md 005, 008 | R2 |
| `performance.breath` | longest continuous sound for wind leads; bag and wheel instruments exempt | at most 10 s; gap at least 250 ms; error | hand-tuned (shared) | R3 |
| `performance.melody_intact` | performed lead, ornaments stripped, against the melody layer | 98% in composed sections (shared default); a given tune 100%; error | V2 section 5; reference.md | performance.general.R8 |

## Sources

- [R] docs/UKRAINIAN.md in [reference.md](reference.md); docs/voice/VOICES.md; docs/LESSONS.md sessions 004-006, 008, 021; engine/instruments.py (vibrato values of the v1 wind and fiddle models).
