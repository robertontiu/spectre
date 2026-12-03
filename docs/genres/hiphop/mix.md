# Hip hop: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Source ids resolve in the genre's README. The EQ map is `engine/eqmaps.json` `hiphop`; the starting ranges and the build recipe are below the rules.

## Rules

- **mix.hiphop.R1** [tool] Kick and 808 are separated in the mix: the 808's masked share against the kick is at most 45% in every section where both play. *Check:* `clarity.masked_share`. *Source:* 59% in a past track, no notch or ducking [R M4]; apart in time, frequency and level [R S13]; 45% hand-tuned.
- **mix.hiphop.R2** [tool] The drums lead the balance: in hook sections the kick and the snare or clap stems are each louder (short-term) than every melodic stem; the 808 may equal them. *Check:* `mix.drums_on_top`. *Source:* "Kick and snare are the loudest elements after any vocal; the 808 is felt more than heard; melodic elements sit under the drums" (craft, unsourced).
- **mix.hiphop.R3** [tool] The lead's level: an instrument lead sits -5 to -2 LU against the rest of the mix (kick and 808 included), and never over the kick's peaks. *Check:* `mix.lead_level`. *Source:* converted from a hand-tuned figure (0 to +3 LU against the music without kick and 808, unweighted), which reads 3.7-6.5 LU lower as the check reads it (K-weighted, gated, against everything else), mean -4.9; a measured piano lead read -6.0 to -3.8 in its hooks [R M8].
- **mix.hiphop.R4** [tool] The mix is narrow and the low end mono: correlation at least 0.9 below 120 Hz (150 Hz for `golden`), and side minus mid at or under -8.5 LU. *Checks:* `mix.low_end_mono`, `mix.width`. *Source:* hip-hop/rap is the narrowest genre in the 2024 top-10 set, whose all-genre mean is -8.5 LU [R S9]; vinyl-era mono bass to about 150-200 Hz [R S35]; using the mean as the upper bound is hand-tuned.
- **mix.hiphop.R5** [tool] Everything that is not kick or bass is high-passed at 100 Hz or above. *Check:* `clarity.low_end_owner`. *Source:* [R S14]; craft.
- **mix.hiphop.R6** [judge] The low end is settled in the mix, by named means: the ledger says how kick and 808 are kept apart (tail length, keyed notch, duck, tuning) and that the 30-100 Hz region was read against the target before mastering, with the number. *Source:* "hip-hop masters are dense ... so the low end must be settled in the mix" [R S7]; the remasters sat 7-10 dB over the curve at 40 Hz [R M5].
- **mix.hiphop.R7** [guide] Glue: drums on one bus with light compression and saturation (`clip` 1-2 dB); the melody stack on one bus with a light kick sidechain (depth 0.2-0.3); a short room for drums, a hall for the melody, cut at 300-600 Hz. *Source:* [R S7]; hand-tuned.
- **mix.hiphop.R8** [guide] 808 weight from saturation and its second harmonic, not from EQ; a duplicate 808 distorted and blended is the documented move. *Source:* [R S13, S30].
- **mix.hiphop.R9** [guide] Anger is dry and close; reverb is distance. Loud by clipping the 808 and drum buses, not by the master. *Source:* [R M5; S34].
- **mix.hiphop.R10** [guide] Check in mono and low-passed: the groove should still hit. Check on the phone view: a phone has no 808, so the balance changes most there. *Source:* craft.
- **mix.hiphop.R11** [guide] A lead that sits on the kick and 808 beats is ducked by the limiter with them and its reverb comes up between them, so keep the lead's sends small; make room for it at 300 Hz in the music, not by cutting the 808. *Source:* craft.

## Rule room

**Fixed 50% / free 50%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target by strand: `hiphop_2015` (default), `trap_2015`, `boombap_2010`, `boombap_golden`; ±4 dB per region | [R M1, M2] |
| mix.general.R2 | lead masked share at most 35% | shared, hand-tuned |
| mix.general.R4 | mono point 120 Hz (150 for `golden`) | engine default (hand-tuned); vinyl practice [R S35] |
| mix.general.R7 | see R3 | [R M8] |
| mix.general.R10 | return high-pass at least 200 Hz, low-pass 6-12 kHz | [R S16, S17] |
| mix.general.R11 | see R4 | [R S9] |
| mix.general.R12 | mid crest at least 6 dB in the hook (hand-tuned; 4.5 dB was a fault in the remix pass) | [R M7] |
| mix.general.R15 | the foundation (kick, snare, 808) is on top by design (R2) | craft |

## The EQ map

Starting ranges, not fixed settings: no frequency always works [R S15]; confirm on the actual sounds with the clarity view (`listen --clarity --genre hiphop`). The map is `engine/eqmaps.json` `hiphop`.

| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Kick | 25-30 Hz | 200-500 Hz (boxiness); keep the tail short under an 808 | 50-80 Hz punch, 100-200 Hz knock, 1-5 kHz attack | [R S14, S17] |
| 808 | 20-25 Hz (hand-tuned) | a dynamic notch at the kick's fundamental; 200-400 Hz if it clouds the melody | 30-60 Hz fundamental; harmonics at 100-300 Hz and 700 Hz-1.5 kHz from saturation, not from EQ | [R S13]; ranges hand-tuned |
| Snare | 80-120 Hz | 300-500 Hz boxiness, 400-700 Hz ring, 900 Hz-1.5 kHz papery | 150-250 Hz body, 2-3.5 kHz attack, 8 kHz up air | [R S14] |
| Clap | 120-250 Hz | 400-800 Hz | 1-2 kHz snap, 2-8 kHz | [R S17] |
| Hats, shakers | 500-2,000 Hz | 3-7 kHz harshness | 8-12 kHz | [R S14, S17] |
| Keys, piano, sample | 100-200 Hz (they leave the 808 alone) | 200-500 Hz mud | 2-5 kHz | [R S14, S17]; craft |
| Pads, strings, choir | 150-250 Hz | 200-500 Hz | 1-3 kHz; air above 8 kHz | [R S14, S17] |
| Lead (flute, reed, synth, fiddle) | 200-300 Hz (hand-tuned) | 300-600 Hz; harsh resonances | 1-4 kHz | [R S17] |
| Plucked folk instruments (oud, cobza, kokle, cimbalom) | 100-150 Hz (hand-tuned) | 200-400 Hz | 1.5-2.5 kHz presence, 8-12 kHz air | [R S14], applied by hand |
| Textures (vinyl, rain, tape) | 300-500 Hz (hand-tuned) | everything above about 4-6 kHz unless it is the only "air" | | [R M6] |
| Reverb and delay returns | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | [R S16, S17] |

**Glue:** drums on one bus with light compression and saturation; the melody stack on one bus. Hip-hop masters are dense (about 3.5 dB of limiter gain reduction), so the low end is settled in the mix [R S7].

**Where Spectre stood** [R M4]: in the stems of a late hook the snare alone supplied everything above 2 kHz (no hat, melody or texture within 10 dB of it there); the 808 was 59% masked by the kick (the kick the loudest stem at 60-400 Hz; no notch or ducking separated them); one or two sources per band everywhere. The earlier beats used one `808`, one `kick` and one melody instrument per role in the same way: thin, with the kick and 808 in each other's way.

## How to build it in Spectre

Parameters in [docs/MANUAL.md](../../MANUAL.md) "Production"; the levels are starting points (hand-tuned), set them by ear and by the stack view of `listen --clarity --genre hiphop`. Set `"genre": "hiphop"` so layers get the map's presets (`"eq": "auto"`).
- *Kick*: a `kick`, or a stack of `kicksub` (tuned to the key's root, 50-60 Hz, `tail` 0.06-0.09 so it stops before the 808 speaks) and `kickclick` (`tone` 2500-4000, role `kick`, `"eq": {"hp": 1500, "cut_db": 0, "own_db": 0}`); a `drums` bus with `clip` (1-2 dB).
- *808 as a stack*: `{"role": "808", "layers": [{"name": "body", "inst": {"type": "808", "decay": 1.2, "tone": 0, "glide_ms": 60}, "role": "808"}, {"name": "harm", "inst": {"type": "sub", "shape": "triangle", "harmonics": 1.0, "drive": 0.6, "glide_ms": 60}, "octave": 1, "role": "808", "eq": {"hp": 110, "cut_db": 0, "own_db": 0}, "fx": [{"type": "lpf", "hz": 1500, "slope": 12}], "gain_db": -4}], "fx": [{"type": "dyneq", "hz": <the kick's tune>, "q": 1.5, "depth_db": -8, "key": "kick", "release_ms": 90}, {"type": "mseq", "side_hpf": 120}]}`: the sine owns 30-60 Hz, the octave layer puts its harmonics where phones hear them [R S13], the keyed notch clears the kick's fundamental only when the kick hits.
- *Snare and clap*: one stack, the clap a few ms early (craft): `{"layers": [{"name": "snare", "inst": {"type": "snare"}, "role": "snare"}, {"name": "clap", "inst": {"type": "handclap"}, "role": "clap", "offset_ms": -6, "gain_db": -3, "width": 0.4}]}`.
- *Hats*: `metalhat` (tonal, so a brighter target is met without hiss), role `hats` with `"eq": "auto"`, and `"humanize": {"ms": 3, "beta": 1.0, "vel": 0.05}` instead of `humanize_ms` (correlated drift).
- *Melody or sample*: the main instrument plus what it lacks, as layers of one stack: an octave double (`"octave": 1`, role `support`, 6-10 dB down), a pad body (`polysynth`, role `pad`, `"notes": "all"`), everything kept above 100-200 Hz with the role presets so the 808 owns the low end; a `music` bus with a light kick sidechain (depth 0.2-0.3).
- *Spaces*: `mix.returns` with a short `room` for drums and a `hall` for the melody, cut at 300-600 Hz.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.masked_share` | 808 against kick; lead | at most 45%; lead at most 35%; warn | measured cases; hand-tuned | R1 |
| `mix.drums_on_top` (new) | short-term loudness of kick and snare or clap stems against each melodic stem in hooks | each at or above; warn | craft | R2 |
| `mix.lead_level` | lead against the rest, kick and 808 included | -5 to -2 LU; warn | [R M8]; converted from hand-tuned | R3 |
| `mix.low_end_mono` | correlation below the mono point | at least 0.9 below 120 Hz (150 `golden`); error | hand-tuned; vinyl practice [R S35] | R4 |
| `mix.width` | side minus mid | at most -8.5 LU; warn | [R S9]; bound hand-tuned | R4 |
| `clarity.low_end_owner` | non-low-end stems below 100 Hz | 12 dB down; warn | craft | R5 |
| `spectrum.target_dev`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `clarity.crest`, `mix.eq_extreme` | as shared, values in the configured table | | | mix.general |
