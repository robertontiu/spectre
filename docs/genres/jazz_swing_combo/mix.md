# jazz_swing_combo: Mix

Genre config for [docs/steps/mix.md](../../steps/mix.md). Read that doc whole first. A combo mix keeps what a live recording in one room has: one shared space, the players' own dynamics, light compression, a natural top.

## The EQ map

Carried whole from JAZZ.md "Layer roles and the EQ map" [R]. `engine/eqmaps.json` holds it as the `jazz` map (tolerance 9 dB, the acoustic-genre value) for the clarity check and `"eq": "auto"`.

| Role | High-pass | Cut | Owns | Source |
|---|---|---|---|---|
| voice (voice mode) | 100-140 Hz | 200-400 Hz (box), a small dip at 800 Hz on the engine voice | 1-4 kHz (a broad +3 dB at 1 kHz for projection in a live recording), air at 8 kHz | White, SOS 2019 (HPF 140, +3 dB at 1 kHz); MANUAL blend-d chain (HPF 100, -2.5 dB at 800 Hz, +3 dB shelf at 8 kHz) |
| upright bass | 35-40 Hz | -1 to -2 dB at 300-400 Hz (mud), a dip near 2 kHz | 60-200 Hz (the body resonance about 60-70 Hz; little below it), 800 Hz-1.5 kHz (finger and string) | Senior, SOS 2008 (+1 dB shelf at 81 Hz, -2 dB at 105 Hz, -1 dB at 360 Hz); White 2019 (boost about 50 Hz, a dip near 2 kHz, highs rolled back over 7 kHz); SOS on double bass |
| kick (jazz 18") | 40 Hz | a notch around 100 Hz if it booms against the bass | 60-80 Hz (soft), the beater 2-4 kHz quietly | Senior 2008 (kick notch -8 dB at 100 Hz); the bands hand-tuned |
| snare (brushes / sticks) | 100 Hz | 300-500 Hz | 150-250 Hz body, 2-5 kHz the brush | Senior 2008; hand-tuned |
| ride, hi-hat (overheads) | 150-200 Hz | around 175 Hz, a gentle shelf -2.5 dB from 2.5 kHz if harsh | 3-12 kHz: the ride's "ping" at 3-5 kHz and its wash | Senior 2008 (notch 175 Hz, high shelf -2.5 dB at 2.5 kHz) |
| archtop guitar | 75-100 Hz | over 2.6 kHz rolled off (a dark jazz tone), 200-300 Hz if boomy | 200 Hz-2 kHz | White 2019 (low cut below 75 Hz, roll-off above 2.6 kHz) |
| piano | 60-80 Hz | 200-400 Hz under the lead | 500 Hz-4 kHz | iZotope "9 tips"; hand-tuned |
| reverb return | 200 Hz | -2 dB at 4.8 kHz | n/a | Senior 2008; White 2019 (lows rolled off below 200 Hz) |

The sax as lead has no sourced row. What the control runs used [R, hand-tuned there]: a cut of 1.5 to 2.5 dB at 320-350 Hz, nothing else. Treat the voice row's "owns 1-4 kHz" as the lead's.

**Cross-check** (PRODUCTION.md section 5, item 2) [R: JAZZ.md]: the three sources agree on a dark guitar, a high-passed reverb return and a bass whose weight is 50-110 Hz. The kick notch at 100 Hz and the bass shelf at 81 Hz are one engineer's moves on one recording.

**Low end and top end** [R: JAZZ.md]: the bass is the only low source; its body resonance is about 60-70 Hz with little energy below; the kick stays soft and never a sub. Mono below about 80 Hz (the acoustic genres' value, hand-tuned). The top is cymbals and brushes: modern records are brighter and closer than vintage ones, which are midrange-heavy and often mono (iZotope).

## Glue

No sidechain and no pumping. Light bus compression only: 1.1:1 on the mix (Senior, with a slow limiter), or 2:1 with 3-4 dB on the loud sections "only to catch occasional peaks" (White). Parallel compression on the drums, if anything, for density (iZotope) [R: JAZZ.md "Glue", "How loudness is reached"].

Per source [R: JAZZ.md "Mixing", sourced]: a voice 3:1-4:1 with up to about 4 dB of gain reduction (White: 4:1); the bass 2:1-4:1, about 3 dB (Senior 2:1 with a 65 ms release; White 4:1, 3 dB); the drums light, about 2 dB (White); piano parallel at 1.7:1 (Senior). One control run tamed a single piano hit with a 2:1 compressor at -10 dB instead of a level move [R: session 027 entry 36].

## Space

- **One shared room.** Every instrument sends a little to it; the return is high-passed at 200 Hz (Senior used one "empty club" convolution of about 3 s as a mono send) [R: JAZZ.md]. The room stays the engine `room`: the bank's measured rooms (Aachen AIR, a return of type `ir`) are 0.24-0.84 s, none the club, so the pool's `room_reverb` is rated weak (librarian, 2026-12-01).
- **A plate for a voice** (voice mode): 2.8 s decay, 50 ms pre-delay, lows rolled off under 200 Hz (White), close to the engine's standing voice chain (pre-delay 60 ms). Early reflections on the voice smeared the words in the engine's test: keep the voice out of `room` and send it only to the reverb [R: JAZZ.md; MANUAL.md].
- **A room return is masked by its own source at any sane level.** The control runs measured it 93-98% masked and stopped there: "a louder room is the lounge" [R: sessions 026 entry 27, 027 entry 31]. That reading is not a fault ("Shared rules, configured").
- Microphone bleed in one room makes the instruments one sound; a little shared room on everything stands in for it [R: JAZZ.md "Characteristic imperfection"].

## Stereo (audience view)

From JAZZ.md "Mixing" [R; Senior for the drums and bass, the rest hand-tuned]: drums centre with the overheads narrowed to about 50% left-right; bass centre or slightly off (about 20% right in Senior's mix); the comper to one side, about 30-40%; a second chord instrument on the other side or spread narrow; the lead centre. Width comes from the room and the reverb, not from doubling.

**Pans are free.** The control brief fixed every pan within 0.35 of centre, and all four mixes came out narrow (side minus mid -16.7 to -17.8 LU) [R: control-run1-analysis.md 6]. The positions above are a stage plot to start from, not caps.

**Time alignment:** iZotope suggests delaying the drum bus about 10 ms when the bass sat closer to its microphone. In the engine that is the hi-hat's and ride's placement, already declared in Groove [R: JAZZ.md].

## Levels

- A voice sits about +1 to +3 dB over the accompaniment (records: Gerdes & Siedenburg 2023, via docs/voice/GENERAL.md); a combo that hears its voice "in the band" sits nearer +1 [R: JAZZ.md].
- The comper sits 6-10 dB under the lead and comes up 3-6 dB for its own solo (White automated the guitar up) [R: JAZZ.md, hand-tuned numbers]. The best control runs measured the horn 7-10 dB over the comp [R: session 026 entry 28].
- The bass is felt as loud as the comper in the low mids. The ride is clearly audible, because it is the time. The kick is barely there [R: JAZZ.md, hand-tuned].
- A support horn under the lead: about 9 LU down [R: LESSONS.md session 021].
- **The brush tap must not be the loudest thing in a section.** It was, in session 022 (above the sax), and that was the "static" [R: session 022 entry 13].
- Starting gains that worked for the control ensemble (dB; a start, hand-tuned): sax -4, piano 0, bass -3, ride -10, hat foot -9, sweep -14, brush tap -13, kick -8 [R: prompts/control/fixed-point.md].

**The level budget.** Section dynamics are played. The mix may move any part by at most 3 dB from where the arrangement render had it, **counted as track gain plus section automation together**. The control brief said "±3 dB" without saying what was measured; two runs read it as track gain only and went to +5.5 and +7 dB with automation [R: control-run1-analysis.md 2].

**What the static guard costs.** The guard left the brush sections about 5 dB under the target curve at 8-12.5 kHz in the runs that measured it. That is its price, accepted on purpose; do not open the filters to reach the curve [R: control-run1-analysis.md 6].

## Rules

- **mix.jazz_swing_combo.R1** [tool] There is no sidechain ducking between instruments, and the mix bus compressor's ratio is at most 2:1 with at most 4 dB of gain reduction. *Check:* `mix.bus_comp`. *Source:* Senior 2008; White 2019, via JAZZ.md [R].
- **mix.jazz_swing_combo.R2** [tool] The mix has one shared room that every instrument except a voice sends to, and at most one more space; every return is high-passed at 200 Hz or above. *Checks:* `mix.space_count`, `mix.returns_filtered`. *Source:* Senior; White, via JAZZ.md [R].
- **mix.jazz_swing_combo.R3** [tool] The noise bed is under the lead in every section: the sweep at least 12 dB under the lead by stem level, no noise stem the loudest above 3 kHz in more than 30% of frames, and the brush tap never the loudest stem of a section. *Check:* `clarity.noise_bed`. *Source:* sessions 022, 023 [R]; see [palette.md](palette.md).
- **mix.jazz_swing_combo.R4** [tool] The lead is over the comper by 6 to 10 dB (stem level, in sections where both play), and a voice lead is 1 to 3 dB over the sum of the rest. *Check:* `mix.lead_level`. *Source:* Gerdes & Siedenburg 2023 for the voice [R]; the 6-10 dB is hand-tuned in JAZZ.md and matched by sessions 026 and 027 [R].
- **mix.jazz_swing_combo.R5** [tool] The kick is not a low-end source: at 40-120 Hz the kick stem is at least 6 dB under the bass stem in every section. *Check:* `clarity.kick_under_bass`. *Source:* JAZZ.md "Low end and top end" [R]; hand-tuned value.
- **mix.jazz_swing_combo.R6** [tool] The level budget holds: for every track and section, track gain change plus section automation differs by at most 3 dB from the mix's starting balance (the first render since Mix began whose gains differ from the layers before mix, or the render or gains `mix.marks.start_balance` names; every track reaches Mix at the gains earlier steps left, usually 0 dB, so the first balance itself is not counted), unless the ledger names the track, the section and a measurement. *Check:* `mix.level_budget`. *Source:* the control brief; control-run1-analysis.md 2 and 8 ("a level budget ... is checked on track gain plus section automation, and says so") [R].
- **mix.jazz_swing_combo.R7** [tool] No single peak carries the premaster: the highest bar peak is at most 3 dB over the 95th percentile of bar peaks. *Check:* `mix.peak_outlier`. *Source:* session 023 (one bar at +4.7 dB against about +2 elsewhere cost the limiter 9.1 dB); session 027 (7.2 dB on one piano hit) [R]; the 3 dB is hand-tuned.
- **mix.jazz_swing_combo.R8** [tool] Dynamics on single sources stay light: no track compressor exceeds 4:1 or 4 dB of gain reduction. *Check:* `mix.track_comp`. *Source:* Senior; White, via JAZZ.md [R].
- **mix.jazz_swing_combo.R9** [judge] The static guard is not traded for the curve: where the premaster is under the target at 8-12.5 kHz in brush sections, the ledger records it as the guard's cost, and no mix move opens the guard's filters or raises a noise stem to close the gap. *Source:* control-run1-analysis.md 6 [R].
- **mix.jazz_swing_combo.R10** [guide] Leave the room quiet. If the clarity check says the room is masked, it is doing its job. *Source:* sessions 026, 027 [R].
- **mix.jazz_swing_combo.R11** [guide] If a section's level is wrong, ask Performance, Parts or Groove to play it differently before spending the level budget. *Source:* session 027 [R].
- **mix.jazz_swing_combo.R12** [guide] Bring the comper up for its own solo by playing and by a small ride, 3-6 dB in all. *Source:* White 2019 via JAZZ.md [R].
- **mix.jazz_swing_combo.R13** [guide] When a low-mid EQ on the bass overfills the thin sections, halve it instead of removing it. *Source:* session 027 entries 29, 30 [R].
- **mix.jazz_swing_combo.R14** [guide] Spread the band as on a stage, and wider than you first think: the control's narrow pans gave narrow mixes. *Source:* control-run1-analysis.md 6 [R].
- **mix.jazz_swing_combo.R15** [guide] Do not "fix" the hi-hat's early placement or any player's offset with a track delay. *Source:* JAZZ.md "Time alignment" [R].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the target curve, the lead's margin, the level budget and what it counts, one room, light compression, the noise bed. Free: the balance inside the budget, the pans, the EQ, the room's size and level. Tested: four of four clean masters in the control at about this share; pans are freed because fixing them narrowed every mix (control-run1-analysis.md 6, 7) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| mix.general.R1 | target `jazz_combo` (strand `xmas`: `jazz_bigband`); ±4 dB per region; the regions under 40 Hz are not counted (nothing in the combo plays below the bass's E1, 41 Hz); a deficit at 8-12.5 kHz in brush sections is reported, not failed | JAZZ.md "Tonal balance" [R]; control-run1-analysis.md 4, 6 [R] |
| mix.general.R2 | lead masked share at most 35% (default); the room return and the brush sweep are left out of the "any stem over 90%" test | sessions 024 (sweep 96%, reverb 98%), 026, 027 (room 93-98%): by design [R] |
| mix.general.R3 | core roles as in [palette.md](palette.md); "thin sub" readings where only the bass plays are context, not faults | sessions 022, 024 [R] |
| mix.general.R4 | mono below 80 Hz; correlation at least 0.9 | JAZZ.md (hand-tuned, the acoustic genres' value) [R] |
| mix.general.R7 | as R4 of this file | above |
| mix.general.R9 | section contour within 1.5 LU (default) | shared |
| mix.general.R10 | return high-pass at least 200 Hz | Senior; White [R] |
| mix.general.R11 | side minus mid between -16 and -8 LU; `warn`. The four control mixes sat at -16.7 to -17.8 with fixed narrow pans and their agents called them narrow; no catalogue figure exists (AcousticBrainz has no stereo data), and no ear verdict | control-run1-analysis.md 6 [R]; MASTERING.md "Stereo width" for the upper bound [R]; both ends hand-tuned |
| mix.general.R12 | `clarity.crest`: mid-region crest at least 5 dB in the peak sections; warn | measured [M, 2026-12-01]: `listen --clarity` on the published 021 (this genre's strand, owner-approved), peak sections s1-s4 (the tenor solo) 5.0-6.2 dB; the floor is its lowest reading, above the 4.5 dB heard as a fault [R: LESSONS.md remix pass]; the unpublished combo sessions 022-028 read 5.8-16.3 (context only); one published track: low confidence |
| mix.general.R13 | at most 6 dB per band (default); the guard's filters are not EQ bands | shared |
| mix.general.R17 | the lead's phrase span after the mix is at least half of what Performance recorded (default) | shared |

## Ledger block, additions

- **Decisions:** the stage plot (pans); the room and its level; the hierarchy (lead, then time, then comp, then bass's low mids); each use of the level budget with its dB.
- **Locked:** the noise bed's levels and filters.
- **Open items:** the guard's cost at the top; any ear question for the owner, with times.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.bus_comp` (new) | sidechain routings between tracks; mix bus compressor ratio and largest gain reduction | none; at most 2:1; at most 4 dB; error | Senior; White | R1 |
| `mix.space_count` (new) | number of returns; which tracks send to the room | at most 2; every instrument except a voice; warn | JAZZ.md | R2 |
| `mix.returns_filtered` | return high-pass and low-pass | at least 200 Hz; a low-pass present; warn | Senior; White | R2, shared R10 |
| `clarity.noise_bed` | see [palette.md](palette.md), per section; plus: the tap is not the loudest stem | at least 12 dB; at most 30%; error | sessions 022, 023 | R3 |
| `mix.lead_level` | lead stem minus comp stem; voice lead minus the sum of the rest | 6-10 dB; +1 to +3 dB; warn | Gerdes & Siedenburg; JAZZ.md (hand-tuned) | R4, shared R7 |
| `clarity.kick_under_bass` | kick stem against bass stem at 40-120 Hz, every section | at least 6 dB under; warn | JAZZ.md; hand-tuned | R5 |
| `mix.level_budget` (new) | per track and section: change of track gain plus section automation against the mix's starting balance | at most 3 dB unless named; error | the control brief; control-run1-analysis.md | R6 |
| `mix.peak_outlier` (new) | highest bar peak of the premaster against the 95th percentile of bar peaks | at most 3 dB over; warn | sessions 023, 027; hand-tuned | R7 |
| `mix.track_comp` (new) | per-track compressor ratio and largest gain reduction | at most 4:1; at most 4 dB; warn | Senior; White | R8 |
| `spectrum.target_dev` | premaster against `jazz_combo`, 40 Hz and up | within ±4 dB per region; warn | JAZZ.md curve | shared R1 |
| `clarity.masked_share` | lead; any stem except room return and sweep | at most 35% (warn); over 90% (error) | shared; sessions 024-027 | shared R2 |
| `mix.low_end_mono` | correlation below 80 Hz | at least 0.9; error | JAZZ.md | shared R4 |
| `mix.width` | side minus mid | -16 to -8 LU; warn | control runs; hand-tuned | shared R11 |
| `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.eq_extreme`, `performance.loudness_span` | as shared | shared defaults | shared | shared R3, R5, R6, R8, R9, R13, R17 |
| `clarity.crest` | mid-region crest in the peak sections | at least 5 dB; warn | published 021 (measured) | shared R12 |

## Sources

- [R] docs/JAZZ.md "Configuration", "Layer roles and the EQ map", "Mixing"; prompts/control/fixed-point.md; docs/v2/control-run1-analysis.md 2, 4, 6, 7, 8; docs/LESSONS.md session 021; sessions 022, 023, 024, 026, 027. As cited in JAZZ.md: M. Senior (2008), Mix Rescue: jazz trio, *Sound On Sound*; P. White (2019), Mix Rescue: The Yavuz Akyazici Project, *Sound On Sound*, May 2019; iZotope, "9 tips for mixing jazz"; Gerdes & Siedenburg (2023) via docs/voice/GENERAL.md. None was re-opened in this session.
