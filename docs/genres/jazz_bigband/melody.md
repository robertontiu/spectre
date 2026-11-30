# jazz_bigband: Melody

Genre config for [docs/steps/melody.md](../../steps/melody.md), run inside the Song merge ([song.md](song.md)). The step writes **the tune**: one chorus of melody on the changes. The lead lines of the ensemble passages (the soli, the shout, the backgrounds) are written by Parts from this tune's material; the solos are created in Performance.

## The tune

- **One chorus in the chorus form's sections**, most often AABA: the A sections restate, the bridge contrasts [V: Rogers, "Form & Structure"].
- **It must survive being passed around.** In a big-band chart the tune moves between sections ("first 8 bars ... a sax ... second 8 ... sax unison ... middle 8 ... trumpets or trombones ... last 8 ... block ensemble") [V: scoredchanges.com]. Write it in a range that an alto, a tenor, a trumpet and a trombone can each take at some octave: a span of about a tenth is safe [I].
- **Motifs that can be reused.** "Keep returning to the most characteristic motives of the melody for source material for lines, rhythms and even chord progressions"; a characteristic motive has "a readily identifiable rhythm or intervallic shape" [V: Mossman, step 6]. The whole chart is built from this tune's cells, so the tune needs at least one such cell.
- **Riff-shaped.** Shout choruses re-arrange melodic motives "into short, accented riffs" [V: Wikipedia "Shout chorus"]: a tune with a short rhythmic cell gives the shout its material.
- **Written in even eighths**; the swing is applied later (melody.general.R8).
- **Breath:** "horn players can get very tired playing non-stop and they do need time to breath" [V: scoredchanges.com].
- A given tune is parsed from the owner's file, never retyped (LESSONS.md session 021) [R].

Lead modes: in `vocal_ready` and `voice` the tune is the vocal line: inside the brief's voice range, 1-3 syllables a second, never sixteenths (a swung eighth at 150 bpm is about 150 ms, the shortest note for a syllable) [R: JAZZ.md "What the engine's voice can do"].

## Rules

- **melody.jazz_bigband.R1** [tool] The tune's span is at most 16 semitones, and it lies inside the featured instrument's range less a major second at the top (for `feature: sections`: inside the common range of the alto, tenor, trumpet and trombone at some octave). *Check:* `melody.range`. *Source:* scoredchanges.com (the tune passes between sections) [V]; the span and margin are hand-tuned.
- **melody.jazz_bigband.R2** [tool] In a chorus form with repeated sections, each repeat shares the first statement's onset rhythm over at least three quarters of its bars. *Check:* `melody.section_rhythm_match`. *Source:* Rogers (AABA) [V]; the control brief of the combo (held by four runs) [R]; hand-tuned.
- **melody.jazz_bigband.R3** [tool] The tune has a rest of at least one beat in every 4-bar phrase and sounds for at most 85% of each section. *Checks:* `melody.phrase_rests`, `melody.sounding_share`. *Source:* scoredchanges.com (breath) [V]; control-run1-analysis.md 4 (measured on a combo) [R]; hand-tuned.
- **melody.jazz_bigband.R4** [judge] The tune has a named motif that is short enough to be a riff: a rhythmic or intervallic cell of two bars or less that the ledger names and that recurs in the tune. *Source:* Mossman, step 6 [V]; Wikipedia "Shout chorus" [V].
- **melody.jazz_bigband.R5** [guide] Make the bridge a real contrast in rhythm or register, so the A sections sound fresh when they return unaltered. *Source:* Mossman, step 5 [V].
- **melody.jazz_bigband.R6** [guide] Leave gaps a section can answer: two bars of tune, two beats of nothing. The fills are the band's. *Source:* Mossman ("call and response between sections") [V].
- **melody.jazz_bigband.R7** [guide] Keep the top note for the bridge or the last A, and remember the shout will go higher. *Source:* scoredchanges.com ("keep the really high notes ... to the end") [V].

## Rule room

**Fixed 25% / free 75%** for an original tune (the shared value); **100%** for a given tune (the parsed file).

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| melody.general.R1 | R1 above | above |
| melody.general.R4 | at least 70% on beats 1 and 3, tensions as in [harmony.md](harmony.md) | Levine [B]; hand-tuned |
| melody.general.R5 | at most 4 bars without a one-beat rest | R3 above |
| melody.general.R6 | at least 40% of 4-note cells recur (default) | shared |

## Ledger block, additions

- **Decisions:** the motif (the riff cell); the tune's top note and where it is.
- **Locked:** the tune.
- **Open items:** cells offered to Parts for backgrounds, the soli and the shout.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | span; range against the featured instrument or the sections' common range | at most 16 semitones; error and warn | hand-tuned | R1 |
| `melody.section_rhythm_match` | repeated sections' onset rhythm against the first statement | at least 75% of bars; warn | hand-tuned | R2 |
| `melody.phrase_rests`, `melody.sounding_share` | rests; sounding share per section | at most 4 bars; at most 0.85; error and warn | hand-tuned | R3 |
| `melody.interval_profile`, `melody.leap_recovery`, `melody.chord_fit`, `melody.motif_recurrence`, `melody.given_intact`, `melody.notes_only`, `melody.climax` | as shared | shared defaults | shared | shared R2-R4, R6-R9 |

## Sources

- [V] Rogers, "Form & Structure"; scoredchanges.com; Mossman; Wikipedia "Shout chorus" (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md "The voice"; docs/LESSONS.md session 021; docs/v2/control-run1-analysis.md 4.
