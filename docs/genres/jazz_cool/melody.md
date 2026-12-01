# Cool jazz: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). The melody layer holds **the head**: one composed line over the chorus form. Solos are not written here (Performance creates them); the counter-line is not written here (Parts).

## The head in this genre

- **Lyrical, and in the middle of the instrument.** Sources describe "a lyrical melodic shape" and players who "stayed mostly in the middle registers", where bebop used the whole range [V: Carnegie Hall "Cool Jazz"]. Measured here on the Weimar Jazz Database: the central 80% of the notes of cool trumpet solos lie between D4 and D5, of bebop trumpet solos between F4 and G5 [R: reference.md "Measured on the Weimar Jazz Database"].
- **A line a horn can breathe.** Wind phrases need their rests; the counter-line needs them too, because it answers in the head's gaps (parts.general.R11).
- **Two traditions of head**: the song-like theme in long notes (the ballad, the Mulligan and Brubeck books) and the long, even eighth-note line on standard changes (the Tristano school: "linear improvisation" written down) [V: Wikipedia "Cool jazz"; B for the description of the lines]. Choose one for the track; a head that switches reads as two tunes.
- **Given tunes** stay note for note (melody.general.R7). Paraphrase is Performance's.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1, span | at most 19 semitones (shared default) | hand-tuned (shared) |
| melody.general.R4, share and tensions | at least 70%; the tension table in [harmony.md](harmony.md) | hand-tuned; [B: Levine] |
| melody.general.R5 | for a wind lead: no run longer than 4 bars without a rest of at least one beat (other leads: the shared 8 bars) | [I] from wind practice; values hand-tuned. performance.general.R4 (10 s) is the hard limit |
| melody.general.R9, climax | as shared (at most 2 times; after the first quarter) | hand-tuned (shared) |
| melody.general.R13 (`vocal_ready`) | guide melody inside A3-D5 unless the brief names a voice range; no eighth-note runs faster than quarter = 150 swung; shortest syllable-bearing note about 150 ms | [R: reference.md "Voice mode"] |

## Rules

- **melody.jazz_cool.R1** [tool] With a wind lead, at least 80% of the head's notes lie in the lead's middle band: trumpet and flugelhorn C4-E5, alto saxophone Bb3-Eb5, tenor saxophone F3-C5, baritone saxophone Db3-F#4 (sounding pitch). Other leads have no band. *Check:* `melody.tessitura`. *Source:* middle registers [V: Carnegie Hall]; the bands are the measured central 80% of 49 cool solos by instrument (trumpet D4-D5, alto C4-C#5, tenor G3-Bb4, baritone Eb3-E4), widened by two semitones each way [R: reference.md]; the widening and the 80% share are hand-tuned.
- **melody.jazz_cool.R2** [tool] The head is one statement of the chorus form: its length equals the harmony layer's chorus form, and pickups before bar 1 are marked as pickups. *Check:* `melody.matches_form`. *Source:* the head is the tune over one chorus [B: Berliner 1994]; V2 2.1 (the form of one chorus is Harmony's).
- **melody.jazz_cool.R3** [judge] The ledger names which of the two kinds of head this is (song-like theme, or continuous eighth-note line) and the layer agrees with it in at least three of the chorus form's four quarters. *Source:* [I]; the two traditions [V: Wikipedia "Cool jazz"; B]. A floor against a head that changes idiom midway; it does not ask which kind is better.
- **melody.jazz_cool.R4** [guide] Write the high point below the top of the middle band and reach it once. The genre's intensity comes from the line, not from the register. *Source:* [V: Carnegie Hall]; melody.general.R9.
- **melody.jazz_cool.R5** [guide] Leave holes of two beats or more at the ends of 2- and 4-bar units: they are where the second voice speaks. *Source:* parts.general.R11; [R: producer-workflow.md 5, counter-melodies "into its gaps"].
- **melody.jazz_cool.R6** [guide] Start phrases off the downbeat and end them on a held note that is a colour of the chord (a ninth, a sixth). *Source:* [B: Levine 1995]; melody.general.R16.
- **melody.jazz_cool.R7** [guide] For a contrafact, write the head so that it does not follow the borrowed tune's contour or rhythm: new changes of direction, new phrase lengths. *Source:* brief.general.R8; [I].

## Rule room

**Fixed 25% / free 75%** for an original head, as shared (tested). Fixed: bounds only (the lead's middle band, a head as long as the chorus form with marked pickups, the declared kind of head). Free: the line. **Fixed 100%** for a given tune. Reason for the higher value: the notes are the parsed source's (melody.general.R7). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.tessitura` (new) | share of the head's notes inside the lead instrument's middle band (per instrument, from this config or the pool definition) | at least 80%; warn | Weimar Jazz Database measurement; share hand-tuned | R1 |
| `melody.matches_form` (new) | bars of the head against the harmony layer's chorus form; pickups marked | equal; error | V2 2.1 | R2 |
| `melody.range`, `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence`, `melody.given_intact`, `melody.notes_only`, `melody.climax` | as shared | shared | shared | melody.general |
| `melody.chord_fit` | with the genre's tension table | at least 70%; warn | hand-tuned | melody.general.R4 |
| `melody.phrase_rests` | longest run without a rest of one beat, wind leads | at most 4 bars; error | hand-tuned | melody.general.R5 |

## Sources

[V] Carnegie Hall "Cool Jazz"; Wikipedia "Cool jazz". [B] Berliner 1994; Levine 1995. [R] [reference.md](reference.md); docs/v2/producer-workflow.md 5.
