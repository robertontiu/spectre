# Psytrance: Mix

Genre config for step 10 (Mix). Read the shared doc [docs/steps/mix.md](../../steps/mix.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Much of the mixing is done during production; the final steps after the arrangement are mono compatibility, a correlation meter, reference tracks and level peaks [V S1]. In v2 the Loop step's rough balance carries the first part; this step does the second.

## EQ map

The kick, bass, lead and FX rows are psytrance's own (palette.md has the same table with sources and what each supplies):

| Role | High-pass | Cut / control | Owns |
|---|---|---|---|
| kick | 20-30 Hz | 200-600 Hz just after the transient | 45-80 Hz, 2-5 kHz |
| bass | 18-30 Hz (a phase trim, not a cut) | 250-400 Hz | 40-120 Hz, 0.7-2 kHz |
| lead, acid | 150-250 Hz | 250-400 Hz | 1-4 kHz |
| fx | 150-300 Hz | | 2-12 kHz |
| pad, atmosphere | about 210 Hz | 316 Hz | |
| hats, ride, perc | 300-500 Hz | | 6-16 kHz |

[S S1, S10]; hand-tuned. The upper roles follow a practitioner's electronic EQ map [S S10]:

| Role (upper roles) | High-pass | Cut / control | Emphasise |
|---|---|---|---|
| Pads | 150-300 Hz | 200-500 Hz | 1-3 kHz, 8-12 kHz |
| Vocal textures | 80-120 Hz | 200-400 Hz, 5-9 kHz sibilance | 2-5 kHz, 10-15 kHz |
| Clap / snare | 120-200 Hz | 400-800 Hz | 2-8 kHz |
| Hi-hats | 500-2,000 Hz | 5-8 kHz harshness | 8-14 kHz |
| Risers / FX | 150-400 Hz | competing resonances | by purpose |
| Reverb returns | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz |

## Glue

Drums on a bus with a clipper [S S10]; kick and bass are the loudest elements and stay mono below about 120 Hz; check the mix in mono now and then and with a correlation meter, and lower the side of a sound where the trouble comes from [S S1]. Hand-tuned: Long sends (reverb, delay) are high-passed and ducked by the kick.

## Low end and top end facts

[M/S S1, S7]: kick fundamental 45-60 Hz tuned to the root (F#1 46.2, G1 49.0, A1 55.0 Hz; psy keys commonly sit there, hand-tuned); the bass's fundamental is the same root an octave or two above, its sub between the kicks. The catalogue measures psytrance with **+3.5 to +5 dB more at 40-125 Hz than trance** (both 2015-2021) and the same top [M S7]; the top is hats, acid and FX, not boosted noise.

Club practice holds here too: a clipper before the limiter in stages of 1-2 dB, mono under about 120 Hz, DJ playback with nothing normalised [S S10].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| mix.general.R1 `spectrum.target_dev` | against `psytrance_2015` (`progressive`: `psytrance_prog`); ±4 dB per region; 40-63 Hz within -2 to +3 dB | [M S7, S3]; limits hand-tuned from the first engine check |
| mix.general.R4 mono point | 120 Hz | [S S1, S10]; hand-tuned |
| mix.general.R7 `mix.lead_level` | no measured value; the loudest lead voice -10 to -3 dB against the rest in the drops (hand-tuned); warn | hand-tuned |
| mix.general.R10 returns | high-pass at least 200 Hz, a low-pass, and a duck keyed by the kick on long sends | [S S1, S10]; hand-tuned |
| mix.general.R11 width | no psy measurement; the shared pop reference is reported, warn only | [R S7, S3] |
| mix.general.R15 hierarchy | the foundation leads: kick and bass are the two loudest elements | [S S1, S10] |

## Rules

- **mix.psytrance.R1** [tool] Kick and bass are the two loudest stems in the drive and drop sections. *Check:* `mix.foundation_leads`. *Source:* [S S1, S10].
- **mix.psytrance.R2** [tool] Their summed sub is on the target before mastering: at 40-63 Hz the premaster is within -2 to +3 dB of the strand's target. *Check:* `spectrum.target_dev` (40-63 Hz). *Source:* [M S7, S3, S8, S10].
- **mix.psytrance.R3** [tool] The low end is mono below 120 Hz and the mix survives a mono fold. *Check:* `mix.low_end_mono`; `mix.mono_fold`. *Source:* [R S1, S10]; [V S1].
- **mix.psytrance.R4** [tool] The bass is not sidechained to make room for the kick (their notes do not overlap); a duck on the bass, if any, is fast and on the sub only. Pads, long FX and long returns are ducked by the kick. *Check:* `mix.sidechain_present` (configured: required on `pad` and long returns; on `bass` at most a sub-band duck). *Source:* [S S2, S4].
- **mix.psytrance.R5** [guide] When a sound causes trouble in mono, lower its side, do not narrow the whole mix. *Source:* [S S1, S10].
- **mix.psytrance.R6** [guide] Elements overlap as little as possible; carve by EQ after roles and decay tails have done what they can. *Source:* [V S1].
- **mix.psytrance.R7** [guide] Clip the drum bus in the mix so the master's limiter only catches peaks. *Source:* [S/M S1, S10].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: kick and bass lead, the sub on the target, a mono low end, no pump on the bass. Free: the conversation's balance and all space. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `mix.foundation_leads` | the two loudest stems per drive and drop section | `kick` and `bass`; warn | [S S1, S10] | R1 |
| `spectrum.target_dev` | existing; 40-63 Hz on the premaster | -2 to +3 dB; error | [M S7, S3]; window hand-tuned | R2 |
| `mix.low_end_mono` | shared; 120 Hz | 0.9; error | [R S1, S10] | R3 |
| `mix.mono_fold` | shared | 3 LU; 2 dB; warn | hand-tuned | R3 |
| `mix.sidechain_present` | kick-keyed ducks in the mix layer by role | present on `pad` and long returns; on `bass` none or sub-band only; warn | [S S2, S4] | R4 |
