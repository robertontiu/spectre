# Review: Melody

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `melody` layer, the harmony layer, the ledger block, the check results (including `warn` results) and the piano-roll, contour and range views. **You do not judge** whether the tune is memorable, moving or original, or whether its notes are well chosen.

## Goals

- `melody.general.R10` **The line is built from a motif.**
  - Evidence: the motif the ledger names; the first phrase; later phrases; the `melody.motif_recurrence` result.
  - Fail when: the ledger names no motif; or the named figure is not in the first phrase; or it does not return at least twice, the same or recognisably varied (transposed, with a changed ending, in longer or shorter note values, inverted). Name the phrases checked.

- `melody.general.R11` **Phrases have ends, and they sit on the harmony's ends.**
  - Evidence: the phrase marks; the last note of each phrase and what follows it; the harmony layer's phrase and section ends.
  - Fail when: a marked phrase runs straight into the next with no longer note or rest; or phrase ends repeatedly fall away from the chart's phrase ends and the ledger gives no reason.

- `melody.general.R12` **A quoted or given tune is cut at phrase boundaries.**
  - Evidence: the brief's `given` material or any quote the ledger names; where the layer starts and stops it.
  - Fail when: a quote begins after its phrase's pickup notes or ends before its phrase's last note. If nothing is given or quoted, this goal passes.

- `melody.general.R13` **In `vocal_ready` mode, the guide melody is singable as written.**
  - Evidence: `lead_mode` and the voice range in the brief; `melody.range` and `melody.phrase_rests` results; the genre config's limits for a voice.
  - Fail when: notes lie outside the stated voice range; a phrase starts with no rest before it; or a passage is faster than the genre config allows for a voice. In `instrument` and `voice` modes this goal passes.
