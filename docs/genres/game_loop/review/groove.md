# Review: Groove (game_loop)

Derived from [../groove.md](../groove.md). The step runs merged into Parts; read with [docs/steps/review/groove.md](../../../steps/review/groove.md) and the Parts reviewer docs. Only `[judge]` rules. You cannot hear.

**You receive:** the brief, the `form`, `groove` and `parts` layers, the ledger block, the check results, the drum grid view.

## Goals

- `groove.game_loop.R1` **No accent devices.**
  - Evidence: the drum patterns' velocities per bar; fills and rolls and where they end; the form's section lines and the cycle's last bar.
  - Fail when: a single stroke louder than every other stroke of its voice in the section falls on a section line or on the cycle's first downbeat; or a fill or roll ends on the cycle's last bar line; or a pattern's loudest strokes are on beats 2 and 4.

- `groove.game_loop.R2` **The drums layer stands alone.**
  - Evidence: the low drum's and the frame drums' patterns; the form's `layers` per section.
  - Fail when: no drum voice has a stroke on beat 1 of its cycle; or a section whose `layers` include `drums` has no drum voice playing.
