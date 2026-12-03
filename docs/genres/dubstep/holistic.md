# Dubstep: Holistic pass (genre config)

Nothing replaces or switches off the shared doc: [docs/steps/holistic.md](../../steps/holistic.md) applies whole. Two genre notes.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## Rules

- **holistic.dubstep.R1** [tool] After the pass the genre's hard core still holds: the sub checks, the half-time check and the pre-drop gap pass as they did before. *Checks:* `clarity.sub_purity`, `bass.sub_fundamental`, `groove.halftime_backbeat`, `detail.predrop_gap`, `mix.low_end_mono` (inside `holistic.no_regression`). *Source:* [R S3]; V2 7.1.
- **holistic.dubstep.R2** [guide] The usual connected fix here is at the drop's downbeat: the kick's sub-layer pitch, the sub's first note and the impact's body are three layers (palette, groove, detail) that only work together. Change the smallest one. *Source:* [R S11].
- **holistic.dubstep.R3** [guide] Check that the planned energy relation of the drops survived the mix (017 planned drop 2 at 1.5-2 LU under drop 1 and got 1.1). If it did not, the item is Mix's or Form's; leave it open if it needs more than a level step. *Source:* [R S11].

## Rule room

**Fixed 100% on scope**, as shared. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.no_regression` | includes the five checks named in R1 | no pass turns into a fail; error | V2 7.1 | R1 |
| all other `holistic.*` checks | as shared | shared | shared | holistic.general |
