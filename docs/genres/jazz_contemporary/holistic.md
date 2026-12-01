# Contemporary jazz: Holistic pass (genre config)

Adds to [docs/steps/holistic.md](../../steps/holistic.md). Nothing in the craft of this pass is specific to the genre. One limit follows from the genre's priorities ([workflow.md](workflow.md)).

## Rules

- **holistic.jazz_contemporary.R1** [tool] The pass changes no meter, grouping or cycle length and no note of the ostinato, except to close an item that names those bars. *Check:* `holistic.genre_locks` (locks `meter` and `ostinato`; a change record with `"lock": "meter"` or `"ostinato"` opens one), beside the shared `holistic.locks_intact`. *Source:* the priority order (the cycle ranks above every later step) [R: workflow.md]; holistic.general.R4.
- **holistic.jazz_contemporary.R2** [guide] After any change, recount: a note moved by one pulse in a layered cycle moves every realignment after it. Re-run the `cycle` checks before anything else. *Source:* groove.jazz_contemporary.R3; holistic.general.R3.

## Rule room

**Fixed 100% / free 0%**, as shared (hand-tuned). Fixed: the scope of the pass, as shared, and the meter, grouping, cycle lengths and the ostinato's notes (R1). Free: nothing by design; the fixes inside the scope are the pass's own. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.genre_locks` | groove.marks.meter (meter, grouping, cycle) and the groove layer's bass notes, against the snapshot | error | this config | R1 |
| `holistic.change_budget`, `holistic.change_has_cause`, `holistic.no_regression`, `holistic.contour_delta`, `scope.layer_ownership` | as shared | shared | shared | holistic.general |

## Sources

[R] [workflow.md](workflow.md); docs/steps/holistic.md.
