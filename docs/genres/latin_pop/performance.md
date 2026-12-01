# Latin pop: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). The lead first: a requinto, nylon guitar or piano playing a sung line (Spectre does not sing: removed 2026-12-01 with voice work: Spectre makes instrumentals only).

## Targets

| Item | Value | Source |
|---|---|---|
| Lead timing | against straight 8ths; shared default (SD 4-25 ms, structured) | hand-tuned (shared) |
| Ornament kinds for a guitar lead | arpeggiated approach to a note; runs in thirds or sixths at phrase ends; slides and hammered grace notes; tremolo picking on long notes; a dead (muted) stroke | runs in thirds or sixths: craft [R: harmony.md]; dead strokes [R: LESSONS.md session 014]; slides, grace notes and tremolo: general guitar practice, **unsourced**, hand-tuned |
| Ornament kinds not in the idiom | flamenco flourishes (rasgueado bursts, Phrygian turns) as decoration | the tourist cliché [R: brief.md] |
| Ornament density | 0-25% of lead notes (shared default) | hand-tuned |
| Lead loudness span | at least 5 LU in `bolero` and `ballad`, 3 LU elsewhere | direction measured (dynamic complexity) [R: master.md D]; values hand-tuned |
| Solo | in a bachata mambo the requinto solos and the bass slaps and swoops | Ubisoft parts 2-3 [R] |

## Rules

- **performance.latin_pop.R1** [tool] The lead's loudest and quietest phrases differ by at least 5 LU in `bolero` and `ballad` and 3 LU in the other strands. *Check:* `performance.loudness_span`. *Source:* as in "Targets"; hand-tuned.
- **performance.latin_pop.R2** [tool] A mambo solo fits the changes: strong-beat notes are chord tones or the allowed tensions in at least 70% of cases. *Check:* `melody.chord_fit`, applied to the solo. *Source:* shared performance.general.R9; the value is the shared default.
- **performance.latin_pop.R3** [judge] The lead is performed as a sung line: its phrases follow the melody layer's phrase marks, each ends with a release (a shortened or fading last note before the marked gap), and the answer's entries do not overlap the lead's last note by more than the ledger declares. *Source:* "the melody a singer would sing" [R: reference.md]; call and response [R: reference.md "The shared core" 4]; [I] for the release.
- **performance.latin_pop.R4** [guide] Intimacy is plainness and closeness, not ornament: weigh every note of a bolero; save the run for the phrase end. *Source:* the bolero as "the letter read slowly, every word weighed" [R: reference.md strand table].
- **performance.latin_pop.R5** [guide] One "ugly" detail taught early can carry the story: a phrase crossed out with two dead strokes read only once the accompaniment stopped with it and a bass note rang under the hole. *Source:* LESSONS.md "A mistake can be the motif (014)" [R].
- **performance.latin_pop.R6** [guide] Dynamics of sampled and modelled acoustic instruments barely follow velocity: write the phrase shape as a level curve. *Source:* LESSONS.md sessions 015, 018 [R].

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R4 (`performance.breath`) | applies only to wind or voice leads (a flute, the voice) | shared |
| performance.general.R6 (`performance.ornament_density`) | 0-25%; kinds as in "Targets" | hand-tuned |
| performance.general.R7 (`performance.loudness_span`) | R1's values | hand-tuned |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.loudness_span` | shared | 5 LU (`bolero`, `ballad`), 3 LU (others); warn | hand-tuned | R1 |
| `melody.chord_fit` | shared; on the mambo solo | 70%; warn | hand-tuned | R2 |
