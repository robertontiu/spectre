# Cinematic hybrid: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Orchestration and balance first; the EQ map's moves are light. The carried sections below hold the genre's mixing practice, the EQ map, glue and the low-end and top-end facts.

## Targets

| Item | Value | Source |
|---|---|---|
| Target curve | `cinematic_2012` (`default`, `anthem`, `sounddesign`, `pop`), `cinematic_2019` (`newest`), `cinematic_choir` (`choir`), `cinematic_film` (`score`) | measured [R: master.md] |
| Weight | +3 to +4 dB at 63-100 Hz over 1 kHz; the top 4-6 dB darker than `rock_2015` at 5-12 kHz | measured [R: below] |
| Sub band | 20-80 Hz controlled as its own band | epicomposer 2026 [R: reference.md "Configuration"] |
| Mono | below 120 Hz (80 Hz in `score`) | hand-tuned [R: master.md] |
| Width | wider than an orchestra: supporting strings, pulses, textures and hybrid percussion panned well beyond their seats. No measurement exists | epicomposer 2026 [R: below] |
| Width (side minus mid) | -12 to -5 LU | hand-tuned from that advice and the 2024 top-10 range (MASTERING.md "Stereo width") |
| Hall return | high-pass 200-300 Hz, low-pass 6-10 kHz. The engine's `hall` defaults to 80 Hz: set it. The hall stays the engine's: the bank's measured responses (a return of type `ir`) hold no concert hall, so `hall_reverb` is rated weak (librarian, 2026-12-01) | EQ map [R: below]; MANUAL.md |
| EQ map tolerance | 8 dB | hand-tuned [R: below] |

## Rules

- **mix.cinematic_hybrid.R1** [tool] The premaster lies within ±4 dB of the strand's target per region. *Check:* `spectrum.target_dev`. *Source:* the curves have narrow middle-half widths (1.4-3.6 dB from 63 Hz to 5 kHz) [R: reference.md "Catalogue measurements"]; the limit is the shared hand-tuned one.
- **mix.cinematic_hybrid.R2** [tool] The low end is mono below 120 Hz (80 Hz in `score`). *Check:* `mix.low_end_mono`. *Source:* the sub must not "be wide" [R: palette.md "Layer roles"]; mono points hand-tuned [R: master.md].
- **mix.cinematic_hybrid.R3** [tool] Every hall and room return has a high-pass at or above 150 Hz and a low-pass. *Check:* `mix.returns_filtered`. *Source:* EQ map, return row (200-300 Hz) [R: below]; the check keeps the shared 150 Hz floor.
- **mix.cinematic_hybrid.R4** [tool] The theme is in the audio: the stems that carry the theme sum to between 4.3 LU under and 4.7 LU over the sum of the rest in the sections where it plays (K-weighted, gated), and no stem designed as motor or theme is more than 90% masked. *Checks:* `mix.lead_level` (-4.3 to +4.7 LU), `clarity.masked_share`. *Source:* session 018: the motor was not in the audio and the descant sat 5-8 dB under the orchestra, "felt more than heard" [R: LESSONS.md]; the range is converted from hand-tuned: -6 to +3 LU by the earlier unweighted stem reading, plus the 1.7 LU between the two readings on the published session 018 (median over its sections, IQR 0.3-3.0) [M, 2026-12-01]; 018 itself reads -16.8 to +3.2, mostly under the range; warn.
- **mix.cinematic_hybrid.R5** [tool] Width lies between -12 and -5 LU. *Check:* `mix.width`. *Source:* as in "Targets"; hand-tuned; warn.
- **mix.cinematic_hybrid.R6** [judge] The ledger holds a per-act stem level table for the roles the earlier steps designed (the motor, each theme carrier, each soloist, the choir), and every one of them lies within 12 dB of the loudest stem of its act, or is named there as deliberately in the background. *Source:* "Measure per-stem levels after the first full render ... balance with gains and section automation, not velocity" [R: LESSONS.md session 018]; 12 dB is hand-tuned.
- **mix.cinematic_hybrid.R7** [guide] One hall return for orchestra, choir and soloists; a shorter room for the drums; the hall must not wash the ostinato's attacks. *Source:* [R: below, "Glue"; palette.md "Layer roles"].
- **mix.cinematic_hybrid.R8** [guide] Push short strings and brass with a little saturation, not EQ; light compression on percussion and orchestral buses; duck the sub from the big hits. *Source:* Output (Townley); epicomposer 2026 [R: below]; the ducking is hand-tuned there.
- **mix.cinematic_hybrid.R9** [guide] Keep the low and low-mid warmth of strings, woodwinds and brass: high-pass only where a problem is heard. *Source:* [R: below].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 (`spectrum.target_dev`) | the strand's target, ±4 dB | [R] |
| mix.general.R3 (`clarity.lowmid_crowd`) | 6 in the climax ([parts.md](parts.md) R4) | hand-tuned |
| mix.general.R4 (`mix.low_end_mono`) | 120 Hz; 80 Hz in `score` | hand-tuned |
| mix.general.R7 (`mix.lead_level`) | -4.3 to +4.7 LU, on the theme-carrying stems | converted from hand-tuned (session 018) |
| mix.general.R11 (`mix.width`) | -12 to -5 LU | hand-tuned |
| mix.general.R13 (`mix.eq_extreme`) | 6 dB (default); the map's tolerance is 8 dB | [R] |

## Carried from v1: mixing

**Mixing** [S]: trailer mixes are wider than an orchestra ("not about recreating the experience of a concert hall ... about maximum impact and scale": supporting strings, pulses, textures and hybrid percussion panned well beyond their orchestral seats), light compression on percussion and orchestral buses, a conservative limiter and glue on the mix bus, volume automation at the end (epicomposer 2026); low and low-mid energy of strings, woodwinds and brass is their warmth, so high-pass only where a problem is heard (same source and the search summary of [Thinkspace](https://thinkspace.ac.uk/?p=137203)). The film-score mixer's view (orchestra first, mild bus processing) is in docs/CHAMBER_SCORE.md.

## Carried from v1: EQ map, glue, low end and top end

**EQ map** (proposed `cinematic` entry for engine/eqmaps.json; light moves, orchestration and balance first, as for chamber score; cross-checks noted):
| Role | High-pass | Cut or control | Owns | Source / cross-check |
|---|---|---|---|---|
| sub | 20-25 Hz | above 100-120 Hz (low-pass) | 30-60 Hz | dubstep map (sine sub); epicomposer (20-80 Hz band controlled with multiband) |
| low-strings | 30-40 Hz | 200-400 Hz | 60-200 Hz | chamberscore map (hp 40-100, cut 200-500); epicomposer (keep low-mid warmth) [H between them] |
| strings | 80-150 Hz (lower when the violins are alone) | 1-4 kHz harshness, lightly | 8-16 kHz air | chamberscore map (hp 200 for a chamber blend; lower here because the strings carry the theme in octaves) [H]; Output / Townley (saturation, not EQ, to push shorts) |
| brass | 60-80 Hz (tuba lower, 30) | 250-500 Hz against drums and celli | 500 Hz-2 kHz (horn body to the trumpet's bite) | epicomposer (separate brass from percussion; slight saturation) [S]; ranges [S]; points [H] |
| choir | 100-200 Hz | 200-400 Hz, 2.5-3 kHz under a lead | 1-3 kHz, 8-16 kHz | the former docs/voice/MIXING.md "Choir" (hpf 85-110 for a choir alone, 200-250 under a band; in git history) |
| kick / big drums (taiko) | 25-35 Hz | 250-500 Hz box | 50-150 Hz, 2-5 kHz stick | hip-hop and dubstep maps (kick); taiko values [H] |
| perc (toms, snares) | 60-100 Hz | 300-600 Hz | 1-5 kHz | dubstep/hip-hop snare rows; [H] |
| hits / impacts | 25 Hz | 200-400 Hz | sub and 2-8 kHz transient | [H] |
| lead (folk soloists) | 150-250 Hz | 400-800 Hz | 1.5-4 kHz | chamberscore lead row; trance lead row |
| pad, synth pulse | 150-300 Hz | 200-500 Hz | 1-3 kHz | trance and dubstep maps |
| return (hall) | 200-300 Hz | 300-600 Hz | (low-pass 6-10 kHz) | chamberscore and dubstep return rows |
Disagreement kept: chamber-score practice high-passes strings at 200 Hz in a blend; trailer practice keeps the low-mid warmth and high-passes only where needed (epicomposer). The map takes the lower point for strings because in this genre they double the theme an octave apart; tolerance 8 dB [H].

**Glue** [S, H]: percussion bus with light compression and some saturation (epicomposer); hybrid layers compressed together so stacked percussion and synths "hold in place" (epicomposer); brass bus saturation; one long hall for orchestra and choir (send the theme instruments from the same return so the relay sounds like one room), a shorter room for drums; the sub ducked by the big hits (sidechain) [H]; the master: glue plus heavy limiting for the trailer strands (DR4-6), mild limiting for the score strand (DR8-12).

**Low end and top end** (item 5) [M, S]: the measured curves put the trailer albums' weight at **+3 to +4 dB at 63-100 Hz** over 1 kHz (big drums, low brass, sub hits), far less than the bass-music genres (`dubstep_2015` +8) and close to `rock_2015` below 2 kHz (within 2.3 dB); the top is **4-6 dB darker than `rock_2015` at 5-12 kHz** and 5-7 dB brighter than `chamberscore_ref`: the air comes from violins, cymbals and choir, not from synth hiss.

**Census of a reference arrangement** (item 8): no published multitrack breakdown of a trailer cue was found. **Remix table** (item 9): no earlier Spectre track is in this genre; session 015 (chamber score) is a neighbour whose idiom treated "trailer-hybrid" as a contrast; nothing in it changes.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | shared | ±4 dB against the strand's target; warn | hand-tuned | R1 |
| `mix.low_end_mono` | shared | 0.9 below 120 Hz (80 in `score`); error | hand-tuned | R2 |
| `mix.returns_filtered` | shared | high-pass at least 150 Hz; a low-pass; warn | [R] | R3 |
| `mix.lead_level` | shared; theme-carrying stems | -4.3 to +4.7 LU; warn | converted from hand-tuned (session 018) | R4 |
| `clarity.masked_share` | shared | 90% on any stem; error | PRODUCTION.md | R4 |
| `mix.width` | shared | -12 to -5 LU; warn | hand-tuned | R5 |
