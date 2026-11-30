# Chamber score: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). A heavy step here: after orchestration, phrasing is what separates a score from a sample demo. The lead is whoever carries the theme in each section; the piano as narrator comes first.

## Targets

| Item | Value | Source |
|---|---|---|
| Two characters from the same notes | fast, staccato, many colours = the moment; slow, legato, few colours = the memory of it | [R: form.md "The idiom"] |
| Piano | staccato accents on beats 2 and 3 in the happy passages; alone and soft in the sad ones | the AAU thesis [R: parts.md] |
| Strings | legato, pizzicato and spiccato; the long swelling bow for the swell | [R: parts.md; palette.md] |
| Rubato | at phrase ends; sharp ritardandi into the slow passages (the tempo ramps themselves are Form's) | [R: reference.md "Configuration", Tempo] |
| Dynamics | "build gradually as more instruments join"; a quiet solo passage several dB under the swell | [R: reference.md] |
| Lead loudness span | at least 8 LU | hand-tuned, as [form.md](form.md) R3 |

## Rules

- **performance.chamber_score.R1** [tool] The theme's quietest and loudest phrases differ by at least 8 LU. *Check:* `performance.loudness_span`, on the stems that carry the theme. *Source:* as in "Targets"; hand-tuned.
- **performance.chamber_score.R2** [tool] Both articulations are used: across the theme's statements, detached notes (sounding under 0.6 of their length) and legato notes (over 0.95) each make up at least 15% of the notes. *Check:* `performance.articulation_variety`, 15%. *Source:* staccato for the moment, legato for the memory [R: form.md "The idiom"]; 15% is hand-tuned; warn. Off in the `piano` strand under a pedal.
- **performance.chamber_score.R3** [tool] Timing is flexible at phrase ends and steady inside: lead onsets deviate with an SD of 4-30 ms; notes marked `rubato` may deviate up to 120 ms; no unmarked note deviates more than 60 ms. *Check:* `performance.timing_feel`. *Source:* rubato and ritardandi at phrase ends [R]; the numbers are hand-tuned around the shared defaults.
- **performance.chamber_score.R4** [judge] Rubato sits where the structure is: notes marked `rubato`, held notes and slowings fall in the last bar of a phrase or period, or at a point the form marks as a break in the story; none sits in the middle of a phrase without a note in the ledger. *Source:* "Rubato and ritardandi at phrase ends"; "the theme is interrupted mid-phrase where the story breaks" [R: reference.md "Configuration"].
- **performance.chamber_score.R5** [guide] Write dynamics as curves and gains: `strings_section` barely follows velocity. *Source:* LESSONS.md session 015 [R].
- **performance.chamber_score.R6** [guide] A small consistent imperfection can be a character: session 015 kept one late finger from the child's playing in the grown hand's. *Source:* LESSONS.md session 015 [R]; shared performance.general.R20.
- **performance.chamber_score.R7** [guide] The closing statement is slower, often higher, and may leave the theme incomplete. *Source:* [R: form.md "The idiom"].

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2 (`performance.timing_feel`) | R3 | hand-tuned |
| performance.general.R3 (`performance.articulation_variety`) | R2 | hand-tuned |
| performance.general.R5 (`performance.long_note_motion`) | 60% for bowed and blown leads; struck leads (piano, glockenspiel, celesta, vibraphone) exempt: nothing can change after the strike | [I] |
| performance.general.R7 (`performance.loudness_span`) | 8 LU (R1) | hand-tuned |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.loudness_span` | shared | 8 LU; warn | hand-tuned | R1 |
| `performance.articulation_variety` | shared | detached and legato at least 15% each; warn | hand-tuned | R2 |
| `performance.timing_feel` | shared | SD 4-30 ms; 60 ms maximum; 120 ms on `rubato` notes; error | hand-tuned | R3 |
| `performance.long_note_motion` | shared | 60%; struck leads exempt; warn | hand-tuned | shared R5 |
