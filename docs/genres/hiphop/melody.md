# Hip hop: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). Runs inside the Loop merge. Evidence: [reference.md](reference.md) CRAFT 4, C "Harmony and lead".

## The line here

"A 2-bar motif that repeats with small changes. Simple beats complex" [R: reference.md CRAFT 4]. The layer holds the loop's motif and, in `instrument` mode, the lead's themes for hook and verse where they differ from the motif. In a sampled strand the chopped line (which slice, which pitch) is the melody. The 808's line is in `groove`.

## Rules

- **melody.hiphop.R1** [tool] The motif is at most 4 bars long (the loop's length where the loop is shorter). *Check:* `melody.motif_length`. *Source:* "a 2-bar motif" [R: reference.md CRAFT 4]; the ceiling of 4 is hand-tuned.
- **melody.hiphop.R2** [tool] Across the track's statements of the motif, at least one in four differs from the first by at least one note or rhythm, and none differs in more than half its notes. *Check:* `melody.small_changes`. *Source:* "repeats with small changes" [R: reference.md CRAFT 4]; both thresholds hand-tuned; warn.
- **melody.hiphop.R3** [tool] In `vocal_ready` mode the guide melody stays inside the brief's voice range and every loop stem's motif notes above the 808 leave rests of at least a beat in each 2 bars. *Check:* `melody.phrase_rests`, configured to 2 bars and one beat. *Source:* room for a vocal [R: reference.md "Configuration", Role]; values hand-tuned.
- **melody.hiphop.R4** [judge] In `instrument` mode the lead has something of its own: where the lead's theme and the loop's motif sound together, the ledger states their relation (the lead states the motif, answers it, or plays over it in another register), and the notes agree. *Source:* [I]; parts.general.R11 (lines complement each other) [R].
- **melody.hiphop.R5** [guide] Register is feeling: low and soft for sadness, high and bright for joy, high-register tension over sparse low drones for fear. *Source:* [R: reference.md CRAFT 4].
- **melody.hiphop.R6** [guide] Lead vocabulary by strand: short looped saw melodies and bells (rage); a portamento saw line (G-funk); bells, plucks, keys in minor (streaming trap); a chopped soul or piano phrase (boom-bap). *Source:* [R: reference.md C].

## Rule room

**Fixed 25% / free 75%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R5 | 4 bars without a rest of a quarter note (2 bars and a beat in `vocal_ready`: R3) | hand-tuned |
| melody.general.R6 | motif recurrence at least 60% (a loop genre repeats more than the shared 40%) | hand-tuned |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.motif_length` (new) | the named motif's length in bars | at most 4; warn | CRAFT; hand-tuned | R1 |
| `melody.small_changes` (new) | per motif statement, the share of notes that differ from the first statement | at least one statement in four differs; none by more than 50%; warn | CRAFT; hand-tuned | R2 |
| `melody.phrase_rests` | as shared, configured | 4 bars (2 bars and one beat in `vocal_ready`); error | hand-tuned | R3; melody.general.R5 |
| other `melody.*` checks | as shared | shared (recurrence 60%) | shared | melody.general |
