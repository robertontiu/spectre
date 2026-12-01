# Latvian folk for trap: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). A trap mix (808 and kick forward, a narrow, mono low end) with an acoustic folk band inside it. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## What the sessions and the map say

- **EQ map:** the `hiphop` map in `engine/eqmaps.json` (from the iZotope EQ cheat sheet, "How to mix 808s" and Sound On Sound): kick high-passed at 25-30 Hz, owning 50-80 Hz, 100-200 Hz and 1-5 kHz; 808 high-passed at 20-25 Hz, owning 30-60 Hz, cut at 200-400 Hz; snare owning 150-250 Hz, 2-3.5 kHz and the top; hats high-passed at 500 Hz-2 kHz, owning 8-12 kHz; lead high-passed at 200-300 Hz, owning 1-4 kHz; pluck high-passed at 100-150 Hz; texture low-passed at 4-6 kHz; returns high-passed at 200-500 Hz and low-passed at 6-12 kHz [R]. For the folk instruments the moves are light and broad (mix.general.R23): no engineer source for them was found [I].
- **The 808 and the kick:** key the 808's ducking from every kick track, with a dynamic EQ at the kick's tune (-6 to -8 dB, cutting only when they collide) instead of a static notch; a sidechain that listened to one kick track left the other masking the 808 (59% masked, then 31%). Undo old notches in steps: halve before removing [R: LESSONS.md remix pass].
- **Weight from saturation and mids, not sub:** an 808 fundamental 17 dB above the midrange sounded "clunky" on laptop speakers; if the master has to cut near 8 dB, fix the mix [R: LESSONS.md session 001].
- **Width:** hip hop is the narrowest genre measured in the 2024 chart set; kick and bass in the centre, the low end mono, width from the highs and the lead only [R: docs/HIPHOP.md "Configuration", "Granularity" (iZotope 2024; Soundfly)].
- **Noise sources** (wind, rain, breath, vinyl) are lowered and low-passed here; the master cannot turn down one noise in one section [R: LESSONS.md].
- **300-400 Hz:** drone, second lines and kokle all crowd it. A first trial master was boxy (+6.7 dB at 315 Hz); cutting that band in each source brought it to +2.9 dB. Do it per source, before mastering, after the arrangement has been thinned [R: LESSONS.md session 006; reference.md "What session 006 learned"].
- **Top end:** the Latvian folk sets are 4-5 dB darker above 6 kHz than hip hop: do not brighten a folk lead to match a trap hat line [R: reference.md "Mastering per subdivision"].
- **Session 006's remix** separated the 808 but closed no gap beyond the remaster: if a mix move measures as nothing, it comes out (mix.general.R22) [R: LESSONS.md remix pass].

## Rules

- **mix.latvian.R1** [tool] The premaster lies within 4 dB of the strand's target in each region (default strand: `hiphop_2015`), and at most +3 dB over the target at 315 Hz (the fixed case measured +2.9 dB; the boxy one +6.7 dB). *Check:* `spectrum.target_dev`. *Source:* mix.general.R1 [R]; the target per strand in [master.md](master.md); 4 dB is the shared hand-tuned limit.
- **mix.latvian.R2** [tool] The 808 has a duck or dynamic EQ keyed from every kick track in the project, and its masked share against the kick stays at or under 45%. *Checks:* `mix.duck_keys`, `clarity.masked_share`. *Source:* [R: LESSONS.md remix pass (the sidechain that listened to `kick` only)]; 45% is hand-tuned between the two measured cases; warn.
- **mix.latvian.R3** [tool] In the sections it plays, the folk lead's loudness against the sum of the rest lies between -6.4 and -0.4 LU (K-weighted, gated), and its masked share is at most 35%. *Checks:* `mix.lead_level`, `clarity.masked_share`. *Source:* "folk instruments carry the weight in these mixes" [R: reference.md]; no measurement of an instrumental folk lead's level exists: the range is converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders (-8 to -2 LU then; +1.6 LU, median of the published sessions 004, 005 and 006) [M, 2026-12-01]; the published hooks read -6.3 to -4.6 (004's fiddle) and -5.7 to -3.9 (006's choir lead); warn. Not applied in `vocal_ready` mode.
- **mix.latvian.R4** [tool] The mix is narrow and its low end mono: side minus mid loudness between -16 and -8.5 LU; correlation at least 0.9 below 120 Hz. *Checks:* `mix.width`, `mix.low_end_mono`. *Source:* the all-genre mean of the 2024 chart set is -8.5 LU and hip hop is its narrowest genre [R: MASTERING.md "Stereo width"; HIPHOP.md]; `mono_below` 120 [R: engine/genres.json `hiphop`]; the lower bound is hand-tuned; width is a warn.
- **mix.latvian.R5** [tool] Noise-based sources stay under the curve on the phone view in every section. *Check:* `phone.top_end`. *Source:* [R: LESSONS.md "The top end is where synthesized noise gives itself away"].
- **mix.latvian.R6** [guide] Do not brighten the folk lead to sit with the hats; the folk reference sets are darker on top than hip hop. Give it 1-5 kHz. *Source:* [R: reference.md, mastering section].
- **mix.latvian.R7** [guide] Send a crowd back to Parts before reaching for EQ (the Mix → Parts loop-back in [workflow.md](workflow.md)). *Source:* mix.general.R14 [R]; [R: LESSONS.md remix pass].
- **mix.latvian.R8** [guide] Sections without kick or 808 drop about 1 LU as the low end rises around them under the measured target: hold them with gains or accept it and say so. *Source:* [R: LESSONS.md remix pass (004 -1.1, 005 -1.4, 006 -0.9 LU)].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: the target deviation, the keyed 808, the lead's level range, a narrow mix with a mono low end, noise under the curve. Free: the balance inside those bounds, the space, every EQ and dynamics move. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| mix.general.R2 | lead masked share at most 35% (shared default) | hand-tuned (shared) |
| mix.general.R3 | `clarity.lowmid_crowd`: more than 4 sources within 10 dB at 150-400 Hz; core roles as in palette.md | PRODUCTION.md [R] |
| mix.general.R10 | returns high-passed at 200 Hz or above and low-passed at 12 kHz or below | engine/eqmaps.json `hiphop`, `return` [R] |
| mix.general.R12 | `clarity.crest`: mid-region crest at least 5 dB in the peak sections; warn | measured [M, 2026-12-01]: `listen --clarity` on the published versions of the three folk-trap tracks, peak sections: 004 (Romanian) 7.2-10.5 dB, 005 (Ukrainian) 7.4-13.7, 006 (Latvian) 5.0-6.4; the floor is the lowest approved reading (006 hook2, 5.0), above the 4.5 dB heard as a fault [R: LESSONS.md remix pass]; one track per genre, so the three share one value |
| mix.general.R9 | `mix.section_contour` within 1.5 LU (shared) | hand-tuned (shared) |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | premaster against the strand's target, per region | within 4 dB; at most +3 dB over the target at 315 Hz (`window_hz` [280, 355], `window_db` [-4, 3]; the fixed case measured +2.9 dB; the boxy one +6.7 dB); warn | shared limit; LESSONS.md | R1 |
| `mix.duck_keys` | **new.** Every track with role `kick` is a key of the 808's duck or dynamic EQ (read from the mix layer) | all kick tracks; warn | LESSONS.md remix pass | R2 |
| `clarity.masked_share` | existing: 808 against kick; the lead per section | 808 at most 45%; lead at most 35%; warn | LESSONS.md; hand-tuned | R2, R3 |
| `mix.lead_level` | lead against the rest, per section (K-weighted, gated) | -6.4 to -0.4 LU; warn | converted from hand-tuned (sessions 004-006) | R3 |
| `mix.width` | side minus mid loudness of the premaster | -16 to -8.5 LU; warn | MASTERING.md; lower bound hand-tuned | R4 |
| `mix.low_end_mono` | left-right correlation below 120 Hz | at least 0.9; error | genres.json `hiphop`; value hand-tuned (shared) | R4 |
| `phone.top_end` | existing `listen --phone` | existing thresholds | MANUAL.md; LESSONS.md | R5 |
| `mix.returns_filtered` | high-pass and low-pass of each return | high-pass at least 200 Hz; low-pass at most 12 kHz; warn | eqmaps.json `hiphop` | mix.general.R10 |

## Sources

- [R] docs/LATVIAN.md in [reference.md](reference.md); engine/eqmaps.json `hiphop`; engine/genres.json `hiphop`; docs/HIPHOP.md "Configuration"; docs/MASTERING.md "Stereo width"; docs/LESSONS.md sessions 001, 004-006 and the remix pass.
