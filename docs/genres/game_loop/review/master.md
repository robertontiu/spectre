# Review: Master (game_loop)

Derived from [../master.md](../master.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/master.md](../../../steps/review/master.md). You cannot hear; you do not judge whether the master sounds good.

**You receive:** the brief, the `master` layer, the master report, the loop tool's `loop.json` where it exists, the ledger block, the check results.

## Goals

- `master.game_loop.R2` **The loop and its stems are made and reported.**
  - Evidence: the ledger block; `loop.json` (length in samples and bars, stems, their sum against the loop, loudness and true peak on repeat, the seam report).
  - Fail when: the ledger lacks the loop's length in bars and samples, the statement that all stems have that length, the stems' sum against the loop, the loop's true peak on repeat, or the seam verdict; or `loop.json` contradicts a figure the ledger gives; or an item the report marks as failed is not listed under the ledger's open items.

- `master.game_loop.R4` **The master added nothing the mix kept out.**
  - Evidence: the master layer's overrides against the genre's settings; the ledger's reasons.
  - Fail when: an override boosts bands at 2 kHz or above, widens the image or changes `dynamics`, and the ledger gives no measured reason for it.
