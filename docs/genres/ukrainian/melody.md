# Ukrainian folk for trap: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step of this genre's workflow**: the folk material comes before sound, beat and chords ([workflow.md](workflow.md)), so this step locks tempo and key. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The folk material

- **Text drives rhythm**: syllable counts per line shape the tune even without words: the kolomyika couplet (4+4+6), carols (5+5), wedding ladkannia (5+3 to 7+3) [R: reference.md "The shared core" (Grove)].
- **Strophic forms with refrains and line repetition**: two- or three-line stanzas (AB, AAB, ABB) [R: reference.md "The shared core"].
- **The cadence closes to one pitch**: whatever sounds during the line, the stanza ends in unison or at the octave: "the most portable rule for a producer" [R: reference.md "The shared core" (Skazhenyk & Di Virgilio)].
- **Modes by region and layer:** the augmented second is a Carpathian or duma colour, not a national one. Duma mode ("Ukrainian Dorian", 1 2 b3 #4 5 6 b7, e.g. D E F G# A B C; often moving to Phrygian dominant); Hutsul mode (1 2 b3 #4 5 6 7, the 7th raised too); ritual songs narrow and diatonic (three steps in the oldest Polissian songs, no leading tone); Mixolydian and Dorian more than plain major and minor; anhemitonic pentatonic in spring songs (vesnianky); major-minor with a leading tone in later lyric, romance and march songs [R: reference.md "Modes and harmony", "Mode note across regions"].
- **Shapes:** Carpathian lines descend, with a glissando at the stanza end; a duma opens with the zaplachka (an exclamation on a descending phrase that holds the motif the instrument then varies); a lament (holosinnia) is solo with falling lines; a vesnianka ends its stanza with the "gu" call (the glissando is Performance) [R: reference.md "Per region", "Rhythms"].
- **The kolomyika**: duple time, a short driving phrase; also slow (protyazhni). **The hopak**: leaping 2/4; at high tempo it reads as celebration or martial pride [R: reference.md "Rhythms"].

## What this step writes and what it leaves

The melody layer holds the archetype of the tune: pitches, note values, phrase marks, and the name of its mode and rhythm cell or text metre in the ledger. Ornaments, slides, the free timing of a doina, duma or recitative, and second voices are not written here (Performance; Parts). Trap melodies are short and plain: "simple, repetitive structures", usually minor [V: RouteNote]; the folk theme keeps that economy.

## Rules

- **melody.ukrainian.R1** [tool] This step's ledger block locks tempo and key (the modal centre and the mode). *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 (the first musical step locks them) [R]; [workflow.md](workflow.md).
- **melody.ukrainian.R2** [tool] The ledger names a mode (a scale and its centre, with any mobile degrees declared), and at least 90% of the theme's notes are tones of it. *Check:* `melody.mode_fit`. *Source:* the idiom is modal [R: reference.md "Modes and harmony"]; 90% is hand-tuned; warn (the engine's key detector misreads these modes, so the check reads the declared mode, not a detected key [R: LESSONS.md "Shared modes"]).
- **melody.ukrainian.R3** [judge] The folk material is identified: the ledger says whether the theme is a given tune (with its source) or newly written in a named idiom, and names its mode and its rhythm cell, dance type or text metre; the melody layer shows them. A theme described only as "folk-like" fails. *Source:* "a regional source song named and kept recognisable, not a generic mood" [R: reference.md "Current practice"]; the field starts from a found or collected song [V: workflow.md sources].
- **melody.ukrainian.R4** [judge] The mode fits the named region and layer: an augmented second (duma or Hutsul mode) only for Carpathian or kobzar material or by a stated choice; narrow diatonic lines for ritual (calendar, wedding) material; a leading tone only for the later lyric layer or by a stated choice. A brief that names no region may use any of them and says which tradition it borrows. *Source:* [R: reference.md "Modes and harmony" (the qualification of 2026-11-25), "Mode note across regions" (Grove)].
- **melody.ukrainian.R5** [judge] Each stanza of the theme ends on the modal centre (the unison pitch every voice can close to), or the ledger names the open ending as intended. *Source:* "the cadence closes to one pitch" [R: reference.md "The shared core" (Skazhenyk & Di Virgilio 2024)].
- **melody.ukrainian.R6** [guide] Leaps in a fast 2/4 turn the line into a hopak: celebration or martial pride. Keep leaps for the place the brief wants them. *Source:* [R: reference.md "Rhythms"].
- **melody.ukrainian.R7** [guide] Start from a kind of source song you can name (a vesnianka, a kolomyika, a Polissian wedding song) and keep it recognisable. *Source:* [R: reference.md "Current practice"]; modern arrangements "preserve the original melody and the senses it evokes" [V: Euromaidan Press].
- **melody.ukrainian.R8** [guide] Write a line that leaves room for the ornaments: long notes where a turn or a slide will sit, plain steps where the player will fill. Ornament is part of the melody in this music, but it is performed, not notated here. *Source:* [R: reference.md, shared core]; V2 2.1 [R].
- **melody.ukrainian.R9** [guide] In `vocal_ready` mode let the guide melody follow the language's metre so that words will fit: the 4+4+6 kolomyika line or the syllable counts of the named genre. *Source:* [R: reference.md] (no language profile exists in docs/voice/languages/ for this language).

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the lock, a declared mode the notes fit, a named source or idiom, the regional mode rule, the closing pitch. Free: the tune itself, its contour, its rhythm inside the cell, where it breathes. With a `given` tune the step is fixed at 100%: the tune is locked (melody.general.R7). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| melody.general.R1 | span limit: 19 semitones (shared default); for a brief that names the ritual layer, 9 semitones (the sources give a third to a sixth; hand-tuned ceiling) | reference.md [R]; ceilings hand-tuned |
| melody.general.R6 | at least 50% of the theme's 4-note cells recur (raised from 40%): the idiom is repetition with variation | reference.md, shared core [R]; value hand-tuned |
| melody.general.R7 | a given traditional tune is 100% intact after the stated transposition and re-timing | LESSONS.md sessions 011, 021 [R] |
| melody.general.R4 | chord tones are read against the drone or chart written later by Harmony; over a drone every tone of the declared mode is allowed, and the check runs again after Harmony | harmony.md of this genre |

## Shared rules, overridden

- melody.general.R9 (`melody.climax`): off when the brief names the ritual layer. Reason: a three- to five-step ritual tune repeats its top degree in every phrase [R: reference.md "Per region", Polissia]. On otherwise.
- harmony.general.R7 and groove.general.R11 (tempo and key lock): not theirs here. Reason: Melody is the first musical step and locks both.

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | tempo and key first appear under "Locked" in this step's block | error | V2 2.1 | R1 |
| `melody.mode_fit` | **new.** Share of the theme's notes that are tones of the declared mode (scale, centre, declared mobile degrees) | at least 90%; warn | hand-tuned | R2 |
| `melody.range` | span of the theme in semitones | 19 semitones (shared default); for a brief that names the ritual layer, 9 semitones (the sources give a third to a sixth; hand-tuned ceiling); warn | reference.md; hand-tuned | melody.general.R1 |
| `melody.motif_recurrence` | share of the theme's 4-note cells that occur at least twice | at least 50%; warn | hand-tuned | melody.general.R6 |
| `melody.given_intact` | note-for-note equality of a given tune with its parsed source | 100%; error | LESSONS.md sessions 011, 021 | melody.general.R7 |

## Sources

- [R] docs/UKRAINIAN.md in [reference.md](reference.md); docs/LESSONS.md sessions 004-006, 011, 021 and "Shared modes".
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (minor scales; simple, repetitive structures).
- [V] Euromaidan Press, "Beyond Go_A: a playlist and guide to modern Ukrainian folk music" (2021-07-08): https://euromaidanpress.com/2021/07/08/beyond-go_a-a-playlist-and-guide-to-modern-ukrainian-folk-music/
