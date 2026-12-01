# Trance: Mix

Genre config for step 10 (Mix). Read the shared doc [docs/steps/mix.md](../../steps/mix.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The loop-back **Mix → Parts** is the normal one here: a crowded midrange is fixed by an octave or a mute, not by EQ [R: workflow.md].

## EQ map (the producer's map, checked against the sources)

Ranges are starting points; "there are no specific frequencies that will always work" (Mike Senior). The cross-checks per row, the disagreements by era, and what Spectre's first trance tracks did against it are in reference.md B, "The producer's EQ map, checked".

| Instrument | High-pass | Cut / control | Emphasise |
|---|---|---|---|
| Kick | 20-30 Hz | 200-500 Hz | 45-80 Hz, 2-5 kHz |
| Sub bass | 20-30 Hz | low-pass at 80-120 Hz | 40-90 Hz |
| Rolling bass | 90-150 Hz | 200-350 Hz | 150-250 Hz, 700 Hz-2 kHz |
| Upper bass | 180-250 Hz | 300-500 Hz | 800 Hz-3 kHz |
| Main supersaw | 120-200 Hz | 250-400 Hz, harsh resonances | 1-4 kHz |
| Supporting saws | 200-350 Hz | 300-600 Hz | 2-6 kHz |
| Air lead layer | 500-1,000 Hz | harshness at 3-5 kHz | 8-14 kHz |
| Plucks | 150-300 Hz | 250-500 Hz | 2-5 kHz |
| Arpeggios | 200-400 Hz | 300-600 Hz | 2-8 kHz |
| Pads | 150-300 Hz | 200-500 Hz | 1-3 kHz, 8-12 kHz |
| Piano | 100-200 Hz | 200-400 Hz | 2-5 kHz |
| Strings | 150-250 Hz | 300-600 Hz | 2-4 kHz |
| Vocals | 80-120 Hz | 200-400 Hz, 5-9 kHz sibilance | 2-5 kHz, 10-15 kHz |
| Clap / snare | 120-200 Hz | 400-800 Hz | 2-8 kHz |
| Hi-hats | 500-2,000 Hz | 5-8 kHz harshness | 8-14 kHz |
| Risers / FX | 150-400 Hz | competing resonances | by purpose |
| Reverb returns | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz |

## Glue

**Glue** ([S] unless marked): route a stack's layers to one bus; compress it gently (2:1, about 2-4 dB: Attack); saturate the bus lightly; one shared reverb and delay send from the bus, not per layer; sidechain the bus, not the layers one by one; OTT on the bus at partial amount for the modern density (MusicRadar); check the stack in mono. (The v1 note that the engine had no buses is out of date: stacks, buses and returns exist since 2026-11-25, reference.md B "How to build it in Spectre".)

## The genre's moves

- **Kick and bass:** the offbeat placement is the first carve; the sidechain is the second (bass, chords, pads: attack about 1 ms, release 80-120 ms; "2/3 different sidechain ratios"). Keep everything below about 250 Hz narrow and the mids and highs wide [R: reference.md "Mixing and loudness"; A, Sidechain] [S].
- **The kick's fundamental is not carved.** Aim the mix at about +5 to +9 dB at 50-80 Hz against 1 kHz; if the master then reports its EQ at the limit at 50-63 Hz, that is the curve: report it [R: reference.md "What this changes for a trance session"] [M].
- **The clap:** peaks 6-10 dB under the kick's peaks. A clap peaking at the kick's level on 2 and 4 is the mix's crest spike and the first thing that reads as "too loud". Do not saturate a clap to tame it; lower it. Reverb send 0.2-0.3 for the 0.5-1.5 s tail, high-pass 200-300 Hz [R: reference.md "Claps in trance", Level, Reverb and EQ; the owner on session 007: "those claps destroy it"].
- **Spaces:** long, cavernous reverbs on leads and pads; returns high-passed 200-500 Hz, cut at 300-600 Hz, low-passed 6-12 kHz, ducked by the lead; delays ducked by their own source [R: reference.md "Mixing and loudness"; A, Space; B, EQ map].
- **The top:** reached with tonal content (saw harmonics, metal partials); darken noise hats (shelf from 9 kHz, low-pass 12 kHz) so groove-only stretches do not read as hiss on phones [R: reference.md C; "What session 007 learned"].
- **Fix by tuning:** retuning the kick's knock from 90 to 78 Hz filled a hole at 80 Hz that no EQ move had [R: LESSONS.md session 016].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| mix.general.R1 `spectrum.target_dev` | against `trance_2015` (no strand, 2015-2017) or `trance_2018` (2018-2026 briefs); ±4 dB per region | [R: reference.md C, D, J] [M] |
| mix.general.R4 mono point | 120 Hz | [R: reference.md J (Nihil Young; club subs are summed to mono)] [S] |
| mix.general.R7 `mix.lead_level` | no measured value for an instrumental trance lead; -6 to +1 dB against the rest in the drops (hand-tuned); warn | hand-tuned |
| mix.general.R10 returns | high-pass at least 200 Hz; low-pass 6-12 kHz | [R: reference.md B, EQ map (Reverb returns)] [P, S] |
| mix.general.R11 `mix.width` | -9 to -6 LU side minus mid (the v1 proposal; the engine's trance chain measured -8.6); no trance measurement exists | [R: reference.md "Mastering (industry practice)", For Spectre; J] [H] |
| mix.general.R12 `clarity.crest` | mid-band crest in the drops at least 5 dB (hand-tuned) | [R: LESSONS.md remix pass]; hand-tuned |
| mix.general.R15 hierarchy | in the drops: kick, then lead and bass, then clap, pad, hats | [R: reference.md "Claps in trance" (the kick is the loudest element; the clap a few dB below)] [S] |

## Rules

- **mix.trance.R1** [tool] The clap or snare peaks 6-10 dB under the kick's peaks. *Check:* `mix.clap_level` (new). *Source:* [R: reference.md "Claps in trance", Level (Loopmasters: "a few dB below the kick"; Spectre's practice since session 007 v029; First Light v030 about 10 dB under)]; the owner's verdict on session 007.
- **mix.trance.R2** [tool] Bass, pads and chord buses duck to the kick (a sidechain or a kick-keyed dynamic EQ is routed on each). *Check:* `mix.sidechain_present` (new). *Source:* [R: reference.md "Bass: offbeat and rolling" ("the pump is part of the sound"); A, Sidechain] [S].
- **mix.trance.R3** [tool] At 50-80 Hz the premaster lies between +5 and +9 dB against 1 kHz per third octave, and within ±4 dB of the target there; no EQ cut sits on the kick's fundamental. *Check:* `spectrum.target_dev` (sub region); `mix.eq_extreme`. *Source:* [R: reference.md "What this changes for a trance session"; C (Spectre's first masters were 6 dB short in the kick-and-sub band)] [M].
- **mix.trance.R4** [tool] The low end is mono below 120 Hz. *Check:* `mix.low_end_mono`. *Source:* [R: reference.md J] [S].
- **mix.trance.R5** [guide] Glue a stack on its bus: gentle compression, light saturation, one shared reverb and delay send, the sidechain on the bus, OTT at partial amount. *Source:* [R: reference.md B, Glue] [S].
- **mix.trance.R6** [guide] Clip the kick or drum bus 1-2 dB in the mix: the master then reaches the Main Floor loud-section level with under 1 dB of limiting (a single unclipped kick cost 8-9 dB of clipping for the same move). *Source:* [R: reference.md J, "What the engine's trance chain reaches"] [M].
- **mix.trance.R7** [guide] When the midrange is crowded (eight sources within 10 dB at 400 Hz-2 kHz once), queue Parts before reaching for EQ. *Source:* [R: reference.md B, "How Spectre's two trance tracks are built today"; producer-workflow.md 4].
- **mix.trance.R8** [guide] Check 31 and 40 Hz in the stems before the first trial master. *Source:* [R: LESSONS.md session 013].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: clap level, the pump, the uncarved kick and its band, a mono low end. Free: the rest of the balance and all space. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `mix.clap_level` | per-hit peak of the clap or snare stem against the kick stem's peaks, in the drops | 6-10 dB under; warn (error if the clap peaks above the kick) | reference.md "Claps in trance"; owner verdict | R1 |
| `mix.sidechain_present` | the mix layer routes a kick-keyed duck on tracks or buses with roles `bass`, `pad`, and chord parts | present; warn | reference.md "Bass" [S] | R2 |
| `spectrum.target_dev` | existing; 50-80 Hz against 1 kHz and against the target | +5 to +9 dB; within ±4 dB; warn | reference.md "What this changes" [M] | R3 |
| `mix.eq_extreme` | shared; additionally any cut over 1 dB at the kick's fundamental | warn | reference.md "What this changes" | R3 |
| `mix.low_end_mono` | shared; 120 Hz | 0.9; error | reference.md J | R4 |

## Sources

- [R] reference.md "Mixing and loudness", "Claps in trance", "Modern trance production" A, B, C, J, "What session 007 learned"; docs/LESSONS.md sessions 007, 013, 016; engine/eqmaps.json `trance`.
