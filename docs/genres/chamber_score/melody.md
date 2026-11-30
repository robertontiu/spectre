# Chamber score: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). Runs inside Song. "One theme a child could sing, short and diatonic, heard first small (one instrument), then passed around ... The variation is the story; new material is rare" [R: form.md "The idiom"].

## Rules

- **melody.chamber_score.R1** [tool] The theme's range is at most 14 semitones. *Check:* `melody.range`, span 14. *Source:* "a child could sing" [R]; 14 is hand-tuned; warn.
- **melody.chamber_score.R2** [tool] The theme is diatonic: at least 90% of its notes belong to the scale of its section form's key; the others are marked `colour` (a borrowed or Lydian note the chart also has). *Check:* `melody.diatonic_share` (new). *Source:* "short and diatonic" [R: form.md "The idiom"]; 90% is hand-tuned; warn.
- **melody.chamber_score.R3** [judge] There is one theme: the melody layer holds a main theme, at most one contrasting theme (B), and otherwise only lines declared as variants of those, each with its kind of variation (register, rhythm, ending, augmentation, a cut mid-phrase). *Source:* the reference cue is "built from three 16-bar variants of one theme"; "the same thematic material throughout" [R: reference.md "Configuration", Form; form.md "The idiom"].
- **melody.chamber_score.R4** [guide] An unanswered gesture only lands if it has been answered before: let the close ask and answer the pickup twice before leaving it open. *Source:* LESSONS.md "An unanswered gesture only lands if it has been answered before (015)" [R].
- **melody.chamber_score.R5** [guide] A pentatonic tune survives being played at two tempos at once and on any colour. *Source:* LESSONS.md session 015 [R].
- **melody.chamber_score.R6** [guide] Plan the register of each statement with the feeling: in the reference cue the piano plays higher in the sad passages than in the happy ones. Tell Parts. *Source:* the AAU thesis [R: form.md "The idiom"].

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1 (`melody.range`) | span 14 (R1); the playable range is the role's range in the pool (Palette runs later) | hand-tuned; [README.md](README.md) open issue 3 |
| melody.general.R5 (`melody.phrase_rests`) | 8 musical bars (in a waltz in one, 8 bars last about 8.5 s) | shared; meter-aware |
| melody.general.R6 (`melody.motif_recurrence`) | 40% (default) | shared |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | shared | span at most 14; warn | hand-tuned | R1 |
| `melody.diatonic_share` (new) | share of theme notes inside the scale of the section form's key; unmarked chromatic notes | at least 90%; warn | [R]; value hand-tuned | R2 |
