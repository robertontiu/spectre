# Cool jazz: Holistic pass (genre config)

Adds to [docs/steps/holistic.md](../../steps/holistic.md). Nothing in the craft of this pass is specific to the genre. Two limits follow from the genre's priorities ([workflow.md](workflow.md)).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| holistic.general.R1, change budget | as shared (3 layers; 5% of events; 10% of parameters) | hand-tuned (shared) |
| holistic.general.R5, contour | within 1 LU (shared); the genre's whole span may be only 3 LU, so a 1 LU move is a third of it: any section-level change is recorded with the span before and after | [form.md](form.md); [I] |

## Rules

- **holistic.jazz_cool.R1** [tool] The pass changes no note of the head (melody layer) and no note of a part declared `counter` or `harmonised` in a head statement, except to close an item that names those bars. *Check:* `holistic.genre_locks` (locks `head` and `head_parts`; a change record with `"lock": "head"` or `"head_parts"` opens one), beside the shared `holistic.locks_intact`. *Source:* the priority order (Melody, then Parts) [R: workflow.md]; holistic.general.R4.
- **holistic.jazz_cool.R2** [guide] If the worklist says the track is too even, the fix is almost never level. Look first at whether a chorus repeats the one before it (form.jazz_cool.R3). *Source:* [I]; holistic.general.R12.

## Rule room

**Fixed 100% / free 0%**, as shared (hand-tuned). Fixed: the scope of the pass, as shared, and the notes of the head and of declared counter and harmonised parts (R1). Free: nothing by design; the fixes inside the scope are the pass's own. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.genre_locks` | the head (melody notes) and the parts declared `counter` or `harmonised` in head statements, against the snapshot | error | this config | R1 |
| `holistic.change_budget`, `holistic.change_has_cause`, `holistic.no_regression`, `holistic.contour_delta`, `scope.layer_ownership` | as shared | shared | shared | holistic.general |

## Sources

[R] [workflow.md](workflow.md); docs/steps/holistic.md.
