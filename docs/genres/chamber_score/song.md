# Chamber score: Song (genre config for the merged step)

Adds to [docs/steps/song.md](../../steps/song.md). The merged step reads this file, [harmony.md](harmony.md) and [melody.md](melody.md), and the three shared docs. It is the first musical step: it locks tempo, key **and meter**. Its output is a short score: the theme with its chart. Orchestration, the waltz accompaniment and every doubling are Parts.

## Rules

- **song.chamber_score.R1** [tool] The theme A and the contrasting theme B differ measurably where a B exists: mean pitch by at least 2 semitones, or median note length by 25%. *Check:* `song.section_contrast` (the shared defaults). *Source:* A, A' and a contrasting B [R: form.md "Form, in engine terms"]; shared song.general.R3; warn. Off when the form model is an ostinato with one theme.
- **song.chamber_score.R2** [guide] Write the theme and its slow version together: at exactly 2:1, with a pentatonic tune, the fast version can run inside the slow one and the slow one over the fast one without rubbing. *Source:* LESSONS.md "Two feelings at once can be two tempos at once (015)" [R].
- **song.chamber_score.R3** [guide] The chart's main emotional chord can be a major seventh (it contains a minor triad): let the harmony hold both feelings so the theme need not change mode. *Source:* the AAU thesis on "Married Life" [R: harmony.md].
- **song.chamber_score.R4** [guide] Test the theme on one instrument, then on a second in another register: it must survive being passed around. *Source:* [R: form.md "The idiom"]; [I].

## Rule room

The values of the steps it merges: Harmony and Melody, as stated in [harmony.md](harmony.md) and [melody.md](melody.md).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| (all `harmony.*` and `melody.*` checks) | as configured in harmony.md and melody.md | | | shared R1 |
| `scope.layer_ownership` | configured: `harmony` and `melody` | error | V2 2.1 | shared R2 |
| `song.section_contrast` | shared | 2 semitones or 25%, A against B; warn; off with one theme | hand-tuned | R1 |
