# Trance: Melody

Genre config for step 4 (Melody). Read the shared doc [docs/steps/melody.md](../../steps/melody.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Written inside the Song step.

- **The theme** is what a vocalist would sing: a line with a real shape over the chord loop, 8 or 16 bars [R S1, S10].
- **The ostinato** (strands `progressive`, `melodic_techno`): an arp or pluck cell in continuous 16ths is the lead and the track's identity; the supersaw becomes the wash under it [R S10]. One track's cell: five notes that never restart, against accents fixed to the bar in 3+3+2+3+3+2, so the accented notes make a melody that is always the same material and never the same line [R S13].
- **Arps** as accompaniment (16ths through each chord for 2-4 bars) belong to Parts, not here [R S1].
- **What made the landings work** [R S13]: the hook held back; one changed note as the release; a second wave that reaches a new top note; a hook that halves each pass with every lost note conserved elsewhere; a ♭2 that never resolves as the unstable nucleus.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| melody.general.R1 `melody.range` | span at most 19 semitones for a theme (shared default); `vocal_ready`: the brief's range | hand-tuned |
| melody.general.R2 `melody.interval_profile` | themes: shared values. An ostinato or arp cell declared as the lead: steps and repeats at least 25% (chord-tone leaps are the idiom) | the shared doc lets arpeggio-built lines override; value hand-tuned |
| melody.general.R5 `melody.phrase_rests` | themes: 8 bars (shared). A declared ostinato is exempt (it runs continuously by design) | [R S10] |
| melody.general.R9 `melody.climax` | per statement, shared values; the main-drop statement may carry a new top note (song.md) | [R S4] |

## Rules

- **melody.trance.R1** [tool] The theme is 8 or 16 bars long and fits its section form's chord loop a whole number of times. *Check:* `melody.theme_length` (new). *Source:* [R S1, S6].
- **melody.trance.R2** [judge] In a strand whose lead is an ostinato, the cell is declared as the lead and something in it can carry change without new notes (an accent pattern against the bar, a harmony moving under it, a note that is withheld): the ledger names what. *Source:* [R S10, S13].
- **melody.trance.R3** [guide] Shape first: an arch or a climb that falls back. The climb E - F♯ - G - A that always falls back, refused once by a new chord, was one track's whole drama. *Source:* [R S13].
- **melody.trance.R4** [guide] Keep one note in reserve for the main drop: the landing can be a single changed or added top note. *Source:* [R S13].
- **melody.trance.R5** [guide] Write the theme where the lead stack speaks: body at 1-4 kHz. Tell Parts which octave the supporting layers and the arp must leave clear. *Source:* [R S6].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: theme length on the block grid; a named source of change for an ostinato. Free: the line. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `melody.theme_length` | theme length in bars; chord loop length divides it | 8 or 16 bars; warn | [S S1]; [V S6] | R1 |
