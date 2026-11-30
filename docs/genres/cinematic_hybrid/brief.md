# Cinematic hybrid: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Read [reference.md](reference.md) "Strands of the modern era" before choosing a strand.

## Targets by strand

| `strand` | What it is | Tempo range (written, 4/4; 6/8 or 12/8 for a galloping feel) | Length range | Source |
|---|---|---|---|---|
| `default` | hybrid orchestral-electronic, modern (2012-2026) | 90-130 (median 105, middle half 81-121; half-time drums) | 3:00-4:30; a standalone narrative track 3:40-4:20, aim about 4:00 | 404 tracks [R: reference.md]; the 4:00 aim is hand-tuned |
| `newest` | the 2019-2026 sound | 100-130 (about 120 in 2019-21, thin) | 3:00-4:30 (3:57) | 58 tracks, thin [R] |
| `choir` | epic orchestral with choir (the 2000s template) | 85-110 (91; 85-100 felt) | 2:30-3:45 (2:53) | 270 tracks [R] |
| `score` | hybrid film score or pulse score (album) | 80-110 (96-100) | 3:00-5:30 (4:02; 4:48 in 2017-21) | 107 tracks [R] |
| `sounddesign` | pulses, hits, silences | 60-120 (pulses, ticks, heartbeats) | 2:00-2:40 (2:22) | 32 tracks, thin and lossy [R] |
| `pop` | cinematic pop and rock anthem | 100-125, a backbeat | 3:30-4:30 (4:10) | 20 tracks, thin [R] |
| `anthem` | a long quiet first act before a full climax (a master variant of `default`) | as `default` | as `default` | session 018 [R] |

`sports` (sports and broadcast themes) is a contrast, not a strand to make. A brief that names no era takes the modern hybrid (`default`).

## Rules

- **brief.cinematic_hybrid.R1** [tool] `strand` is one of `default`, `newest`, `choir`, `score`, `sounddesign`, `pop`, `anthem`; `null` is read as `default`. *Check:* `brief.fields`, with this list. *Source:* `engine/genres.json` `cinematic.master_by_strand` [R]; reference.md "Strands".
- **brief.cinematic_hybrid.R2** [tool] `tempo_proposed` and `length` lie inside the strand's row, or the brief carries a `deviation`. *Check:* `brief.in_genre_range`. *Source:* catalogue [R]; edges hand-tuned around the measured medians.
- **brief.cinematic_hybrid.R3** [judge] The brief states the arc in acts: one line per act (setup, build, climax; a fourth act or a coda if planned), and what is heard small at the start that the whole ensemble takes at the end. In `sounddesign` the second part may be a sound or a pulse instead of a theme. *Source:* "a dramatic arc in acts"; "a short, singable theme or motif that grows from few players to everyone" [R: reference.md "The shared core" 1, 2].
- **brief.cinematic_hybrid.R4** [judge] A `given` tune names the public-domain score it is parsed from, and any later arrangement of it that is under copyright is named as excluded (its orchestration, harmonisation, tempo and introduction are not described or used). *Source:* the verified-melody case [R: case-ode-relay.md]; ORCHESTRATION.md standing rules 13, 14 [R].
- **brief.cinematic_hybrid.R5** [judge] If the prompt's subject is political, the brief says so and rules out every `singer` voicebank; `lead_mode: voice` is then possible only with the engine's own synthesised wordless voices. *Source:* every `singer` voice in engine/voices.json carries Lotte V's terms, "no political, hateful or illegal use" [R: case-ode-relay.md "Voices"].
- **brief.cinematic_hybrid.R6** [guide] Name a neighbour among the wrong feelings. The genre's own: **pomp without struggle** (everything at maximum from bar one); **a sports-broadcast intro** (a bright-major fanfare and a sting); **a war-film march** (a snare march, minor brass in unison); **a 2011 trailer parody** (the braam on every act change). A brief with a given anthem or a folk colour adds its own (an official ceremony, a Eurovision cliché, a medley, a hymn singalong). *Source:* written for one brief and marked editorial there [R: case-ode-relay.md "Nearest wrong feelings", "Nearest wrong sounds"]; generalised here [I].
- **brief.cinematic_hybrid.R7** [guide] Choose the strand by what the brief needs: the hybrid strand for "modern and powerful"; the choir strand for a communal voice without words; game scoring's habit for folk soloists over an orchestra; not the sound-design strand if there is a theme to carry. *Source:* [R: case-ode-relay.md, the recommendation].
- **brief.cinematic_hybrid.R8** [guide] Propose the key from the theme's register on its first, small instrument and from where the low brass and basses speak; a minor-to-major path on one tonic is the canonical struggle-to-triumph. *Source:* [R: harmony.md]; [I].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R1 (`strand`) | the list of R1; `null` = `default` | [R] |
| brief.general.R4 (ranges) | the table above | [R] |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | shared | strand list of R1; error | genres.json [R] | R1 |
| `brief.in_genre_range` | shared | the strand's row; error | catalogue [R]; edges hand-tuned | R2 |
