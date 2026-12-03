# Dubstep: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Loudness-critical: the master reaches its level only if the mix has clipped its groups first. The EQ map is `engine/eqmaps.json` `dubstep`.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## The EQ map and the glue

| Role | High-pass | Cut or control | Owns | Source |
|---|---|---|---|---|
| kick | 25-30 Hz | 300-500 Hz | 45-80 Hz, 100-200 Hz, 1-5 kHz | [R S7] |
| sub | 20-25 Hz | above 100-150 Hz (low-pass) | 30-80 Hz | [R S6, S7] |
| upper-bass (mid-bass) | 90-150 Hz | 200-300 Hz narrowly against kick and snare | 300 Hz-3 kHz | [R S6] |
| snare | 100-150 Hz | 300-700 Hz | 180-250 Hz, 2-5 kHz, 8-12 kHz | [R S6] |
| clap | 150-250 Hz | 400-800 Hz | 1-8 kHz | [R S6] |
| hats | 500-2000 Hz | 3-6 kHz | 8-14 kHz | [R S7] |
| pad, choir, strings | 200-300 Hz | 200-500 Hz | 1-3 kHz, 8-16 kHz | [R S1] |
| lead, pluck | 200-300 Hz | 300-600 Hz | 1-4 kHz | hand-tuned (no genre source) |
| return | 200-500 Hz | 300-600 Hz | (low-pass 6-12 kHz) | [R S7] |

The ranges are starting points. One source high-passes the mid-bass at 100 Hz, another cuts only its sides at 150-180 Hz; both hold together (mid below 100 Hz is the sub's, 100-180 Hz is mono mid-bass) [R S6, S7; I].

**Glue** [R S6, S7]: drum groups (claps, hats, kick) clipped; the bass group through OTT or multiband compression and saturation; the sub sidechained to the kick (and snare) with a release of about 200-400 ms at 140, or chopped around the hits; transient shaping on drums; a clipper rather than a hard limiter on the master. Reverb and delay are composition in the UK strands, short and controlled in the heavy ones.

**Low end and top end** [R S6, S7]: kick fundamental 45-60 Hz; sub 40-60 Hz, mono; the snare's body at 200 Hz; the top comes from metallic mid-bass harmonics, screeches and hats (tonal content), not hiss; widening only above about 7 kHz.

## Rules

- **mix.dubstep.R1** [tool] The low end is mono below 150 Hz, and the sides carry nothing below 150-180 Hz. *Check:* `mix.low_end_mono`, mono point 150 Hz. *Source:* sides cut at 150-180 Hz; the engine's `mono_below` 150 [R S7]; 0.9 correlation is the shared hand-tuned value.
- **mix.dubstep.R2** [tool] The sub ducks for the kick and the snare: its level falls at least 6 dB on each kick and snare hit in the drops and recovers within 200-400 ms at 140 bpm, or it is chopped around the hits. *Check:* `mix.sub_duck`. *Source:* release about 200-400 ms at 140, sidechained to the kick or chopped around kick and clap [R S7, S6]; 6 dB hand-tuned.
- **mix.dubstep.R3** [tool] The drum group and the bass group are clipped or saturated on their buses before the master, and the premaster's drop is dense enough for the master: short-term loudness of the loudest drop, measured on the premaster normalised to -1 dBTP, at or above -10 LUFS. *Check:* `mix.premaster_density`. *Source:* clip first, then a gentle limiter; clipped clap, hat and kick groups; the engine test reached a -6.5 LUFS drop from clipped `drums` and `bass` buses with at most 2.6 dB of limiting [R S6, S9]; the -10 figure is hand-tuned from that test's PLR (7.1) and needs calibration; warn.
- **mix.dubstep.R4** [tool] Width sits high: below 150 Hz the side is at least 20 dB under the mid; the mid-bass's side energy is confined above 150-180 Hz. *Check:* `mix.width_by_band`. *Source:* widening only well above the sub (above 7 kHz in one source, phasing lower down); recorded riddim motifs side against mid above 1 kHz about 0 dB; recorded reese side below 150 Hz -24 dB [R S7, S9]; 20 dB hand-tuned near the measured -24.
- **mix.dubstep.R5** [tool] Transients survive the clipping: in the drop the mid region's crest is at least 5 dB, and the snare stem's crest at least 9 dB. *Check:* `clarity.crest`. *Source:* mid crest 4.5 dB under stacked OTT was heard as a fault [R S11]; recorded dubstep snares crest 12.2 dB, the fitted preset 10.6 [R S9]; minimums hand-tuned under those.
- **mix.dubstep.R6** [judge] The hierarchy in the drop is stated and is one of the genre's: kick and snare on top with the bass under them, or the bass leading with the drums cutting through it; in either, the sub is not ranked below any pad, bed or FX. The measured stem loudness does not contradict it. *Source:* the sub's share varies by strand: dominant in deep, under the mid-bass in heavy strands [R S3]; mix.general.R15 [R].
- **mix.dubstep.R7** [judge] Loudness is reached in stages and recorded: the ledger lists where clipping or saturation sits (which groups, the master's clipper is not counted) and what each stage takes, and no single stage is stated to take more than the others combined. *Source:* loud, dense masters reached by clipping in stages [R S3, S7]; the proportion is hand-tuned.
- **mix.dubstep.R8** [guide] A gain on a track feeding a clipped bus barely moves it (+3 dB moved the drop's bands by 0.3-0.5 dB); use a final `gain` fx at the end of the stack's chain. To lower a section, include the tracks that sit on no bus. *Source:* [R S11].
- **mix.dubstep.R9** [guide] The master's EQ is relative to 1 kHz: thinning the bass's midrange deepens its 50 Hz cut. Set kick and sub against the target in the mix. *Source:* [R S11].
- **mix.dubstep.R10** [guide] Kick: scoop the boxy 300-500 Hz, a little at 1 kHz for click; layers tuned and in phase (out-of-phase kicks sound thin). Snare: body at 200 Hz, shelve above it, a clap or china on top with reverb. Bass group through OTT or multiband compression; drums transient-shaped. *Source:* [R S6, S7, S3].
- **mix.dubstep.R11** [guide] Returns: cut the low end from the send (high-pass 200-500 Hz), low-pass 6-12 kHz; long tails in the deep strand, short in the heavy ones. *Source:* [R S7].

## Rule room

**Fixed 50% / free 50%**, as shared. Fixed: the mono low end, the duck, staged clipping, width high up. Free: the balance inside the stated hierarchy, the space. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target by strand: `dubstep_2015` (default), `dubstep_2018`, `dubstep_riddim`, `dubstep_melodic`, `dubstep_2005`; ±4 dB per region | [R S2]; the readings in [master.md](master.md) |
| mix.general.R2 | lead = the mid-bass; masked share at most 35% in drops | shared, hand-tuned |
| mix.general.R4 | mono point 150 Hz | [R S7] |
| mix.general.R10 | return high-pass at least 200 Hz | [R S7] (the EQ map above) |
| mix.general.R11 | width: no genre measurement; the shared range (-10.9 to -6 LU side minus mid) as `warn` | shared ([docs/steps/mix.md](../../steps/mix.md)); hand-tuned for this genre |
| mix.general.R12 | see R5 | |
| mix.general.R13 | 6 dB, except the declared low-pass on the sub and high-pass on mid-bass layers | shared |

## Shared rules, overridden

- mix.general.R7: off. Reason: the lead is the mid-bass, which is also half of the foundation; no measured lead-to-rest range exists for it. The hierarchy is covered by mix.dubstep.R6. Source: none found (true peak, PLR, LRA and width have no genre measurement, [R S2]).
- mix.general.R6: the "no track exceeds 0 dBFS" clause is measured **after** each bus clipper. Reason: clipping drum and bass groups is the genre's method. Source: [R S6, S7] (Glue above).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.low_end_mono` | correlation below the mono point | at least 0.9 below **150 Hz**; error | [R S7]; value hand-tuned | R1 |
| `mix.sub_duck` (new) | sub stem level at kick and snare onsets against its level between them; recovery time | at least 6 dB; recovery 200-400 ms at 140 (scaled by tempo); warn | [R S7]; depth hand-tuned | R2 |
| `mix.premaster_density` (new) | short-term loudness of the loudest drop on the premaster normalised to -1 dBTP; clip or saturation fx present on the drum and bass buses | at least -10 LUFS; fx present; warn | [R S9]; hand-tuned | R3 |
| `mix.width_by_band` (new) | side minus mid level below 150 Hz, and per stem for `upper-bass` | at most -20 dB below 150 Hz; warn | [R S9]; hand-tuned | R4 |
| `clarity.crest` | mid-region crest in the drop; snare stem crest | at least 5 dB; at least 9 dB; warn | [R S11, S9]; hand-tuned | R5 |
| `spectrum.target_dev`, `clarity.masked_share`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `mix.width`, `mix.eq_extreme` | as shared, values in the configured table | | | mix.general |
| `mix.lead_level` | off | | no source | (mix.general.R7 off) |
