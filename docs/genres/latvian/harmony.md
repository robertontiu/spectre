# Latvian folk for trap: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). A **light** step in this genre, after Melody and Palette: the tune is given to it and stays unchanged (harmony.general.R8). Tempo and key are already locked by Melody. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## What the chart is here

- **The drone is the harmony:** a held tone on the tonic or the fifth under the line. Two types: the bagpipe-type drone (one held vowel or tone) and the syllabic drone (the drone voices speak the words on one pitch): the second is a rhythm as well, and the chart marks which is meant [R S63].
- **By region:** thirds with the melody on top and a homophony that "majorizes" modal tunes in Latgale and Augšzeme; almost no drone around the Gulf of Riga, where the later lyrical and choral layer and four-part choir harmonisation dominate [R S6].
- **Folk-trap default:** the drone, or a loop of at most four chords from the mode, with open fifths in the plucked accompaniment [R S44]. The chart states the drone's pitch class only; its octave is a part (a drone on D1 leaked into the sub band in a tested track and moved up to D2 [R S35]).

## Rules

- **harmony.latvian.R1** [tool] Each section form is a drone (marked `drone`, with its pitch class) or uses at most four distinct chords, with at most one change per bar. A section marked `functional` with a reason (lăutar, later-layer or choral material) is exempt from the count. *Checks:* `harmony.chord_count`, `harmony.rhythm`. *Source:* the free song over one held drone or chord [R S39]; trap loops are harmonically plain [V S31, S12]; the numbers are hand-tuned; warn.
- **harmony.latvian.R2** [tool] The chart stays inside the melody's declared mode: at least 95% of the chord tones are tones of the mode, unless the chord is marked `borrowed` with a reason. *Check:* `harmony.mode_fit`. *Source:* "keep out the chords that would turn the mode into a key" (harmony.general.R18) [R]; the idiom's modes [R S39]; 95% is hand-tuned; warn.
- **harmony.latvian.R3** [judge] The chart's home is the tune's: the drone or the tonic chord is on the drone's pitch (the tonic or the fifth of the mode). A chart centred elsewhere names the reason. *Source:* [R S28]; harmony.general.R9 [R].
- **harmony.latvian.R4** [guide] With a drone or a one-chord loop, movement comes from the 808's notes, the upper lines and the texture, not from changes. A one-note 808 leaves gaps in the low spectrum that the master then fills with lifts: let the chart give the 808 at least a second bass note (the fifth, the seventh below). *Source:* harmony.general.R18 [R]; [R S64].
- **harmony.latvian.R5** [guide] Thirds above or below the tune are a regional colour (Latgale, Augšzeme), not a default; a drone region gets no chordal thirds. *Source:* [R S46].
- **harmony.latvian.R6** [guide] Name the texture for Parts here, before the beat exists: which drone (bagpipe-type or syllabic), whether there is a repeat, a half part or thirds. The scene's own order is song, then style, then the vocal harmonies, and only then the arrangement. *Source:* [V S65] [R S32].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: a small chart or a drone, inside the mode, centred where the tune closes. Free: drone or chords, which chords, where the one change sits.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| harmony.general.R4 | changes on beat 1 or 3 of the written bar (the half-time feel puts the backbeat on 3); at most 1 change per bar | [R S43]; hand-tuned |
| harmony.general.R5 | phrase unit 4 bars; a free-rhythm section (doina, duma, solo recitative) is marked `irregular` | [R S66]; [R S39] |
| harmony.general.R6 | over a `drone` every tone of the declared mode counts as allowed; `melody.chord_fit` at 70% otherwise | shared default; [I] |

## Shared rules, overridden

- harmony.general.R7 (tempo and key lock): off. Reason: Melody is the first musical step of this workflow and locks both.
- harmony.general.R10 (cadences at phrase ends): on a `drone` section a held centre counts as the arrival. Reason: a drone has no cadence of its own; the tune closes over it.

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chord_count` | **new.** Distinct chords per section form (a `drone` counts as one) | at most 4, unless `functional`; warn | hand-tuned | R1 |
| `harmony.rhythm` | changes per bar; onsets on the strong positions | at most 1 per bar; beats 1 or 3; warn | hand-tuned | R1 |
| `harmony.mode_fit` | **new.** Share of chord tones inside the melody's declared mode | at least 95%; warn | hand-tuned | R2 |

