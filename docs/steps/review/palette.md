# Review: Palette

Derived from [../palette.md](../palette.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `palette` layer, the genre config for this step, the ledger block, the check results and the stack view. **You do not judge** whether a sound is beautiful, modern or right for the feeling. You cannot hear it.

## Goals

- `palette.general.R9` **Every layer of a stack has its own job.**
  - Evidence: each stack's layers and their stated role or purpose; the stack view's shares per region.
  - Fail when: a layer states no purpose; two layers of one stack state the same purpose; or a layer's stated purpose is contradicted by the stack view (it claims "air" and has no share above 6 kHz). Name the stack and the layers.

- `palette.general.R10` **The core sounds are tied to the brief, and none is a listed wrong sound.**
  - Evidence: the palette's one-line reason per core sound; the brief's `feeling`, `strand`; the genre config's "nearest wrong sounds".
  - Fail when: a core sound has no stated reason; the reason does not refer to the brief's feeling or frame; or a chosen sound appears in the genre's wrong-sounds list for this strand or era.

- `palette.general.R11` **The lead mode is respected.**
  - Evidence: `lead_mode` in the brief; the tracks whose role is `lead`.
  - Fail when: `vocal_ready` and a lead instrument is cast; or `voice` and an instrument is cast as the lead alongside the voice (an instrument that answers between phrases passes).

- `palette.general.R20` **A ported track is cast fresh.**
  - Evidence: `brief.port`; the palette's tracks (`inst`, `layers`, `preset`) and their reasons; `port/v1-project.json` for the v1 instruments.
  - Fail when: in a ported track a track's instrument, preset or layer stack is the v1 one or is named as matching it, or a track is left uncast; or in a composition port a kept part sounds outside its new instrument's range and no request was filed. A track that is not ported passes.
