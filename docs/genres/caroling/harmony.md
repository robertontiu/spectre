# Caroling: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). One of the two main steps. **Here the harmony layer holds the chart and the bass voice** (V2 2.1). Background: [reference/tradition.md](reference/tradition.md) "Harmony, rhythm, form".

## What the step writes

- The chart of **one verse** (and of the refrain, and of a re-harmonised last verse if Form will want one: written as a second section form, the melody unchanged).
- **One bass line** under it: octave-specific notes, one per chord, with passing notes where the line wants them. It is the lowest of the four parts whoever plays it (tuba, cello, organ pedal).
- Not the alto and tenor: those are Parts.

## How to work (the order the craft uses)

1. Key and likely key areas (tonic, dominant, subdominant, the relative). The key is already locked by Melody.
2. **Cadences first.** Find where the phrases end and fit a cadence to each: perfect or half; the dominant needs its major third. Sketch the bass at the cadences only.
3. **Then the whole bass line and the chord positions**: a mix of root positions and first inversions, contrary motion against the tune where possible, passing notes to make the line step. Be ready to change the cadence bass again.
4. Leave the inner voices to Parts, but think of them: a chord whose third nobody can reach will come back as a request.

Steps 2-4 are the order of a university harmonisation guide [V: Oxford, "Harmonising a chorale melody in four voice parts"].

## The idiom

- Diatonic major: I, IV, V, with ii and vi; secondary dominants at cadences (CAROL's V/V on "Peace on the earth", the F♯4 leading into G); half cadences in the middle of a verse, plagal and perfect cadences at its end; a minor-mode carol is the exception [R: tradition.md].
- Mostly one chord per beat [R: tradition.md "The carolers' choir"].
- **The last verse may be re-harmonised:** the melody stays, the harmony is varied, usually heavier, with the bass line brought out [V: Wikipedia "Last verse harmonisation", search summary; R: strands-and-masters.md, strand B, "descant and reharmonised last verse"].
- Later arrangements and harmonisations of a public-domain carol are not public domain: **write your own harmony** [R: carols.md].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4, strong positions | every beat of the metre: 3 in 3/4, 2 (the dotted quarters) in 6/8, 4 in 4/4; at most one change per beat | "mostly one chord per beat" [R] |
| harmony.general.R5, phrase unit | 4 carol bars (verse forms of 8 or 16 carol bars), counted in carol bars, not engine bars | [R: tradition.md; carols.md "The grid"] |
| harmony.general.R6, `melody.chord_fit` | at least 80% of the tune's notes on beats are chord tones | hand-tuned; with a chord per beat the tune's beat notes are almost all chord tones [I] |
| harmony.general.R7 | does not apply: Melody locked tempo and key | [workflow.md](workflow.md) |
| harmony.general.R8 | applies whenever the melody is given; for an original tune a change is a request to Melody (loop-back H → M) | V2 section 5 |

## Rules

- **harmony.caroling.R1** [tool] The layer holds the chart and **exactly one** bass line: a monophonic, octave-specific line whose note at each chord onset is a tone of that chord (the root, or the third or fifth where the chart writes an inversion). It holds no other voicing. *Check:* `harmony.no_voicings`, configured to allow one bass voice, and `bass.follows_chart`, applied to that voice with "chord tone named by the chart" at 100%. *Source:* V2 2.1 ("Harmony: caroling") [R]; [V: Oxford, step three].
- **harmony.caroling.R2** [tool] The bass line stays in a bass range, E2-C4, and never rises above the melody. *Check:* `parts.range`, applied to the harmony layer's bass voice with this range. *Source:* the range of a choral bass part [B: Aldwell & Schachter, *Harmony and Voice Leading*; the Oxford guide prints the four ranges as notation, not read as numbers here]; the exact limits are hand-tuned.
- **harmony.caroling.R3** [tool] Bass and melody make no consecutive perfect fifths or octaves. *Check:* `parts.voice_parallels` with `outer_only` (the melody track against the bass voice's track), and `parts.parallels` inside one track's chords. *Source:* the traditional rule [V: Huron 2001, via docs/steps/parts.md; V: Oxford, "parallel and contrary motion"].
- **harmony.caroling.R4** [tool] The chord vocabulary is triads, dominant sevenths, diminished triads and sevenths, and suspensions; no added ninths, elevenths or thirteenths, no altered dominants. A section form marked `reharmonised` may add seventh chords on other degrees. *Check:* `harmony.vocabulary` (new). *Source:* [R: tradition.md "Harmony"]; the closed list is hand-tuned from it.
- **harmony.caroling.R5** [judge] Each verse form closes its middle phrase openly (a half cadence, or a cadence in the dominant) and its last phrase with a perfect or plagal cadence on the tonic; secondary dominants appear at cadences and not as colour in the middle of a phrase. A `reharmonised` form may differ in its interior but still ends on the tonic. *Source:* [R: tradition.md "Harmony"]; [V: Oxford, step one].
- **harmony.caroling.R6** [judge] A `reharmonised` section form leaves the melody untouched and differs from the plain form in at least a quarter of its chords; the ledger says which verse it is for. A "re-harmonisation" that changes two chords, or one that needs a changed melody note, fails. *Source:* [V: Wikipedia "Last verse harmonisation"]; the quarter is hand-tuned.
- **harmony.caroling.R7** [judge] The ledger states that the harmonisation was written for this track and names no published arrangement or hymnal setting as its source. *Source:* "later arrangements, harmonizations and translations are not [public domain] (write your own harmony)" [R: carols.md].
- **harmony.caroling.R8** [guide] Let the bass move against the tune: contrary motion at cadences, steps and passing notes between roots, a first inversion to avoid two roots a fourth apart landing as a bare fourth. *Source:* [V: Oxford].
- **harmony.caroling.R9** [guide] Keep one chord for a held note of the tune and change under moving notes; slow the harmonic rhythm into the last cadence. *Source:* harmony.general.R15 [R]; [I].
- **harmony.caroling.R10** [guide] A minor carol may end on a major chord. *Source:* the tierce de Picardie [V: Oxford, step two].
- **harmony.caroling.R11** [guide] For the last verse, bring out the bass: a stepwise descending bass under the tune's repeated descent (THE FIRST NOWELL circles D C♯ B A) gives new chords without touching the tune. *Source:* [I] from the form of the tune [R: carols.md] and the practice [V: Wikipedia].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: exactly one bass line on chord tones, in its range and under the tune, no consecutive fifths or octaves with the melody, the chord vocabulary, the cadence plan of a verse, a re-harmonised form that leaves the tune and differs in a quarter of its chords, a harmonisation written for this track. Free: every chord inside the vocabulary, the bass's line and the inversions, whether a verse is re-harmonised and how. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- harmony.general.R3: replaced by harmony.caroling.R1. Reason: the bass is a voice of the harmony in chorale writing and is written with it. Source: V2 2.1; [V: Oxford].
- harmony.general.R18 (modal and static harmony): not used. Reason: the idiom is functional. Source: [R: tradition.md].

## Ledger additions

- **Locked:** the chart of each verse form **and the bass line**. Parts doubles the bass but does not change it.
- **Open items for Parts:** chords where an inner voice will need care (a missing third, a leading note that must rise); the verse meant for the `reharmonised` form.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.no_voicings` | configured: one monophonic octave-specific bass voice allowed, nothing else | error | V2 2.1 | R1 |
| `bass.follows_chart` | the harmony layer's bass voice against the chart's chord (root or the stated inversion) at each chord onset | 100%; error | this config | R1 |
| `parts.range` | applied to the bass voice: E2-C4, below the melody throughout | error | hand-tuned | R2 |
| `parts.voice_parallels` (new), `parts.parallels` | melody against the bass voice (separate tracks); inside one track's chords | none; error | traditional rule; Huron 2001 | R3 |
| `harmony.vocabulary` (new) | every chord quality against the genre's allowed list (per section-form marking) | error | hand-tuned list | R4 |
| `harmony.rhythm` | onsets on beats; at most one change per beat | error and warn | reference/tradition.md | harmony.general.R4 |
| `harmony.phrase_grid` | section forms modulo 4 **carol** bars (needs a metre-aware bar count) | warn | reference | harmony.general.R5 |
| `melody.chord_fit` | at least 80% | warn | hand-tuned | harmony.general.R6 |
| `harmony.chart_complete`, `harmony.symbols_valid` | as shared | shared | shared | harmony.general |

## Sources

[V] University of Oxford, Faculty of Music, "Harmonising a chorale melody in four voice parts": https://music.web.ox.ac.uk/files/choraleharmonisationinstructions-2pdf ; Wikipedia, "Last verse harmonisation" (search summary). [B] E. Aldwell, C. Schachter, *Harmony and Voice Leading*. [R] reference/tradition.md, reference/carols.md, reference/strands-and-masters.md; docs/steps/parts.md (Huron 2001).
