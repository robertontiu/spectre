# game_loop: Form

Genre config for [docs/steps/form.md](../../steps/form.md). Source ids resolve in [README.md](README.md). **In this genre the form is a loop**: a circle of sections with no beginning, no climax and no ending, and a plan of which delivery layers sound where. Form has the highest priority of the workflow ([workflow.md](workflow.md)): a loop that does not close is a broken asset.

## Targets

| Item | Value | Source |
|---|---|---|
| Length | the brief's bar count, a multiple of 8, 4:00-6:00 | [brief.md](brief.md) |
| Sections | 8 or 16 bars each, typed (below); lengths mixed, so the loop is not a row of equal blocks | [I]; hand-tuned |
| Start | in motion: the first section is a `bed` or `thin` section with the pulse already playing. An introduction, if the brief asks for one, is a separate `intro` section before the loop point (the loop tool's `--loop-from`) | README "Loop craft" [B S2; V S4] |
| End | a `turn`: the last 4-8 bars lead into bar 1; no final cadence, ritardando, held chord or fade | README "Loop craft" |
| Dynamic span | loudest section minus quietest 2-6 LU; no climax | README "Mixing under sound effects"; hand-tuned |
| Rate of change | one layer enters, leaves or changes at every section line (every 8-16 bars); the ostinato changes a cell at least every 8 bars | [B S2: compositional dynamics, repeating figures]; bar counts hand-tuned |
| Melody | in `theme` sections only; at most half of the loop's bars; not in the loop's first 8 or last 4 bars | [V S4, S6]; shares hand-tuned |

## Section types

Each section declares `form.marks.sections.<name>.type`:

| Type | What it is | Layers that sound (typical) |
|---|---|---|
| `intro` | optional, one-shot, before the loop point; never part of the cycle | any; it may end on a held chord |
| `bed` | the ostinato over the harmony, no melody | pulse, bed, often drums |
| `theme` | the motif stated or varied by the flute | pulse, bed, melody, drums by choice |
| `contrast` | the other side of the mode: the contrast chart form, or the same chart with a different layer set and register | changes two layers against the section before |
| `thin` | a valley: one or two layers | pulse alone, or pulse and bed |
| `turn` | the last section: it leads into bar 1 | the same set as the first section, or one layer more |

Each section also declares `layers` (the delivery layers that sound in it) and `energy` (the shared field).

## Rules

- **form.game_loop.R1** [tool] Every section is typed `intro`, `bed`, `theme`, `contrast`, `thin` or `turn`, and the loop has at least one `bed`, one `theme` and one `turn`. *Check:* `form.section_types`. *Source:* README "Loop craft"; the type list is hand-tuned.
- **form.game_loop.R2** [tool] Section lengths stay on the 4-bar phrase unit and the cycle's duration inside the brief's length. *Check:* `form.bar_counts`. *Source:* bar lines the game can use (README "Adaptive music"); shared form.general.R1.
- **form.game_loop.R3** [tool] The loop has no climax and no hole: the loudest section is 2 to 6 LU above the quietest. *Check:* `form.energy_curve`, `span_lu` 2, `span_max_lu` 6. *Source:* music under effects must neither vanish nor jump out (README "Mixing under sound effects"); the references' own range is wider (LRA 8-15 LU [R M1]), and the lower end is chosen for a background loop; hand-tuned; warn.
- **form.game_loop.R4** [judge] The seam is the least marked boundary of the loop. The last section is typed `turn`; the layer sets of the last and the first section are equal or differ by one layer; the `pulse` layer is in both; the melody sounds in neither the last 4 bars nor the first 8; no section inside the cycle declares a fade, a ritardando, a tempo change or a `"seam": "cut"`; and the ledger states the seam in one line (what plays through it, what the turn does). *Source:* "prevent the listener from identifying where the music starts and ends" [V S4]; no final cadence, the last bars lead into the first [B S2]; a fixed tempo so other cues join on bar lines [V S7; I]; the bar counts are hand-tuned.
- **form.game_loop.R5** [judge] The layer plan is declared and it moves: every section lists its `layers`; `pulse` is in every section of the cycle; no two adjacent sections have the same type and the same layer set; and at least one section is `thin` or drops the `drums` layer. *Source:* compositional dynamics as the loop's variation [B S2]; layer 1 "is generally playing all the time" [V S7, quoting Sweet]; a valley gives the ear a rest and the game a calm state to match [I].
- **form.game_loop.R6** [judge] The melody is rationed: `melody` is in the layer set of at most half of the cycle's bars, and where the theme is stated more than once the ledger says how each later statement differs (register, the answering instrument, its second half, the layer set under it). *Source:* [V S4, S6]; "a succession of variations" [B S2]; the half is hand-tuned.
- **form.game_loop.R7** [guide] Make the section lengths uneven (8, 16, 8, 16, 16, 8 ...) and avoid a symmetry that puts the same event at the same place in every 32 bars: regularity is what a listener learns first. *Source:* [I, from S4].
- **form.game_loop.R8** [guide] Put the loop's fullest section in its middle third and its thinnest about two thirds through, so that the turn rises gently into bar 1 instead of falling off a peak. *Source:* [I].
- **form.game_loop.R9** [guide] A `contrast` section earns its place by what it removes: take the dulcimer out, drop the drums to a frame drum alone, give the harmony to the choir. *Source:* form.general.R14; [I].
- **form.game_loop.R10** [guide] Every 8-bar line should be a place where a fight cue could take over without breaking a phrase: keep phrases inside their 8 bars. *Source:* README "Adaptive music" [I].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the types, the seam, `pulse` everywhere, the span, the melody's ration. Free: the order and lengths of the sections, the layer plan inside those floors, where the valley and the fullest section fall.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 (`form.bar_counts`) | unit 4, as shared; the "free ending" does not apply to a `turn` | shared |
| form.general.R3 (`form.energy_curve`) | span 2-6 LU; warn | hand-tuned |
| form.general.R4 (`seams.unprepared_swap`) | on, as shared | shared |
| form.general.R5 (`coherence.two_songs`) | on (one motif, one tonic) | shared |
| form.general.R6 (`events.drought_bars`, `events.highlight_drought`, `loops.run_bars`) | 16 bars without an event, 32 without a highlight, 8 near-identical bars; all warn | hand-tuned; rule of room 3: a background loop is steady by design |
| form.general.R8 (`form.simultaneous_roles`) | 4 roles; warn | hand-tuned |

## Shared rules, overridden

- form.general.R7: off. Reason: the check runs only in the club genres; there is no drop to rise into. Source: docs/steps/form.md.
- form.general.R11: off. Reason: the loop has no main peak and nothing is withheld for one; its replacement is the span cap of R3 and the layer plan of R5. Source: the shared core 1 and 2 (README) [B S2; V S4].
- form.general.R13: replaced by form.game_loop.R4. Reason: the track does not end; the stated decision is the seam.

## The loop seam

What a mechanical seam check must test is specified in README "Seamless-loop rendering". Its written-music part (item 4 there: the layer sets, the chords, the melody's absence at the wrap) is what R4 asks the reviewer; the mechanical check, `master.loop_seam`, measures only the rendered wrap, at Master.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.section_types` | every section typed; `bed`, `theme`, `turn` present | error | hand-tuned list | R1 |
| `form.bar_counts` | shared | unit 4; the brief's length; error | shared | R2 |
| `form.energy_curve` | shared | span 2-6 LU; warn | hand-tuned | R3 |
| `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | shared | 16, 32, 8 bars; warn | hand-tuned | shared R6 |
| `form.simultaneous_roles` | shared | 4; warn | hand-tuned | shared R8 |
| the written-music side of the seam (judged; `master.loop_seam` covers the audio at Master) | README "Seamless-loop rendering", item 4 | | | R4 |
