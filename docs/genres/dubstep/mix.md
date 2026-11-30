# Dubstep: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Loudness-critical: the master reaches its level only if the mix has clipped its groups first. Read [reference.md](reference.md) "Layering and EQ carving" (the EQ map, Glue, low end and top end facts) and "Mastering per subdivision" (how the loudness is reached). The EQ map is `engine/eqmaps.json` `dubstep`.

## Rules

- **mix.dubstep.R1** [tool] The low end is mono below 150 Hz, and the sides carry nothing below 150-180 Hz. *Check:* `mix.low_end_mono`, mono point 150 Hz. *Source:* sides cut at 150-180 Hz (Futureproof); the engine's `mono_below` 150 [R: reference.md "Mid-bass versus sub"]; 0.9 correlation is the shared hand-tuned value.
- **mix.dubstep.R2** [tool] The sub ducks for the kick and the snare: its level falls at least 6 dB on each kick and snare hit in the drops and recovers within 200-400 ms at 140 bpm, or it is chopped around the hits. *Check:* `mix.sub_duck`. *Source:* release about 200-400 ms at 140 (Mixgraph); "sidechained to the kick" (Cymatics), chopped around kick and clap (EDMProd) [R: reference.md "Glue"]; 6 dB hand-tuned.
- **mix.dubstep.R3** [tool] The drum group and the bass group are clipped or saturated on their buses before the master, and the premaster's drop is dense enough for the master: short-term loudness of the loudest drop, measured on the premaster normalised to -1 dBTP, at or above -10 LUFS. *Check:* `mix.premaster_density`. *Source:* "clip first, then a gentle limiter" (Infekt); clipped clap, hat and kick groups (EDMProd); the engine test reached a -6.5 LUFS drop from clipped `drums` and `bass` buses with at most 2.6 dB of limiting [R: reference.md "Configuration"; MANUAL.md "Mastering a loud drop"]; the -10 figure is hand-tuned from that test's PLR (7.1) and needs calibration; warn.
- **mix.dubstep.R4** [tool] Width sits high: below 150 Hz the side is at least 20 dB under the mid; the mid-bass's side energy is confined above 150-180 Hz. *Check:* `mix.width_by_band`. *Source:* widening only well above the sub (iZotope / Skrillex 2011: above 7 kHz; lower "you get phasing"); recorded riddim motifs side against mid above 1 kHz about 0 dB; recorded reese side below 150 Hz -24 dB [R: reference.md "Configuration", Low end; MANUAL.md "Bass music, fitted"]; 20 dB hand-tuned near the measured -24.
- **mix.dubstep.R5** [tool] Transients survive the clipping: in the drop the mid region's crest is at least 5 dB, and the snare stem's crest at least 9 dB. *Check:* `clarity.crest`. *Source:* mid crest 4.5 dB under stacked OTT was heard as a fault [R: LESSONS.md remix pass]; recorded dubstep snares crest 12.2 dB, the fitted preset 10.6 [R: MANUAL.md "Bass music, fitted"]; minimums hand-tuned under those.
- **mix.dubstep.R6** [judge] The hierarchy in the drop is stated and is one of the genre's: kick and snare on top with the bass under them, or the bass leading with the drums cutting through it; in either, the sub is not ranked below any pad, bed or FX. The measured stem loudness does not contradict it. *Source:* the sub's share varies by strand: dominant in deep, under the mid-bass in heavy strands [R: reference.md "Elements, shared or varying", Sub]; mix.general.R15 [R].
- **mix.dubstep.R7** [judge] Loudness is reached in stages and recorded: the ledger lists where clipping or saturation sits (which groups, the master's clipper is not counted) and what each stage takes, and no single stage is stated to take more than the others combined. *Source:* "Loud, dense masters reached by clipping in stages" [R: reference.md "The shared core" 5]; the proportion is hand-tuned.
- **mix.dubstep.R8** [guide] A gain on a track feeding a clipped bus barely moves it (+3 dB moved the drop's bands by 0.3-0.5 dB); use a final `gain` fx at the end of the stack's chain. To lower a section, include the tracks that sit on no bus. *Source:* [R: LESSONS.md session 017].
- **mix.dubstep.R9** [guide] The master's EQ is relative to 1 kHz: thinning the bass's midrange deepens its 50 Hz cut. Set kick and sub against the target in the mix. *Source:* [R: LESSONS.md session 017 revision; "When the bass carries the sub"].
- **mix.dubstep.R10** [guide] Kick: scoop the boxy 300-500 Hz, a little at 1 kHz for click; layers tuned and in phase ("out-of-phase kicks sound thin"). Snare: body at 200 Hz, shelve above it, a clap or china on top with reverb. Bass group through OTT or multiband compression; drums transient-shaped. *Source:* [R: reference.md "Drums"; "Glue" (Futureproof; iZotope / Skrillex; EDMProd)].
- **mix.dubstep.R11** [guide] Returns: cut the low end from the send (high-pass 200-500 Hz), low-pass 6-12 kHz; long tails in the deep strand, short in the heavy ones. *Source:* [R: reference.md "EQ map", return row].

## Rule room

**Fixed 50% / free 50%**, as shared. Fixed: the mono low end, the duck, staged clipping, width high up. Free: the balance inside the stated hierarchy, the space. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target by strand: `dubstep_2015` (default), `dubstep_2018`, `dubstep_riddim`, `dubstep_melodic`, `dubstep_2005`; ±4 dB per region | measured curves, reference.md "Tonal balance" |
| mix.general.R2 | lead = the mid-bass; masked share at most 35% in drops | shared, hand-tuned |
| mix.general.R4 | mono point 150 Hz | Futureproof |
| mix.general.R10 | return high-pass at least 200 Hz | reference.md "EQ map" |
| mix.general.R11 | width: no genre measurement; the shared range (-10.9 to -6 LU side minus mid) as `warn` | MASTERING.md "Stereo width"; hand-tuned for this genre |
| mix.general.R12 | see R5 | |
| mix.general.R13 | 6 dB, except the declared low-pass on the sub and high-pass on mid-bass layers | shared |

## Shared rules, overridden

- mix.general.R7: off. Reason: the lead is the mid-bass, which is also half of the foundation; no measured lead-to-rest range exists for it. The hierarchy is covered by mix.dubstep.R6. Source: none found (searched in v1 research; reference.md "Mastering per subdivision" lists what was not measured).
- mix.general.R6: the "no track exceeds 0 dBFS" clause is measured **after** each bus clipper. Reason: clipping drum and bass groups is the genre's method. Source: reference.md "Glue".

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.low_end_mono` | correlation below the mono point | at least 0.9 below **150 Hz**; error | Futureproof; value hand-tuned | R1 |
| `mix.sub_duck` (new) | sub stem level at kick and snare onsets against its level between them; recovery time | at least 6 dB; recovery 200-400 ms at 140 (scaled by tempo); warn | Mixgraph; depth hand-tuned | R2 |
| `mix.premaster_density` (new) | short-term loudness of the loudest drop on the premaster normalised to -1 dBTP; clip or saturation fx present on the drum and bass buses | at least -10 LUFS; fx present; warn | engine test; hand-tuned | R3 |
| `mix.width_by_band` (new) | side minus mid level below 150 Hz, and per stem for `upper-bass` | at most -20 dB below 150 Hz; warn | fitted references; hand-tuned | R4 |
| `clarity.crest` | mid-region crest in the drop; snare stem crest | at least 5 dB; at least 9 dB; warn | LESSONS.md; fitted references; hand-tuned | R5 |
| `spectrum.target_dev`, `clarity.masked_share`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `mix.width`, `mix.eq_extreme` | as shared, values in the configured table | | | mix.general |
| `mix.lead_level` | off | | no source | (mix.general.R7 off) |
