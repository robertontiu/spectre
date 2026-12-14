# Chamber score: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs inside Song. The vocabulary below is sourced chord by chord. Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Mode | major with borrowed and modal colours; minor as a full option (about 40% of the catalogue reads minor) | [R M1, S2] |
| Theme form | A in 8 or 16 bars; A' with the same harmony and rhythm; a contrasting B | [R S1] |
| Bars | musical bars of the declared meter (a waltz bar is 12 steps) | docs/MANUAL.md "Other meters" |
| Allowed tensions for `melody.chord_fit` and `parts.chart_fidelity` | 6, maj7, 7, 9, add9, sus2, sus4 on any diatonic chord; ♯4 (the Lydian fourth) over a tonic or a major II where the chart marks it | "diatonic sixths, sevenths, and ninths"; sus2 and sus4; Lydian as a colour [R S1, S2, S12, S13, S14]; the list as a check setting is hand-tuned |

## Rules

- **harmony.chamber_score.R1** [tool] Each section form is 8 or 16 musical bars, or a multiple of 4 marked `irregular` with a reason. *Check:* `harmony.phrase_grid`, counting musical bars of the declared meter. *Source:* the theme in 8 or 16 bars; periods of 16 [R S1].
- **harmony.chamber_score.R2** [judge] The chart serves one of the genre's two form models, and says which: (a) theme and variations, where every form marked as a variant of A keeps A's chords or lists its substitutions, and a contrasting B is marked as such; or (b) an ostinato progression that stays while layers change. A chart with several unrelated progressions fits neither and fails. *Source:* "A, A' with the same harmony and rhythm, and B"; the same thematic material throughout; the neo-classical variant [R S1, S3].
  *Retro (033-snow-globe, P2):* Name the model in the ledger block's decisions ('form model: (a) theme and variations'): Form and the reviewer read the ledger, and a mark in the harmony layer alone does not count.
- **harmony.chamber_score.R3** [guide] The sourced colours: the Leittonwechsel I-iii for wonder and nostalgia; the borrowed minor iv for the ache; a minor tonic at the end of a major phrase; the Lydian raised fourth as a colour (a major II under a sustained tonic), not as a mode for the whole track; suspensions and added sixths, sevenths and ninths over a diatonic frame; in minor, i-III-v-VII and iv7. *Source:* [R S1, S2, S11, S12, S13, S14] ("The vocabulary" below).
- **harmony.chamber_score.R4** [guide] Sadness need not be minor: the reference cue is sad in a purely major passage, by tempo, dynamics and texture. *Source:* [R S1].
- **harmony.chamber_score.R5** [guide] A whole-tone lift for the closing period is a habit of the idiom: use it only if it means something. A key change can be a door. *Source:* [R S1]; a key change can be a door [R M6]. Shared harmony.general.R11 carries the floor.
- **harmony.chamber_score.R6** [guide] Write the chart so inner voices can move by step: Parts will come back for a chord if the voice leading needs it. *Source:* V2 2.2 (Parts to Harmony).

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 (`harmony.rhythm`) | 3/4: changes on beat 1 (beat 1 of each waltz bar); at most 1 per waltz bar. 4/4: beats 1 and 3, at most 2 per bar | hand-tuned; a waltz felt in one [R S1] |
| harmony.general.R5 (`harmony.phrase_grid`) | R1 | [R S1] |
| harmony.general.R6 (`melody.chord_fit`) | tensions as in "Targets" | hand-tuned |

## The vocabulary

- **Major with borrowed and modal colours, minor as a full option.** About 40% of the catalogue's tracks read as minor [R M1].
- **The Leittonwechsel, I-iii** (C major to E minor: the root steps down a semitone, the third and fifth stay): in Hollywood scores of 1985-2024 it is frequently associated with awe-inducing wonder, childlike belief, nostalgia and empathy, and one animated score builds a character's theme on the loop between I and iii [R S11]. The reference cue is analysed as vi65-I43 and as F6/D preferred to Dm7, with **Fmaj7 the main emotional chord** (it contains a minor triad) [R S1].
- **The borrowed minor iv** for the ache: a film's sympathy theme and its farewell turn on it [R S11]. The **minor tonic** at the end of a major phrase: vi-iii6-IV-I6-i6 in one analysed main theme [R S2].
- **Lydian, the raised fourth, for wonder:** a harp laying a simple Lydian structure under an oboe for wonder and delicateness [R S12]; a famous flying theme gives prominence to the raised fourth in its coda [R S13]; the raised fourth leans up toward the fifth, a harmony that lifts instead of settling, awe rather than triumph [R S14] (an argument rather than a measurement). Use it as a colour (a major II under a sustained tonic), not as a mode for the whole track.
- **Suspensions and added notes:** sus2 and sus4 (vi-IVsus2-I-V; VIIsus2sus4 and iv9 in the analysed cues [R S2]); diatonic sixths, sevenths and ninths over a diatonic frame [R S1]; minor-key cues lean on i-III-v-VII and iv7 [R S2].
- **Modulation:** the reference cue lifts a whole tone (F to G, via F#m♭5) for its closing period [R S1]; a habit of the idiom, to use only if it means something: a key change can be a door [R M6].

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.phrase_grid` | shared; in musical bars | 8 or 16 (multiple of 4 if marked); warn | [R S1] | R1 |
| `harmony.rhythm` | shared | per meter, as configured; error and warn | hand-tuned | shared R4 |
| `melody.chord_fit` | shared | 70% with the tensions above; warn | hand-tuned | shared R6 |
