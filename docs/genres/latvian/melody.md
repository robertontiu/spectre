# Latvian folk for trap: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step of this genre's workflow**: the folk material comes before sound, beat and chords ([workflow.md](workflow.md)), so this step locks tempo and key. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The folk material

- **The daina**: a quatrain of two unrhymed couplets, each couplet or line usually repeated when sung. The text metre is the dipodic trochee (strong-weak pairs; eight syllables a line), with the dactylic tetrameter as the second standard; the strong-weak pairs land on the beats [R: reference.md "The shared core" (Muktupāvels; Boiko)]. Without words the metre still shapes the line: even pairs, a repeated phrase.
- **Short, repeating, narrow**: two-bar melodies repeated many times; a range of a fourth or fifth in the old layer; three or four tones in the most archaic songs. "Short repeating phrases suit trap loops directly" [R: reference.md "Modes and rhythm", "The shared core"].
- **Recited or sung**: the recited style is narrow and speech-like, a soloist plus a group repeat and drone; the sung style is mostly solo and may exceed an octave [R: reference.md "The dimensions"].
- **Modes:** Dorian, Aeolian, Mixolydian, Ionian, with a drone on the tonic or the fifth. **No augmented seconds** (unlike the Balkan and Ukrainian material). Documented exceptions: one archaic tune with a diminished fourth, a later one with an augmented fourth; Latgale's homophonic singing "majorizes" modal tunes [R: reference.md "Modes and rhythm"].
- **Metre:** even metres (2/4, 3/4, 6/8); the group sections run in a loose 2/4 under the trochee; solo sections may be strict, loose or free; sung songs with shifting metres (5/8, 5/4, 7/8, 2/4+3/4) are documented (weaker evidence) [R: reference.md "Modes and rhythm", "Metre and mode across regions"].
- **Refrain songs**: the "līgo" refrain of midsummer, rotāšana songs ending in "rotā" [R: reference.md "The shared core"].

## What this step writes and what it leaves

The melody layer holds the archetype of the tune: pitches, note values, phrase marks, and the name of its mode and rhythm cell or text metre in the ledger. Ornaments, slides, the free timing of a doina, duma or recitative, and second voices are not written here (Performance; Parts). Trap melodies are short and plain: "simple, repetitive structures", usually minor [V: RouteNote]; the folk theme keeps that economy.

## Rules

- **melody.latvian.R1** [tool] This step's ledger block locks tempo and key (the modal centre and the mode). *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 (the first musical step locks them) [R]; [workflow.md](workflow.md).
- **melody.latvian.R2** [tool] The ledger names a mode (a scale and its centre, with any mobile degrees declared), and at least 90% of the theme's notes are tones of it. *Check:* `melody.mode_fit`. *Source:* the idiom is modal [R: reference.md "Modes and rhythm"]; 90% is hand-tuned; warn (the engine's key detector misreads these modes, so the check reads the declared mode, not a detected key [R: LESSONS.md "Shared modes"]).
- **melody.latvian.R3** [judge] The folk material is identified: the ledger says whether the theme is a given tune (with its source) or newly written in a named idiom, and names its mode and its rhythm cell, dance type or text metre; the melody layer shows them. A theme described only as "folk-like" fails. *Source:* "a regional source song named and kept recognisable, not a generic mood" [R: reference.md "Current practice"]; the field starts from a found or collected song [V: workflow.md sources].
- **melody.latvian.R4** [judge] The line is in the idiom's modes: Dorian, Aeolian, Mixolydian or Ionian, without an augmented second; a diminished or augmented fourth, or a major-leaning Latgale colour, is named in the ledger with the region it belongs to. *Source:* [R: reference.md "Modes and rhythm" (MFS495; Beitāne 2016)].
- **melody.latvian.R5** [judge] The theme is a short cell that repeats: one phrase of at most 4 bars (2 in the recited style) is the theme, and the theme's statements are repeats and small variants of it. A through-composed line of 8 bars or more with no repeat fails. *Source:* "two-bar melodies repeated many times"; quatrains chained freely over one tune [R: reference.md "Modes and rhythm", "The shared core"].
- **melody.latvian.R6** [guide] A dotted 6/8 skip in the first loop reads as a jig; even pairs with a triplet sway under them read as a crowd. *Source:* [R: LESSONS.md session 006].
- **melody.latvian.R7** [guide] Write the call so that it can be repeated by a second voice a step or more lower and held against a drone: the form is the hook. *Source:* [R: reference.md "Per region" (teikšana); LESSONS.md 006].
- **melody.latvian.R8** [guide] Write a line that leaves room for the ornaments: long notes where a turn or a slide will sit, plain steps where the player will fill. Ornament is part of the melody in this music, but it is performed, not notated here. *Source:* [R: reference.md, shared core]; V2 2.1 [R].
- **melody.latvian.R9** [guide] In `vocal_ready` mode let the guide melody follow the language's metre so that words will fit: trochaic eight-syllable lines in couplets, each repeated. *Source:* [R: reference.md] (no language profile exists in docs/voice/languages/ for this language).

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the lock, a declared mode the notes fit, a named source or idiom, the regional mode rule, the short repeating cell. Free: the tune itself, its contour, its rhythm inside the cell, where it breathes. With a `given` tune the step is fixed at 100%: the tune is locked (melody.general.R7). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| melody.general.R1 | span limit: for a brief that names the recited style: 7 semitones (a fourth or fifth is sourced; the ceiling is hand-tuned); otherwise 14 (the sung style "can exceed an octave"; hand-tuned) | reference.md [R]; ceilings hand-tuned |
| melody.general.R6 | at least 50% of the theme's 4-note cells recur (raised from 40%): the idiom is repetition with variation | reference.md, shared core [R]; value hand-tuned |
| melody.general.R7 | a given traditional tune is 100% intact after the stated transposition and re-timing | LESSONS.md sessions 011, 021 [R] |
| melody.general.R4 | chord tones are read against the drone or chart written later by Harmony; over a drone every tone of the declared mode is allowed, and the check runs again after Harmony | harmony.md of this genre |

## Shared rules, overridden

- melody.general.R9 (`melody.climax`): off. Reason: a cell of three to five tones repeated many times states its top tone in every bar [R: reference.md "Modes and rhythm"].
- harmony.general.R7 and groove.general.R11 (tempo and key lock): not theirs here. Reason: Melody is the first musical step and locks both.

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | tempo and key first appear under "Locked" in this step's block | error | V2 2.1 | R1 |
| `melody.mode_fit` | **new.** Share of the theme's notes that are tones of the declared mode (scale, centre, declared mobile degrees) | at least 90%; warn | hand-tuned | R2 |
| `melody.range` | span of the theme in semitones | for a brief that names the recited style: 7 semitones (a fourth or fifth is sourced; the ceiling is hand-tuned); otherwise 14 (the sung style "can exceed an octave"; hand-tuned); warn | reference.md; hand-tuned | melody.general.R1 |
| `melody.motif_recurrence` | share of the theme's 4-note cells that occur at least twice | at least 50%; warn | hand-tuned | melody.general.R6 |
| `melody.given_intact` | note-for-note equality of a given tune with its parsed source | 100%; error | LESSONS.md sessions 011, 021 | melody.general.R7 |

## Sources

- [R] docs/LATVIAN.md in [reference.md](reference.md); docs/LESSONS.md sessions 004-006, 011, 021 and "Shared modes".
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (minor scales; simple, repetitive structures).
