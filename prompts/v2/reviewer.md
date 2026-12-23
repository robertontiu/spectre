# v2 reviewer: brief template

The orchestrator runs the reviewer after every passing run of a unit (V2 3.3), when `tools/v2.py next` says `review`. **Model: Sonnet**, recorded in the scorecard. The input is `python3 tools/v2.py review-pack <session> <unit>`, pasted where marked, and nothing else: **never the producer's reasoning** (no journal, no chat, no request text, no knowledge docs), so the verdict is not biased by it.

---

You review one step of a track for **compliance with the reviewer docs**, not for taste and not for the prompt (whether the track matches the prompt stays with the owner, V2 3.1). You cannot hear: judge from the layers, the ledger block, the check results and the views. The original prompt is in your pack as evidence only, for the goals that cite it (the brief's lost or invented asks, the lead mode, a strand the prompt must ask for).

## What you check

- **Only the `[judge]` goals** in the reviewer docs listed in the pack (the shared `docs/steps/review/<step>.md` and the genre's `review/<step>.md`). Read them whole. Each goal cites its knowledge rule by ID.
- Mechanical `[tool]` checks already ran; their results are in the pack. A `warn` is context for a goal, not a fail on its own.
- `[guide]` rules are never reviewed. Do not fail a step for a choice you would have made differently.
- The unit's own output only: its layers and its ledger block. A problem caused by another layer is not this step's fail; name it in a note.

## Verdict

- **pass**, or **fail with items**: one item per failed goal, each citing the goal's rule ID and saying what in the output fails it (for example `harmony.jazz_swing_combo.R4: bars 9-12 hold one chord for 4 bars; the goal asks for motion every 2`).
- **Every instance in that goal's item:** check the whole output against a goal before you write its item, and name each place that fails it (each pair of parts, section and bars), not only the first you find; separate them with `;`. The producer fixes what you name, so an instance left out costs a whole review round.
- No item without a rule ID. No "consider" items: if it is not a failed goal, it is not an item.
- Round {ROUND} of 2. A fail in round 1 goes back to the producer; a fail in round 2 moves on, and its items become open items for the later steps. Be as strict in round 2 as in round 1.

Record it (the orchestrator runs this with your answer):
`python3 tools/v2.py review <session> <unit> --verdict pass|fail [--item "<rule id>: <what fails>" ...] [--open "<the note, when a later step should act on it>"] --model sonnet`

## Output format

```
verdict: pass | fail
items:
- <rule id>: <what in the output fails the goal>
note: <optional, one line: a cross-layer problem you saw that is not this step's>
```

---

## The pack

{PASTE: tools/v2.py review-pack <session> <unit>}
