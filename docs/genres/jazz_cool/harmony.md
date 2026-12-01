# Cool jazz: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Harmony is the **first musical step**: it locks tempo and key (harmony.general.R7).

## What the chart is here

- **One chorus form and its changes**: 32 bars (AABA or ABAC), 12 bars (the blues) or 16 bars, as in the swing tradition this genre grew from [B: Berliner 1994; Levine 1995]. The chorus form belongs to this layer; the roadmap (how many choruses, who plays) belongs to Form [R: producer-workflow.md 6].
- **Three cases for the changes:**
  1. *A given tune* (a standard the user names and supplies, or a user's own tune): the song's chords, on the song's bars, re-voiced (R1).
  2. *A contrafact*: the chorus form and functions of an existing progression with a new head. This is the Tristano school's normal practice and common in the nonet's book [B: Wikipedia "Contrafact"; not re-opened]. The chart is written here and is this track's own; no melody is borrowed (brief.general.R8).
  3. *An original*: free, inside the idiom's language below.
- **Extra section forms** the arrangement may need: an intro, an interlude, a coda. Classical procedures are part of the idiom (the Modern Jazz Quartet "played classical forms quite precisely"; rondos and fugues [V: Wikipedia "Cool jazz"; Carnegie Hall]). A fugue-like intro still needs its chords in this layer.
- **Sparse.** The style is described as having "sparse harmonies" [V: Carnegie Hall]. With `chordal: none` only the bass and two or three lines state each chord, so every chord must be one that three notes can state ([parts.md](parts.md) R9).

## Keeping the chords and re-voicing them (carried from v1)

"Keeping the harmony" means the **roots and functions on their bars** [R: reference.md "Harmony", from Levine 1995; where the line is drawn is hand-tuned there]:
- **Colour (always allowed).** Major: 6, maj7, 6/9. Minor: m7, m6, m9, m(maj7); m6 is the classic minor tonic. Dominant: 7, 9, 13; toward a minor chord 7b9 or 7b13. Engine qualities: `6/9`, `maj7`, `m7`, `mmaj7`, `13`, `7b9`, `7b13`, `m7b5`, `dim7`.
- **Approaches (short).** A target chord's own ii-V in the last half-bar or bar before it: ii-V-I in major, iiø-V7b9-i in minor. A secondary dominant on the last beats works the same way.
- **The tritone substitute** on a dominant (G7 → Db7): the bass then falls by a half step. Once or twice a chorus.
- **Passing chords.** A diminished seventh between two diatonic chords, or a chord a half step above the target.
- **Turnarounds** in a held tonic bar and at the ending: I-vi-ii-V, or I-bIII7-bVI7-bII7.
- **Not "keeping".** A new key for a section, a modal re-harmonisation that changes the tonic's function, or a melody note that no longer fits its chord. Each is a new arrangement and is named as one (R1).
- Minor-key tunes on i, iv, V: i becomes m6 or m(maj7), iv becomes m7 or m6, V becomes 7b9; a ii-V into the relative major is the most idiomatic single colour.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4, strong positions | beats 1 and 3 in 4/4; beat 1 (and the grouping's second accent) in 3/4 and 5/4; anticipations on the "and" of 4 are marked `anticipation` | [R: reference.md "Fills, kicks and trading"] |
| harmony.general.R4, changes per bar | at most 2; at quarter = 200 and over, at most 2 on average over a chorus with single bars up to 4 | [B: Levine]; values hand-tuned |
| harmony.general.R5, phrase unit | 4 bars; the 12-bar blues passes (3 units) | [B] |
| harmony.general.R6 / melody.general.R4, allowed tensions | major: 6, 7, 9, #11. Minor: 6, 7, maj7, 9, 11. Dominant: 9, 13, b9, #9, #11, b13. Half-diminished: 11, b13. Diminished seventh: the notes a whole step above each chord tone | [B: Levine 1995, "available tensions"; not re-opened] |
| harmony.general.R6, share | at least 70% of strong-beat melody notes; warn | hand-tuned (shared default) |

## Rules

- **harmony.jazz_cool.R1** [judge] Where the tune is given, the chart keeps its roots and functions on their bars. Every departure beyond colour, an approach of at most one bar, a tritone substitute, a passing chord or a turnaround is listed in the ledger as a reharmonisation with its bars. *Source:* [R: reference.md "Harmony" (Levine 1995); the boundary is hand-tuned in v1].
- **harmony.jazz_cool.R2** [tool] The layer declares one chorus form of 12, 16, 24 or 32 bars (or another length marked `irregular` with a reason) with its letter scheme, and every solo section form is that chorus form or a variant declared `blowing` that keeps its length. *Check:* `harmony.chorus_form`. *Source:* solos run over the head's form [B: Berliner 1994]; lengths as above; "Budo" bookends its solos like a bebop head arrangement [V: Wikipedia "Birth of the Cool"].
- **harmony.jazz_cool.R3** [tool] Where the palette declares `chordal: none`, no chord in the chorus form needs more than three notes to be told from its neighbours: each chord symbol carries at most one tension beyond the seventh. *Check:* `harmony.tension_limit`. *Source:* [I] from the pianoless texture (bass plus two lines) [V: Wikipedia "Gerry Mulligan"]; the limit is hand-tuned.
- **harmony.jazz_cool.R4** [judge] The ledger says which of the three cases the chart is (given, contrafact, original); for a contrafact it names the form type only ("32-bar AABA with a bridge of dominants moving by fifths") and the chart is stated to be written for this track. *Source:* brief.general.R8; ORCHESTRATION.md standing rule 13 (no cover of a quoted piece) [R].
- **harmony.jazz_cool.R5** [guide] Use the tritone substitute once or twice a chorus, not everywhere; one new colour per chorus reads better than a new chord in every bar. *Source:* [R: reference.md "Harmony"]; harmony.general.R12.
- **harmony.jazz_cool.R6** [guide] Let an inner chromatic line suggest the colours (a fifth rising to the sharp fifth, sixth and seventh over a held minor chord): it hands Parts a ready counter-line. *Source:* [B: Levine 1995]; [I].
- **harmony.jazz_cool.R7** [guide] Choose the key for the horns' middle register and the lead's best octave, not for the piano. Flat keys (F, Bb, Eb, Ab) sit well on trumpet and saxophones. *Source:* [B: Adler]; [I]; [melody.md](melody.md) R1.
- **harmony.jazz_cool.R8** [guide] A modal or pedal passage (a vamp on one or two chords for an intro, an interlude or an ending) is in the idiom from the late 1950s on; keep the strong dominant out of it (harmony.general.R18). *Source:* [B: Levine 1995]; [R: producer-workflow.md 8, "Modal" is a Harmony config].
- **harmony.jazz_cool.R9** [guide] Meters other than 4/4 are part of the idiom (3/4, 5/4, 9/4 "were used more often") [V: Carnegie Hall]. Declare the grouping with the meter (5/4 as 3+2) so that Groove and Parts can state it.

## Rule room

**Fixed 50% / free 50%** for an original tune or a contrafact, as shared (hand-tuned). Fixed: one chorus form of a standard length with its letter scheme, solo forms that are that form or a declared variant, chords that need no more than three notes with `chordal: none`, the stated case. Free: the progression, the key, the colour. **Fixed 75% / free 25%** for a given tune. Reason for the higher value: the roots and functions are the tune's and stay on their bars (harmony.jazz_cool.R1); only colour, approaches and substitutes are free. A given chart was held exactly by 4 of 4 control runs (control-run1-analysis.md 7, Harmony row) [R]. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chorus_form` (new) | a declared chorus form with a letter scheme; its length in bars; each solo section form equals it or is a `blowing` variant of equal length | 12, 16, 24 or 32 bars unless `irregular`; error | Berliner; lengths [B] | R2 |
| `harmony.symbols_valid` | as shared | error | shared | harmony.general.R2 |
| `harmony.tension_limit` | with `chordal: none`, tensions beyond the seventh per symbol | at most 1; warn | hand-tuned | R3 |
| `harmony.chart_complete`, `harmony.no_voicings`, `harmony.phrase_grid` | as shared | shared | shared | harmony.general.R1, R3, R5 |
| `harmony.rhythm` | chord onsets on beats 1 or 3 unless `anticipation`; changes per bar | at most 2 per bar (see the table for fast tempi); error and warn | hand-tuned | harmony.general.R4 |
| `melody.chord_fit` | with the tension table above | at least 70%; warn | hand-tuned | harmony.general.R6 |
| `ledger.tempo_key_lock` | this step locks tempo and key | error | V2 2.1 | harmony.general.R7 |

## Sources

[V] Carnegie Hall "Cool Jazz"; Wikipedia "Cool jazz", "Birth of the Cool", "Gerry Mulligan" (URLs in [workflow.md](workflow.md)). [B] Levine, *The Jazz Theory Book* (1995); Berliner, *Thinking in Jazz* (1994); Adler, *The Study of Orchestration*; Wikipedia "Contrafact". [R] [reference.md](reference.md) "Harmony"; docs/v2/producer-workflow.md 6, 8.
