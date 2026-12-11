# game_loop: Performance

Genre config for [docs/steps/performance.md](../../steps/performance.md). Source ids resolve in [README.md](README.md). The step performs the flute and shapes the played dynamics of the whole ensemble. There are no solos and no improvised choruses. What is unusual: the performance is heard many times in a row, and it wraps.

## What performance means here

- **The flute.** Breath attacks, a slow vibrato that arrives late on long notes, a grace note or a cut before a phrase goal, the phrase tapering into its rest. A wooden flute's ornaments are few and short.
- **Variation between statements.** The second statement of the theme differs from the first by performance as well as by Form's choices: a different ornament, a held note shortened, a phrase started a little later.
- **The ensemble's dynamics.** Section levels are played (velocities, how many strings, which strokes), not automated; the span stays inside Form's 2-6 LU.
- **Time.** The tempo is fixed. Rubato, a ritardando or a breath that stretches a bar breaks the bar lines the game relies on. Expressive timing is placement inside the bar (the flute behind the beat), never a change of the bar's length.

## Rules

- **performance.game_loop.R1** [judge] The performance holds no tempo change and no stretched bar: no section or track declares a tempo ramp, a ritardando, a fermata or rubato, and the flute's timing offsets are placements inside the bar. *Source:* other cues join on bar lines and the loop is cut on them [V S7; R S9]; README "Imperfection that belongs".
- **performance.game_loop.R2** [judge] The performed state is the same at both ends of the cycle: no curve (level, filter, vibrato depth, pitch) on any track ends the cycle at a value different from the one it starts with, and no note of the flute is held across the seam. *Source:* a parameter that jumps at the wrap is heard as the restart (README "Seamless-loop rendering", items 2 and 4) [I].
- **performance.game_loop.R3** [guide] Ornament less than the shared band allows: one ornament per phrase is plenty, and the plainest statement should be the first. *Source:* an ornament heard twenty times becomes a tic [I, from S4, S6].
- **performance.game_loop.R4** [guide] Let the flute start most phrases late and quiet, and let its loudest phrase stay under the ostinato's level. It is a voice in the room, not a soloist. *Source:* [mix.md](mix.md) R3; [V S6].
- **performance.game_loop.R5** [guide] Shape the harp by phrase (a swell over four bars, a softer repeat) so the pulse layer has dynamics of its own when it plays alone. *Source:* "containing dynamics and emotional levels" [V S7, quoting Sweet].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: the fixed tempo, the same state at both ends. Free: every inflection inside those.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R7 (`performance.loudness_span`) | the lead's span at least 3 LU; warn | hand-tuned (a background lead: shaped, not dramatic) |
| performance.general.R4 (`performance.breath`) | shared 10 s for the flute | shared |
| performance.general.R6 (`performance.ornament_density`) | shared band | shared; R3 asks for the low end of it |

## Shared rules, overridden

- performance.general.R16: off. Reason: there is no improvised solo in this genre.
- performance.general.R11: applies with this reading: a phrase's dynamic high point lies at its goal note, and the taper after it runs into the rest; there is no track-level climax for phrases to aim at. Reason: form.general.R11 is off in this genre.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.loudness_span` | shared | 3 LU; warn | hand-tuned | shared R7 |
| `performance.velocity_shape`, `performance.timing_feel`, `performance.articulation_variety`, `performance.breath`, `performance.long_note_motion`, `performance.ornament_density`, `performance.melody_intact` | shared | shared values | shared | shared |
