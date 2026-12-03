# Techno: Mix

Genre config for step 10 (Mix). Read the shared doc [docs/steps/mix.md](../../steps/mix.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

The drive is made in the mix: a saturated, clipped kick and drum bus, a distorted rumble. The master then needs only a soft clipper and a limiter that catches peaks [R S5, S8]. And the low end is supplied here: `techno_2015` holds +15 dB at 63 Hz over 1 kHz, the heaviest curve in the project, and the master may add only 2 dB of it [R S2]; the 2 dB cap is hand-tuned.

## EQ map

**EQ map** (engine/eqmaps.json `techno`; ranges are starting points):
| Role | High-pass | Cut or control | Owns | Source |
|---|---|---|---|---|
| kick | 25-30 Hz (45-55 Hz when a rumble carries the sub) | 300-600 Hz (about -3 dB near 500 Hz) | 45-80 Hz, 100-200 Hz, 2-5 kHz | [R S5, S6] (roll off under 30 Hz, boost the fundamental 1-3 dB; high-pass about 50 Hz under a rumble, -3 dB at 500 Hz) |
| sub (rumble or offbeat sub) | 20-30 Hz | above 100-200 Hz (low-pass), a notch near 135 Hz | 30-100 Hz | [R S6, S5] (low-pass 96.6-250 Hz, 135 Hz notch, high-pass 30 Hz, shelf above 150-200 Hz) |
| bass (rolling, acid, lead-bass) | 120-160 Hz | 200-300 Hz narrowly against the kick | 300 Hz-3 kHz | [R S5] (acid high-passed about 150 Hz; activity at 100-400 Hz; a rolling bass audible in the mids) |
| clap / snare | 150-250 Hz | 400-800 Hz | 1-8 kHz | no techno-specific source; hand-tuned |
| hats, ride | 500-1000 Hz | 2-5 kHz when harsh | 6-14 kHz | [R S6] (ride rolled off below 1 kHz); the rest hand-tuned |
| perc (toms, congas) | 80-150 Hz | 300-500 Hz | 150-400 Hz body, 2-6 kHz slap | hand-tuned from the instruments |
| lead, stab, pluck | 200-300 Hz | 300-600 Hz | 1-4 kHz | [R S5] (mid-side: cut 200-400 Hz in the sides); the rest hand-tuned |
| pad, texture | 200-300 Hz | 200-500 Hz | 1-3 kHz, 8-16 kHz | hand-tuned |
| vocal (a wordless `vox2` fragment) | 100-150 Hz | 200-400 Hz | 2-5 kHz | hand-tuned |
| return | 200-500 Hz (the rumble return excepted: 20-30 Hz) | 300-600 Hz | (low-pass 6-12 kHz) | hand-tuned; the rumble exemption [R S6] |
Disagreements kept [R S5, S6]: the rumble's low-pass runs from 96.6 Hz through 150-250 Hz to 800 Hz: the lower, the more it is sub only; the higher, the more rattle and grit is heard. The mono point is 120 Hz in one source and 150 Hz in another; 120 is the master's, 150 the mix's for a hard track.

## Glue

**Glue** [R S5, S6, S7]: the kick and rumble on one group with a glue compressor (about 5 dB of gain reduction) and overdrive or a limiter to control the transient peak; a drum bus with drive and low boost (drive 17%, a low boost of 45% at 55 Hz, out -3 dB in one walk-through); rumble, bass and sometimes the lead sidechained to the kick; the ride and pads ducked by the kick; a small hall for mid-sized clubs, a large hall or warehouse space for big rooms; mid-side at the end: cut 200-400 Hz in the sides, a high shelf above 8 kHz on the sides.

## Low end and top end facts

**Low end and top end facts** [R S5, S6]: kick fundamental 45-60 Hz tuned to the key; rumble under 100-250 Hz, mono; mono below 120-150 Hz; the top from 909 hats and ride (6-bit sampled metal), distorted percussion and the acid's resonance: tonal and gritty, not hiss.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| mix.general.R1 `spectrum.target_dev` | against the strand's target (`techno_2015`, `techno_2018`, `techno_hard`, `techno_dub`, `techno_melodic`, `techno_2000`, `techno_1990`); ±4 dB per region; at 50-80 Hz a deficit of at most 2 dB | [R S2, S8]; limits hand-tuned from the master's +2 dB low-boost cap |
| mix.general.R4 mono point | 120 Hz; 150 Hz in `hard` | [R S5, S6] |
| mix.general.R7 `mix.lead_level` | the hook against the rest: no measured value exists; the range is -12 to -3 dB (hand-tuned) and the check is warn only | hand-tuned |
| mix.general.R10 returns | high-pass 200-500 Hz, low-pass 6-12 kHz; **the rumble return is exempt** (high-pass 20-30 Hz) | [R S5, S6] |
| mix.general.R11 width | no techno measurement exists; the shared pop reference (-10.9 to -6 LU side minus mid) is reported, warn only | [R S2, S8] |
| mix.general.R12 crest | mid-band crest in the peak section at least 5 dB (hand-tuned; 4.5 dB under stacked OTT was heard as a fault in the remix pass) | [R S12]; hand-tuned |
| mix.general.R15 hierarchy | the foundation leads: kick first, then the sub source, then hats and the hook | [R S5] |

## Rules

- **mix.techno.R1** [tool] The kick is the loudest stem in the main and peak sections, and sits about 5-6 dB under the mix total (window 3-8 dB). *Check:* `mix.foundation_leads` (new). *Source:* [R S5, S6]; the window is hand-tuned.
- **mix.techno.R2** [tool] The mix supplies the low end: at 50-80 Hz the premaster is no more than 2 dB under the strand's target, and no more than 4 dB over it. *Check:* `spectrum.target_dev` (sub region). *Source:* [R S2, S8, S6]; the curve measured [R S2]; the 2 and 4 dB are hand-tuned.
- **mix.techno.R3** [tool] The low end is mono below 120 Hz (150 Hz in `hard`), the rumble channel wholly mono. *Check:* `mix.low_end_mono`. *Source:* [R S5, S6].
- **mix.techno.R4** [tool] The loudness is made here, not by the master's limiter: the kick or drum bus carries a clip or saturation stage, and the loudest section of the premaster is within 3 LU of the strand's loud-section aim after gain matching. *Check:* `mix.drive_in_mix` (new). *Source:* [R S5, S8]; 3 LU is hand-tuned.
- **mix.techno.R5** [guide] Group kick and rumble with a glue compressor; sidechain rumble, bass and sometimes the hook to the kick; duck ride and pads from the kick. *Source:* [R S5].
- **mix.techno.R6** [guide] Distort, then check the kick's transient survived. Recorded hard-techno kicks have a crest near 7 dB; the engine's `hardkick` sits at 3.8-4.1. *Source:* [R S10].
- **mix.techno.R7** [guide] Space by room size: a small hall for mid-sized clubs, a large hall or warehouse space for big rooms. Industrial is dry. *Source:* [R S5, S3].
- **mix.techno.R8** [guide] Mid-side at the end of the mix, not in the master (the engine's master has no mid-side EQ): 200-400 Hz out of the sides, a high shelf above 8 kHz on the sides. *Source:* [R S5]; placing it in the mix is [I].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: the kick leads, the low end is supplied and mono, the drive is in the mix. Free: every other balance and all space. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `mix.foundation_leads` | kick stem loudness against every other stem and against the mix total, per main section | loudest stem; 3-8 dB under the total; warn | [R S5, S6]; window hand-tuned | R1 |
| `spectrum.target_dev` | existing; premaster against the strand's target, 50-80 Hz | -2 to +4 dB; error | [R S2]; hand-tuned | R2 |
| `mix.low_end_mono` | shared; mono point 120 Hz (150 in `hard`) | 0.9; error | [R S5, S6] | R3 |
| `mix.drive_in_mix` | a clip or saturation stage on the kick or drum bus (from the mix layer); loudest 120 s of the premaster (the window of `master.loud_section`, so the aim and the reading match) against the strand's loud-section aim after matching integrated level | present; within 3 LU; warn | [R S5, S8]; hand-tuned | R4 |
| `mix.returns_filtered` | shared; the rumble return exempt | warn | [R S6] | mix.general.R10 |
