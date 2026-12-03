# Joc țigănesc: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Runs after the band is written and before Performance.

## The form of a joc

- **Rounds of the tune.** The strains (A B, or A B C D) are played round after round, each round varied, **faster each round**; a stop or a cadence at the end. The Muntenian "Dans Țigănesc" is a slow part in 6/8, then a fast part in 2/4 whose strains A B C D repeat three times; the Romani (Hungarian) order is slow, medium, fast and "even faster" [R S24].
- **An optional slow opening** (*rar*), then the fast dance (*repede*). "The slow part (if any) is a door, not the room" [R S53].
- **Preludes and interludes** of the primaș between rounds [R].
- **Tempo:** the dance at quarter = 110-140; the tempo steps up between rounds and may ramp inside the last one (a section `bpm` as a number or `[from, to]`). Where present, the cimbalom signals the accelerations; in the Romani (Hungarian) order the fast czardas is followed by "the even faster friss". Tested: a door at 50, then 100 → 140 in steps between rounds and ramps "where the room gets up and in the last round"; "the climb itself carried the wedding's lift" [R S13].
- **Rate of change:** something changes every strain (4-8 pattern bars): a new variation, an ornament level, an instrument in or out [R; the exact rate is hand-tuned craft].
- **The ending is at the peak** [R S13].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 pattern bars (8 bars of 2/4); duration 3:00-5:00 | [R S52] |
| form.general.R3, energy | rank agreement at least 0.7 (shared); span between the quietest and loudest section at least 6 LU | folk masters keep "a loudness range of at least 6 LU"; [R S54]; using 6 LU for the section span is hand-tuned |
| form.general.R6 | `events.drought_bars`: 16; `loops.run_bars`: 8 pattern bars | "something changes every strain" [R] |
| form.general.R7 | off | [R S55] |
| form.general.R8, cap | 5 roles (lead, afterbeat, bass, drum, dancers) | the band [R]; shared default |
| form.general.R11, peak | the last round | [R S13] |
| form.general.R13, endings | on the peak, with a stop or a cadence; no fade, no decay | "a stop or cadence at the end" [R] |

## Rules

- **form.joc_tiganesc.R1** [tool] The tempo map climbs: every dance section's tempo lies in 110-140 (or is covered by the brief's `deviation`), no dance round is slower than the round before it, and the last round is the fastest. *Checks:* `form.tempo_plan` (the range), `form.tempo_climb` (new; the climb over the rounds at 110 bpm or more). *Source:* [R S12].
- **form.joc_tiganesc.R2** [tool] The dance is the room: the sections at dance tempo make up at least 70% of the track's duration. *Check:* `form.section_share` (new). *Source:* [R S47]; 70% is hand-tuned.
- **form.joc_tiganesc.R3** [judge] The form is rounds of the strains: every dance section is a statement of strains from the melody layer, in a stated order, and the sections between rounds are only those the form names as prelude, interlude or stop. A section with new thematic material that is not a strain (a bridge, a breakdown, a second tune) fails. *Source:* [R S24].
- **form.joc_tiganesc.R4** [judge] Each round is told apart from the one before by something the form names besides the tempo: the variation, the ornament level it asks of Performance, an instrument in or out. Rounds that differ only in tempo fail. *Source:* "each repeated with variation"; the rate of change [R S52].
- **form.joc_tiganesc.R5** [guide] Climb only, with subtraction inside the climb: hold the band back for one pass so that the next lifts. *Source:* [R S13].
- **form.joc_tiganesc.R6** [guide] Step the tempo between rounds and keep the ramp for where the room gets up and for the last round. A sudden presto for effect is the tourist cliché. *Source:* [R S20, S47].
- **form.joc_tiganesc.R7** [guide] Give the primaș a prelude or an interlude where the band stops or thins: it is the idiomatic place for free playing, and it lets the next round land. Mark it `prelude` or `paraphrase` so Performance may leave the written notes. *Source:* [R S24].
- **form.joc_tiganesc.R8** [guide] A slow opening can be metred (the same oom-pa at 50) and still be slow; a free doina that never leaves is the wrong feeling. *Source:* [R S20, S47].
- **form.joc_tiganesc.R9** [guide] If the subject is a union, plan where the two motifs are apart, where they trade, where they fuse; the fused pass read best with the band held back. *Source:* [R S16].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: a tempo that climbs inside 110-140 with the last round fastest, the dance's share of at least 70% of the duration, rounds of the strains in a stated order, a named difference between rounds besides the tempo. Free: the number and order of rounds, the prelude, interludes and stops, where the climb steepens.

## Ledger additions

- **Locked:** the order of rounds, the tempo of each (and any ramp), the prelude and interlude sections, the ending.
- **Open items for Performance:** the ornament level asked of each round; which sections are `paraphrase`.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.tempo_plan` | tempo per section and ramp against the range | 110-140; error | [R S12] | R1 |
| `form.tempo_climb` (new) | over the dance rounds: no round starts slower than the one before ends; the last the fastest | error | [R S12] | R1 |
| `form.section_share` (new) | share of the duration at dance tempo | at least 70%; warn | hand-tuned | R2 |
| `form.bar_counts` | sections modulo 4 pattern bars; duration 3:00-5:00 | error | [R S24, S8] | form.general.R1 |
| `form.energy_curve` | rank agreement; span | at least 0.7; at least 6 LU; warn | [R S54]; hand-tuned | form.general.R3 |
| `loops.run_bars` | near-identical bars | over 8 pattern bars | [R S50] | form.general.R6 |
| `events.drought_bars` | bars without an event | over 16 | calibrated (shared) | form.general.R6 |
| `tension.respiro_rise` | | off | shared default | form.general.R7 |
| `form.references_resolve`, `seams.unprepared_swap`, `coherence.two_songs`, `form.simultaneous_roles` | as shared | shared | shared | form.general |

