# Chamber score: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs inside Song. The vocabulary below ("Carried from v1") is sourced chord by chord.

## Targets

| Item | Value | Source |
|---|---|---|
| Mode | major with borrowed and modal colours; minor as a full option (about 40% of the catalogue reads minor) | [R: below; reference.md "Configuration", Keys] |
| Theme form | A in 8 or 16 bars; A' with the same harmony and rhythm; a contrasting B | the AAU thesis [R: form.md] |
| Bars | musical bars of the declared meter (a waltz bar is 12 steps) | [R: form.md] |
| Allowed tensions for `melody.chord_fit` and `parts.chart_fidelity` | 6, maj7, 7, 9, add9, sus2, sus4 on any diatonic chord; ♯4 (the Lydian fourth) over a tonic or a major II where the chart marks it | "diatonic sixths, sevenths, and ninths"; sus2 and sus4; Lydian as a colour [R: below]; the list as a check setting is hand-tuned |

## Rules

- **harmony.chamber_score.R1** [tool] Each section form is 8 or 16 musical bars, or a multiple of 4 marked `irregular` with a reason. *Check:* `harmony.phrase_grid`, counting musical bars of the declared meter. *Source:* the theme in 8 or 16 bars; periods of 16 [R: form.md "Form, in engine terms"; the AAU thesis].
- **harmony.chamber_score.R2** [judge] The chart serves one of the genre's two form models, and says which: (a) theme and variations, where every form marked as a variant of A keeps A's chords or lists its substitutions, and a contrasting B is marked as such; or (b) an ostinato progression that stays while layers change. A chart with several unrelated progressions fits neither and fails. *Source:* "A, A' with the same harmony and rhythm, and B"; "the same thematic material throughout"; the neo-classical variant [R: form.md "Form, in engine terms"; reference.md "Configuration", Form].
- **harmony.chamber_score.R3** [guide] The sourced colours: the Leittonwechsel I-iii for wonder and nostalgia; the borrowed minor iv for the ache; a minor tonic at the end of a major phrase; the Lydian raised fourth as a colour (a major II under a sustained tonic), not as a mode for the whole track; suspensions and added sixths, sevenths and ninths over a diatonic frame; in minor, i-III-v-VII and iv7. *Source:* [R: below].
- **harmony.chamber_score.R4** [guide] Sadness need not be minor: the reference cue is sad in a purely major passage, by tempo, dynamics and texture. *Source:* the AAU thesis [R: reference.md "Configuration", Form].
- **harmony.chamber_score.R5** [guide] A whole-tone lift for the closing period is a habit of the idiom: use it only if it means something. A key change can be a door. *Source:* [R: below; LESSONS.md session 012]. Shared harmony.general.R11 carries the floor.
- **harmony.chamber_score.R6** [guide] Write the chart so inner voices can move by step: Parts will come back for a chord if the voice leading needs it. *Source:* V2 2.2 (Parts to Harmony) [R].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 (`harmony.rhythm`) | 3/4: changes on beat 1 (beat 1 of each waltz bar); at most 1 per waltz bar. 4/4: beats 1 and 3, at most 2 per bar | hand-tuned; a waltz felt in one [R] |
| harmony.general.R5 (`harmony.phrase_grid`) | R1 | [R] |
| harmony.general.R6 (`melody.chord_fit`) | tensions as in "Targets" | hand-tuned |

## Carried from v1

### Harmony
- **Major with borrowed and modal colours, minor as a full option.** About 40% of the catalogue's tracks read as minor (above).
- **The Leittonwechsel, I-iii** (C major to E minor: the root steps down a semitone, the third and fifth stay): in Hollywood scores 1985-2024 it is "frequently associated with" "awe-inducing wonder, childlike belief, nostalgia, Christmas magic, and empathy"; in *Up* it is Ellie's theme, "the seemingly eternal loop between the I and iii" ([Dinsfriend 2025, University of Oregon MA thesis](https://scholarsbank.uoregon.edu/bitstreams/9f1fff42-205e-4ccd-95df-48dab2abfdc5/download)). "Married Life" itself is analysed as vi65-I43 (Hooktheory) and as F6/D preferred to Dm7, with **Fmaj7 the main emotional chord** (it contains a minor triad: the AAU thesis).
- **The borrowed minor iv** for the ache: the "emotive 'borrowed' iv chord" of the Sympathy theme in *Edward Scissorhands*, a change to the minor iv in the farewell (Dinsfriend 2025). The **minor tonic** at the end of a major phrase: "Spirited Away" vi-iii6-IV-I6-i6 (Hooktheory).
- **Lydian, the raised fourth, for wonder:** Horner uses Lydian "to establish an overall sense of wonder and delicateness" in *Jumanji*, a harp laying "a simple Lydian structure" under the oboe ([Lee 2025, *Frisson and Film*, University of Oregon MA thesis](https://scholarsbank.uoregon.edu/bitstreams/f551273b-5bf6-4964-b917-711f9b5fb009/download)); E.T.'s Flying theme gives "prominence to the note F# (the raised or Lydian fourth)" in its coda ([Pearson A-level notes, E.T. Flying Theme](https://qualifications.pearson.com/content/dam/pdf/A%20Level/Music/2013/Teaching%20and%20learning%20materials/Unit-6-45-John-Williams-ET-1982-Flying-Theme.pdf)); the raised fourth leans up toward the fifth, "a harmony that lifts instead of settling", "awe rather than triumph" ([Mark Slater, Why Lydian sounds like wonder, 2024](https://markslater.net/?p=2051); a blog, an argument rather than a measurement). Use it as a colour (a major II under a sustained tonic), not as a mode for the whole track.
- **Suspensions and added notes:** sus2 and sus4 (River Flows in You vi-IVsus2-I-V; Merry-Go-Round's VIIsus2sus4 and iv9), sixths, sevenths and ninths over a diatonic frame (AAU: "diatonic sixths, sevenths, and ninths"); minor-key cues lean on i-III-v-VII and iv7 (Comptine, A Town with an Ocean View).
- **Modulation:** "Married Life" lifts a whole tone (F to G, via F#m♭5) for its closing period; a habit of the idiom, to use only if it means something (docs/LESSONS.md, 012: a key change can be a door).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.phrase_grid` | shared; in musical bars | 8 or 16 (multiple of 4 if marked); warn | [R] | R1 |
| `harmony.rhythm` | shared | per meter, as configured; error and warn | hand-tuned | shared R4 |
| `melody.chord_fit` | shared | 70% with the tensions above; warn | hand-tuned | shared R6 |
