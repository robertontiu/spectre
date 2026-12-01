# Joc țigănesc: Holistic pass (genre config)

Adds to [docs/steps/holistic.md](../../steps/holistic.md). **Nothing genre-specific beyond three reminders**; the shared doc and its checks apply unchanged.

## Rules

- **holistic.joc_tiganesc.R1** [guide] The usual late faults here are an unplayable double stop, vibrato that crept onto sixteenths at a slow tempo, and a tobă stroke sitting on a bass note. Fix the note or the tuning, not the level. *Source:* [R: docs/LESSONS.md, 010].
- **holistic.joc_tiganesc.R2** [guide] Do not touch the țiitură to make a round "more interesting": its sameness is locked on purpose. *Source:* parts.joc_tiganesc.R2; [R: LESSONS.md, 010].
- **holistic.joc_tiganesc.R3** [guide] Do not add an instrument, an air layer or a second reverb here (holistic.general.R7). *Source:* V2 section 5 [R]; mix.joc_tiganesc.R1, R2.

## Rule room

**Fixed 100% / free 0%**, as shared (hand-tuned). Fixed: the scope of the pass, as shared (the genre adds only `[guide]` reminders). Free: nothing by design; the fixes inside the scope are the pass's own. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

No genre check. `holistic.no_regression` re-runs this genre's enabled checks, including `groove.afterbeat`, `parts.tiitura_constant`, `performance.vibrato_placement` and `performance.double_stop_playable`.
