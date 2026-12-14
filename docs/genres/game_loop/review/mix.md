# Review: Mix (game_loop)

Derived from [../mix.md](../mix.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/mix.md](../../../steps/review/mix.md), with the shared goals for mix.general.R15 and R27 read as mix.md "Shared rules, overridden" says (the melody is last in the hierarchy). You cannot hear; you do not judge whether the balance is pleasing.

**You receive:** the brief, the `palette`, `form` and `mix` layers, the ledger block, the check results, the mix views.

## Goals

- `mix.game_loop.R1` **The layers are declared and independent.**
  - Evidence: `mix.marks.loop_layers`; the palette's layer list; the mix's buses, compressors, duckers and dynamic EQs with their keys.
  - Fail when: a track is in no layer or in two, or in a different layer than the palette's ledger gave it; or a bus other than the master holds tracks of two layers; or a compressor, ducker or dynamic EQ is keyed by a track of another layer; or a compressor sits on a bus carrying more than one layer.

- `mix.game_loop.R5` **Dynamics are played, not ridden.**
  - Evidence: per track, the gain and the section automation across the cycle; the automation values in the last and the first bar.
  - Fail when: a track's gain plus automation leaves ±2 dB of its starting value; or an automated value in the cycle's last bar differs from its value in the first bar.

- `mix.game_loop.R6` **The layers were measured alone and together.**
  - Evidence: the ledger block; for the low level, the `listen --low-level` report it quotes (the mix and each layer: audible, thin, gone).
  - Fail when: the ledger lacks a loudness figure for one of the declared layers alone, or for their sum, or does not state the mono and low-level checks.
