# Review: Melody (jazz_bigband)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/melody.md](../../../steps/review/melody.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony` and `melody` layers, the ledger block, the check results. **You do not judge** whether the tune is good.

## Goals

- `melody.jazz_bigband.R4` **The tune has a riff-sized motif.**
  - Evidence: the ledger's named motif; the melody layer.
  - Fail when: no motif is named; or the named cell is longer than two bars; or it occurs only once in the tune. A given tune passes if the ledger names a cell of it.
