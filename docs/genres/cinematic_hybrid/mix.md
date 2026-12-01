# Cinematic hybrid: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Orchestration and balance first; the EQ map's moves are light. The sections below the rules hold the genre's mixing practice, the EQ map, glue and the low-end and top-end facts. Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Target curve | `cinematic_2012` (`default`, `anthem`, `sounddesign`, `pop`), `cinematic_2019` (`newest`), `cinematic_choir` (`choir`), `cinematic_film` (`score`) | [R M1] |
| Weight | +3 to +4 dB at 63-100 Hz over 1 kHz; the top 4-6 dB darker than `rock_2015` at 5-12 kHz | [R M1] |
| Sub band | 20-80 Hz controlled as its own band | [R S5] |
| Mono | below 120 Hz (80 Hz in `score`) | hand-tuned |
| Width | wider than an orchestra: supporting strings, pulses, textures and hybrid percussion panned well beyond their seats. No measurement exists | [R S5] |
| Width (side minus mid) | -12 to -5 LU | hand-tuned from that advice and the 2024 chart top-10 width range |
| Hall return | high-pass 200-300 Hz, low-pass 6-10 kHz. The engine's `hall` defaults to 80 Hz: set it. The hall stays the engine's: the bank's measured responses (a return of type `ir`) hold no concert hall, so `hall_reverb` is rated weak | "The EQ map" below (hand-tuned); docs/MANUAL.md |
| EQ map tolerance | 8 dB | hand-tuned |

## Rules

- **mix.cinematic_hybrid.R1** [tool] The premaster lies within ±4 dB of the strand's target per region. *Check:* `spectrum.target_dev`. *Source:* the curves have narrow middle-half widths (1.4-3.6 dB from 63 Hz to 5 kHz) [R M1]; the limit is the shared hand-tuned one.
- **mix.cinematic_hybrid.R2** [tool] The low end is mono below 120 Hz (80 Hz in `score`). *Check:* `mix.low_end_mono`. *Source:* the sub must not be wide (palette.md "Layer roles"); mono points hand-tuned.
- **mix.cinematic_hybrid.R3** [tool] Every hall and room return has a high-pass at or above 150 Hz and a low-pass. *Check:* `mix.returns_filtered`. *Source:* the EQ map's return row (200-300 Hz, hand-tuned); the check keeps the shared 150 Hz floor.
- **mix.cinematic_hybrid.R4** [tool] The theme is in the audio: the stems that carry the theme sum to between 4.3 LU under and 4.7 LU over the sum of the rest in the sections where it plays (K-weighted, gated), and no stem designed as motor or theme is more than 90% masked. *Checks:* `mix.lead_level` (-4.3 to +4.7 LU), `clarity.masked_share`. *Source:* a past track's motor was not in the audio and its descant sat 5-8 dB under the orchestra, felt more than heard [R M2]; the range is converted from hand-tuned: -6 to +3 LU by the earlier unweighted stem reading, plus the 1.7 LU between the two readings (median over the sections, IQR 0.3-3.0) [R M3]; that track itself reads -16.8 to +3.2, mostly under the range; warn.
- **mix.cinematic_hybrid.R5** [tool] Width lies between -12 and -5 LU. *Check:* `mix.width`. *Source:* as in "Targets"; hand-tuned; warn.
- **mix.cinematic_hybrid.R6** [judge] The ledger holds a per-act stem level table for the roles the earlier steps designed (the motor, each theme carrier, each soloist, the choir), and every one of them lies within 12 dB of the loudest stem of its act, or is named there as deliberately in the background. *Source:* measure per-stem levels after the first full render; balance with gains and section automation, not velocity [R M2]; 12 dB is hand-tuned.
- **mix.cinematic_hybrid.R7** [guide] One hall return for orchestra, choir and soloists; a shorter room for the drums; the hall must not wash the ostinato's attacks. *Source:* [R S5]; "Glue" below.
- **mix.cinematic_hybrid.R8** [guide] Push short strings and brass with a little saturation, not EQ; light compression on percussion and orchestral buses; duck the sub from the big hits. *Source:* [R S6, S5]; the ducking is hand-tuned.
- **mix.cinematic_hybrid.R9** [guide] Keep the low and low-mid warmth of strings, woodwinds and brass: high-pass only where a problem is heard. *Source:* [R S5, S7].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 (`spectrum.target_dev`) | the strand's target, ±4 dB | [R M1] |
| mix.general.R3 (`clarity.lowmid_crowd`) | 6 in the climax ([parts.md](parts.md) R4) | hand-tuned |
| mix.general.R4 (`mix.low_end_mono`) | 120 Hz; 80 Hz in `score` | hand-tuned |
| mix.general.R7 (`mix.lead_level`) | -4.3 to +4.7 LU, on the theme-carrying stems | converted from hand-tuned [R M3] |
| mix.general.R11 (`mix.width`) | -12 to -5 LU | hand-tuned |
| mix.general.R13 (`mix.eq_extreme`) | 6 dB (default); the map's tolerance is 8 dB | hand-tuned |

## Mixing practice

Trailer mixes are wider than an orchestra (maximum impact and scale, not a concert hall: supporting strings, pulses, textures and hybrid percussion panned well beyond their orchestral seats), light compression on percussion and orchestral buses, a conservative limiter and glue on the mix bus, volume automation at the end [R S5]; the low and low-mid energy of strings, woodwinds and brass is their warmth, so high-pass only where a problem is heard [R S5, S7]. The film-score view: orchestra first, mild bus processing.

## The EQ map

Light moves: orchestration and balance first. The points rest on neighbouring genres' maps and on the trailer sources; where no source gives a point it is hand-tuned.

| Role | High-pass | Cut or control | Owns | Source |
|---|---|---|---|---|
| sub | 20-25 Hz | above 100-120 Hz (low-pass) | 30-60 Hz | [R S5] (the 20-80 Hz band controlled with multiband); points hand-tuned |
| low-strings | 30-40 Hz | 200-400 Hz | 60-200 Hz | [R S5] (keep the low-mid warmth); hand-tuned |
| strings | 80-150 Hz (lower when the violins are alone) | 1-4 kHz harshness, lightly | 8-16 kHz air | hand-tuned (a chamber blend high-passes at 200 Hz; lower here because the strings carry the theme in octaves); [R S6] (saturation, not EQ, to push shorts) |
| brass | 60-80 Hz (tuba lower, 30) | 250-500 Hz against drums and celli | 500 Hz-2 kHz (horn body to the trumpet's bite) | [R S5] (separate brass from percussion; slight saturation); [R S17] ranges; points hand-tuned |
| choir | 100-200 Hz | 200-400 Hz, 2.5-3 kHz under a lead | 1-3 kHz, 8-16 kHz | hand-tuned (85-110 Hz for a choir alone, 200-250 under a band) |
| kick / big drums (taiko) | 25-35 Hz | 250-500 Hz box | 50-150 Hz, 2-5 kHz stick | hand-tuned |
| perc (toms, snares) | 60-100 Hz | 300-600 Hz | 1-5 kHz | hand-tuned |
| hits / impacts | 25 Hz | 200-400 Hz | sub and 2-8 kHz transient | hand-tuned |
| lead (folk soloists) | 150-250 Hz | 400-800 Hz | 1.5-4 kHz | hand-tuned |
| pad, synth pulse | 150-300 Hz | 200-500 Hz | 1-3 kHz | hand-tuned |
| return (hall) | 200-300 Hz | 300-600 Hz | (low-pass 6-10 kHz) | hand-tuned |

Disagreement kept: chamber practice high-passes strings at 200 Hz in a blend; trailer practice keeps the low-mid warmth and high-passes only where needed [R S5]. The map takes the lower point for strings because here they double the theme an octave apart; tolerance 8 dB (hand-tuned).

## Glue

Percussion bus with light compression and some saturation; hybrid layers compressed together so stacked percussion and synths hold in place [R S5]; brass bus saturation; one long hall for orchestra and choir (send the theme instruments from the same return so a relay sounds like one room), a shorter room for drums; the sub ducked by the big hits (sidechain, hand-tuned); the master: glue plus heavy limiting for the trailer strands (DR 4-6), mild limiting for `score` (DR 8-12) [R S19].

## Low end and top end

The measured curves put the trailer albums' weight at **+3 to +4 dB at 63-100 Hz** over 1 kHz (big drums, low brass, sub hits), far less than the bass-music genres (about +8) and close to `rock_2015` below 2 kHz (within 2.3 dB); the top is **4-6 dB darker than `rock_2015` at 5-12 kHz** and 5-7 dB brighter than `chamberscore_ref`: the air comes from violins, cymbals and choir, not from synth hiss [R M1]. No published multitrack breakdown of a trailer cue exists.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | shared | ±4 dB against the strand's target; warn | hand-tuned | R1 |
| `mix.low_end_mono` | shared | 0.9 below 120 Hz (80 in `score`); error | hand-tuned | R2 |
| `mix.returns_filtered` | shared | high-pass at least 150 Hz; a low-pass; warn | shared | R3 |
| `mix.lead_level` | shared; theme-carrying stems | -4.3 to +4.7 LU; warn | converted from hand-tuned [R M3] | R4 |
| `clarity.masked_share` | shared | 90% on any stem; error | shared | R4 |
| `mix.width` | shared | -12 to -5 LU; warn | hand-tuned | R5 |
