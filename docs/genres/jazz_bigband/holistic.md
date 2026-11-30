# jazz_bigband: Holistic pass

Genre config for [docs/steps/holistic.md](../../steps/holistic.md). Read that doc whole first; little here is genre-specific. The pass is rare and changes as little as possible.

## What the genre adds

- **Where a big-band problem usually starts** [I, from the sources in parts.md and mix.md; no track of ours exists]: a soloist buried by backgrounds is a Parts problem (thin the backgrounds); a section that does not read as one instrument is a Performance problem (the chairs' spread and articulation); a high point that is not the loudest section is a Form or Performance problem (something was not held back); crowded low mids in a tutti are a voicing problem.
- **Never the tune.** The melody layer and the lead lines Parts locked are not changed.
- **`warn` results are not a worklist.** `coherence.two_songs`, `events.drought_bars` and `events.highlight_drought` are `warn` in this genre ([form.md](form.md)); the pass acts on them only where an open item or a failed review item names the same place.

## Rules

- **holistic.jazz_bigband.R1** [tool] After the pass the high point is still the loudest section and every chair still has its rests. *Checks:* `form.high_point`, `parts.horn_rest` (both inside `holistic.no_regression`). *Source:* [form.md](form.md) R2; [parts.md](parts.md) R3.
- **holistic.jazz_bigband.R2** [judge] No change record cites only a `warn` result of `coherence.two_songs`, `events.drought_bars` or `events.highlight_drought` as its cause. *Source:* control-run1-analysis.md 6 (measured on the combo control) [R].
- **holistic.jazz_bigband.R3** [guide] Thin before you lower: take a chair or a background out before turning a section down. *Source:* PRODUCTION.md 2, point 7 [R]; Mossman ("simpler is better") [V].

## Rule room

**Fixed 100% / free 0% on scope**; the fixes themselves are free. The shared value.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.no_regression` | every step's enabled checks before and after, at this genre's severities | no pass turns into a fail; error | V2 7.1 | R1, shared R3 |
| `form.high_point`, `parts.horn_rest` | as in [form.md](form.md) and [parts.md](parts.md) | as there | as there | R1 |
| `holistic.change_budget`, `holistic.change_has_cause`, `holistic.locks_intact`, `holistic.contour_delta`, `scope.layer_ownership` | as shared | shared defaults | shared | shared R1, R2, R4-R6 |

`holistic.change_budget` note: 5% of note events in the `parts` layer of a 13-horn chart is a large number of notes; the shared share stands until a track shows otherwise.

## Sources

- [R] docs/v2/control-run1-analysis.md 6; docs/PRODUCTION.md 2. [V] Mossman ([workflow.md](workflow.md)).
