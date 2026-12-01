# Romanian folk for trap: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step of this genre's workflow**: the folk material comes before sound, beat and chords ([workflow.md](workflow.md)), so this step locks tempo and key. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The folk material

- **The tune is re-made in performance**: there is no fixed original, a "latent archetype" is varied by each performer [R: reference.md "The shared core", after Brăiloiu]. The melody layer holds the archetype; Performance varies it, and queues Melody when a variant should become the theme ([workflow.md](workflow.md): X → M).
- **Phrases of 2 or 4 bars in duple metre** (the dance metre is mostly 2/4); the asymmetric metres are regional additions [R: reference.md "The shared core"].
- **The doina shape** for the free song every region has: a long held note, then a cascade of ornaments, then a fall to the tonic, over one held drone or chord [R: reference.md "Two layers", "Scales and modes"]. The held note and the fall are melody; the cascade is Performance.
- **Modes:** diatonic modes with mobile degrees; Dorian, Phrygian and Mixolydian dominate. The raised fourth (Dorian #4, "Romanian minor", 1 2 b3 #4 5 6 b7) is at home in Bihor (as a Lydian fourth), the south and lăutar music; the augmented second (harmonic minor, Phrygian dominant / hijaz, 1 b2 3 4 5 b6 b7) is a southern and lăutar colour (Muntenia, Oltenia, manele); Transylvania and Maramureș are pentatonic or plainly diatonic; Crișana cadences on the low seventh degree; Moldavia has half cadences on the second degree [R: reference.md "The shared core", "Regions", "Contradictions with the earlier briefs"].
- **A given tune** (a traditional melody the user hands over, or the national anthem) is parsed, never retyped. The anthem's verified melody, its engine blocks and its phrase table are in [anthem.md](anthem.md).

## What this step writes and what it leaves

The melody layer holds the archetype of the tune: pitches, note values, phrase marks, and the name of its mode and rhythm cell or text metre in the ledger. Ornaments, slides, the free timing of a doina, duma or recitative, and second voices are not written here (Performance; Parts). Trap melodies are short and plain: "simple, repetitive structures", usually minor [V: RouteNote]; the folk theme keeps that economy.

## Rules

- **melody.romanian.R1** [tool] This step's ledger block locks tempo and key (the modal centre and the mode). *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 (the first musical step locks them) [R]; [workflow.md](workflow.md).
- **melody.romanian.R2** [tool] The ledger names a mode (a scale and its centre, with any mobile degrees declared), and at least 90% of the theme's notes are tones of it. *Check:* `melody.mode_fit`. *Source:* the idiom is modal [R: reference.md "The shared core", Modes]; 90% is hand-tuned; warn (the engine's key detector misreads these modes, so the check reads the declared mode, not a detected key [R: LESSONS.md "Shared modes"]).
- **melody.romanian.R3** [judge] The folk material is identified: the ledger says whether the theme is a given tune (with its source) or newly written in a named idiom, and names its mode and its rhythm cell, dance type or text metre; the melody layer shows them. A theme described only as "folk-like" fails. *Source:* "a regional source song named and kept recognisable, not a generic mood" [R: reference.md "Current practice"]; the field starts from a found or collected song [V: workflow.md sources].
- **melody.romanian.R4** [judge] The mode fits the named region and scene: the raised fourth is used for Bihor, the south or lăutar material, the augmented second for the south, lăutar music or manele, pentatonic or plain diatonic modes for Transylvania and Maramureș; or the ledger says why the track departs. A brief that names no region may use any of them and says which tradition it borrows. *Source:* [R: reference.md "Contradictions with the earlier briefs" (the #4 is not *the* Romanian scale), "Regions" dialect table (RTM, after Bartók and Brăiloiu)].
- **melody.romanian.R5** [judge] A quote of "Deșteaptă-te, române!" is a fragment or fragments, never the full a-b-b statement presented as the anthem; each clean quote is exact (taken from the blocks of [anthem.md](anthem.md), transposed only by the track's transposition) and runs from its own upbeat to its line's last syllable; a deliberate break inside a line is named in the ledger. *Source:* [R: anthem.md "What this means for a track", "Quote by phrase, not by bar"; LESSONS.md session 011].
- **melody.romanian.R6** [guide] Write the melody against the cell Groove will carry: a 2+2+3 or 3+3+2 grouping in the line's accents lets the beat and the tune limp together. Melodic notes sit on sixteenths of a four-beat bar, so an aksak melody fits only approximately (a gap: README "Open issues"). *Source:* [R: LESSONS.md 004; reference.md "Rhythm cells per subdivision"].
- **melody.romanian.R7** [guide] For a sârba or a Maramureș de învârtit feel, write triplet runs over the duple bass (fractional sixteenth steps). *Source:* [R: reference.md "Rhythm cells"; LESSONS.md session 006 (engine fix: triplet notes as multiples of 4/3)].
- **melody.romanian.R8** [guide] Write a line that leaves room for the ornaments: long notes where a turn or a slide will sit, plain steps where the player will fill. Ornament is part of the melody in this music, but it is performed, not notated here. *Source:* [R: reference.md, shared core]; V2 2.1 [R].
- **melody.romanian.R9** [guide] In `vocal_ready` mode let the guide melody follow the language's metre so that words will fit: eight-syllable lines for shouted couplets (strigături), each word's stressed syllable on a strong beat or a longer note. *Source:* [R: reference.md]; the Romanian language profile (voice/languages/ro.md, removed 2026-12-01 with voice work, in git history) [R].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the lock, a declared mode the notes fit, a named source or idiom, the regional mode rule, the anthem rules. Free: the tune itself, its contour, its rhythm inside the cell, where it breathes. With a `given` tune the step is fixed at 100%: the tune is locked (melody.general.R7). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| melody.general.R1 | span limit: 19 semitones (shared default); the anthem's own range is an eleventh (D4-G5 in G minor) | reference.md [R]; ceilings hand-tuned |
| melody.general.R6 | at least 50% of the theme's 4-note cells recur (raised from 40%): the idiom is repetition with variation | reference.md, shared core [R]; value hand-tuned |
| melody.general.R7 | a given tune is 100% intact after the stated transposition and re-timing; for the anthem the source is the block in anthem.md | LESSONS.md sessions 011, 021 [R] |
| melody.general.R4 | chord tones are read against the drone or chart written later by Harmony; over a drone every tone of the declared mode is allowed, and the check runs again after Harmony | harmony.md of this genre |

## Shared rules, overridden

- harmony.general.R7 and groove.general.R11 (tempo and key lock): not theirs here. Reason: Melody is the first musical step and locks both.

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | tempo and key first appear under "Locked" in this step's block | error | V2 2.1 | R1 |
| `melody.mode_fit` | **new.** Share of the theme's notes that are tones of the declared mode (scale, centre, declared mobile degrees) | at least 90%; warn | hand-tuned | R2 |
| `melody.range` | span of the theme in semitones | 19 semitones (shared default); the anthem's own range is an eleventh (D4-G5 in G minor); warn | reference.md; hand-tuned | melody.general.R1 |
| `melody.motif_recurrence` | share of the theme's 4-note cells that occur at least twice | at least 50%; warn | hand-tuned | melody.general.R6 |
| `melody.given_intact` | note-for-note equality of a given tune with its parsed source | 100%; error | LESSONS.md sessions 011, 021 | melody.general.R7 |

## Sources

- [R] docs/ROMANIAN.md in [reference.md](reference.md) and [anthem.md](anthem.md); docs/LESSONS.md sessions 004-006, 011, 021 and "Shared modes".
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (minor scales; simple, repetitive structures).
