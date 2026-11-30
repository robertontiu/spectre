# Review: Master (dubstep)

Derived from [../master.md](../master.md). Read with [docs/steps/review/master.md](../../../steps/review/master.md) (3 shared goals; 4 in all). An EQ band at its limit below the track's root, reported with that reason, is an accepted warning under `master.general.R12`.

## Goals

- `master.dubstep.R6` **The drop's short-term loudness is reported and the choice is stated.**
  - Evidence: the ledger block's readout; the master report's short-term figure for the loudest drop; the `--lufs` used; the override list.
  - Fail when: the ledger gives only the integrated figure; or `--lufs` differs from the strand's value with no statement of why.
