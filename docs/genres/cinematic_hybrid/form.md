# Cinematic hybrid: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md).

## Targets

| Item | Value | Source |
|---|---|---|
| Form | three acts: setup (sparse, may state the theme), build (rhythm and tension rising), climax (full energy). A standalone track may carry a fourth movement (a coda, or the theme returning quietly) | Sound On Sound; Rare Form; UJAM [R: reference.md "Configuration"]; Envato [V: workflow.md]; the fourth movement is hand-tuned [R: below] |
| Boundaries | hard: a hit, a cut, a bar of silence, a new key or texture, because editors cut cues into sections | [R: reference.md] |
| Lead-in | the bars before the climax are sparse, "almost no bass" | Rare Form; UJAM [R] |
| Ending | a final hit or a held chord, then a short tail | [R] |
| Rate of change | a new layer or rhythm level every 4-8 bars inside an act | sources as above; the bar counts are hand-tuned [R] |
| Dynamics | dynamic complexity 6.2 in 2012-18 (4.3 in the choir era, 6.7 in 2019-21): more contrast between quiet and loud acts than any band genre | catalogue [R] |

## Rules

- **form.cinematic_hybrid.R1** [tool] The section list is grouped into acts, each typed `setup`, `build`, `climax` or `coda`, with at least one of each of the first three, in that order. `sounddesign` may instead declare `"acts": "sections"` (many short sections). *Check:* `form.section_types` (new). *Source:* three acts [R: reference.md "Configuration", Form].
- **form.cinematic_hybrid.R2** [tool] The climax act holds the loudest section, and the span between the quietest and the loudest section is at least 8 LU (6 LU in `choir`, 5 LU in `pop`). *Check:* `form.energy_curve`. *Source:* "a climax that is the loudest, densest and highest moment" [R: reference.md "The shared core" 1]; the direction of the strand values is measured (dynamic complexity) [R]; the LU values are hand-tuned (session 018 measured a +13.5 dB step into its climax); warn.
- **form.cinematic_hybrid.R3** [tool] The lead-in is thin: in the last bar before the climax act, the level at 20-120 Hz is at least 10 dB under that of the climax's first bar. *Check:* `form.leadin_drop` (new). *Source:* the lead-in "made sparse ('almost no bass') so the climax reads larger" [R: reference.md "Configuration", Form]; 10 dB and one bar are hand-tuned; warn.
- **form.cinematic_hybrid.R4** [tool] Inside a `build` act no stretch longer than 8 bars passes without an event (a layer entering, a rhythm level, a register step). *Check:* `events.drought_bars`, 8 in build acts, 16 elsewhere. *Source:* rate of change [R: reference.md "Configuration"]; hand-tuned; warn.
- **form.cinematic_hybrid.R5** [judge] Act boundaries are edit points: each boundary names its event (a hit, a cut to silence, a new key, a new texture), and no phrase of the theme crosses it, unless the ledger names the overlap as the planned device (an anticipation taken by the whole ensemble). *Source:* editors reassemble sections [R: reference.md "Configuration", Form]; the anticipation as arrival [R: LESSONS.md session 018].
- **form.cinematic_hybrid.R6** [judge] The theme grows through the form: the in/out map shows the theme's first statement on one or two parts and its last full statement on the largest ensemble of the track, with no later act stating it on fewer parts than an earlier one, except a coda. *Source:* "grows from few players to everyone" [R: reference.md "The shared core" 2]; the relay model (each statement keeps the theme and adds weight) [R: case-ode-relay.md].
- **form.cinematic_hybrid.R7** [guide] Loudness is the destination: a quiet, divided first half makes the climax; everything at maximum from bar one is the "pomp without struggle" neighbour. *Source:* [R: case-ode-relay.md "Nearest wrong feelings"].
- **form.cinematic_hybrid.R8** [guide] Make each act climb above the one before: in session 018 the struggle's peak was as loud as the third act, and the third act rose only about 1 LU over its sections. *Source:* LESSONS.md session 018, "What didn't" [R].
- **form.cinematic_hybrid.R9** [guide] A coda can finish what the first act cut off. *Source:* [R: case-ode-relay.md, the arc].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R4 (`seams.unprepared_swap`) | on. Act boundaries declared `"seam": "cut"` are exempt by the shared rule; the genre makes them cuts by design, so declare them | [R]; rule of room 3 (a given that sets off a check carries its exemption) |
| form.general.R5 (`coherence.two_songs`) | on (one theme through all acts) | shared |
| form.general.R6 (`events.drought_bars`, `loops.run_bars`) | 8 bars in build acts, 16 elsewhere; loops 8 | hand-tuned |
| form.general.R7 (`tension.respiro_rise`) | off (the lead-in is shorter than the check's four bars; R3 covers it) | [I] |
| form.general.R8 (`form.simultaneous_roles`) | 5 outside the climax; no cap in the climax act (a tutti is the point) | [R: "The shared core" 5]; hand-tuned |

## Carried from v1: act structure

**Act structure** [S unless marked]: setup (sparse, a motif or a solo, ambience), build (rhythm and density rising, a pulse or ostinato appears and climbs a register at a time), climax (everyone, the theme at full scale); between them hard cuts, a hit, or a bar of silence; the lead-in to the climax nearly empty of bass (Rare Form, UJAM, SOS above). Editors lay a "music bed" of about three cues, one per act (Filmmaker Magazine via search summary; [Filmmaker 2020](https://filmmakermagazine.com/?p=110546), not opened) [S, weak]. For a standalone track the three acts can carry a fourth movement (a coda, or the theme returning quietly) [H].

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.section_types` (new) | every section belongs to a typed act; setup, build, climax present in order | error | [R] | R1 |
| `form.energy_curve` | shared | loudest section in the climax act; span 8 LU (6 `choir`, 5 `pop`); warn | hand-tuned | R2 |
| `form.leadin_drop` (new) | 20-120 Hz level of the last bar before the climax act against the climax's first bar | at least 10 dB lower; warn | [R]; values hand-tuned | R3 |
| `events.drought_bars` | shared | 8 in build acts; 16 elsewhere; warn | hand-tuned | R4 |
| `form.simultaneous_roles` | shared | 5; off in the climax act | hand-tuned | shared R8 |
