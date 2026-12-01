# Hip hop: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). A separate step, before or after Loop ([workflow.md](workflow.md)). The bass lives here: the 808 or bass line, written after the key exists. Read [reference.md](reference.md) CRAFT 1-3, "Configuration" (Meter and groove), C (Groove, Drum pattern rows), D (drill) and G.

## The feel in numbers

| Thing | Value | Source |
|---|---|---|
| Swing of the even 16ths (50% = straight) | lo-fi, boom-bap **55-60%**; heavy, lazy pocket **62-66%**; trap **50-52%**, swing only inside hat rolls | CRAFT 1 (craft values, unsourced there; the catalogue cannot measure swing) |
| Snare placement | **5-15 ms late** = laid back | CRAFT 1 (craft) |
| Kick placement | a little early = urgency; "Dilla time": different voices on different feels at once, a kick rushing 20-30 ms | CRAFT 1 (craft) |
| Velocity | main hits 0.85-1.0; offbeat hats lower; ghost snares 0.3-0.45, usually the 16th before or after the backbeat | CRAFT 1 (craft) |
| Hats | `"humanize": {"ms": 3, "beta": 1.0, "vel": 0.05}` (correlated drift), not independent jitter | reference.md "How to build it"; PRODUCTION.md 4 |
| Clap against snare | the clap about 6 ms early | CRAFT 2; reference.md "How to build it" (`offset_ms` -6) |

## Patterns by strand

| Strand | Kick and snare | Hats | 808 or bass | Source |
|---|---|---|---|---|
| `golden`, `boombap` | kick on 1 and the "and" of 2 or similar; snare on 2 and 4; ghost notes; revival and drumless: sparse or none | swung 8ths or 16ths | the record's bass or a short kick-led bass; no long 808 | CRAFT 2; reference.md C |
| `lofi` | soft, swung; rimshots for snares; muffled kick | soft | soft bass | CRAFT 2 |
| `trap` | kick firm on 1, moving around it; snare or clap on **3**; the 808 often does the kick's job | 8ths or 16ths with rolls: 1/32, 16th- and 32nd-note triplets, 1/64 bursts, pitched rolls | long, tuned, gliding 808 | CRAFT 2; Lex Luger via reference.md C |
| `drill_uk` | snare on 3 plus one displaced off the grid position | a 3+3+2 figure (from grime); triplets | **sliding** 808s | reference.md D |
| `drill_chicago` | "busy snare drum patterns", crash cymbals | "skippy, syncopated" | trap 808s, **no slides** | reference.md D |
| `rage` | "basic, energetic trap rhythms" | trap | "bouncy, often overdriven" 808 | reference.md C |
| `pluggnb` | claps on 2 and 4; "beat skips" | sparse 8ths; swinging | the 808 stands in for the kick | reference.md C, F 5 |
| `jerk` | "fidgety rhythms, staggered snares" | | sidechained bass | reference.md C, F 6 |
| Jersey bounce | five kicks on 16th steps 1, 5, 9, 12, 15 | | sliding 808s | reference.md F 10 |

## Rules

- **groove.hiphop.R1** [tool] The backbeat is where the pocket puts it: `boombap` pocket: snare, rim or clap on beats 2 and 4; `halftime` pocket: on beat 3 of the written bar; in at least 85% of bars not marked as fills, breaks or switches. *Check:* `groove.backbeat_share`. *Source:* [R: reference.md B, Meter and backbeat (Berklee Today; Cambridge chapter)]; 85% hand-tuned. Displaced extra snares (drill, jerk) are allowed beside it.
- **groove.hiphop.R2** [tool] Swing and placement lie in the strand's range: 16th swing 55-66% for `golden`, `boombap`, `lofi`, `gfunk`; 50-52% for `trap`, `rage`, `drill_*` (rolls exempt); snare placement 0 to +15 ms; kick -30 to +5 ms. *Check:* `groove.feel_declared`. *Source:* table above [R: reference.md CRAFT 1]; craft values, hand-tuned as thresholds.
- **groove.hiphop.R3** [tool] Velocities are shaped: main kick and snare hits 0.85-1.0, ghost snares 0.3-0.45, and hats use at least three levels. *Check:* `groove.velocity_levels`, with these bands. *Source:* [R: reference.md CRAFT 1].
- **groove.hiphop.R4** [tool] Hat rolls use the genre's rates (16th- and 32nd-note triplets, 1/32, 1/64 bursts) and each roll ends on a beat or an accented 8th. *Check:* `groove.roll_target`. *Source:* "Rolls point at something. A hat roll accents the beat it lands on" [R: reference.md CRAFT 2; C (Lex Luger)]. Clap and snare stay under the shared roll limit (groove.general.R6).
- **groove.hiphop.R5** [tool] The 808 is in key and on the chart: every 808 note is a scale tone of the locked key, and at chord onsets it plays the root (or the chart's bass note) in at least 80% of cases. *Checks:* `bass.in_key`, `bass.follows_chart`. *Source:* "Tune the 808 to the key; it's a bass instrument, not a drum" [R: reference.md CRAFT 3]; 80% shared, hand-tuned. Glide notes between targets are exempt.
- **groove.hiphop.R6** [tool] Kick and 808 do not own 50-60 Hz at the same instant: the 808's masked share against the kick in the groove loop is at most 45%, and the loop's 30-100 Hz region is within ±4 dB of the strand's target. *Checks:* `clarity.masked_share`, `spectrum.target_dev`. *Source:* [R: reference.md "Where Spectre stands" (011: the 808 59% masked by the kick); "Aggressive hip hop" (remasters 7-10 dB over the curve at 40 Hz); CRAFT 3]; 45% hand-tuned between measured cases.
- **groove.hiphop.R7** [tool] 808 slides match the strand: none in `drill_chicago`; present (at least one glide per 8 bars) in `drill_uk`; free elsewhere. *Check:* `bass.glides`. *Source:* [R: reference.md D, drill table; I (the CRAFT drill line is the UK and Brooklyn branch)]; the count is hand-tuned; warn.
- **groove.hiphop.R8** [judge] The pocket is declared per voice and the voices are not all on one feel by accident: the ledger says which voices are locked to the grid and which sit late, early or swung, and the layer's numbers agree. *Source:* "different elements on different feels at once" [R: reference.md CRAFT 1]; groove.general.R14 [R].
- **groove.hiphop.R9** [judge] The 808 and the kick have a stated relation in each section: the kick is short and the 808 follows it, the 808 is ducked or notched under the kick, or the 808 stands in for the kick; and the patterns show it. *Source:* [R: reference.md CRAFT 3; "Layer roles", Kick and 808; C (pluggnb)].
- **groove.hiphop.R10** [guide] Space: a missing kick on the 1 after a fill hits harder than a kick; the most powerful 808 moment can be the silence before it returns. *Source:* [R: reference.md CRAFT 1, 3].
- **groove.hiphop.R11** [guide] Glide up is lift and swagger, down is sinking. Vary the 808's notes so the low end is even across the loop. *Source:* [R: reference.md CRAFT 3; "Aggressive hip hop" (005)].
- **groove.hiphop.R12** [guide] Half-time switch (the snare moves from 2 and 4 to 3): weight drops and time slows. Plan it with Form. *Source:* [R: reference.md CRAFT 7].
- **groove.hiphop.R13** [guide] A hat pattern, an 808 flip or a kick variation every 4-8 bars; a 16-bar verse with zero change is dead air. *Source:* [R: reference.md CRAFT 6 (unsourced craft, as "Configuration" says)].
- **groove.hiphop.R14** [guide] A culture's rhythm can sit on the percussion over a straight trap grid; an even stomp on every quarter reads as an army. *Source:* [R: LESSONS.md sessions 004-006].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred there; hand-tuned here). Fixed: the backbeat, the strand's swing band, velocity bands, the 808 in key and clear of the kick. Free: every pattern, roll and fill. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1 | ranges of R2 | CRAFT 1 |
| groove.general.R2 | SD at most 15 ms; single onsets to 40 ms (a declared Dilla kick to 30 ms is inside it) | shared |
| groove.general.R4 | see R3 | CRAFT 1 |
| groove.general.R6 | clap and snare no faster than 16ths; hats exempt | shared; CRAFT 2 |
| groove.general.R8 | 808 against kick, at most 45% | measured cases |
| groove.general.R10 | `loops.run_bars` over 8 | PRODUCTION.md 4c (song genres) |
| groove.general.R11 | locks tempo when Groove runs first | workflow.md |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.backbeat_share` (new; the same measure as dubstep's `groove.halftime_backbeat`, with the positions as a parameter) | share of unmarked bars with snare, rim or clap on the pocket's backbeat positions | at least 85%; error | reference.md B; value hand-tuned | R1 |
| `groove.feel_declared` | swing and placement per voice against the strand's ranges | R2's ranges; error | CRAFT 1 (craft) | R2 |
| `groove.velocity_levels` | velocity bands of main hits and ghosts; hat levels | 0.85-1.0; 0.3-0.45; at least 3; warn | CRAFT 1 | R3 |
| `groove.roll_target` (new) | each hat roll's rate and whether its last hit lands on a beat or accented 8th | rates from the list; lands on target; warn | CRAFT 2 | R4 |
| `bass.in_key` (new) | 808 note pitch classes against the locked key (glides exempt) | 100%; error | CRAFT 3 | R5 |
| `bass.follows_chart` | 808 at chord onsets | at least 80%; warn | shared | R5 |
| `clarity.masked_share` | 808 against kick | at most 45%; warn | measured cases | R6 |
| `spectrum.target_dev` | 30-100 Hz of the groove loop against the strand's target | ±4 dB; warn | hand-tuned | R6 |
| `bass.glides` (new) | glide count per 8 bars on the 808 | 0 in `drill_chicago`; at least 1 in `drill_uk`; warn | reference.md D | R7 |
| `groove.microtiming_range`, `groove.humanize_structure`, `groove.syncopation_index`, `groove.roll_rate`, `ring.tone`, `loops.run_bars`, `ledger.tempo_key_lock` | as shared | shared | shared | groove.general |
