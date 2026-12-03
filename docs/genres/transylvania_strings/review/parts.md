# Review: Parts (Transylvanian string band)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/parts.md](../../../steps/review/parts.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 6 goals.

This step runs merged with Groove: the same output is also reviewed with [groove.md](groove.md).

## Goals

- `parts.transylvania_strings.R2` **The bass states the pulse and nothing else.**
  - Evidence: the bass part per dance; the table of rhythms in ../groove.md; `passing` marks; the ledger; the `bass.follows_chart` result (a warning is context).
  - Fail when: the bass plays a walking line, a fill or a counter-melody; or more than a few of its notes are not the chord's root and they are neither marked `passing` nor explained in the ledger.

- `parts.transylvania_strings.R3` **The band follows the prímás at every new tune.**
  - Evidence: the form's tune starts; the kontra and bass parts in the bars around each; the ledger's line per tune start (rests, holds the previous chord, or enters with the fiddle).
  - Fail when: a tune start has no such line; the layer does something else than the line says; or every tune of a dance starts with the whole band on the downbeat and the ledger gives no reason.

