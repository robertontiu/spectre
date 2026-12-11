# Review: Holistic pass (game_loop)

Derived from [../holistic.md](../holistic.md). Read with [docs/steps/review/holistic.md](../../../steps/review/holistic.md). Only `[judge]` rules. You cannot hear.

## Goals

- `holistic.game_loop.R1` **The wrap was read.**
  - Evidence: the pass's ledger block; its change records; the open items.
  - Fail when: the block does not say what was found at the wrap; or it names a fault there with neither a change record that closes it nor an open item.
