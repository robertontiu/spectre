# game_loop: Melody

Genre config for [docs/steps/melody.md](../../steps/melody.md). Runs inside the merged Song step ([song.md](song.md)). Source ids resolve in [README.md](README.md).

## What the melody is here

One short motif for a wooden flute, and a theme built from it: two to four phrases with long rests between them. The melody is the part of a loop that tires first, so there is little of it, it is easy to drop (its own layer), and it is the material every other cue of the game will quote. The step writes the theme once; Form decides where it sounds and Performance how it is varied.

**Register.** Write for the flute's middle: about D4 to E5 for the `nai` model or a tenor instrument, an octave higher for a soprano colour. The line's weight then lies at 300 Hz-1.3 kHz with its breath above, clear of the 2-5 kHz band left to effects ([mix.md](mix.md)).

## Rules

- **melody.game_loop.R1** [judge] The theme is sparse by construction: each phrase is at most 4 bars long, every phrase is followed by a rest at least half as long as the phrase, and the whole theme's sounding bars are at most half of the section form it is written over. *Source:* the melody tires first: muting it is a published remedy for loop fatigue [V S4]; motifs work "very subtle, very low-keyed, almost subliminal" [V S6]; the shares are hand-tuned. *Check:* `melody.form_sparseness` (warn until calibrated).
  *Retro (032-two-hearts, P1):* Each section form is counted on its own, a contrast form's theme included, and the rest after a form's last phrase is counted only up to that form's end, because Song does not know what Form will put after it (the reviewer's goal already counts both this way); where leaving that rest takes a phrase end off the chart's phrase end, say so in the ledger: that is the reason melody.general.R11 asks for.
- **melody.game_loop.R2** [tool] No stretch of continuous notes runs longer than 4 bars without a rest of at least half a bar. *Check:* `melody.phrase_rests`, `max_bars` 4, `rest16` 8. *Source:* as R1; the flute breathes; hand-tuned; warn until calibrated.
- **melody.game_loop.R3** [tool] The theme spans at most a ninth (14 semitones). *Check:* `melody.range`, `span` 14. *Source:* a folk flute tune sits inside an octave and a step; a narrow line stays in the background [I]; hand-tuned; warn.
- **melody.game_loop.R4** [judge] The theme's phrases do not end on a long tonic on a strong beat except once, and that phrase is not the theme's last: the last phrase ends on another degree (the second, fourth, fifth or seventh). *Source:* a final tonic is an ending, and the loop has none [B S2]; README "Loop craft"; the "once" is hand-tuned.
- **melody.game_loop.R5** [guide] Make the motif's rhythm its signature (a long note and a turn, a dotted pickup): a rhythm survives a change of mode in the fight cue better than a contour does. *Source:* README "Adaptive music" [I]; melody.general.R16.
- **melody.game_loop.R6** [guide] State the mode's colour note in the theme (Dorian's sixth) on a long note, once. *Source:* [I].
- **melody.game_loop.R7** [guide] Leave the phrase starts off the downbeat. A tune that enters on beat one of a section announces the section line. *Source:* [I, from S4].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: the sparseness, the span, no closing tonic. Free: the motif, its contour and rhythm, the number of phrases.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1 (`melody.range`) | span 14 semitones (warn); the range from the pool definition of the cast flute | hand-tuned |
| melody.general.R5 (`melody.phrase_rests`) | 4 bars, rest of 8 sixteenths; warn | hand-tuned |
| melody.general.R6 (`melody.motif_recurrence`) | shared value (40%) | shared |

## Shared rules, overridden

- melody.general.R9: applies with this reading: the theme's highest pitch occurs at most twice and not in the first quarter, as shared; it marks the phrase's high point, not a climax of the track. Reason: the loop has no peak section (form.md), so the rule's "main theme" reading is kept and its link to a track climax is dropped.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.phrase_rests` | shared | 4 bars; rest 8 sixteenths; warn | hand-tuned | R2 |
| `melody.form_sparseness` | phrases per section form: length, the rest after each (the last up to the form's end), the share of bars that sound | 4 bars; rest at least half the phrase; at most half the bars sound; warn | hand-tuned | R1 |
| `melody.range` | shared | span 14; warn (range: error) | hand-tuned | R3 |
| `melody.interval_profile`, `melody.leap_recovery`, `melody.chord_fit`, `melody.motif_recurrence`, `melody.notes_only`, `melody.climax` | shared | shared values | shared | shared |
