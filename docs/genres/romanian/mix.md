# Romanian folk for trap: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). A trap mix (808 and kick forward, a narrow, mono low end) with an acoustic folk band inside it. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## What the sessions and the map say

- **EQ map:** the `hiphop` map in `engine/eqmaps.json` (from the iZotope EQ cheat sheet, "How to mix 808s" and Sound On Sound): kick high-passed at 25-30 Hz, owning 50-80 Hz, 100-200 Hz and 1-5 kHz; 808 high-passed at 20-25 Hz, owning 30-60 Hz, cut at 200-400 Hz; snare owning 150-250 Hz, 2-3.5 kHz and the top; hats high-passed at 500 Hz-2 kHz, owning 8-12 kHz; lead high-passed at 200-300 Hz, owning 1-4 kHz; pluck high-passed at 100-150 Hz; texture low-passed at 4-6 kHz; returns high-passed at 200-500 Hz and low-passed at 6-12 kHz [R]. For the folk instruments the moves are light and broad (mix.general.R23): no engineer source for them was found [I].
- **The 808 and the kick:** key the 808's ducking from every kick track, with a dynamic EQ at the kick's tune (-6 to -8 dB, cutting only when they collide) instead of a static notch; a sidechain that listened to one kick track left the other masking the 808 (59% masked, then 31%). Undo old notches in steps: halve before removing [R S54].
- **Weight from saturation and mids, not sub:** an 808 fundamental 17 dB above the midrange sounded "clunky" on laptop speakers; if the master has to cut near 8 dB, fix the mix [R S128].
- **Width:** hip hop is the narrowest genre measured in the 2024 chart set; kick and bass in the centre, the low end mono, width from the highs and the lead only [R S129].
- **Noise sources** (wind, rain, breath, vinyl) are lowered and low-passed here; the master cannot turn down one noise in one section [R S11].
- **Space:** lăutari ask for a plate reverb "with a long audible tail" on their own recordings; a village or taraf colour takes a plate, not a hall [R S130].
- **Scene colour is sound design, not mastering:** an amplified wedding-band violin's distortion, a period recording's band limit (a low-pass on the band, a narrow room) [R S131].
- **Low mids:** a nai cut of 3 dB at 350 Hz bought 1 dB on the spectrum and cost its own section 0.9 LU: leave the folk band's 150-400 Hz to the arrangement. A 41 Hz notch on the 808 at -3 dB sent the master to -8 dB at 40 Hz and was restored [R S54].

## Rules

- **mix.romanian.R1** [tool] The premaster lies within 4 dB of the strand's target in each region (default strand: `hiphop_2015`), and within +4 dB of the target at 150-400 Hz (shared limit). *Check:* `spectrum.target_dev`. *Source:* mix.general.R1 [R]; [R S132]; 4 dB is the shared hand-tuned limit.
- **mix.romanian.R2** [tool] The 808 has a duck or dynamic EQ keyed from every kick track in the project, and its masked share against the kick stays at or under 45%. *Checks:* `mix.duck_keys`, `clarity.masked_share`. *Source:* [R S133]; 45% is hand-tuned between the two measured cases; warn.
- **mix.romanian.R3** [tool] In the sections it plays, the folk lead's loudness against the sum of the rest lies between -6.4 and -0.4 LU (K-weighted, gated), and its masked share is at most 35%. *Checks:* `mix.lead_level`, `clarity.masked_share`. *Source:* [R S43]; [R S134]; [R S135]; warn. Not applied in `vocal_ready` mode.
- **mix.romanian.R4** [tool] The mix is narrow and its low end mono: side minus mid loudness between -16 and -8.5 LU; correlation at least 0.9 below 120 Hz. *Checks:* `mix.width`, `mix.low_end_mono`. *Source:* the all-genre mean of the 2024 chart set is -8.5 LU and hip hop is its narrowest genre [R S136, S137]; `mono_below` 120 [R S94]; the lower bound is hand-tuned; width is a warn.
- **mix.romanian.R5** [tool] Noise-based sources stay under the curve on the phone view in every section. *Check:* `phone.top_end`. *Source:* [R S126].
- **mix.romanian.R6** [guide] Do not brighten the folk lead to sit with the hats; the folk reference sets are darker on top than hip hop. Give it 1-5 kHz. *Source:* [R S70].
- **mix.romanian.R7** [guide] Send a crowd back to Parts before reaching for EQ (the Mix → Parts loop-back in [workflow.md](workflow.md)). *Source:* mix.general.R14 [R]; [R S54].
- **mix.romanian.R8** [guide] Sections without kick or 808 drop about 1 LU as the low end rises around them under the measured target: hold them with gains or accept it and say so. *Source:* [R S138].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: the target deviation, the keyed 808, the lead's level range, a narrow mix with a mono low end, noise under the curve. Free: the balance inside those bounds, the space, every EQ and dynamics move.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| mix.general.R2 | lead masked share at most 35% (shared default) | hand-tuned (shared) |
| mix.general.R3 | `clarity.lowmid_crowd`: more than 4 sources within 10 dB at 150-400 Hz; core roles as in palette.md | [R S139] |
| mix.general.R10 | returns high-passed at 200 Hz or above and low-passed at 12 kHz or below | [R S140] |
| mix.general.R12 | `clarity.crest`: mid-region crest at least 5 dB in the peak sections; warn | [R S151]: the tested folk-trap tracks read 5.0 to 13.7 dB in their peak sections; the floor is the lowest approved reading (5.0), above the 4.5 dB heard as a fault; one value for the three folk-trap genres |
| mix.general.R9 | `mix.section_contour` within 1.5 LU (shared) | hand-tuned (shared) |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | premaster against the strand's target, per region | within 4 dB; within +4 dB of the target at 150-400 Hz (shared limit); warn | shared limit; [R S11] | R1 |
| `mix.duck_keys` | **new.** Every track with role `kick` is a key of the 808's duck or dynamic EQ (read from the mix layer) | all kick tracks; warn | [R S54] | R2 |
| `clarity.masked_share` | existing: 808 against kick; the lead per section | 808 at most 45%; lead at most 35%; warn | [R S11]; hand-tuned | R2, R3 |
| `mix.lead_level` | lead against the rest, per section (K-weighted, gated) | -6.4 to -0.4 LU; warn | [R S141] | R3 |
| `mix.width` | side minus mid loudness of the premaster | -16 to -8.5 LU; warn | [R S142]; lower bound hand-tuned | R4 |
| `mix.low_end_mono` | left-right correlation below 120 Hz | at least 0.9; error | [R S98]; value hand-tuned (shared) | R4 |
| `phone.top_end` | existing `listen --phone` | existing thresholds | [R S127]; [R S11] | R5 |
| `mix.returns_filtered` | high-pass and low-pass of each return | high-pass at least 200 Hz; low-pass at most 12 kHz; warn | [R S71] | mix.general.R10 |

