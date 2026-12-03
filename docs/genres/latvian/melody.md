# Latvian folk for trap: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step of this genre's workflow**: the folk material comes before sound, beat and chords ([workflow.md](workflow.md)), so this step locks tempo and key. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## The folk material

- **The daina**: a quatrain of two unrhymed couplets, each couplet or line usually repeated when sung. The text metre is the dipodic trochee (strong-weak pairs; eight syllables a line), with the dactylic tetrameter as the second standard; the strong-weak pairs land on the beats [R S25]. Without words the metre still shapes the line: even pairs, a repeated phrase.
- **Short, repeating, narrow**: two-bar melodies repeated many times; a range of a fourth or fifth in the old layer; three or four tones in the most archaic songs. "Short repeating phrases suit trap loops directly" [R S26].
- **Recited or sung**: the recited style is narrow and speech-like, a soloist plus a group repeat and drone; the sung style is mostly solo and may exceed an octave [R S27].
- **Modes:** Dorian, Aeolian, Mixolydian, Ionian, with a drone on the tonic or the fifth. **No augmented seconds** (unlike the Balkan and Ukrainian material). Documented exceptions: one archaic tune with a diminished fourth, a later one with an augmented fourth; Latgale's homophonic singing "majorizes" modal tunes [R S28].
- **Metre:** even metres (2/4, 3/4, 6/8); the group sections run in a loose 2/4 under the trochee; solo sections may be strict, loose or free; sung songs with shifting metres (5/8, 5/4, 7/8, 2/4+3/4) are documented (weaker evidence) [R S29].
- **Refrain songs**: the "līgo" refrain of midsummer, rotāšana songs ending in "rotā" [R S30].

## What this step writes and what it leaves

The melody layer holds the archetype of the tune: pitches, note values, phrase marks, and the name of its mode and rhythm cell or text metre in the ledger. Ornaments, slides, the free timing of a recitative, and second voices are not written here (Performance; Parts). Trap melodies are short and plain: "simple, repetitive structures", usually minor [V S31]; the folk theme keeps that economy.

## Rules

- **melody.latvian.R1** [tool] This step's ledger block locks tempo and key (the modal centre and the mode). *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 (the first musical step locks them) [R]; [R S32].
- **melody.latvian.R2** [tool] The ledger names a mode (a scale and its centre, with any mobile degrees declared), and at least 90% of the theme's notes are tones of it. *Check:* `melody.mode_fit`. *Source:* the idiom is modal [R S28]; 90% is hand-tuned; warn (the engine's key detector misreads these modes, so the check reads the declared mode, not a detected key [R S33]).
- **melody.latvian.R3** [judge] The folk material is identified: the ledger says whether the theme is a given tune (with its source) or newly written in a named idiom, and names its mode and its rhythm cell, dance type or text metre; the melody layer shows them. A theme described only as "folk-like" fails. *Source:* [R S7]; the field starts from a found or collected song [V S19].
- **melody.latvian.R4** [judge] The line is in the idiom's modes: Dorian, Aeolian, Mixolydian or Ionian, without an augmented second; a diminished or augmented fourth, or a major-leaning Latgale colour, is named in the ledger with the region it belongs to. *Source:* [R S34].
- **melody.latvian.R5** [judge] The theme is a short cell that repeats: one phrase of at most 4 bars (2 in the recited style) is the theme, and the theme's statements are repeats and small variants of it. A through-composed line of 8 bars or more with no repeat fails. *Source:* "two-bar melodies repeated many times"; quatrains chained freely over one tune [R S26].
- **melody.latvian.R6** [guide] A dotted 6/8 skip in the first loop reads as a jig; even pairs with a triplet sway under them read as a crowd. *Source:* [R S35].
- **melody.latvian.R7** [guide] Write the call so that it can be repeated by a second voice a step or more lower and held against a drone: the form is the hook. *Source:* [R S36, S37].
- **melody.latvian.R8** [guide] Write a line that leaves room for the ornaments: long notes where a turn or a slide will sit, plain steps where the player will fill. Ornament is part of the melody in this music, but it is performed, not notated here. *Source:* [R S38]; V2 2.1 [R].
- **melody.latvian.R9** [guide] In `vocal_ready` mode let the guide melody follow the language's metre so that words will fit: trochaic eight-syllable lines in couplets, each repeated. *Source:* [R S39].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the lock, a declared mode the notes fit, a named source or idiom, the regional mode rule, the short repeating cell. Free: the tune itself, its contour, its rhythm inside the cell, where it breathes. With a `given` tune the step is fixed at 100%: the tune is locked (melody.general.R7).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| melody.general.R1 | span limit: for a brief that names the recited style: 7 semitones (a fourth or fifth is sourced; the ceiling is hand-tuned); otherwise 14 (the sung style "can exceed an octave"; hand-tuned) | [R S39]; ceilings hand-tuned |
| melody.general.R6 | at least 50% of the theme's 4-note cells recur (raised from 40%): the idiom is repetition with variation | [R S38]; value hand-tuned |
| melody.general.R7 | a given traditional tune is 100% intact after the stated transposition and re-timing | [R S40] |
| melody.general.R4 | chord tones are read against the drone or chart written later by Harmony; over a drone every tone of the declared mode is allowed, and the check runs again after Harmony | [R S41] |

## Shared rules, overridden

- melody.general.R9 (`melody.climax`): off. Reason: a cell of three to five tones repeated many times states its top tone in every bar [R S28].
- harmony.general.R7 and groove.general.R11 (tempo and key lock): not theirs here. Reason: Melody is the first musical step and locks both.

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | tempo and key first appear under "Locked" in this step's block | error | V2 2.1 | R1 |
| `melody.mode_fit` | **new.** Share of the theme's notes that are tones of the declared mode (scale, centre, declared mobile degrees) | at least 90%; warn | hand-tuned | R2 |
| `melody.range` | span of the theme in semitones | for a brief that names the recited style: 7 semitones (a fourth or fifth is sourced; the ceiling is hand-tuned); otherwise 14 (the sung style "can exceed an octave"; hand-tuned); warn | [R S39]; hand-tuned | melody.general.R1 |
| `melody.motif_recurrence` | share of the theme's 4-note cells that occur at least twice | at least 50%; warn | hand-tuned | melody.general.R6 |
| `melody.given_intact` | note-for-note equality of a given tune with its parsed source | 100%; error | [R S40] | melody.general.R7 |

