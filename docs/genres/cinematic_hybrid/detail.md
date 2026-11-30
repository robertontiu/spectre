# Cinematic hybrid: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). A full step here: the genre's transitions are designed sounds. Devices: braams, hits and impacts with a sub boom and a tail, sub drops into act changes, risers, Shepard-tone rises, reverse swells, whooshes, pulses and ticks, a cut to silence [R: [palette.md](palette.md) "Synth layers"; reference.md "Strands"]. Orchestral percussion (timpani rolls, cymbal swells) is written in Parts and Groove.

## Rules

- **detail.cinematic_hybrid.R1** [tool] Every act boundary is realised: it has a device or a declared silence in the layers, and no stop is bare. *Checks:* `seams.unprepared_swap`, `events.bare_freeze`. *Source:* "a hard change (a hit, a cut to silence, a new key or a new texture) at every act boundary" [R: reference.md "Configuration", Rate of change]; shared detail.general.R1, R3.
- **detail.cinematic_hybrid.R2** [tool] A signature device is rationed: the same braam or hit design sounds at most once per 8 bars outside the climax act, and not at every act boundary. *Check:* `detail.device_rate` (new). *Source:* "the 2010 Inception braam on every act change (reads 2011 trailer parody)" [R: palette.md "Nearest wrong sounds"]; "braams on every downbeat" as pomp without struggle [R: case-ode-relay.md]; the count is hand-tuned; warn.
- **detail.cinematic_hybrid.R3** [tool] Tuned devices are in the harmony: a braam, a sub drop's landing pitch and a tuned hit sound the root or fifth of the chord where they land, unless marked `clash`. *Check:* `detail.in_key`. *Source:* shared detail.general.R9; a braam is written "at the note's pitch (C2-G2)" [R: MANUAL.md].
- **detail.cinematic_hybrid.R4** [judge] Silence at an edit point is designed: for each cut to silence or bar of rest, the ledger says whether the tails stop with it or what hangs through it (a reverb tail, a reverse swell, a held sub), and passes that on to Mix as a lock. *Source:* silence as the climax device [R: reference.md "Bleeding edge" row 8]; the sparse lead-in, then one beat of silence [R: case-ode-relay.md, the arc]; shared detail.general.R15 is the guide form.
- **detail.cinematic_hybrid.R5** [guide] A Shepard rise can be written as overlapping octave glides or with `shepard`; a pulse or tick can replace the string ostinato in the newest strand. *Source:* [R: reference.md "Bleeding edge" rows 4, 8].
- **detail.cinematic_hybrid.R6** [guide] If a stop or a hit needs a bar the form does not have, queue Form; do not squeeze the theme. *Source:* V2 2.2 (Detail to Form) [R].

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| detail.general.R4 (`events.highlight_drought`, `events.drought_bars`) | 16 and 8 bars inside build acts; defaults elsewhere | hand-tuned ([form.md](form.md) R4) |
| detail.general.R5 (`tension.respiro_rise`) | off | [form.md](form.md) |
| detail.general.R8 (`detail.lead_mask_delta`) | default; a hit may cover the theme for its first beat at an act boundary | [I] |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `seams.unprepared_swap`, `events.bare_freeze` | shared | existing thresholds | PRODUCTION.md 4b, 4c | R1 |
| `detail.device_rate` (new) | per device design: instances per 8 bars outside the climax; share of act boundaries carrying it | at most 1 per 8 bars; not all boundaries; warn | hand-tuned | R2 |
| `detail.in_key` | shared | root or fifth of the chord; warn | [I] | R3 |
