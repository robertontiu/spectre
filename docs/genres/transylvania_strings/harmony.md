# Transylvanian string band: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). **A light step, after Form** ([workflow.md](workflow.md)): it writes the chart under the tunes as they are laid out. The kontra's notes and rhythm are Parts' and Groove's.

## Two ways to harmonise

**Mixture (the old manner, the default).** The chords follow the tune. "The bass, playing the rhythmic scheme of the given dance, attempts to follow the skeletal notes of the tune, while the kontra plays a series of major chords whose roots correspond to the same skeletal notes"; the result is "harmonization with major chord mixtures" [V: Szalay 2021]. The successive chords "are not related to each other ...; the only principle is following the pillar notes of the melody" [V: Árendás 2018 ch. 4, my translation].
- Only major triads. "When a major triad is altered, the change is never for a minor chord, but usually for the implied dominant seventh chord" [V: Szalay 2021].
- Which chords: tunes with a major third are accompanied by the major chords on degrees I, II, IV, V and VI; tunes with a minor or mixed third by the major triads on I, ♭III, IV, V and ♭VI (Avasi 1954 on the Szék band, as quoted in [V: Árendás 2018 ch. 4]); this is "only a consequence of the tunes' different note sets", not a second method.
- How dense: "at a very slow pace, this way of harmonization may be realized perfectly, for the kontra bows each alternating metrical unit separately. For dances accompanied with two beats bowed at one stroke (dűvő), the possibilities of chord change are restricted. And the same applies to the estam-accompaniment of faster dances" [V: Szalay 2021].
- Not every chord fits: "the pillar notes of the harmonies do not coincide with the main notes of the melody in every case" [V: Árendás 2018 ch. 4, my translation]. A major chord under a minor-third tune is the style, not a mistake: in the Romanian material too "il est possible qu'un accord majeur soutienne une mélodie ou un fragment mélodique mineur" [V: Rădulescu 1993].

**Functional (where the brief says so).** Taken "primarily from urban Romani style": "most chord progressions are in the authentic direction, and before any chord, its dominant chords is sounded"; "each beat is usually assigned a new chord, or at least its variant with the seventh" [V: Szalay 2021]; dominant sevenths and diminished chords link the main chords in fixed patterns the players call sablon [V: Árendás 2018 ch. 4]. At home in the Szilágyság and Kalotaszeg and some neighbouring valleys [V: Szalay 2021]. `harmony.marks.harmonisation: "functional"` switches the two mixture checks off; the shared harmony rules then carry the step.

**Interludes** have their own stock progressions: V-I alternating in major; in minor "VII-III repeated three times and then ended with V-i" [V: Szalay 2021].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4, `harmony.rhythm` | strong positions: every quarter pulse (steps 0, 4, 8, 12); at most 4 changes a pattern bar | in the slowest dances each pulse can carry its chord; functional playing changes on each beat [V: Szalay 2021] |
| harmony.general.R5, `harmony.phrase_grid` | unit 2 pattern bars | as [form.md](form.md) |
| harmony.general.R6, `melody.chord_fit` | at least 60% of the tune's strong-beat notes are chord tones; warn | the chords follow the pillar notes, "not in every case" [V: Árendás 2018]; 60% hand-tuned |
| harmony.general.R9 | the home is the tune's final; the chart's last chord is the major triad on it | [V: Szalay 2021] (roots on skeletal notes); [I] for the final |
| harmony.general.R11 | a chord outside the tune's mode is not a modulation in the mixture manner | the chords are unrelated verticals [V: Árendás 2018] |

## Rules

- **harmony.transylvania_strings.R1** [tool] In the mixture manner every chord of the chart is a major triad or a dominant seventh; no minor, diminished or extended chord. *Check:* `harmony.major_mixture`. *Source:* [V: Szalay 2021; Árendás 2018 ch. 4].
- **harmony.transylvania_strings.R2** [tool] In the mixture manner the chords stand on the tune: in at least 60% of the chords that sound under the lead, the root is the lead note that sounds longest under that chord or the note the chord starts on. A warning, not an error. *Check:* `harmony.pillar_roots`. *Source:* [V: Szalay 2021] (roots on the skeletal notes); [V: Árendás 2018 ch. 4] (not in every case); 60% and the definition of a pillar note are hand-tuned.
- **harmony.transylvania_strings.R3** [judge] The manner is declared and fits the brief: the ledger says `mixture` or `functional`; `functional` is used only where the brief names a region or band that plays so, or gives a reason; and the two are not mixed inside one dance without the ledger saying where. *Source:* the regional spread of functional harmonisation [V: Szalay 2021]; the mixing "to varying degrees" is attested, so it is allowed when named.
- **harmony.transylvania_strings.R4** [guide] Thin the chords as the dance gets faster: a chord to each pulse in a limping dance, to each bow (two pulses) in the dűvő dances, to each bar or half bar under esztam. *Source:* [V: Szalay 2021; Árendás 2018 ch. 4].
- **harmony.transylvania_strings.R5** [guide] Do not correct the clash of a major chord under a minor third, and do not "improve" a mixture into a functional cadence: a ii-V-I in a Mezőség dance is the wrong band. *Source:* [V: Szalay 2021; Rădulescu 1993].
- **harmony.transylvania_strings.R6** [guide] Give the interludes their stock progressions and keep them in the dance's key. *Source:* [V: Szalay 2021].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the chord vocabulary of the declared manner, the roots' tie to the tune, the density bound. Free: which pillar note each chord takes, where a dominant seventh colours a cadence, the interludes.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.major_mixture` (new) | chord symbols that are not a major triad or a dominant seventh (mixture only) | none; error | Szalay 2021; Árendás 2018 | R1 |
| `harmony.pillar_roots` (new) | share of chords whose root is the lead's longest or first note under them (mixture only) | at least 60%; warn | Szalay 2021; value hand-tuned | R2 |
| `harmony.rhythm` | chord onsets on quarter pulses; at most 4 changes a bar | error; warn | Szalay 2021 | harmony.general.R4 |
| `harmony.phrase_grid` | unit 2 | warn | as Form | harmony.general.R5 |
| `melody.chord_fit` | strong-beat tune notes that are chord tones | at least 60%; warn | hand-tuned | harmony.general.R6 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `melody.given_intact` | as shared | shared | shared | harmony.general |

## Sources

[reference.md](reference.md) "Sources".
