# Techno: Form

Genre config for step 6 (Form). Read the shared doc [docs/steps/form.md](../../steps/form.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The form is a DJ tool. It is made from the 8-bar loop by subtraction and return, with an element in or out about every 16 bars [V: MusicRadar 2023: "Generally in techno something new is introduced into the track every 16 bars, or an element is removed"]. Producers also *perform* this step: record a pass of mutes and parameter moves, then tidy it ([workflow.md](workflow.md); Butler, in producer-workflow.md 6).

## The sourced form

| Section | Bars | What sounds |
|---|---|---|
| intro | 16-32 | kick (and rumble) only; DJ-mixable |
| first main section | 32-64 | bass, hook and percussion added layer by layer |
| breakdown | 16-32, without the kick (`hypnotic`, `minimal`: 8 or none; `dub`: almost none) | atmosphere; in hard strands the rumble and acid continue |
| re-entry and peak | 32-64 | everything; something changes every 8 bars in the busier strands |
| outro | 16-32 | back to kick and percussion |

[R: reference.md "Configuration", Form; Futureproof, MusicRadar 2023, Mixgraph] [S]. Exact bar counts inside these ranges are hand-tuned. At 150 bpm 224 bars is 5:58; at 132 bpm 200 bars is 6:04.

By strand: `default` one clear breakdown and a big re-entry; `hard` the full five-part form, 6-8 minutes in its sources; `industrial` long, functional, few events; `hypnotic`, `minimal` almost no breakdown, the change is the filter; `melodic` long builds, few full stops, festival breakdowns; hard groove: 1-2-bar loops extended, filter moves [R: reference.md "Strands of the modern era"] [S].

## What the owner's ear taught (sessions 019)

- "The song is mostly the same from start to finish. There are no quick freeze moments and no highlighting elements" (v030): 127 bars without an event, six loop runs of 13-23 bars. The events, loops and tension checks were calibrated on this [R: PRODUCTION.md 4c].
- "The transition at 2:08 seems forced" (v025, bar 81): a swap at the same loudness right after the old section moved away from where the new one lands [R: PRODUCTION.md 4b].
- A breakdown that is a level drop with nothing rising inside it is a dull respiro [R: PRODUCTION.md 4c (a)].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| form.general.R1 phrase unit and length | 8 bars; total 5:30-7:00 unless the brief deviates | [R: reference.md "Configuration"] [M, S] |
| form.general.R3 `form.energy_curve` | span at least 4 LU between the quietest and loudest section (whole tracks sit 4-5 dB under their loud sections); `hypnotic`: 3 LU | [R: reference.md "Tonal balance" reading 4; "Mastering per subdivision" (Raw / Deep / Hypnotic range 3.2 LU: the flattest)] [M]; the floors are hand-tuned |
| form.general.R6 `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | 16 bars without any event; 32 without a highlight; loop runs over 12 bars. DJ intro and outro are reported, not flagged | [R: PRODUCTION.md 4c, calibrated on session 019 v030 and 020 v035] |
| form.general.R7 `tension.respiro_rise` | on (a DJ genre) | [R: PRODUCTION.md 4c (a)] |
| form.general.R8 `form.simultaneous_roles` | 5 (shared default); about 6-9 *sources* sound at the peak, which is a different count | [R: reference.md "Census of a reference arrangement"] |

## Shared rules, overridden

- form.general.R12: off. Reason: there is no lead to thin the texture for; the hook's room at the peak is kept by parts.techno.R1.

## Rules

- **form.techno.R1** [tool] DJ ends: the first and the last section are 16-32 bars each, and only `kick`, `sub`, `hats` and `perc` roles sound in the first 16 bars of the intro and the last 16 of the outro. *Check:* `form.dj_ends` (new). *Source:* [R: reference.md "Configuration" Form (intro "of kick (and rumble) only"; outro "mostly percussion ... to help DJs mix out"); Mixgraph: DJ blends of 32-64 bars] [S].
- **form.techno.R2** [tool] The kick leaves only for a breakdown or a short stop: bars without the kick lie inside a section typed `breakdown` (at most 32 bars; `hypnotic`, `minimal`, `dub`: at most 8) or in stops of at most one bar. *Check:* `form.kick_presence` (new). *Source:* [R: reference.md "Configuration" Rate of change ("the kick leaves only for a breakdown"); Form] [S].
- **form.techno.R3** [tool] Something enters or leaves at least every 16 bars inside the main sections, and no loop runs unchanged for more than 12 bars. *Check:* `events.drought_bars`, `loops.run_bars`. *Source:* [V: MusicRadar 2023 (every 16 bars)]; [R: PRODUCTION.md 4c, calibrated on the owner's verdict on session 019].
- **form.techno.R4** [tool] The track has at least one quick freeze or kick stop. *Check:* `events.no_freeze` (the existing `listen --events` flag "a DJ track without a freeze or kick stop"). *Source:* [R: PRODUCTION.md 4c (b); owner on session 019 v030: "no quick freeze moments and no highlighting elements"].
- **form.techno.R5** [tool] One tempo: the form declares no tempo change. *Check:* `groove.tempo_constant`. *Source:* [R: reference.md "Characteristic imperfection"] [S].
- **form.techno.R6** [guide] Build by density and pressure, not by drops: layers, filter, distortion and subdivision rise and are held. The climax is a groove held for 48-80 bars, not a lead melody. *Source:* [R: reference.md opening paragraph; "Nearest wrong feelings" (festival big-room EDM)] [H].
- **form.techno.R7** [guide] A breakdown in the hard strands is pressure, not rest: the kick out, the rumble and the hook continuing, filtered and more resonant. *Source:* [R: reference.md "The strand for this brief", Arc] [H].
- **form.techno.R8** [guide] Prefer rare, varied big stops to one device every 8 bars; put a highlight where the kick drops out. *Source:* [R: LESSONS.md session 019 v037, v041, via docs/steps/detail.md].
- **form.techno.R9** [guide] Mark for the Detail step which seams need a ramp and which parameter should move into each (the acid opening over 16 bars, the rumble's low-pass). *Source:* [R: PRODUCTION.md 4b "For the producer"].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: DJ ends, the kick's presence, the rate of change, one tempo, one freeze. Free: the number and order of sections, where the peak is, whether there is a breakdown at all in the strands that allow none. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `form.dj_ends` | length of the first and last section; roles sounding in the first and last 16 bars | 16-32 bars each; only kick, sub, hats, perc; error | reference.md "Configuration" [S] | R1 |
| `form.kick_presence` | runs of bars without a kick onset, and the type of the section they are in | at most 32 bars in a `breakdown` (8 in `hypnotic`, `minimal`, `dub`); at most 1 bar elsewhere; error | reference.md "Configuration" [S] | R2 |
| `events.drought_bars` | existing | over 16; error | PRODUCTION.md 4c, calibrated | R3 |
| `loops.run_bars` | existing | over 12; error | PRODUCTION.md 4c, calibrated | R3 |
| `events.no_freeze` | existing `listen --events` flag | at least 1 freeze or kick stop; warn at Form (Detail builds it), error after Detail | PRODUCTION.md 4c, calibrated | R4; detail.techno.R1 |
| `groove.tempo_constant` | see groove.md | error | reference.md [S] | R5 |
| `tension.respiro_rise` | existing; on | existing thresholds; warn at Form, error after Detail | PRODUCTION.md 4c | form.general.R7 |

## Sources

- [V] MusicRadar 2023 (as in loop.md). [R] reference.md "Configuration", "Strands of the modern era", "The strand for this brief"; docs/PRODUCTION.md 4b, 4c; docs/LESSONS.md.
