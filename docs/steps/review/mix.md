# Review: Mix

Derived from [../mix.md](../mix.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `mix` layer, the ledger (this block and the performance and detail blocks), the check results (spectrum, clarity, mono, width, phone, contour, including `warn` results) and the spectrum, masking and stereo views. **You do not judge** whether the mix sounds good, clear, warm or deep. You cannot hear it. You check that problems the numbers show were dealt with in the way the doc requires.

## Goals

- `mix.general.R14` **Arrangement problems are sent back, not mixed over.**
  - Evidence: the `clarity.masked_share`, `clarity.role_empty` and `mix.eq_extreme` results; the ledger's decisions and open items; queued requests.
  - Fail when: a stem flagged as masked beyond the limit, an empty core role, or an EQ move over the limit has no entry in the ledger saying it was removed by a mix move, queued to Parts, Palette or Groove, or left for a stated reason. Name the stem or role.

- `mix.general.R15` **The balance follows the stated hierarchy.**
  - Evidence: the hierarchy in the ledger; stem loudness in the peak section (clarity table); the genre config's note on what leads.
  - Fail when: no hierarchy is stated; or an element is louder in the peak section than one ranked two or more places above it, and neither the ledger nor the genre config explains it.

- `mix.general.R16` **The space has a concept, and the sends agree with it.**
  - Evidence: the space concept in the ledger; each track's sends; the returns' types and lengths.
  - Fail when: no concept is stated; or sources stated as near have larger sends to the long reverb than sources stated as far; or the lead is the wettest source and the brief does not ask for distance.

- `mix.general.R17` **The mix keeps what was locked.**
  - Evidence: the performance block's locks and its lead loudness span; the lead's span in the premaster (`performance.loudness_span` re-run); the detail block's locked stops and silences; level in those bars.
  - Fail when: the lead's span has shrunk below the genre's minimum or by more than half; or a locked silence or stop now carries reverb or delay tails above the level the detail block recorded.

- `mix.general.R30` **The depth plan is written and the moves follow it.**
  - Evidence: the ledger's front and back lists and the moves for each source behind; the `mix.front_back`, `mix.shared_space` and `mix.aliasing` results (warnings included); queued requests.
  - Fail when: no source is named as in front or behind; or a source stated as behind has no move that puts it there (level, shared-room send, pre-delay, high cut); or a warning from one of the three checks has no mix move, queued request or stated reason in the ledger. Name the source or the check.
