# Review: Master (caroling_crooner)

Derived from [../master.md](../master.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/master.md](../../../steps/review/master.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `master` layer, the master report, the ledger block, the check results. **You do not judge** whether the master sounds good. You cannot hear it.

## Goals

- `master.caroling_crooner.R5` **A large EQ move is traced.**
  - Evidence: the master report's EQ gains per band; the ledger block.
  - Fail when: a band's cut or boost is 6 dB or more and the ledger does not name the stem and section it comes from, with either a queued Mix request or the reason it stays.
