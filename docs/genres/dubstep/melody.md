# Dubstep: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). Runs inside the Loop merge and is small. The lead of this genre is the mid-bass riff, and it is written in the `groove` layer ([loop.md](loop.md) "Which layer holds what"). The `melody` layer holds **melodic themes only**.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## What goes in the layer

- A `hook_ref`: the groove track or tracks that carry the hook.
- By strand: `deep`, `riddim`, `tearout`: at most a short motif (2-8 notes) for the intro and breakdown, or nothing. `melodic`: a topline or guide melody and plucked or arpeggio themes over the chords. `colour`: the top line that the chord-ringing bass traces. The melody, if any, lives in the breakdowns and intros [R S6].
- A layer with a `hook_ref` and no theme is complete.

## Rules

- **melody.dubstep.R1** [tool] The layer has a `hook_ref` naming an existing groove track, or a theme marked as the hook. *Check:* `melody.hook_ref`. *Source:* the bass is the lead [R S6]; the field is this config's proposal.
- **melody.dubstep.R2** [tool] A motif for the intro and breakdown stays inside an octave and inside the key and mode the Loop step locks. *Check:* `melody.range`, span at most 12 (strands other than `melodic`, `colour`). *Source:* [I]; hand-tuned; warn.
- **melody.dubstep.R3** [judge] A theme that appears in the intro or breakdown is related to the riff: the ledger names what they share (pitches, a rhythm cell, a contour), and the notes show it; or the ledger declares the contrast as the point (beauty against brutality in the `melodic` strand). *Source:* a through-line across sections [R S11]; the motif heard once, clean, in the intro [R S10]; `melodic` contrast [R S3].
- **melody.dubstep.R4** [guide] No heroic lead over the drop. A minor-key hero line over a heavy drop reads as a boss fight; a supersaw lift reads as melodic catharsis. Use them only when the brief asks for those. *Source:* [R S10].
- **melody.dubstep.R5** [guide] State the motif once, clean, before the bass takes it or destroys it. *Source:* [R S10].

## Rule room

**Fixed 25% / free 75%**, as shared. The layer is small here; nothing is fixed about a theme beyond the shared floors and its tie to the riff. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- melody.general.R1 to R6, R9 to R11: apply to themes in the `melody` layer only, never to the bass riff. Reason: the riff is groove material (one repeated pitch with a moving rate is a valid riff). Source: [R S5] (riddim's motif; [palette.md](palette.md)).
- melody.general.R6, R10: off when the layer holds only a `hook_ref`. Reason: there is no theme to test.
- melody.general.R13 (`vocal_ready`): applies in the `melodic` strand only; see [README.md](README.md) "Lead mode".

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.hook_ref` (new) | the layer names an existing groove track as the hook, or marks a theme as the hook | error | this config | R1 |
| `melody.range` | motif span | at most 12 semitones outside `melodic`, `colour` (19 there); warn | hand-tuned | R2 |
| other `melody.*` checks | as shared, on themes only; skipped when the layer has none | shared defaults | shared | melody.general |
