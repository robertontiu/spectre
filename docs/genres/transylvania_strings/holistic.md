# Transylvanian string band: Holistic pass (genre config)

Adds to [docs/steps/holistic.md](../../steps/holistic.md). **Nothing genre-specific beyond three reminders**; the shared doc and its checks apply unchanged.

## Rules

- **holistic.transylvania_strings.R1** [guide] The usual late faults of a three-player band are a kontra chord outside its compass, a bass note that fights the fiddle's drone string, and a tempo step the band takes a bar late. Fix the note or the bar, not the level. *Source:* [I], from [parts.md](parts.md) and [form.md](form.md).
- **holistic.transylvania_strings.R2** [guide] Do not even out the accompaniment's sameness or the limp to make a dance "more interesting", and do not turn a major chord under a minor third into a minor chord. Both are locked on purpose. *Source:* groove.transylvania_strings.R1; harmony.transylvania_strings.R1.
- **holistic.transylvania_strings.R3** [guide] Do not add an instrument, a drum, an air layer or a second reverb here (holistic.general.R7). *Source:* V2 section 5 [R]; palette.transylvania_strings.R1.

## Rule room

**Fixed 100% / free 0%**, as shared (hand-tuned). Fixed: the scope of the pass, as shared (the genre adds only `[guide]` reminders). Free: nothing by design; the fixes inside the scope are the pass's own. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

No genre check. `holistic.no_regression` re-runs this genre's enabled checks, including `palette.string_band`, `form.dance_cycle`, `groove.kontra_rhythm`, `parts.kontra_voicing`, `harmony.major_mixture` and `harmony.pillar_roots`.
