# jazz_swing_combo: Mix

Genre config for [docs/steps/mix.md](../../steps/mix.md). Read that doc whole first. A combo mix keeps what a live recording in one room has: one shared space, the players' own dynamics, light compression, a natural top.

## The EQ map

Layer roles and the EQ map [R S75]. `engine/eqmaps.json` holds it as the `jazz` map (tolerance 9 dB, the acoustic-genre value) for the clarity check and `"eq": "auto"`.

| Role | High-pass | Cut | Owns | Source |
|---|---|---|---|---|
| upright bass | 35-40 Hz | -1 to -2 dB at 300-400 Hz (mud), a dip near 2 kHz | 60-200 Hz (the body resonance about 60-70 Hz; little below it), 800 Hz-1.5 kHz (finger and string) | [V S57]; [V S58]; [V S59]|
| kick (jazz 18") | 40 Hz | a notch around 100 Hz if it booms against the bass | 60-80 Hz (soft), the beater 2-4 kHz quietly | [V S57]; the bands hand-tuned |
| snare (brushes / sticks) | 100 Hz | 300-500 Hz | 150-250 Hz body, 2-5 kHz the brush | [V S57]; hand-tuned |
| ride, hi-hat (overheads) | 150-200 Hz | around 175 Hz, a gentle shelf -2.5 dB from 2.5 kHz if harsh | 3-12 kHz: the ride's "ping" at 3-5 kHz and its wash | [V S57]|
| archtop guitar | 75-100 Hz | over 2.6 kHz rolled off (a dark jazz tone), 200-300 Hz if boomy | 200 Hz-2 kHz | [V S58]|
| piano | 60-80 Hz | 200-400 Hz under the lead | 500 Hz-4 kHz | [V S53]; hand-tuned |
| reverb return | 200 Hz | -2 dB at 4.8 kHz | n/a | [V S57]; [V S58]|
| toms (`perc`) | 50-60 Hz | 250-600 Hz | 60-120 Hz, 800 Hz-1.5 kHz | hand-tuned, after the pop_rock map's Toms row; clarity check only, no `eq: auto` preset |
| second voice (`support`: vibraphone, horn) | 100-150 Hz | 200-400 Hz | 400 Hz-3 kHz | hand-tuned, as jazz_cool's lead row; clarity check only, no `eq: auto` preset |

The sax as lead has no sourced row. What the control runs used [R, hand-tuned there]: a cut of 1.5 to 2.5 dB at 320-350 Hz, nothing else. Treat the voice row's "owns 1-4 kHz" as the lead's.

**Cross-check** [R S25] [R S1]: the three sources agree on a dark guitar, a high-passed reverb return and a bass whose weight is 50-110 Hz. The kick notch at 100 Hz and the bass shelf at 81 Hz are one engineer's moves on one recording.

**Low end and top end** [R S1]: the bass is the only low source; its body resonance is about 60-70 Hz with little energy below; the kick stays soft and never a sub. Mono below about 80 Hz (the acoustic genres' value, hand-tuned). The top is cymbals and brushes: modern records are brighter and closer than vintage ones, which are midrange-heavy and often mono [V S99].

## Glue

No sidechain and no pumping. Light bus compression only: 1.1:1 on the mix (with a slow limiter) [V S97], or 2:1 with 3-4 dB on the loud sections "only to catch occasional peaks" [V S98]. Parallel compression on the drums, if anything, for density [V S99] [R S1].

Per source [R S1]: a voice 3:1-4:1 with up to about 4 dB of gain reduction (4:1) [V S98]; the bass 2:1-4:1, about 3 dB (2:1 with a 65 ms release; 4:1, 3 dB) [V S97, S98]; the drums light, about 2 dB [V S98]; piano parallel at 1.7:1 [V S97]. One control run tamed a single piano hit with a 2:1 compressor at -10 dB instead of a level move [R S7].

## Space

- **One shared room.** Every instrument sends a little to it; the return is high-passed at 200 Hz (one reference mix used one "empty club" convolution of about 3 s as a mono send) [R S1]. The room stays the engine `room`: the bank's measured rooms (Aachen AIR, a return of type `ir`) are 0.24-0.84 s, none the club, so the pool's `room_reverb` is rated weak (librarian).
- **A plate for the lead** (carried from the voice research): 2.8 s decay, 50 ms pre-delay, lows rolled off under 200 Hz [V S98]. Keep a horn lead out of early reflections if they smear its line, and send it only to the reverb [R S1, S60].
- **A room return is masked by its own source at any sane level.** The control runs measured it 93-98% masked and stopped there: "a louder room is the lounge" [R S12]. That reading is not a fault ("Shared rules, configured").
- Microphone bleed in one room makes the instruments one sound; a little shared room on everything stands in for it [R S1].

## Stereo (audience view)

Placement ([V S97] for the drums and bass, the rest hand-tuned): drums centre with the overheads narrowed to about 50% left-right; bass centre or slightly off (about 20% right in one reference mix); the comper to one side, about 30-40%; a second chord instrument on the other side or spread narrow; the lead centre. Width comes from the room and the reverb, not from doubling.

**Pans are free.** The control brief fixed every pan within 0.35 of centre, and all four mixes came out narrow (side minus mid -16.7 to -17.8 LU) [R S13]. The positions above are a stage plot to start from, not caps.

**Time alignment:** [V S99] suggests delaying the drum bus about 10 ms when the bass sat closer to its microphone. In the engine that is the hi-hat's and ride's placement, already declared in Groove [R S1].

## Levels

- A sung lead sits about +1 to +3 dB over the accompaniment on records [R S61]; an instrument lead in the singer's place takes the same; a combo that hears its lead "in the band" sits nearer +1 [R S1].
- The comper sits 6-10 dB under the lead and comes up 3-6 dB for its own solo (one reference mix automated the guitar up) [R S1; partly hand-tuned]. The best control runs measured the horn 7-10 dB over the comp [R S7].
- The bass is felt as loud as the comper in the low mids. The ride is clearly audible, because it is the time. The kick is barely there [R S1; partly hand-tuned].
- A support horn under the lead: about 9 LU down [R S24].
- **The brush tap must not be the loudest thing in a section.** When it was (above the sax), that was the "static" [R S7].
- Starting gains that worked for the control ensemble (dB; a start, hand-tuned): sax -4, piano 0, bass -3, ride -10, hat foot -9, sweep -14, brush tap -13, kick -8 [R S2].

**The level budget.** Section dynamics are played. The mix may move any part by at most 3 dB from where the arrangement render had it, **counted as track gain plus section automation together**. The control brief said "±3 dB" without saying what was measured; two runs read it as track gain only and went to +5.5 and +7 dB with automation [R S13].

**What the static guard costs.** The guard left the brush sections about 5 dB under the target curve at 8-12.5 kHz in the runs that measured it. That is its price, accepted on purpose; do not open the filters to reach the curve [R S13].

## Rules

- **mix.jazz_swing_combo.R1** [tool] There is no sidechain ducking between instruments, and the mix bus compressor's ratio is at most 2:1 with at most 4 dB of gain reduction. *Check:* `mix.bus_comp`. *Source:* [V S57]; [R S58]
- **mix.jazz_swing_combo.R2** [tool] The mix has one shared room that every instrument except a voice sends to, and at most one more space; every return is high-passed at 200 Hz or above. *Checks:* `mix.space_count`, `mix.returns_filtered`. *Source:* [V S57]; [R S58]
- **mix.jazz_swing_combo.R3** [tool] The noise bed is under the lead in every section: the sweep at least 12 dB under the lead by stem level, no noise stem the loudest above 3 kHz in more than 30% of frames, and the brush tap never the loudest stem of a section. *Check:* `clarity.noise_bed`. *Source:* [R S12]; see [palette.md](palette.md).
- **mix.jazz_swing_combo.R4** [tool] The lead is over the comper by 6 to 10 dB (stem level, in sections where both play), and a voice lead is 1 to 3 dB over the sum of the rest. *Check:* `mix.lead_level`. *Source:* [R S61]; [R S62; the 6-10 dB is hand-tuned in JAZZ]
- **mix.jazz_swing_combo.R5** [tool] The kick is not a low-end source: at 40-120 Hz the kick stem is at least 6 dB under the bass stem in every section. *Check:* `clarity.kick_under_bass`. *Source:* [R S1]; hand-tuned value.
- **mix.jazz_swing_combo.R6** [tool] The level budget holds: for every track and section, track gain change plus section automation differs by at most 3 dB from the mix's starting balance (the first render since Mix began whose levels differ from the layers before mix, or the render or levels `mix.marks.start_balance` names; every track reaches Mix at the gains earlier steps left, usually 0 dB, so the first balance itself is not counted), unless the ledger names the track, the section and a measurement. A trailing `gain` right after EQ cuts, up to the deepest cut, is makeup and no move. *Check:* `mix.level_budget`. *Source:* the control brief; [R S13]
- **mix.jazz_swing_combo.R7** [tool] No single peak carries the premaster: the highest bar peak is at most 3 dB over the 95th percentile of bar peaks. *Check:* `mix.peak_outlier`. *Source:* [R S7]; [R S7]; the 3 dB is hand-tuned.
- **mix.jazz_swing_combo.R8** [tool] Dynamics on single sources stay light: no track compressor exceeds 4:1 or 4 dB of gain reduction. *Check:* `mix.track_comp`. *Source:* [V S57]; [R S58]
- **mix.jazz_swing_combo.R9** [judge] The static guard is not traded for the curve: where the premaster is under the target at 8-12.5 kHz in brush sections, the ledger records it as the guard's cost, and no mix move opens the guard's filters or raises a noise stem to close the gap. *Source:* [R S13]
- **mix.jazz_swing_combo.R10** [guide] Leave the room quiet. If the clarity check says the room is masked, it is doing its job. *Source:* [R S12]
- **mix.jazz_swing_combo.R11** [guide] If a section's level is wrong, ask Performance, Parts or Groove to play it differently before spending the level budget. *Source:* [R S7]
- **mix.jazz_swing_combo.R12** [guide] Bring the comper up for its own solo by playing and by a small ride, 3-6 dB in all. Detail is skipped here, so the ride is written in mix.json: `"sections": {"<section>": {"auto": {"<track>": {"gain_db": 2.5}}}}`; past 3 dB it needs the name R6 asks for. *Source:* [R S58]
- **mix.jazz_swing_combo.R13** [guide] When a low-mid EQ on the bass overfills the thin sections, halve it instead of removing it. *Source:* [R S7]
- **mix.jazz_swing_combo.R14** [guide] Spread the band as on a stage, and wider than you first think: the control's narrow pans gave narrow mixes. *Source:* [R S13]
- **mix.jazz_swing_combo.R15** [guide] Do not "fix" the hi-hat's early placement or any player's offset with a track delay. *Source:* [R S1]

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the target curve, the lead's margin, the level budget and what it counts, one room, light compression, the noise bed. Free: the balance inside the budget, the pans, the EQ, the room's size and level. Tested: four of four clean masters in the control at about this share; pans are freed because fixing them narrowed every mix [R S13].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| mix.general.R1 | target `jazz_combo` (strand `xmas`: `jazz_bigband`); ±4 dB per region; the regions under 40 Hz are not counted (nothing in the combo plays below the bass's E1, 41 Hz); a deficit at 8-12.5 kHz in brush sections is reported, not failed | [R S1]; [R S13]|
| mix.general.R2 | lead masked share at most 35% (default); the room return and the brush sweep are left out of the "any stem over 90%" test | [R S12]|
| mix.general.R3 | core roles as in [palette.md](palette.md); "thin sub" readings where only the bass plays are context, not faults | [R S12]|
| mix.general.R4 | mono below 80 Hz; correlation at least 0.9 | [R S63; hand-tuned]|
| mix.general.R7 | as R4 of this file | above |
| mix.general.R9 | section contour within 1.5 LU (default) | shared |
| mix.general.R10 | return high-pass at least 200 Hz | [V S57]; [V S98] |
| mix.general.R11 | side minus mid between -16 and -8 LU; `warn`. The four control mixes sat at -16.7 to -17.8 with fixed narrow pans and their agents called them narrow; no catalogue figure exists (AcousticBrainz has no stereo data), and no ear verdict | [R S13]; [R S64]; both ends hand-tuned |
| mix.general.R12 | `clarity.crest`: mid-region crest at least 5 dB in the peak sections; warn | [R S101]: the floor is the lowest reading of the genre's published track's peak sections (5.0-6.2 dB), above the 4.5 dB heard as a fault |
| mix.general.R13 | at most 6 dB per band (default); the guard's filters are not EQ bands | shared |
| mix.general.R17 | the lead's phrase span after the mix is at least half of what Performance recorded (default) | shared |

## Ledger block, additions

- **Decisions:** the stage plot (pans); the room and its level; the hierarchy (lead, then time, then comp, then bass's low mids); each use of the level budget with its dB.
- **Locked:** the noise bed's levels and filters.
- **Open items:** the guard's cost at the top; any ear question for the owner, with times.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.bus_comp` (new) | sidechain routings between tracks; mix bus compressor ratio and largest gain reduction | none; at most 2:1; at most 4 dB; error | [V S57]; [V S98] | R1 |
| `mix.space_count` (new) | number of returns; which tracks send to the room | at most 2; every instrument except a voice; warn | [R S1]| R2 |
| `mix.returns_filtered` | return high-pass and low-pass | at least 200 Hz; a low-pass present; warn | [V S57]; [V S98] | R2, shared R10 |
| `clarity.noise_bed` | see [palette.md](palette.md), per section; plus: the tap is not the loudest stem | at least 12 dB; error; at most 30%: warn | [R S12]| R3 |
| `mix.lead_level` | lead stem minus comp stem; voice lead minus the sum of the rest | 6-10 dB; +1 to +3 dB; warn | [B S100]; [R S19; hand-tuned]| R4, shared R7 |
| `clarity.kick_under_bass` | kick stem against bass stem at 40-120 Hz, every section | at least 6 dB under; warn | [R S1]; hand-tuned | R5 |
| `mix.level_budget` (new) | per track and section: change of track gain plus section automation against the mix's starting balance | at most 3 dB unless named; error | the control brief; [R S13]| R6 |
| `mix.peak_outlier` (new) | highest bar peak of the premaster against the 95th percentile of bar peaks | at most 3 dB over; warn | [R S12]; hand-tuned | R7 |
| `mix.track_comp` (new) | per-track compressor ratio and largest gain reduction (100 ms windows, in the section where the track is loudest) | at most 4:1; at most 4 dB; warn | [V S57]; [V S98] | R8 |
| `spectrum.target_dev` | premaster against `jazz_combo`, 40 Hz and up | within ±4 dB per region; warn | [R S65]| shared R1 |
| `clarity.masked_share` | lead; any stem except room return and sweep | at most 35% (warn); over 90% (error) | shared; [R S12]| shared R2 |
| `mix.low_end_mono` | correlation below 80 Hz | at least 0.9; error | [R S1]| shared R4 |
| `mix.width` | side minus mid | -16 to -8 LU; warn | [R S27]; hand-tuned | shared R11 |
| `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.eq_extreme`, `performance.loudness_span` | as shared | shared defaults | shared | shared R3, R5, R6, R8, R9, R13, R17 |
| `clarity.crest` | mid-region crest in the peak sections | at least 5 dB; warn | [R S101] | shared R12 |
