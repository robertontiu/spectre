# Fanfare: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step: it locks key and tempo.** This layer holds the strains plain; every ornament and every articulation is Performance's ("ornaments as something that could be added or taken away from the melodic line" [V: TOL p. 66]). Background: [reference.md](reference.md) section 3.

## The strain

The unit is the **period**: an antecedent and a consequent of equal length, the second repeating the first's material and closing more firmly [V: TOL pp. 72-74]. In the transcriptions the source describes, periods are 4, 6 or 8 bars of 2/4 (antecedent and consequent of 2, 3 or 4 bars each); "the antecedent closing on the third or fifth degree of the harmonic progression, and the consequent concluding on the tonic, making each period pronounced" [V: TOL p. 74]. Periods are "often symmetrical" [V: TOL p. 73].

In the engine one pattern bar is two bars of 2/4, so a strain is a pattern of **2, 3 or 4 bars** (or 8 for a doubled period). Each strain is declared:

```
"marks": {"mode": {"centre": "G", "scale": [0, 2, 3, 5, 7, 8, 10], "mobile": [11]},
          "strains": {"strainA": {"centre": "G", "bars": 2}, "strainB": {"centre": "D", "bars": 2}},
          "theme": ["strainA"]}
```

`centre` is the tone the strain closes on (the tonic of the harmony it sits in, which changes when a strain is restated in another key).

## What the line is made of [V: TOL pp. 71-77]

- Steps and thirds: "Intervals larger than a 3rd are not common ... (unless to emphasize tonic-dominant movement)".
- Chord tones on the weight: the line "often emphasizes the third, fifth, or tonic of the harmonic progression"; "the use of non-chord tones is minimal" (passing tones, neighbour tones, appoggiaturas).
- Short cells of three and four notes that return: four semiquavers, three falling by step and one rising; a quaver and two semiquavers; two semiquavers rising by step and a quaver.
- A strain restated in another key: the same period in the dominant, the relative minor, the subdominant.

## Modes [V: TOL pp. 71, 83-86]

| Mode | Scale (semitones from the centre) | Where |
|---|---|---|
| major, minor | 0 2 4 5 7 9 11; 0 2 3 5 7 8 10, with 11 as a mobile leading tone | the "ethnic Romanian" hora; marches; borrowed tunes |
| Hicaz as these players use it | 0 1 4 5 7 8 10, with 11 mobile ("at times sharpen ... as a leading tone") | the Roma hora, the manea |
| raised-fourth | 0 2 3 6 7 9 10 | hora and manea; "frequently accompanied only by tonic drones" |
| a mixture of Hicaz and Phrygian on one centre | 0 1 3 4 5 7 8 10 | a manea ("Turka") |

The tempered flat second replaces the Turkish microtone on these instruments [V: TOL p. 84]; the engine writes semitones. The thesis shows these scales as figures, which are images and were not read: the semitone rows above are the standard forms of the modes it names, adjusted as its text says (lowered sixth, mobile seventh) [I].

## Rules

- **melody.fanfare.R1** [tool] Leaps are rare: successive intervals larger than a major third (over 4 semitones) make up at most 15% of the line, not counting leaps between the declared tonic and its fifth. *Check:* `melody.wide_leaps`. *Source:* "Intervals larger than a 3rd are not common ... (unless to emphasize tonic-dominant movement)" [V: TOL p. 71]; the 15% is hand-tuned (warn until calibrated on a track).
- **melody.fanfare.R2** [tool] Every strain is declared in `melody.marks.strains` with its centre, and its last note is that centre. *Check:* `melody.period_close`. *Source:* "the consequent concluding on the tonic, making each period pronounced" [V: TOL p. 74].
- **melody.fanfare.R3** [tool] The mode is declared, and at least 90% of the theme's notes belong to it (mobile tones count). *Check:* `melody.mode_fit`. *Source:* the modes above [V: TOL]; the share is hand-tuned.
- **melody.fanfare.R4** [judge] Each strain is a period: its second half restates the material of its first half (the same opening, at pitch or a step away) and differs in its close. *Source:* antecedent and consequent [V: TOL pp. 72-74].
- **melody.fanfare.R5** [judge] The tune has at least two strains, and the ledger says what sets the second apart: another centre, another mode, or another register. A one-strain tune is named as such in the ledger with its reason. *Source:* the transcribed hora restates its periods in five keys; the manea has two parts with different harmonisations [V: TOL pp. 74-77, 86].
- **melody.fanfare.R6** [guide] Close the antecedent on the third or the fifth, the consequent on the tonic. *Source:* [V: TOL p. 74].
- **melody.fanfare.R7** [guide] Build each strain from one or two cells of three or four notes and let them return; a new strain can be the old one moved to the dominant, the relative minor or the subdominant. *Source:* [V: TOL pp. 75-77].
- **melody.fanfare.R8** [guide] A sârba's line runs in triplets over the duple beat (a 12-step grid inside the bar); a hora's in semiquavers and quavers. *Source:* [R: docs/genres/romanian/reference.md "Rhythm cells"].
- **melody.fanfare.R9** [guide] Write for the lead horn's sounding range and leave it room above the staff for the last strain. Keep the semiquaver runs stepwise: they will be double-tongued at speed. *Source:* [V: TOL pp. 64-65]; the pool's ranges [R: palette.md].
- **melody.fanfare.R10** [guide] Leave the quavers and longer notes plain and exposed: that is where Performance puts its graces, trills and mordents. *Source:* ornaments "mainly on quavers or notes with longer duration" [V: TOL p. 66].
- **melody.fanfare.R11** [guide] A borrowed tune stays itself: its pitches and rhythm are the given (melody.general.R7); the idiom arrives in Performance. *Source:* [V: TOL p. 56; FCW].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: the period as the unit and its close, the declared mode, the cap on leaps. Free: every pitch and rhythm inside them.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1 | range from the lead horn's pool definition (alto saxophone sounding D♭3-A♭5; trumpet E3-C6) | [R: docs/MANUAL.md] |
| melody.general.R2 | the shared floor (steps and repeated notes at least 50%); R1 of this file adds the cap on wide leaps | shared; [V: TOL p. 71] |
| melody.general.R5 | a phrase gap at least every 8 pattern bars (shared); wind players breathe (Performance checks breath) | shared |
| melody.general.R13 | `vocal_ready`: the guide is a plainer line in a voice's range; the horn strains are not singable as written | [workflow.md](workflow.md) |

## Ledger block, additions

- **Decisions:** the mode and its mobile tones; each strain with its centre and length; which strain is the theme.
- **Locked:** key and tempo; the strains' pitches and rhythm.
- **Open items:** variant strains Performance may ask for.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.wide_leaps` (new) | share of successive intervals over 4 semitones, tonic-fifth leaps left out | at most 15%; warn | reference; share hand-tuned | R1 |
| `melody.period_close` (new) | each declared strain ends on its declared centre | all; error | reference | R2 |
| `melody.mode_fit` | theme notes inside the declared mode | at least 90%; warn | reference; hand-tuned | R3 |
| `melody.range`, `melody.interval_profile`, `melody.leap_recovery`, `melody.chord_fit`, `melody.phrase_rests`, `melody.motif_recurrence`, `melody.given_intact`, `melody.notes_only`, `melody.climax`, `ledger.tempo_key_lock` | as shared | shared | shared | melody.general |

## Sources

[V] TOL; [R] docs/genres/romanian/reference.md; docs/MANUAL.md.
