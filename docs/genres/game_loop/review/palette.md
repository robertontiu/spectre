# Review: Palette (game_loop)

Derived from [../palette.md](../palette.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/palette.md](../../../steps/review/palette.md). You cannot hear; you do not judge whether the instruments are well chosen.

**You receive:** the brief, the `palette` layer, the ledger block, the check results.

## Goals

- `palette.game_loop.R1` **Every track has one layer.**
  - Evidence: the ledger's list of tracks per layer; the palette's tracks; the brief's `layers` line.
  - Fail when: a track is in no layer or in two; or a layer the brief names has no track; or the ledger has no such list.

- `palette.game_loop.R4` **No transient devices.**
  - Evidence: the palette's tracks and their instruments.
  - Fail when: a track's instrument is an impact, hit, riser, whoosh, braam or crash cymbal, or a drum track declares a rimshot piece.

- `palette.game_loop.R5` **Weak and fallback casts are stated.**
  - Evidence: the palette's instruments against `engine/genres/game_loop/pool.json`; the ledger.
  - Fail when: a track plays a role's `fallback`, or the `frame_drum` role, and the ledger does not say so with the rating.
