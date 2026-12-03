# Techno: Form

Genre config for step 6 (Form). Read the shared doc [docs/steps/form.md](../../steps/form.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

The form is a DJ tool. It is made from the 8-bar loop by subtraction and return, with an element in or out about every 16 bars [V S5]. Producers also *perform* this step: record a pass of mutes and parameter moves, then tidy it [R S13].

## The sourced form

| Section | Bars | What sounds |
|---|---|---|
| intro | 16-32 | kick (and rumble) only; DJ-mixable |
| first main section | 32-64 | bass, hook and percussion added layer by layer |
| breakdown | 16-32, without the kick (`hypnotic`, `minimal`: 8 or none; `dub`: almost none) | atmosphere; in hard strands the rumble and acid continue |
| re-entry and peak | 32-64 | everything; something changes every 8 bars in the busier strands |
| outro | 16-32 | back to kick and percussion |

[R S5, S1]. Exact bar counts inside these ranges are hand-tuned. At 150 bpm 224 bars is 5:58; at 132 bpm 200 bars is 6:04.

By strand: `default` one clear breakdown and a big re-entry; `hard` the full five-part form, 6-8 minutes in its sources; `industrial` long, functional, few events; `hypnotic`, `minimal` almost no breakdown, the change is the filter; `melodic` long builds, few full stops, festival breakdowns; hard groove: 1-2-bar loops extended, filter moves [R S3].

## What the owner's verdicts taught

- A track that stayed mostly the same from start to finish, with no quick freezes and no highlighting elements, was rejected: it had 127 bars without an event and six loop runs of 13-23 bars. The events, loops and tension checks were calibrated on it [R S12].
- A transition was heard as forced: a swap at the same loudness right after the old section had moved away from where the new one lands [R S12].
- A breakdown that is a level drop with nothing rising inside it is a dull respiro [R S12].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| form.general.R1 phrase unit and length | 8 bars; total 5:30-7:00 unless the brief deviates | [R S5] |
| form.general.R3 `form.energy_curve` | span at least 4 LU between the quietest and loudest section (whole tracks sit 4-5 dB under their loud sections); `hypnotic`: 3 LU | [R S2, S8]; the floors are hand-tuned |
| form.general.R6 `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | 16 bars without any event; 32 without a highlight; loop runs over 12 bars. DJ intro and outro are reported, not flagged | [R S12] |
| form.general.R7 `tension.respiro_rise` | on (a DJ genre) | [R S12] |
| form.general.R8 `form.simultaneous_roles` | 5 (shared default); about 6-9 *sources* sound at the peak, which is a different count | [R S5] |

## Shared rules, overridden

- form.general.R12: off. Reason: there is no lead to thin the texture for; the hook's room at the peak is kept by parts.techno.R1.

## Rules

- **form.techno.R1** [tool] DJ ends: the first and the last section are 16-32 bars each, and only `kick`, `sub`, `hats` and `perc` roles sound in the first 16 bars of the intro and the last 16 of the outro. *Check:* `form.dj_ends` (new). *Source:* [R S5, S7, S1].
- **form.techno.R2** [tool] The kick leaves only for a breakdown or a short stop: bars without the kick lie inside a section typed `breakdown` (at most 32 bars; `hypnotic`, `minimal`, `dub`: at most 8) or in stops of at most one bar. *Check:* `form.kick_presence` (new). *Source:* [R S5, S6].
- **form.techno.R3** [tool] Something enters or leaves at least every 16 bars inside the main sections, and no loop runs unchanged for more than 12 bars. *Check:* `events.drought_bars`, `loops.run_bars`. *Source:* [V S5]; [R S12].
- **form.techno.R4** [tool] The track has at least one quick freeze or kick stop. *Check:* `events.no_freeze` (the existing `listen --events` flag "a DJ track without a freeze or kick stop"). *Source:* [R S12].
- **form.techno.R5** [tool] One tempo: the form declares no tempo change. *Check:* `groove.tempo_constant`. *Source:* [R S6, S7].
- **form.techno.R6** [guide] Build by density and pressure, not by drops: layers, filter, distortion and subdivision rise and are held. The climax is a groove held for 48-80 bars, not a lead melody. *Source:* [R S3, S11]; hand-tuned.
- **form.techno.R7** [guide] A breakdown in the hard strands is pressure, not rest: the kick out, the rumble and the hook continuing, filtered and more resonant. *Source:* [R S11]; hand-tuned.
- **form.techno.R8** [guide] Prefer rare, varied big stops to one device every 8 bars; put a highlight where the kick drops out. *Source:* [R S12; docs/steps/detail.md].
- **form.techno.R9** [guide] Mark for the Detail step which seams need a ramp and which parameter should move into each (the acid opening over 16 bars, the rumble's low-pass). *Source:* [R S12].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: DJ ends, the kick's presence, the rate of change, one tempo, one freeze. Free: the number and order of sections, where the peak is, whether there is a breakdown at all in the strands that allow none. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `form.dj_ends` | length of the first and last section; roles sounding in the first and last 16 bars | 16-32 bars each; only kick, sub, hats, perc; error | [R S5] | R1 |
| `form.kick_presence` | runs of bars without a kick onset, and the type of the section they are in | at most 32 bars in a `breakdown` (8 in `hypnotic`, `minimal`, `dub`); at most 1 bar elsewhere; error | [R S5] | R2 |
| `events.drought_bars` | existing | over 16; error | [R S12], calibrated | R3 |
| `loops.run_bars` | existing | over 12; error | [R S12], calibrated | R3 |
| `events.no_freeze` | existing `listen --events` flag | at least 1 freeze or kick stop; warn at Form (Detail builds it), error after Detail | [R S12], calibrated | R4; detail.techno.R1 |
| `groove.tempo_constant` | see groove.md | error | [R S6, S7] | R5 |
| `tension.respiro_rise` | existing; on | existing thresholds; warn at Form, error after Detail | [R S12] | form.general.R7 |
