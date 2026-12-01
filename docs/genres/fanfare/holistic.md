# Fanfare: Holistic pass (genre config)

Adds to [docs/steps/holistic.md](../../steps/holistic.md). **Nothing genre-specific beyond three reminders**; the shared doc and its checks apply unchanged.

## Rules

- **holistic.fanfare.R1** [guide] The usual late faults to look for here: an afterbeat horn whose attack arrives late at tempo, a tuba note below its range, an ornament that landed on a semiquaver, a cymbal that sits over the reeds. Fix the note, the length or the instrument's setting, not the level. *Source:* the engine limits in [palette.md](palette.md) [R]; [I].
- **holistic.fanfare.R2** [guide] Do not touch the beat to make a strain "more interesting": the fixed pulse is the idiom. *Source:* groove.fanfare.R1; [V: TOL pp. 71-72].
- **holistic.fanfare.R3** [guide] Do not add an instrument, a second reverb or a low layer under the tubas here (holistic.general.R7). *Source:* V2 section 5 [R]; palette.fanfare.R1, R2.

## Rule room

**Fixed 100% / free 0%**, as shared (hand-tuned). Fixed: the scope of the pass, as shared (the genre adds only `[guide]` reminders). Free: nothing by design; the fixes inside the scope are the pass's own. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

No genre check. `holistic.no_regression` re-runs this genre's enabled checks, including `palette.brass_band_cast`, `groove.duple_pulse`, `melody.period_close`, `performance.ornament_on_long` and `performance.detached_runs`.
