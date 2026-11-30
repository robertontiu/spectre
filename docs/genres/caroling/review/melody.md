# Review: Melody (caroling)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/melody.md](../../../steps/review/melody.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 6 goals.

For a **given** tune the shared goals `melody.general.R10` and `R11` are read against the tune's own motif and phrase table (it cannot be changed), and pass when the ledger names them. **You do not judge** whether an original tune is memorable or moving.

## Goals

- `melody.caroling.R4` **An original tune is a strophic verse.**
  - Evidence: the ledger's phrase plan; the melody layer's phrase marks and note lengths.
  - Fail when: there is no phrase plan; or the verse is not four or eight phrases of two or four carol bars (with or without a refrain); or a phrase ends on a note shorter than a beat; or no phrase returns inside the verse. If the whole tune is a given carol, this goal passes.

- `melody.caroling.R5` **Every quoted phrase has a named, allowed source.**
  - Evidence: the ledger's statement of sources; the `given` marks in the melody layer; the result of `melody.given_source_verified`.
  - Fail when: a section marked `given` or `quote` has no source in the ledger; or the ledger names a carol outside the verified list, or a tune first published in 1929 or later; or the ledger does not state that the rest is original. (You are not asked to recognise unnamed quotations.)
