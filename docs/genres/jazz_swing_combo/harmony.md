# jazz_swing_combo: Harmony

Genre config for [docs/steps/harmony.md](../../steps/harmony.md). Read that doc whole first. This step is the workflow's **first musical step**: it locks tempo and key. It writes "the changes": the chord chart of **one chorus** and of the intro, tag and ending. How the piano or guitar voices a chord belongs to Parts.

## The chorus

Everything in this genre is counted in choruses of the tune's form. Harmony writes that form once.

| Chorus form | Bars | Source |
|---|---|---|
| AABA song form | 32 (8 + 8 + 8 + 8) | "commonly follows twelve bar blues form or thirty-two-bar (AABA) song form" [V: Wikipedia "Big band", on swing-era choruses]; the control brief's tune [R] |
| ABAC | 32 | [B: common practice] |
| blues | 12 | [V, as above] |
| strophic verse (folk tunes, carols) | 16, or the tune's own length | sessions 021, 022 [R] |

A given tune keeps its own form, even an irregular one (mark it `irregular` with the reason).

Harmonic rhythm: one chord per bar, or two (two beats each); turnarounds run at two per bar [R: the control brief's chart]. Ballads may carry more.

## Keeping the chords and re-voicing them (a given tune)

Carried from JAZZ.md "Harmony" (Levine 1995, sourced; where the line between keeping and changing is drawn is hand-tuned there) [R]. "Keeping the harmony" means the **roots and functions on their bars**: the same tonic, subdominant and dominant arrive where the song puts them. Everything else is the arranger's.

- **Colour the chords (always allowed).** A major triad becomes a 6, maj7 or 6/9. A minor triad becomes m7, m6, m9 or m(maj7); m6 is the classic minor tonic in swing. A dominant becomes 7, 9 or 13; on the way to a minor chord, 7b9 or 7b13. Engine qualities exist for all of these: `6/9`, `maj7`, `m7`, `mmaj7`, `13`, `7b9`, `7b13`, `m7b5`, `dim7`.
- **Approaches (allowed, short).** Precede a target chord with its own ii-V in the last half-bar or bar before it. In major: ii-V-I (Dm7-G7-C). In minor: iiø-V7b9-i (Eø7-A7b9-Dm6). A secondary dominant (V7 of the next chord) on the last beats works the same way.
- **The tritone substitute (allowed on dominants).** Replace V7 with the dominant a tritone away (G7 → Db7); the bass then moves down a half step into the target. Once or twice a chorus, not everywhere.
- **Passing chords.** A diminished seventh between two diatonic chords (C - C#dim7 - Dm7), or a chromatic chord a half step above the target.
- **Turnarounds.** Where the tonic holds for two bars, and at the tag: I-vi-ii-V (C6 Am7 Dm7 G7), or its substitute form (C Eb7 Ab7 Db7).
- **Not "keeping".** A new key for a section, a modal reharmonisation that changes the tonic's function, or a melody note that no longer fits the chord under it. Each of those is a new arrangement, not the song's chords.

**Minor-key folk songs and carols** often sit on i, iv and V (sometimes VII and III). In swing, i becomes m6 or m(maj7), iv becomes m7 or m6, V becomes 7b9. A ii-V into the relative major (III) is the most idiomatic single colour [R: JAZZ.md, Levine]. About a third of the measured combo tracks are in minor (36% of 181) [R: JAZZ.md, measured].

**An original tune** uses the same language from the start: a chorus form from the table, ii-V motion toward its targets, a bridge that leaves the tonic (the control brief's bridge goes to the subdominant by its own ii-V and walks back through dominants), a turnaround at the end of each A except the last [R: prompts/control/fixed-point.md].

## Tensions the chart allows (for `melody.chord_fit`)

On strong beats a melody or solo note counts as fitting when it is a chord tone or one of these [B: Levine 1995, chord-scale chapters; not re-opened]:

| Chord quality | Allowed tensions |
|---|---|
| maj7, 6, 6/9 | 9, 6 (13), #11 |
| m7, m9 | 9, 11 |
| m6, m(maj7) | 9, 6, maj7 |
| 7, 9, 13 (resolving to major) | 9, 13, #11 |
| 7b9, 7b13 (resolving to minor, or altered) | b9, #9, b13, #11 |
| m7b5 | 11, b13 |
| dim7 | a whole step above any chord tone |

## Modal variant (`harmony: modal` in the brief)

Modal jazz is a Harmony variant, not a genre: it changes this config and leaves the order of work alone (producer-workflow.md 8) [R]. No targets are measured for it; what follows is practice cited from prior knowledge [B: Levine 1995, modal harmony].
- Few chords, each held long: 4, 8 or 16 bars. A 32-bar AABA can be one mode for the A sections and the same mode a half step up for the bridge.
- The chart names the mode per section (D Dorian), not a chain of functions. Keep out the chords that would turn the mode into a key: a strong dominant drags a Dorian vamp to minor (harmony.general.R18).
- Movement comes from the bass (a pedal, an ostinato, a walk inside the mode), from quartal comping voicings (Parts) and from the texture, not from the changes.
- `melody.chord_fit` is measured against the mode's scale, not against chord tones.
- The harmonic-rhythm range below does not apply; a modal section is marked `modal` in the chart.

## Bebop config (`idiom: bebop`)

The workflow is unchanged and no different targets are measured (V2 2.3). The chart may be a contrafact: a new head over the changes of a standard form (rhythm changes, a blues, a 32-bar standard) [B: Wikipedia "Contrafact", via producer-workflow.md 8]. Harmonic rhythm of two chords per bar is common, and ii-V chains move through several keys. The limits on substitutes in R3 below still hold.

## Rules

- **harmony.jazz_swing_combo.R1** [tool] The chart declares one chorus form, of a kind and length in the table above (or `irregular` with a reason, for a given tune), and marks its sections (A, B, ...). *Check:* `harmony.chorus_form`. *Source:* Wikipedia "Big band" [V]; JAZZ.md "Form and arrangement" [R].
- **harmony.jazz_swing_combo.R2** [tool] For a given tune, the root of the chord on each bar's first beat equals the source's, or is its tritone substitute on a dominant, in at least 90% of bars; approach chords appear only in the last half of a bar. *Check:* `harmony.given_roots`. *Source:* JAZZ.md "Harmony" (Levine) [R]; the 90% is hand-tuned.
- **harmony.jazz_swing_combo.R3** [tool] At most two tritone substitutes per chorus. *Check:* `harmony.sub_count`. *Source:* "once or twice a chorus, not everywhere" [R: JAZZ.md]; the control brief ("a tritone sub once a chorus") [R]; the count is hand-tuned.
- **harmony.jazz_swing_combo.R4** [tool] The chart speaks in sixths and sevenths: at least 80% of its chords carry a 6th, a 7th or an extension. Modal sections are exempt. *Check:* `harmony.colour_share`. *Source:* JAZZ.md "Colour the chords" [R]; the share is hand-tuned.
- **harmony.jazz_swing_combo.R5** [tool] Tempo and key are locked in this step's ledger block, with the tempo class. *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1; workflow.md [R].
- **harmony.jazz_swing_combo.R6** [judge] A given tune's chords are kept in the sense above: no section is in a new key, the tonic keeps its function, and every strong-beat note of the given melody fits the chord under it (chord tone or allowed tension). *Source:* JAZZ.md "Not keeping" [R].
- **harmony.jazz_swing_combo.R7** [judge] The chorus turns around and closes: each repeat of the main section ends on a turnaround or a dominant that leads back, and the chorus's last section ends on the tonic, or the ledger names the open ending as intended. *Source:* JAZZ.md "Turnarounds" [R]; the control brief's chart (A1 ends B♭6 F7, A2 and A3 end B♭6) [R].
- **harmony.jazz_swing_combo.R8** [judge] The intro, tag and ending are built from the tune's own harmony: the intro from the last 4 bars or a ii-V vamp of the key, the tag from the last 2-4 bars or a turnaround, the ending a held tonic 6/9 or maj7. Another choice is named in the ledger with its reason. *Source:* JAZZ.md "Form and arrangement" (Berliner; the bar counts hand-tuned there) [R].
- **harmony.jazz_swing_combo.R9** [guide] Re-voice, never replace: a ii-V into a target, a tritone sub once a chorus, a turnaround where the tonic holds, a three-times tag. *Source:* prompts/control/fixed-point.md [R].
- **harmony.jazz_swing_combo.R10** [guide] Choose the key from the lead's range: the head's top note should sit a third or more under the instrument's ceiling, so the solo has somewhere to go (the tenor stops at E5 sounding and has no altissimo). *Source:* LESSONS.md session 021 [R].
- **harmony.jazz_swing_combo.R11** [guide] A note that is in every chord of the chorus can become the tune's anchor; look for it before Melody does. *Source:* session 027 (D in every chord: "the fixed point") [R].
- **harmony.jazz_swing_combo.R12** [guide] Keep one harmonic colour back for the last chorus or the tag (a late tonic, a substitute turnaround). *Source:* session 022 (the tonic note only in the last phrase) [R].

## Rule room

**Fixed 50% / free 50%** for an original tune (the shared value). Fixed: the chorus form's kinds and lengths, the harmonic rhythm band, the vocabulary floor, the cap on substitutes. Free: the progression, the key, the bridge's destination, the one colour held back.

**Fixed 75% / free 25%** for a given tune. Reason for the higher value: the roots and functions are the tune's and stay on their bars (R2, R6); only colour, approaches and substitutes are free. A given chart was held exactly by 4 of 4 control runs (control-run1-analysis.md 2) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| harmony.general.R4 | strong positions: beats 1 and 3; at most 2 changes per bar (4 in `ballad`); anticipations on the and of 4 marked | the control brief; JAZZ.md "Ensemble kicks" [R]; hand-tuned |
| harmony.general.R5 | phrase unit 4 bars; the chorus form's length as R1 | above |
| harmony.general.R6 | at least 70% of strong-beat melody notes fit, with the tension table above; against the scale in modal sections | Levine [B]; share hand-tuned |

## Ledger block, additions

- **Decisions:** tempo and tempo class; key; the chorus form with its section letters; for a given tune, each bar where the chart differs from the source and the device used (colour, approach, substitute, passing chord).
- **Locked:** tempo, key, the chorus form and its chords. Parts and Performance read the chart; a head that wants another chord queues Harmony (M → H).
- **Open items:** kicks or anticipations the chart marks for Parts and Groove.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chorus_form` (new) | a declared chorus form with section letters; its kind and bar count against the table | 12, 16 or 32 bars, or `irregular` with a reason; error | Wikipedia [V]; JAZZ.md | R1 |
| `harmony.given_roots` (new; given tunes) | per bar, the root on beat 1 against the parsed source (equal, or a tritone away on a dominant) | at least 90% of bars; error | JAZZ.md; hand-tuned | R2 |
| `harmony.sub_count` (new) | chords marked `tritone_sub` per chorus | at most 2; warn | JAZZ.md; hand-tuned | R3 |
| `harmony.colour_share` (new) | share of chords whose quality has a 6th, 7th or extension | at least 80%; warn | JAZZ.md; hand-tuned | R4 |
| `ledger.tempo_key_lock` | the lock is in this block | error | V2 2.1 | R5 |
| `harmony.rhythm` | changes on beats 1 and 3; changes per bar | 100% of unmarked onsets; at most 2 (4 in ballads) | hand-tuned | shared R4 |
| `harmony.phrase_grid` | section lengths | multiple of 4; warn | hand-tuned | shared R5 |
| `melody.chord_fit` | strong-beat notes against chord tones and the tension table | at least 70%; warn | Levine [B]; hand-tuned | shared R6 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings` | as shared | error | shared | shared R1-R3 |

## Sources

- [V] Wikipedia, "Big band" (chorus forms of swing arrangements): https://en.wikipedia.org/wiki/Big_band (opened 2026-11-30).
- [R] docs/JAZZ.md "Configuration", "Harmony: keeping the chords and re-voicing them", "Form and arrangement", "Catalogue measurements"; prompts/control/fixed-point.md; sessions 021, 022, 027; docs/v2/producer-workflow.md 8.
- [B] M. Levine (1995), *The Jazz Theory Book*, Sher Music (voicings, ii-V, tritone substitution, reharmonisation, modal harmony, chord scales). Not re-opened: check the tension table against it before the check is set to `error`.
