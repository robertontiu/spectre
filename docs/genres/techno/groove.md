# Techno: Groove

Genre config for step 5 (Groove). Read the shared doc [docs/steps/groove.md](../../steps/groove.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Runs inside the Loop step. **The bass lives here** (V2 2.1): the rumble's rhythm, the offbeat sub or the rolling bass is written with the kick as one unit.

## The grid

4/4, a kick on every quarter, never half time; the offbeat (open hat, bass or ride) answers it; 16th hats [R: reference.md "Configuration", Meter and groove] [S].

| Voice | Pattern | Feel |
|---|---|---|
| kick | every quarter | machine-straight: swing 0.5, placement 0, no humanizing |
| rumble | follows the kick (it is the kick's tail); a rhythmic rumble adds a delay before the reverb, or a "MIDI rumble" of 16ths with the on-beat 16ths nearly silent | as the kick |
| offbeat sub | a sine root on the offbeats (the "oompa"), lightly sidechained | straight |
| rolling bass | 16ths with the first 16th of each beat rested, sidechained, audible in the mids | straight |
| closed hat | 16ths with the first 16th of the beat left to the kick, velocities varied | swing 0.50-0.54 |
| open hat | the offbeat; the main hat of hard groove | swing 0.50-0.54 |
| ride | 8ths or quarters, every second hit shorter and quieter | straight or as hats |
| clap / snare | 2 and 4, or none | straight |
| percussion | minimal in peak-time (a shaker, toms); layered in hard groove: congas, bongos, chopped loops in call and response, a tom every other bar | swing 0.52-0.54; loose against the grid in hard groove |

[R: reference.md "Sound design", Hats and cymbals, Percussion and groove, The bass, Rhythmic rumble] [S].

By strand: `hard` and `industrial` straight; hard groove and Detroit swung and syncopated; `minimal` microscopic percussion with swing; `hypnotic` restrained, polymetric percussion (a tom on a 3- or 5-step loop over the four on the floor) [R: reference.md "Strands of the modern era"; "Shared and varying"] [S].

Polymetric loops in the engine: a pattern with `"free": true` keeps its phase across sections; fractional `bars` are verified (a 3-step loop `"bars": 0.1875`, a 5-step `0.3125`) [R: reference.md "Built 2026-11-26", gap 6].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| groove.general.R1 feel ranges | kick, rumble, sub, clap: swing 0.5, placement 0 ms, humanize none. Hats, ride, percussion: swing 0.50-0.54; structured drift allowed on percussion only | [R: reference.md "Configuration" Meter and groove (Attack: swing 50-54%); "Settings for this brief" Groove] [S] |
| groove.general.R2 microtiming | kick, rumble, sub: SD 0 (at most 1 ms). Percussion: SD at most 10 ms | machine-straight kick [S]; 10 ms is hand-tuned |
| groove.general.R4 velocity levels | kick, rumble, sub, clap are declared mechanical (exempt). Hats, ride and percussion need at least 3 levels | [R: reference.md "Sound design", Hats ("velocities varied")] [S] |
| groove.general.R5 syncopation band | above 0 on the combined drum and percussion pattern; upper limit left at the shared default; warn. In `hard`, `industrial` a value of 0 is reported, not failed | [R: reference.md "Bleeding edge" row 7 (Attack 2023; Witek 2014)]; band hand-tuned |
| groove.general.R10 `loops.run_bars` | 12 bars (DJ genre); DJ intro and outro reported, not flagged | [R: PRODUCTION.md 4c, calibrated on sessions 019 and 020] |

## Rules

- **groove.techno.R1** [tool] The kick plays on every quarter note of every bar in which it plays at all. No half time, no broken-beat kick. A kick repeat or fill is allowed in the last bar of an 8-bar phrase. *Check:* `groove.four_on_floor` (new). *Source:* [R: reference.md "Configuration" Meter; "The shared core" 1] [S].
- **groove.techno.R2** [tool] The tempo is one value for the whole track. *Check:* `groove.tempo_constant` (new). *Source:* [R: reference.md "Characteristic imperfection" ("a tempo that changes inside the track (DJs cannot mix it)")] [S].
- **groove.techno.R3** [tool] The kick's 16th is left clear: a rolling bass has no onset on the quarter notes, and a rumble or sub is ducked there. *Check:* `groove.kick_slot_clear` (new). *Source:* [R: reference.md "Sound design", The bass ("16ths with the first 16th of each beat rested"); The rumble] [S].
- **groove.techno.R4** [tool] No pitched percussion pattern produces a ring: `ring.tone` passes on the groove alone. *Check:* `ring.tone`. *Source:* [R: PRODUCTION.md 4c (d), session 019 v030, owner verdict].
- **groove.techno.R5** [judge] The low end follows one declared habit (rumble, offbeat sub, or rolling bass), the ledger names it, and the written pattern is that habit's pattern. *Source:* [R: reference.md "Sound design", The bass (three habits)] [S].
- **groove.techno.R6** [guide] The pulse voice is the kick; the answering voice is the offbeat (open hat, bass or ride). Name both for groove.general.R12. *Source:* [R: reference.md "Configuration" Meter and groove].
- **groove.techno.R7** [guide] At 145 bpm and over, put the syncopation and swing in the percussion on top of the straight kick: the motor of hard techno and the hips of hard groove. *Source:* [R: reference.md "The strand for this brief", Drive] [S, H].
- **groove.techno.R8** [guide] Mark phrase ends in the pattern itself: a kick repeat at the end of every 8 bars, a tom fill, a hat that opens. One-bar turns written into the patterns cleared every loop flag in one session. *Source:* [R: reference.md "Sound design", Percussion (a kick repeat at the end of every 8 bars); LESSONS.md via docs/steps/groove.md step 7].
- **groove.techno.R9** [guide] A polymetric loop (3 or 5 steps over 4/4) is the hypnotic strands' way to vary without adding parts. *Source:* [R: reference.md "Sound design", Percussion (Attack, polyrhythms; Ableton)] [S].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: four on the floor, one tempo, the straight kick, the clear kick slot. Free: all percussion, the swing inside 50-54%, the bass habit. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `groove.four_on_floor` | in every bar where the kick track has an onset: onsets on all four quarters; no bar with fewer, except bars marked as a stop | error | reference.md "Configuration" [S] | R1 |
| `groove.tempo_constant` | the number of distinct tempo values in the groove and form layers | 1; error | reference.md "Characteristic imperfection" [S] | R2; form.techno.R5 |
| `groove.kick_slot_clear` | bass onsets coinciding with kick onsets; for a rumble or sub, a duck keyed by the kick | none; duck present; error | reference.md "Sound design" [S] | R3 |
| `ring.tone` | existing, on the groove render | existing thresholds; error | PRODUCTION.md 4c | R4 |
| `groove.feel_declared` | configured with the ranges above | error | reference.md "Configuration" [S] | groove.general.R1 |
| `groove.roll_rate` | shared, unchanged: no clap or snare roll faster than 16ths. This overrules the v1 worked example's snare roll "climbing to 16th triplets" | error | LESSONS.md session 019 v041 (the same track, later verdict) | groove.general.R6 |

## Sources

- [R] reference.md "Configuration", "Sound design", "Strands of the modern era", "Characteristic imperfection", "Built 2026-11-26"; docs/PRODUCTION.md 4c; docs/LESSONS.md.
