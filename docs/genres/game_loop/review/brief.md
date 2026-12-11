# Review: Brief (game_loop)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md). Floors, never taste.

**You receive:** the user's prompt, the `brief` layer, the ledger block, the check results. **You do not judge** whether the feeling is well chosen or the tempo is the best one inside its range.

## Goals

- `brief.game_loop.R3` **The game's needs are written down.**
  - Evidence: the brief's `constraints`; its `length`.
  - Fail when: one of the lines `loop`, `intro`, `layers`, `family`, `sfx_room` is missing; or the length is not also given as a bar count at the proposed tempo; or that bar count is not a multiple of 8.

- `brief.game_loop.R5` **No climax, no ending.**
  - Evidence: `feeling`, `references`, `constraints`.
  - Fail when: the brief asks for a build to a peak, a climax, a final cadence or an ending, unless the user's prompt asks for it in so many words (then the brief must carry a `deviation`).
