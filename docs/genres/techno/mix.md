# Techno: Mix

Genre config for step 10 (Mix). Read the shared doc [docs/steps/mix.md](../../steps/mix.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The drive is made in the mix: a saturated, clipped kick and drum bus, a distorted rumble. The master then needs only a soft clipper and a limiter that catches peaks [R: reference.md "Configuration", How loudness is reached] [S]. And the low end is supplied here: `techno_2015` holds +15 dB at 63 Hz over 1 kHz, the heaviest curve in the project, and the master may add only 2 dB of it [R: reference.md "Tonal balance", reading 1; "Settings per kind of brief"] [M, H].

## EQ map

**EQ map** (engine/eqmaps.json `techno`, merged 2026-11-26; ranges are starting points):
| Role | High-pass | Cut or control | Owns | Source / cross-check |
|---|---|---|---|---|
| kick | 25-30 Hz (45-55 Hz when a rumble carries the sub) | 300-600 Hz (about -3 dB near 500 Hz) | 45-80 Hz, 100-200 Hz, 2-5 kHz | MusicRadar 2023 (roll off under 30 Hz, boost the fundamental 1-3 dB); Attack (high-pass about 50 Hz, -3 dB at 500 Hz); trance map (200-500 cut) |
| sub (rumble or offbeat sub) | 20-30 Hz | above 100-200 Hz (low-pass), a notch near 135 Hz | 30-100 Hz | MusicRadar 10 steps (96.6 Hz low-pass, 135 Hz notch); Futureproof (high-pass 30 Hz, shelf above 150-200 Hz); Bonedo (250 Hz) |
| bass (rolling, acid, lead-bass) | 120-160 Hz | 200-300 Hz narrowly against the kick | 300 Hz-3 kHz | Futureproof (acid high-passed about 150 Hz; activity at 100-400 Hz); MusicRadar 2023 (rolling bass audible in the mids); dubstep map |
| clap / snare | 150-250 Hz | 400-800 Hz | 1-8 kHz | dubstep and trance maps; no techno-specific source [H] |
| hats, ride | 500-1000 Hz | 2-5 kHz when harsh | 6-14 kHz | Attack (ride rolled off below 1 kHz); dubstep map |
| perc (toms, congas) | 80-150 Hz | 300-500 Hz | 150-400 Hz body, 2-6 kHz slap | [H] from the instruments; hip-hop map |
| lead, stab, pluck | 200-300 Hz | 300-600 Hz | 1-4 kHz | trance map; Futureproof (mid-side: cut 200-400 Hz in the sides) |
| pad, texture | 200-300 Hz | 200-500 Hz | 1-3 kHz, 8-16 kHz | trance map |
| vocal (a wordless `vox2` fragment) | 100-150 Hz | 200-400 Hz | 2-5 kHz | the former docs/voice/MIXING.md (in git history) |
| return | 200-500 Hz (the rumble return excepted: 20-30 Hz) | 300-600 Hz | (low-pass 6-12 kHz) | trance map; the rumble sources |
Disagreements kept: the rumble's low-pass runs from 96.6 Hz (MusicRadar) through 150-250 Hz (Futureproof, Bonedo, MusicRadar 2023) to 800 Hz (Computer Music): the lower, the more it is sub only; the higher, the more "rattle" and grit is heard. The mono point is 120 Hz (MusicRadar) or 150 Hz (Futureproof); 120 is the master's, 150 the mix's for a hard track.

## Glue

**Glue** [S]: the kick and rumble on one group with a glue compressor (about 5 dB of gain reduction in Attack's reverb-kick walk-through) and overdrive or a limiter "to control the transient peak"; a drum bus with drive and low boost (Ableton Drum Buss drive 17%, "boom" 45% at 55 Hz, out -3 dB: Attack); rumble, bass and sometimes the lead sidechained to the kick (Futureproof); the ride and pads ducked by the kick (MusicRadar 2025, Attack); a small hall for mid-sized clubs, a large hall or warehouse space for big rooms (MusicRadar 2023); on the master, mid-side: cut 200-400 Hz in the sides, a high shelf above 8 kHz on the sides (Futureproof).

## Low end and top end facts

**Low end and top end facts** (checklist item 5) [S]: kick fundamental 45-60 Hz tuned to the key; rumble under 100-250 Hz, mono; mono below 120-150 Hz; the top from 909 hats and ride (6-bit sampled metal), distorted percussion and the acid's resonance: tonal and gritty, not hiss.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| mix.general.R1 `spectrum.target_dev` | against the strand's target (`techno_2015`, `techno_2018`, `techno_hard`, `techno_dub`, `techno_melodic`, `techno_2000`, `techno_1990`); ±4 dB per region; at 50-80 Hz a deficit of at most 2 dB | [R: reference.md "Settings per kind of brief"; "Tonal balance"] [M]; limits hand-tuned from the master's +2 dB low-boost cap |
| mix.general.R4 mono point | 120 Hz; 150 Hz in `hard` | [R: reference.md "EQ map", Disagreements kept (MusicRadar 120; Futureproof 150)] [S] |
| mix.general.R7 `mix.lead_level` | the hook against the rest: no measured value exists; the range is -12 to -3 dB (hand-tuned) and the check is warn only | hand-tuned |
| mix.general.R10 returns | high-pass 200-500 Hz, low-pass 6-12 kHz; **the rumble return is exempt** (high-pass 20-30 Hz) | [R: reference.md "EQ map", return row] [S] |
| mix.general.R11 width | no techno measurement exists; the shared pop reference (-10.9 to -6 LU side minus mid) is reported, warn only | [R: reference.md "Mastering per subdivision" ("no techno-specific measurement")] |
| mix.general.R12 crest | mid-band crest in the peak section at least 5 dB (hand-tuned; 4.5 dB under stacked OTT was heard as a fault in the remix pass) | [R: LESSONS.md remix pass]; hand-tuned |
| mix.general.R15 hierarchy | the foundation leads: kick first, then the sub source, then hats and the hook | [R: reference.md "Configuration" Role] [S] |

## Rules

- **mix.techno.R1** [tool] The kick is the loudest stem in the main and peak sections, and sits about 5-6 dB under the mix total (window 3-8 dB). *Check:* `mix.foundation_leads` (new). *Source:* [R: reference.md "Sound design", The kick ("kick level about -5 to -6 dB relative to the mix")] [S]; the window is hand-tuned.
- **mix.techno.R2** [tool] The mix supplies the low end: at 50-80 Hz the premaster is no more than 2 dB under the strand's target, and no more than 4 dB over it. *Check:* `spectrum.target_dev` (sub region). *Source:* [R: reference.md "Settings per kind of brief" (`max_low_boost_db` +2: "the kick and rumble must supply 50-80 Hz in the mix; a master that boosts 4 dB there into a limiter pumps")] [H]; [M] for the curve.
- **mix.techno.R3** [tool] The low end is mono below 120 Hz (150 Hz in `hard`), the rumble channel wholly mono. *Check:* `mix.low_end_mono`. *Source:* [R: reference.md "Configuration" Low end] [S].
- **mix.techno.R4** [tool] The loudness is made here, not by the master's limiter: the kick or drum bus carries a clip or saturation stage, and the loudest section of the premaster is within 3 LU of the strand's loud-section aim after gain matching. *Check:* `mix.drive_in_mix` (new). *Source:* [R: reference.md "Configuration", How loudness is reached (Futureproof; Nihil Young: clipping in stages)] [S]; 3 LU is hand-tuned.
- **mix.techno.R5** [guide] Group kick and rumble with a glue compressor; sidechain rumble, bass and sometimes the hook to the kick; duck ride and pads from the kick. *Source:* [R: reference.md "Glue"] [S].
- **mix.techno.R6** [guide] Distort, then check the kick's transient survived. Recorded hard-techno kicks have a crest near 7 dB; the engine's `hardkick` sits at 3.8-4.1. *Source:* [R: reference.md "Built 2026-11-26", gap 2] [M].
- **mix.techno.R7** [guide] Space by room size: a small hall for mid-sized clubs, a large hall or warehouse space for big rooms. Industrial is dry. *Source:* [R: reference.md "Glue"; "Strands"] [S].
- **mix.techno.R8** [guide] Mid-side at the end of the mix, not in the master (the engine's master has no mid-side EQ): 200-400 Hz out of the sides, a high shelf above 8 kHz on the sides. *Source:* [R: reference.md "Glue" (Futureproof)] [S]; placing it in the mix is [I].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: the kick leads, the low end is supplied and mono, the drive is in the mix. Free: every other balance and all space. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `mix.foundation_leads` | kick stem loudness against every other stem and against the mix total, per main section | loudest stem; 3-8 dB under the total; warn | reference.md "Sound design" [S]; window hand-tuned | R1 |
| `spectrum.target_dev` | existing; premaster against the strand's target, 50-80 Hz | -2 to +4 dB; error | reference.md "Settings per kind of brief" | R2 |
| `mix.low_end_mono` | shared; mono point 120 Hz (150 in `hard`) | 0.9; error | reference.md "Configuration" [S] | R3 |
| `mix.drive_in_mix` | a clip or saturation stage on the kick or drum bus (from the mix layer); loudest 120 s of the premaster (the window of `master.loud_section`, so the aim and the reading match) against the strand's loud-section aim after matching integrated level | present; within 3 LU; warn | reference.md "Configuration" [S]; hand-tuned | R4 |
| `mix.returns_filtered` | shared; the rumble return exempt | warn | reference.md "EQ map" | mix.general.R10 |

## Sources

- [R] reference.md "Layering and EQ carving" (EQ map, Glue, Low end and top end facts), "Configuration", "Tonal balance", "Settings per kind of brief", "Built 2026-11-26"; engine/eqmaps.json `techno`.
