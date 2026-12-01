# Psytrance: Melody (with the second Palette pass)

Genre config for step 4 (Melody). Read the shared doc [docs/steps/melody.md](../../steps/melody.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

The second musical step, merged with a second Palette pass: one agent designs the lead, acid and FX sounds **and** writes what they play, because here the sound's modulation is the line [I S12]. It writes the `melody` layer and adds to the `palette` layer (see [palette.md](palette.md) for the sound rules; this file covers the notes). The same producer order: after drums, bass and groove elements, a producer moves on to leads and sequences [V S6].

## What is written

- **The conversation:** leads, acid lines and FX are sound design that answer each other. Psy has no verse and chorus [R S1, S2]. The voices enter in 8-bar answers [R S1, S5].
- **Motifs, not themes, in the drive:** acid squelch (303 lines with accents and slides), FM sweeps, gated and filtered stabs, short riffs.
- **The theme, in the big breakdown:** the most melody of the track; in festival psy a supersaw theme; then the lead answers the theme in the main drop [R S2, S4, S1, S5].
- **`progressive`:** fewer leads; the groove is the hook. **`night`:** less melody, more FX.

Accents, slides and the movement of cutoff and FM index are **performance** (written by the merged Detail + Performance step), not notes.

## The owner's verdict this step exists to prevent

On one track the owner heard the first part as a masterpiece and the second as a different song, with nothing holding the two acts together. The breakdown brought a glockenspiel stating a carol and a new lead; its material appeared for the first time at 60% of the track, with material none of act 1 played, and the act-1 riffs were reduced to the bass. A shared key and a shared kick were not enough [R S9]. After a revision the owner still heard two acts at 53% of act 2's cells heard in act 1; the flag now sits at 58% shared cells and a best-match motif of 0.45 [R S9].

So: the breakdown's theme is **grown from a drive motif or foreshadowed by one**, and that is decided here, where both are written.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| melody.general.R1 `melody.range` | per voice; span at most 24 semitones for acid and FM voices (octave jumps are the idiom), 19 for the theme | hand-tuned |
| melody.general.R6 `melody.motif_recurrence` | 40% (shared), measured per voice | hand-tuned |

## Shared rules, overridden

- melody.general.R2: off for acid, FM and stab voices; on for the breakdown theme. Reason: octave jumps, repeated notes and slides are the idiom of the motifs.
- melody.general.R3: off for acid, FM and stab voices. Reason: as R2.
- melody.general.R9: off for motifs; on for the breakdown theme. Reason: a looping motif has no climax note.

## Rules

- **melody.psytrance.R1** [tool] Each drive motif is a cell of 1 to 4 bars that repeats; the breakdown theme is 8 or 16 bars. *Check:* `melody.hook_length` (per voice). *Source:* [S S1, S2]; the cell limit is hand-tuned.
- **melody.psytrance.R2** [tool] The two acts share material: of the 4-note cells of everything written for the big breakdown and after it, at least 58% occur in the motifs of the first half, or the best-match motif score between the halves is at least 0.45. *Check:* `coherence.two_songs` (run on the `melody` layer at this step). *Source:* [M S9].
- **melody.psytrance.R3** [judge] The voices converse: the ledger names at least two voices (two leads, or a lead and an FX voice) and who answers whom, and in the layer one rests or holds while the other speaks. In the `progressive` and `night` strands one voice is enough if the ledger says the groove or the FX is the other. *Source:* [S S1, S2].
- **melody.psytrance.R4** [judge] The breakdown's theme has a stated origin: the ledger names the drive motif it grows from and the transformation (slowed, re-voiced, an octave up, its rhythm recast), or the fragment of it that will be heard before the breakdown and where (an open item for Form). *Source:* [R S9].
- **melody.psytrance.R5** [guide] Write the line and the sound's movement together: a three-note acid figure is nothing until the cutoff and the slides are heard. Hand the movement to Performance as an open item. *Source:* [I S12].
- **melody.psytrance.R6** [guide] When a quoted tune is the seasoning: the bell instrument states 4-8 notes slowly in the breakdown; then the lead takes the same notes as the build's riff, an octave down and in the track's minor key, so the quote becomes the drive. *Source:* [R S11]; hand-tuned.
- **melody.psytrance.R7** [guide] Leave holes for the answer. A voice that never rests has nobody to talk to. *Source:* [R S1, S2].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: short motifs, shared material across the acts, a named conversation, a theme with a stated origin. Free: every note and which voices. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Decisions: each voice and what it answers; the theme and its origin. Locked: the motifs and the theme. Open items: pre-echoes Form must place; movement Performance must write; a chord the theme wants (queue Harmony); the last kick-and-bass trim (queue Loop).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `melody.hook_length` | per voice: the repeating cell's length; the theme's length | motifs 1-4 bars; theme 8 or 16; warn | [S S1, S2, S5]; hand-tuned | R1 |
| `coherence.two_songs` | existing measure, applied to the notes of the `melody` layer split at the big breakdown | at least 58% shared cells or best-match motif at least 0.45; error | [M S9], calibrated on the owner's ear | R2 |
| `scope.layer_ownership` | configured for this merged step: `melody`, and additions to `palette` (no change to entries the Loop step locked) | error | workflow.md | (merge) |
