# jazz_swing_combo: Holistic pass

Genre config for [docs/steps/holistic.md](../../steps/holistic.md). Read that doc whole first; almost nothing here is genre-specific. The pass is rare, takes its worklist from open items and failing checks, and changes as little as possible.

## What the genre adds

- **Where jazz problems usually start.** In sessions 022-027 the faults that reached the end were of four kinds, each with a home layer [R: the sessions' state files]:
  - noise from brushes, hat or ride read as static: the palette's guard or a level (palette, mix);
  - a section too loud or too quiet for the declared order: velocities and comping density (performance, parts, groove), not a fader;
  - one peak the limiter has to take (five instruments landing together on a ramp; one piano hit): a velocity or the ramp (performance, parts, mix);
  - low-mid crowding in the head (sax, bass, comper, hats within 10 dB at 150-400 Hz): a voicing register or a broad cut (parts, mix).
- **Never the tune, never the time.** The head's notes and every player's `swing8` and `push_ms` are locks. A holistic fix does not touch them.
- **`warn` results are not a worklist.** `coherence.two_songs`, `events.drought_bars` and `events.highlight_drought` are `warn` in this genre because the genre's own roadmap sets them off ([form.md](form.md)). The pass does not act on them unless an open item or a failed review item names the same place.

## Rules

- **holistic.jazz_swing_combo.R1** [tool] After the pass the noise bed is still under the lead and every chorus still differs from the one before it. *Checks:* `clarity.noise_bed`, `form.chorus_change` (both inside `holistic.no_regression`). *Source:* sessions 022, 023 [R]; JAZZ.md [R].
- **holistic.jazz_swing_combo.R2** [judge] No change record cites only a `warn` result of `coherence.two_songs`, `events.drought_bars` or `events.highlight_drought` as its cause. *Source:* control-run1-analysis.md 6 (a fixed item bent, and up to half of a run's iterations spent, to clear flags the roadmap itself raises) [R].
- **holistic.jazz_swing_combo.R3** [guide] Fix a level problem where it is played before reaching for automation; halve before removing. *Source:* session 027 [R]; LESSONS.md, remix pass [R].
- **holistic.jazz_swing_combo.R4** [guide] If the only open item is an ear question (does the hat read as a clock, is the top dull), leave it for the owner and say where to listen, with times. *Source:* sessions 022, 027 state.md [R].

## Rule room

**Fixed 100% / free 0% on scope**; the fixes themselves are free. The shared value.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.no_regression` | the union of every step's enabled checks before and after, with this genre's severities | no pass turns into a fail; error | V2 7.1 | R1, shared R3 |
| `clarity.noise_bed`, `form.chorus_change` | as in [palette.md](palette.md) and [form.md](form.md) | as there | as there | R1 |
| `holistic.change_budget`, `holistic.change_has_cause`, `holistic.locks_intact`, `holistic.contour_delta`, `scope.layer_ownership` | as shared | shared defaults | shared | shared R1, R2, R4-R6 |

Run for reading, at this genre's severities: `seams.unprepared_swap` (error), `loops.run_bars` (error, over 8 bars), `ring.tone` (error), `coherence.two_songs` (warn), `events.drought_bars` and `events.highlight_drought` (warn), `tension.respiro_rise` (off).

## Sources

- [R] sessions 022, 023, 027 (state.md, journals); docs/v2/control-run1-analysis.md 6, 8; docs/LESSONS.md, remix pass.
