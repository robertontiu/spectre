# jazz_swing_combo: Detail

**Skipped in this genre's workflow** ([workflow.md](workflow.md)). No Detail agent runs, the `detail` layer stays empty, and no `detail.general` rule or check applies. This file exists so the docs lint finds the step and so nothing the v1 DETAIL stage did is lost.

Why: in jazz, "fills and setups are the drummer's performance; endings belong to Form", and there are no risers, sweeps or impacts to place (producer-workflow.md 3 and 6) [R, I]. No control run used an engine transition device; one made it a rule ("every seam played by the band") [R: control-run1-analysis.md 4].

## Where the v1 DETAIL stage's work goes

What the DETAIL agents of sessions 022-027 actually did, and its owner in v2 [R: the sessions' journals and state files]:

| v1 DETAIL move | v2 owner | Rule |
|---|---|---|
| drum fills and set-ups at phrase ends | Groove | groove.jazz_swing_combo.R6, R10; groove.general.R13 |
| ensemble kicks (comper and drums on the anticipation) | Form marks them; Groove and Parts play them | form.md "Devices"; parts.jazz_swing_combo.R7 |
| the break and its approach; one-beat stops | Form declares; Groove and Parts stop their own tracks; Performance plays the pickup | form.jazz_swing_combo.R4 |
| the ritardando of the tag | Form (a tempo ramp) | form.md "Devices" |
| the ending's cymbal roll or swell | Groove | groove.md vocabulary |
| the lead's falls, scoops, growl, subtone | Performance | performance.jazz_swing_combo.R7 |
| section level automation as dynamics | first played (Performance, Parts, Groove), then Mix within its budget | mix.jazz_swing_combo.R6 |
| the event map, chasing the event meter | nobody: the meter is `warn` here | form.md "Shared rules, overridden" |
| filter moves on the piano as "tension" (session 024) | nobody: not part of the idiom; a rising passage is played | form.jazz_swing_combo.R12 |

## Rules

None. If a later brief needs a device this table does not cover (a room change, a tape stop asked for by the prompt), the genre's workflow has to enable the step first; that is a workflow change, not a per-track decision.

## Rule room

Not applicable: the step does not run.

## Checks needed

None at this step. `seams.unprepared_swap` runs at Form, at Mix and in the Holistic pass; `phone.top_end` and `ring.tone` at Palette, Groove and Mix; `groove.roll_rate` at Groove.

## Sources

- [R] docs/v2/producer-workflow.md 3, 6; docs/v2/control-run1-analysis.md 4, 6; sessions 022-027 (journals).
