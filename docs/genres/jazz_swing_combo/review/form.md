# Review: Form (jazz_swing_combo)

Derived from [../form.md](../form.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/form.md](../../../steps/review/form.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony`, `melody` and `form` layers, the ledger block, the check results (in this genre `coherence.two_songs`, `events.drought_bars` and `events.highlight_drought` arrive as `warn` context and do not fail anything by themselves), the energy and in/out views. **You do not judge** whether the roadmap is interesting or the solos are in the best order.

## Goals

- `form.jazz_swing_combo.R5` **Head, solos, head.**
  - Evidence: the section list with each section's `lead` and `chorus` fields; the ledger.
  - Fail when: a solo comes before any statement of the head; or there is no solo chorus; or the head does not return before the tag; and the ledger does not name the departure with a reason.

- `form.jazz_swing_combo.R6` **The band ends it.**
  - Evidence: the last sections; the ledger's stated ending.
  - Fail when: the track ends by fading out music that is still running; or the ending is none of a tag, a turnaround vamp, a held chord or a ritardando and the ledger gives no reason. A fade of the final chord's ring passes.

- `form.jazz_swing_combo.R7` **Every solo has a soloist and a peak.**
  - Evidence: each solo section's `lead` and `solo_peak`; the palette's cast.
  - Fail when: a solo section names no soloist, names an instrument that is not in the cast, or has no `solo_peak`.
