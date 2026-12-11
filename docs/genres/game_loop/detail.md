# game_loop: Detail

**Skipped in this genre's workflow** ([workflow.md](workflow.md)). No Detail agent runs, the `detail` layer stays empty, and no `detail.general` rule or check applies. This file exists so the docs lint finds the step and so every transition move has a named owner. Source ids resolve in [README.md](README.md).

Why: Detail's tools are risers, impacts, drops, stops and filter rides. Under a game each of them is a sound effect the game did not ask for, and at the seam each of them marks the restart (README "Mixing under sound effects", "Loop craft") [I].

## Who owns each transition move

| Move | Owner | Rule |
|---|---|---|
| a layer entering or leaving at a section line | Form declares, Parts and Groove write | form.game_loop.R5; parts.general.R12 as configured |
| the turn into bar 1 | Form (the section), Harmony (the chord), Parts (the ostinato through the bar line) | form.game_loop.R4; harmony.game_loop.R3; parts.game_loop.R2 |
| a drum turn figure before an internal section line | Groove | groove.md "Shared rules, overridden", R13 |
| a harp glissando or a timpani roll into a section | Parts or Groove, at or under the pattern's level, never into the seam | groove.game_loop.R1 |
| section dynamics | played (Performance, Parts, Groove), then Mix within its budget | performance.md; mix.game_loop.R5 |
| a one-shot introduction | Form (`intro`, before the loop point) | form.md "Section types" |
| risers, impacts, whooshes, stops, tape effects | nobody: not part of the idiom | palette.game_loop.R4 |

## Rules

None. If a later brief needs a device this table does not cover, the genre's workflow has to enable the step first; that is a workflow change, not a per-track decision.

## Rule room

Not applicable: the step does not run.

## Checks needed

None at this step. `seams.unprepared_swap` runs at Form and at Mix; `events.*` at Form and Mix as warnings.
