# Techno: Groove

Genre config for step 5 (Groove). Read the shared doc [docs/steps/groove.md](../../steps/groove.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

Runs inside the Loop step. **The bass lives here** (V2 2.1): the rumble's rhythm, the offbeat sub or the rolling bass is written with the kick as one unit.

## The grid

4/4, a kick on every quarter, never half time; the offbeat (open hat, bass or ride) answers it; 16th hats [R S6].

| Voice | Pattern | Feel |
|---|---|---|
| kick | every quarter | machine-straight: swing 0.5, placement 0, no humanizing |
| rumble | follows the kick (it is the kick's tail); a rhythmic rumble adds a delay before the reverb, or a MIDI rumble of 16ths with the on-beat 16ths nearly silent | as the kick |
| offbeat sub | a sine root on the offbeats (the oompa), lightly sidechained | straight |
| rolling bass | 16ths with the first 16th of each beat rested, sidechained, audible in the mids | straight |
| closed hat | 16ths with the first 16th of the beat left to the kick, velocities varied | swing 0.50-0.54 |
| open hat | the offbeat; the main hat of hard groove | swing 0.50-0.54 |
| ride | 8ths or quarters, every second hit shorter and quieter | straight or as hats |
| clap / snare | 2 and 4, or none | straight |
| percussion | minimal in peak-time (a shaker, toms); layered in hard groove: congas, bongos, chopped loops in call and response, a tom every other bar | swing 0.52-0.54; loose against the grid in hard groove |

[R S5, S6, S7].

By strand: `hard` and `industrial` straight; hard groove and Detroit swung and syncopated; `minimal` microscopic percussion with swing; `hypnotic` restrained, polymetric percussion (a tom on a 3- or 5-step loop over the four on the floor) [R S3].

Polymetric loops in the engine: a pattern with `"free": true` keeps its phase across sections; fractional `bars` are verified (a 3-step loop `"bars": 0.1875`, a 5-step `0.3125`) [R S10].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| groove.general.R1 feel ranges | kick, rumble, sub, clap: swing 0.5, placement 0 ms, humanize none. Hats, ride, percussion: swing 0.50-0.54; structured drift allowed on percussion only | [R S6, S11] |
| groove.general.R2 microtiming | kick, rumble, sub: SD 0 (at most 1 ms). Percussion: SD at most 10 ms | machine-straight kick [R S6]; 10 ms is hand-tuned |
| groove.general.R4 velocity levels | kick, rumble, sub, clap are declared mechanical (exempt). Hats, ride and percussion need at least 3 levels | [R S5, S6] |
| groove.general.R5 syncopation band | above 0 on the combined drum and percussion pattern; upper limit left at the shared default; warn. In `hard`, `industrial` a value of 0 is reported, not failed | [R S4, S9]; band hand-tuned |
| groove.general.R10 `loops.run_bars` | 12 bars (DJ genre); DJ intro and outro reported, not flagged | [R S12] |

## Rules

- **groove.techno.R1** [tool] The kick plays on every quarter note of every bar in which it plays at all. No half time, no broken-beat kick. A kick repeat or fill is allowed in the last bar of an 8-bar phrase. *Check:* `groove.four_on_floor` (new). *Source:* [R S6, S3, S5].
- **groove.techno.R2** [tool] The tempo is one value for the whole track. *Check:* `groove.tempo_constant` (new). *Source:* [R S6, S7].
- **groove.techno.R3** [tool] The kick's 16th is left clear: a rolling bass has no onset on the quarter notes, and a rumble or sub is ducked there. *Check:* `groove.kick_slot_clear` (new). *Source:* [R S5, S6].
- **groove.techno.R4** [tool] No pitched percussion pattern produces a ring: `ring.tone` passes on the groove alone. *Check:* `ring.tone`. *Source:* [R S12].
- **groove.techno.R5** [judge] The low end follows one declared habit (rumble, offbeat sub, or rolling bass), the ledger names it, and the written pattern is that habit's pattern. *Source:* [R S5].
- **groove.techno.R6** [guide] The pulse voice is the kick; the answering voice is the offbeat (open hat, bass or ride). Name both for groove.general.R12. *Source:* [R S6].
- **groove.techno.R7** [guide] At 145 bpm and over, put the syncopation and swing in the percussion on top of the straight kick: the motor of hard techno and the hips of hard groove. *Source:* [R S11, S9]; hand-tuned.
- **groove.techno.R8** [guide] Mark phrase ends in the pattern itself: a kick repeat at the end of every 8 bars, a tom fill, a hat that opens. One-bar turns written into the patterns cleared every loop flag in one track. *Source:* [R S7, S12; docs/steps/groove.md].
- **groove.techno.R9** [guide] A polymetric loop (3 or 5 steps over 4/4) is the hypnotic strands' way to vary without adding parts. *Source:* [R S7, S6].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: four on the floor, one tempo, the straight kick, the clear kick slot. Free: all percussion, the swing inside 50-54%, the bass habit. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `groove.four_on_floor` | in every bar where the kick track has an onset: onsets on all four quarters; no bar with fewer, except bars marked as a stop | error | [R S6] | R1 |
| `groove.tempo_constant` | the number of distinct tempo values in the groove and form layers | 1; error | [R S6, S7] | R2; form.techno.R5 |
| `groove.kick_slot_clear` | bass onsets coinciding with kick onsets; for a rumble or sub, a duck keyed by the kick | none; duck present; error | [R S5, S6] | R3 |
| `ring.tone` | existing, on the groove render | existing thresholds; error | [R S12] | R4 |
| `groove.feel_declared` | configured with the ranges above | error | [R S6, S7] | groove.general.R1 |
| `groove.roll_rate` | shared, unchanged: no clap or snare roll faster than 16ths, even where an arc asks for a climbing roll | error | [R S12] (a faster roll fused into a flutter) | groove.general.R6 |
