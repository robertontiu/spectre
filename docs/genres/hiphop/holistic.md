# Hip hop: Holistic pass (genre config)

Nothing replaces or switches off the shared doc: [docs/steps/holistic.md](../../steps/holistic.md) applies whole.

## Rules

- **holistic.hiphop.R1** [tool] After the pass the backbeat check, the kick-against-808 masking check and the low-end mono check pass as before. *Checks:* `groove.backbeat_share`, `clarity.masked_share` (808 against kick), `mix.low_end_mono` (inside `holistic.no_regression`). *Source:* [R: reference.md B "The shared core"]; V2 7.1.
- **holistic.hiphop.R2** [guide] The usual connected fix is the low end across three layers: the kick's tune (palette), the 808's notes (groove), the notch or duck (mix). Change the tuning first. *Source:* [R: reference.md "Aggressive hip hop"; LESSONS.md session 008].

## Rule room

**Fixed 100% on scope**, as shared.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.no_regression` | includes the three checks named in R1 | error | V2 7.1 | R1 |
| all other `holistic.*` checks | as shared | shared | shared | holistic.general |
