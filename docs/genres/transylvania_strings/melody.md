# Transylvanian string band: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step**: it writes the tunes of each dance, plain, and locks the key and each dance's starting tempo. Figuration, ornaments, slides and double stops are Performance's ([performance.md](performance.md)).

## The tunes

- **A stock per dance.** Couple dances "are danced to many tunes", men's dances "to several"; "some tunes are suitable to start a dance, while others always come later" [V: Szalay 2021]. A dance in a track has two to four tunes ([form.md](form.md)).
- **Strophic, in four lines.** Tunes are strophes of four lines (AABB, AAcBB and the like [R: reference.md "Carried from the Romanian research"]); a line is four bars in the dance tunes built on the "goliardic" rhythm, which "may partly or wholly progress in sixteenth notes" on an instrument [V: Szalay 2021].
- **Rhythm.** In the 20th century "dotted rhythm rose to preponderance ... as the melodic rhythm of most dance tunes", mostly "mixed with the progression in eighth notes"; syncopated tunes belong to the fast csárdás [V: Szalay 2021]. Over a limping accompaniment the tune may stay "in steady 4/4 time" [V: Szalay 2021].
- **Mode.** A pentatonic substrate or plain diatonic modes; little augmented-second chromaticism (that is the south and the lăutar style) [R: reference.md "Carried from the Romanian research"]. Many tunes have a minor or a mixed third and are still accompanied with major chords ([harmony.md](harmony.md)).
- **Sung and unsung.** The slow couple dances and the csárdás are sung by the dancers, so their tunes are vocal: one note to a syllable, a voice's range. The men's dances customarily exclude singing, and there "the degree of instrumental transformation increases" [V: Szalay 2021].
- **One tune, two dances.** "The same tune is reinterpreted in metrical, rhythmic, and tempo frames for two consecutive dances": the slow cigánytánc and the slow csárdás of the Inner Mezőség, the slow and the fast csárdás [V: Szalay 2021]. A tune reused this way is one tune with two rhythmic forms.
- **Interludes.** Musicians attach "further sections of eight or six bars, as interludes", which fit "several, or nearly all, melodies of the same key"; the types "are relatively few": in major the alternation V-I, in minor "VII-III repeated three times and then ended with V-i" [V: Szalay 2021].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1, `melody.range` | G3 to E6 (MIDI 55-88); span not capped beyond the shared warning | the violin's lowest string; the top is hand-tuned (village fiddling stays in the lower positions [I]) |
| melody.general.R2, steps | at least 50% (shared) | shared |
| melody.general.R4, chord fit | read after Harmony, which follows this step (the chords are fitted to the tune, harmony.transylvania_strings.R2) | [workflow.md](workflow.md) |
| melody.general.R6, R10, motif | the tune's four lines are the motif material; a tune that is a known traditional tune is `given` (melody.general.R7, R12) | shared |

## Shared rules, overridden

- melody.general.R5: off. Reason: a fiddle's dance tune runs without rests through its four lines (the bow does not breathe, and the goliardic tunes move in eighths and sixteenths); the phrase ends are the cadences of the lines (melody.general.R11 still applies). `melody.phrase_rests` is `"off"`. Source: [V: Szalay 2021, on the melodic rhythm of the dance tunes].

## Rules

- **melody.transylvania_strings.R1** [tool] Each tune declares its mode, and at least 90% of its notes are tones of it. The declared mode is pentatonic or diatonic; a mode with an augmented second needs a reason in the ledger. *Check:* `melody.mode_fit`. *Source:* [R: reference.md "Carried from the Romanian research" (the dialect table after Bartók and Brăiloiu)]; 90% hand-tuned.
- **melody.transylvania_strings.R2** [judge] Every tune belongs to a dance: the ledger lists each tune with the dance it is for, its line scheme (for example AABB) and the length of a line in bars; a tune used in two consecutive dances is listed once, with both rhythmic forms named. A tune with no dance, or a dance with no tune, fails. *Source:* the stock per dance; the reinterpreted tune [V: Szalay 2021].
- **melody.transylvania_strings.R3** [judge] The layer holds tunes, not performances: lines of a strophe and interludes marked as interludes, with no written-out figuration of a repeat. A second, different statement of a tune is a declared variant ([workflow.md](workflow.md) "Loop-backs"). *Source:* the tune and its instrumental figuration are two things [V: Szalay 2021]; V2 2.1.
- **melody.transylvania_strings.R4** [guide] Write the tunes of the sung dances so a dancer could sing them: syllabic, inside a tenth. Write the men's dance tunes for the fiddle. *Source:* [V: Szalay 2021].
- **melody.transylvania_strings.R5** [guide] Dotted pairs and even eighths, mixed; keep syncopation for the fast csárdás. *Source:* [V: Szalay 2021].
- **melody.transylvania_strings.R6** [guide] Let the lines end on notes a major triad can stand on: the kontra will put a major chord under each pillar note. *Source:* [V: Szalay 2021; Árendás 2018 ch. 4].
- **melody.transylvania_strings.R7** [guide] Carrying one tune from the slow dance into the faster one is the tradition's own device for unity; use it once in a cycle. *Source:* [V: Szalay 2021].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: the range, the mode bound, the tune-per-dance ledger. Free: every pitch and rhythm of every tune.

## Ledger block, additions

Locked: the key (or keys) of the cycle; each dance's starting tempo; the list of tunes per dance.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.mode_fit` | share of a tune's notes inside its declared mode | at least 90%; error | hand-tuned | R1 |
| `melody.range` | notes inside MIDI 55-88 | error | the violin; top hand-tuned | melody.general.R1 |
| `melody.phrase_rests` | | off | continuous dance tunes | melody.general.R5 |
| `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence`, `melody.climax`, `melody.notes_only`, `melody.given_intact`, `ledger.tempo_key_lock` | as shared | shared | shared | melody.general |

## Sources

[reference.md](reference.md) "Sources".
