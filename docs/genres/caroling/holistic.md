# Caroling: Holistic pass (genre config)

Adds to [docs/steps/holistic.md](../../steps/holistic.md). **Nothing genre-specific beyond three reminders**; the shared doc and its checks apply unchanged.

## Rules

- **holistic.caroling.R1** [guide] A given tune is never changed in this pass (holistic.general.R4 already locks it); neither is the bass line without re-running the outer-voice check of Harmony. *Source:* [workflow.md](workflow.md), priority order; [R: reference/carols.md].
- **holistic.caroling.R2** [guide] The usual late faults here are a part crossing after an octave change and a phrase end where one part forgot to lift. Fix the note, not the level. *Source:* [I] from parts.caroling.R1 and performance.caroling.R1.
- **holistic.caroling.R3** [guide] Do not add a verse, a descant or a bell layer here: those are Form's and Parts' devices (holistic.general.R7). *Source:* V2 section 5 [R].

## Checks needed

No genre check. `holistic.no_regression` re-runs this genre's enabled checks, including `parts.satb_texture`, `parts.voice_parallels` and `performance.phrase_lift`.
