# Contemporary jazz: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Harmony runs **merged with Groove** as the step `cycle` ([workflow.md](workflow.md)): the chart is written with the meter and the ostinato, by the same agent. Read [groove.md](groove.md) first. The harmony layer is still only a chord chart (harmony.general.R3): the ostinato's notes are in the groove layer.

## What the chart is here

- **Section forms, not one chorus form.** Each section has its own chord cycle, whose length is a whole number of the section's metric cycles. A 32-bar song form is possible and is then one option among others.
- **Slow harmonic rhythm over a busy rhythm.** One chord or mode per bar, per two bars or per cycle; a pedal with changing upper chords. The sources read describe this music by its meter and ostinati and say almost nothing about its chords: what follows on the chord language is [B] and [I], and is marked.
- **The language** [B: Levine 1995, chapters on modal harmony, slash chords and sus chords; not re-opened]:
  - modes as key areas (Dorian, Aeolian, Lydian, Phrygian), stated in the chart per section;
  - sus chords, slash chords (a triad over a foreign bass), major sevenths with a sharp eleventh, minor elevenths, open fifths;
  - root motion by step and by third; plain triads borrowed from rock and folk harmony. A thesis on one pianist's rock covers describes "rhythmic devices more common in classical music and rock than common-practice jazz" in that repertoire [V, search result text only: Fillion, McGill University]; nothing on its harmony was read;
  - functional ii-V language where a passage swings ([reference.md](reference.md) "Harmony" keeps v1's vocabulary for that case).
- **Solo forms.** A solo runs over the theme's form, over a vamp (one section form repeated), or over changes written for it. The choice is declared (R3).
- **Given tunes** keep their roots and functions on their bars, as in every jazz genre here (R4).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4, strong positions | the first pulse of each group of the section's declared grouping; in 4/4, beats 1 and 3 | bar lengths and chord placement follow the harmonic and melodic content of the ostinato layer [V: Schumann 2.8]; groove.jazz_contemporary.R8 |
| harmony.general.R4, changes per bar | at most 2; a median of at most 1 per bar over the track | slow harmonic rhythm: [I] from the idiom; hand-tuned |
| harmony.general.R5, phrase unit | 4 bars, `warn` only; sections whose length follows a cycle are marked `irregular` with the cycle as the reason | 4- and 8-measure hypermeter is common, and cycles are cut to keep it [V: Orco; Schumann 1.2]; irregular lengths are also normal |
| harmony.general.R6 / melody.general.R4, allowed tensions | major: 6, 7, 9, #11, 13. Minor: 6, 7, 9, 11, 13. Dominant and sus: 9, 11 (on sus), 13, b9, #9, #11, b13. Half-diminished: 9, 11, b13. In a section declared modal: every note of the mode | [B: Levine 1995]; the modal clause is [I] |
| harmony.general.R6, share | at least 60% of strong-pulse melody notes; warn | hand-tuned: lower than the shared 70% because themes often sit on tensions [I] |
| harmony.general.R7 | the `cycle` step locks tempo and key if it runs before Melody | [workflow.md](workflow.md) |

## Rules

- **harmony.jazz_contemporary.R1** [tool] Every section form's length in pulses is a whole multiple of its declared metric cycle (the bar, or the layered cycle of groove.jazz_contemporary.R3), unless the cycle is marked `incomplete`. *Check:* `harmony.cycle_fit`. *Source:* complete and incomplete cycles [V: Schumann 2.3]; V2 2.1 (the form of one section is Harmony's).
- **harmony.jazz_contemporary.R2** [tool] Each section form states its key centre and mode, and a section declared `modal` contains no dominant seventh chord on the fifth degree of its mode. *Check:* `harmony.chart_complete` (mode per section) and `harmony.modal_clean`. *Source:* harmony.general.R18 ("keep out the chords that would turn the mode into a key") [B: Levine 1995]; [I] for making it a check.
- **harmony.jazz_contemporary.R3** [judge] For every solo section the ledger says what the solo runs over (the theme's form, a vamp with its length, or separate changes) and the harmony layer holds that section form; a vamp is at most 4 chords. *Source:* [I] from the idiom (the analyses read do not cover solo sections: [workflow.md](workflow.md)); the limit of 4 chords is hand-tuned.
- **harmony.jazz_contemporary.R4** [judge] Where the tune is given, the chart keeps its roots and functions on their bars; every departure beyond colour, an approach of at most one bar, a substitute dominant, a passing chord or a pedal under unchanged upper chords is listed in the ledger as a reharmonisation with its bars. *Source:* [R: reference.md "Harmony" (docs/JAZZ.md, from Levine 1995; the boundary hand-tuned in v1)].
- **harmony.jazz_contemporary.R5** [guide] Let the bass note and the chord disagree on purpose once per section: a pedal that makes the middle chords of the cycle into slash chords. *Source:* [B: Levine 1995]; harmony.general.R18.
- **harmony.jazz_contemporary.R6** [guide] Change one chord when a section returns, at the group where the cell has its long note. *Source:* harmony.general.R12; LESSONS.md session 018 [R].
- **harmony.jazz_contemporary.R7** [guide] When the rhythm is at its most complex, hold the harmony still; when the harmony moves fast, straighten the rhythm. One of the two is the simple one. *Source:* song.general.R7 [R]; [I].
- **harmony.jazz_contemporary.R8** [guide] A section in a plain major key with triads is a strong colour in this idiom, after modal sections. *Source:* [I]; harmony.general.R14.

## Rule room

**Fixed 50% / free 50%** for an original tune, as shared (hand-tuned). Fixed: section forms in whole metric cycles, a key centre and mode per section form, no dominant seventh on the fifth degree of a modal section, what every solo runs over, vamps of at most 4 chords. Free: the chords, the modes, the colour, how the solo forms relate to the theme's. The step runs merged with Groove as `cycle`; each layer keeps its own value (hand-tuned for the merge). **Fixed 75% / free 25%** for a given tune. Reason for the higher value: the roots and functions are the tune's and stay on their bars (harmony.jazz_contemporary.R4); only colour, approaches and substitutes are free. A given chart was held exactly by 4 of 4 control runs (control-run1-analysis.md 7, Harmony row) [R]. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.cycle_fit` (new) | each section form's length in pulses modulo its declared metric cycle | zero, or marked `incomplete`; error | Schumann | R1 |
| `harmony.modal_clean` (new) | in sections declared `modal`: presence of a dominant seventh on the mode's fifth degree | none; warn | Levine via the shared doc | R2 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings` | as shared | error | shared | harmony.general.R1-R3 |
| `harmony.rhythm` | chord onsets on group starts unless `anticipation`; changes per bar | 100% of unmarked onsets; at most 2 per bar, median at most 1; error and warn | hand-tuned | harmony.general.R4 |
| `harmony.phrase_grid` | section lengths modulo 4 bars | warn | hand-tuned | harmony.general.R5 |
| `melody.chord_fit` | with the tension table above | at least 60%; warn | hand-tuned | harmony.general.R6 |
| `ledger.tempo_key_lock` | the first of `cycle` and Melody locks | error | V2 2.1 | harmony.general.R7 |

## Sources

[V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)). [V, search result text only] Fillion, M., a McGill University thesis on Brad Mehldau's rock covers: https://escholarship.mcgill.ca/downloads/mw22v991h.pdf (not opened). [B] Levine, *The Jazz Theory Book* (1995). [R] [reference.md](reference.md) "Harmony"; docs/LESSONS.md; docs/steps/harmony.md, song.md.
