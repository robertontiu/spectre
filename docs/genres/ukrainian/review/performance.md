# Review: Performance (ukrainian)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/performance.md](../../../steps/review/performance.md) (6 shared goals; 8 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `performance.ukrainian.R4` **Free-rhythm sections are marked and bounded.**
  - Evidence: the `rubato` marks in the performance layer; the form's `free` sections; the harmony under them; the timing-deviation view.
  - Fail when: the lead leaves the grid by more than the timing limit outside a marked section; or a marked section has no drone or held chord under it; or no return bar is marked. If there is no free-rhythm section, this goal passes.

- `performance.ukrainian.R5` **The voice limits hold.**
  - Evidence: the brief's `lead_mode` and subject; the performance layer's voice tracks and their `voice` and `lang` fields; the ledger's credit line.
  - Fail when: a sung voice sounds outside `voice` mode; or words are sung in a language or on a voice the config excludes; or a Lotte V voice sings words in a track whose brief states a political subject; or the ledger names no voice and credit.
