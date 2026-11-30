# Review: Master

Derived from [../master.md](../master.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `master` layer, the master report, the genre's `master` and `master_by_strand` settings, the ledger (this block and the mix block), the check results (including `warn` results) and the loudness and tonal-balance views. **You do not judge** how the master sounds, whether it is loud enough to taste, or whether the genre's target is the right one. You do not approve the track for release: only the owner does, by ear.

## Goals

- `master.general.R12` **Every report warning is dealt with.**
  - Evidence: the report's `warnings`, `eq_at_limit` and every `warn` check result; the ledger's decisions and open items; queued requests to Mix.
  - Fail when: a warning has no entry saying it was fixed by an allowed setting, queued to Mix, or accepted for a reason that cites a rule or a measurement. Name the warning.

- `master.general.R13` **The strand and dynamics path match the brief.**
  - Evidence: the brief's `genre` and `strand`; the master layer's genre, strand and `dynamics`; the genre config.
  - Fail when: the brief names a strand and the master uses another; or the brief names none and the ledger does not say which strand was chosen and why; or the dynamics path differs from the one the genre config gives that strand, with no override entry.

- `master.general.R14` **Every override has a measured or documented reason.**
  - Evidence: each setting that differs from `engine/genres.json`; its reason in the ledger.
  - Fail when: an override has no reason; or its reason is a preference with no measurement or doc rule behind it. If there are no overrides, this goal passes.
