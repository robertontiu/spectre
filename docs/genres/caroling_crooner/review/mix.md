# Review: Mix (caroling_crooner)

Derived from [../mix.md](../mix.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/mix.md](../../../steps/review/mix.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `mix` layer, the ledger block, the check results (spectrum against the target, clarity, width), the stem levels per section. **You do not judge** whether the balance is beautiful. You cannot hear it.

## Goals

- `mix.caroling_crooner.R8` **The curve is not bought with noise or air.**
  - Evidence: the `spectrum.target_dev` result at 2.5-12.5 kHz; the filters on brushes, hi-hat, ride and sleigh bells before and after this step; the mix bus EQ; the ledger.
  - Fail when: the premaster is under the target at 2.5-12.5 kHz and the ledger does not record it with its cause; or this step opened a static-guard filter, raised a noise stem or the sleigh bells, or added a high shelf on the mix bus, and the ledger ties that move to the deficit.

- `mix.caroling_crooner.R9` **In strand classic the narrowing is stated.**
  - Evidence: the brief's `strand`; the pans; the `mix.width` result; the ledger.
  - Fail when: `strand` is `classic` and the ledger does not say how the image was narrowed, or does not give the resulting width reading. Passes for the default strand.
