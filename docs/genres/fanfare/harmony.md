# Fanfare: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). **A light step**: the tune exists and is locked; this layer lays a few chords under each strain and gives the improvisation section its groove chords. Background: [reference.md](reference.md) section 3.

## What the sources say

- "The musical complexities in these dance styles lie mostly in the melodic line, while harmonizations tend to play a less prominent role than in Western common practice (particularly on the Manea)" [V: TOL p. 70].
- The melody "often emphasizes the third, fifth, or tonic of the harmonic progression", and non-chord tones are few [V: TOL pp. 71, 74]: the chords follow from the line.
- Harmony moves in blocks, one tonal centre per strain: the transcribed hora goes "I – V – vi – IV – I – ii – VII – IV – V" and back, each period inside one of those keys [V: TOL pp. 74-77].
- Under an improvisation: "i – iv – i – iv – i – VII – i" in the transcribed piece; a single major chord under a Hicaz improvisation in another [V: TOL pp. 76, 91].
- In the Hicaz mode a first part was harmonised "I – II – I" (E major with F major as its dominant-like neighbour), a second part by a sequence of fifths "i – iv – VII – III – VI – ii° – V – i" [V: TOL p. 86]. The raised-fourth mode "lends itself less well to harmonization" and is "frequently accompanied only by tonic drones" [V: TOL p. 85, quoting Manuel 1989].

## Rules

- **harmony.fanfare.R1** [tool] A strain's chart uses at most 4 different chords (a tonic drone counts as one), unless the chart is marked `functional` with a reason (a sequence of fifths, a borrowed tune's own changes). *Check:* `harmony.chord_count`. *Source:* "harmonizations tend to play a less prominent role" [V: TOL p. 70]; the count is hand-tuned.
- **harmony.fanfare.R2** [tool] The improvisation section sits on a short groove: at most 3 different chords. *Check:* `harmony.solo_vamp`. *Source:* "the accompanying instruments continue performing the piece's rhythmic and harmonic groove" [V: TOL p. 114]; "i – iv – i – iv – i – VII – i" [V: TOL p. 76]; the count is hand-tuned.
- **harmony.fanfare.R3** [tool] At least 70% of the chord tones belong to the melody's declared mode; chords marked `borrowed` are left out. *Check:* `harmony.mode_fit`. *Source:* the modal harmonisations above [V: TOL pp. 85-86]; the share is hand-tuned (a major chord on the flat second and a dominant with a raised seventh fall outside some modes).
- **harmony.fanfare.R4** [judge] Each strain's chart ends on the chord of that strain's declared centre (melody.marks.strains), so that the period's close is harmonised as a close. *Source:* "the consequent concluding on the tonic" [V: TOL p. 74].
- **harmony.fanfare.R5** [guide] Use triads and plain dominant sevenths. Take the chord from the line's weight: the note on the beat is its third, fifth or root. *Source:* [V: TOL pp. 71, 74].
- **harmony.fanfare.R6** [guide] Move by block: restate a strain in the dominant, the relative minor or the subdominant instead of adding chords inside it. *Source:* [V: TOL pp. 74-77].
- **harmony.fanfare.R7** [guide] In Hicaz, the major chord a semitone above the tonic does the dominant's work (I – ♭II – I); in the raised-fourth mode, hold the tonic. *Source:* [V: TOL pp. 85-86].
- **harmony.fanfare.R8** [guide] Give the cue before the improvisation the dominant, and the improvisation the tonic minor or the strain's centre with one neighbour chord. *Source:* "a two-bar 'cue' over E-major harmony that repeats four times" [V: TOL p. 76].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the caps on chord counts, the close of each strain, the fit to the mode. Free: which chords, and where inside the strain they change.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 | chord changes on a beat of the 2/4 bar (steps 0, 4, 8, 12 of a pattern bar) | the fixed duple pulse [V: TOL pp. 71-72] |
| harmony.general.R5 | phrase unit **1 pattern bar** (two bars of 2/4): strains of 2, 3 and 4 pattern bars are all in the idiom | periods of 4, 6 and 8 bars [V: TOL p. 74] |
| harmony.general.R6 | chord fit of the melody: the shared share (70%) | "the use of non-chord tones is minimal" [V: TOL p. 71] |
| harmony.general.R8 | the strains are locked by Melody and are not changed here | [workflow.md](workflow.md) |

## Shared rules, overridden

- harmony.general.R7: off. Reason: Melody is the first musical step and holds the tempo and key lock ([workflow.md](workflow.md)); `ledger.tempo_key_lock` is `"off"` at this step.

## Ledger block, additions

- **Decisions:** the chart per strain; the groove chords of the improvisation section; the cue's chord.
- **Locked:** the chart.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chord_count` | distinct chords per chart | at most 4; warn | reference; hand-tuned | R1 |
| `harmony.solo_vamp` (new) | distinct chords under each improvisation section | at most 3; warn | reference; hand-tuned | R2 |
| `harmony.mode_fit` | chord tones inside the declared mode | at least 70%; warn | reference; hand-tuned | R3 |
| `harmony.phrase_grid` | section forms against the phrase unit | unit 1 pattern bar; warn | reference | harmony.general.R5 |
| `ledger.tempo_key_lock` | n/a at this step | off | this file | (harmony.general.R7, off) |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `harmony.rhythm`, `melody.chord_fit` | as shared | shared | shared | harmony.general |

## Sources

[V] TOL (Toledo 2013; it quotes Manuel 1989 on modal harmonisation, which was not read).
