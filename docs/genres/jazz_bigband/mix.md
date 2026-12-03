# jazz_bigband: Mix

Genre config for [docs/steps/mix.md](../../steps/mix.md). Read that doc whole first. A big-band mix is balanced by the arrangement: who plays, how many, in which register (mix.general.R23). The mix places the sections in one room and keeps the chart's dynamics.

**Honest limit.** The repository's sourced jazz mixing knowledge comes from two Sound On Sound combo mixes and an [V S76] article [R S3]. No big-band mixing source was opened for this config, and no big-band track of ours exists. The rhythm-section rows below are carried from the combo; the horn rows are hand-tuned starting values and are marked so.

## The EQ map

| Role | High-pass | Cut | Owns | Source |
|---|---|---|---|---|
| upright bass | 35-40 Hz | -1 to -2 dB at 300-400 Hz, a dip near 2 kHz | 60-200 Hz (body resonance about 60-70 Hz), 800 Hz-1.5 kHz | [V S49]; [R S50]|
| kick (jazz 18") | 40 Hz | a notch around 100 Hz if it booms against the bass | 60-80 Hz (soft), the beater 2-4 kHz quietly | [R S49]; bands hand-tuned |
| snare (brushes / sticks) | 100 Hz | 300-500 Hz | 150-250 Hz, 2-5 kHz | [R S49]; hand-tuned |
| ride, hi-hat, crash | 150-200 Hz | around 175 Hz; a gentle shelf from 2.5 kHz if harsh | 3-12 kHz | [R S49]|
| archtop guitar | 75-100 Hz | over 2.6 kHz rolled off; 200-300 Hz if boomy | 200 Hz-2 kHz | [R S50]|
| piano | 60-80 Hz | 200-400 Hz under the horns | 500 Hz-4 kHz | [R S51]; hand-tuned |
| trumpets | 150-200 Hz | 2.5-4 kHz only if harsh at the high point | 800 Hz-6 kHz | hand-tuned; unsourced |
| trombones, bass trombone | 60-80 Hz | 200-400 Hz if the low mids crowd | 150 Hz-2.5 kHz | hand-tuned; unsourced |
| saxes | 80-120 Hz (baritone 55-60 Hz) | 300-500 Hz if boxy | 200 Hz-4 kHz | hand-tuned; unsourced |
| reverb return | 200 Hz | -2 dB at 4.8 kHz | n/a | [V S49]; [R S50]|

What the measured curve says about the horns [R S3]: against the combo curve, big-band and Christmas records have 2 dB less at 80-100 Hz, 1 dB more at 400-800 Hz and 2-3.5 dB more at 3-6 kHz. The horns fill the mids and the presence region; the bass is relatively smaller.

## Glue, space, stereo, levels

- **Glue:** no sidechain, no pumping. Bus compression is light but more than a combo's: the measured records are 2 dB louder and less dynamic (dynamic complexity 5.2 against 6.1; Bublé's records 4.1-4.7), and the sourced note for this strand is "more bus compression and a limiter" [R S1]. Start from the combo's sourced practice (1.1-2:1, 2-4 dB on peaks) [V S77, S78] and go to at most 3:1 [hand-tuned]. Section buses (saxes, trumpets, trombones) each get gentle glue so a section is one instrument [I].
- **Space:** one shared room, larger than a combo's; every instrument sends to it; the return high-passed at 200 Hz [R S3]. A voice gets its own plate and stays out of the early reflections [R].
- **Stereo:** the sections are the width. A common stage plot puts saxes, trombones and trumpets in rows with the rhythm section to one side; on record the sections are spread left to right [B S37; not opened]. Lead chairs "are seated in the middle of their sections" [V S5], so each section is panned around its lead. Bass and kick centre; drums overheads narrowed. Pans are free.
- **Levels:** a featured lead or voice about +1 to +3 dB over the band in the theme [R S53]; as `mix.lead_level` reads an instrument lead (K-weighted, gated), +2.7 to +4.7 LU [R S54]. Under a solo the backgrounds are well under the soloist: at least 6 dB by stem [hand-tuned, from the combo's 6-10 dB comp margin]. In the shout the band is the lead.
- **Dynamics are played.** Section loudness comes from the sections' velocities and from who plays; the mix's level budget is ±3 dB, counted as track gain plus section automation [R S16].
- **The noise bed:** brush sweep, tap and hat foot stay under the band as in the combo [R S17].

## Rules

- **mix.jazz_bigband.R1** [tool] No sidechain ducking between instruments; the mix bus compressor's ratio is at most 3:1 with at most 4 dB of gain reduction. *Check:* `mix.bus_comp`. *Source:* [V S49]; [R S50]; the 3:1 for this genre is hand-tuned from "more bus compression"
- **mix.jazz_bigband.R2** [tool] One shared room that every instrument except a voice sends to, at most one more space, every return high-passed at 200 Hz or above. *Checks:* `mix.space_count`, `mix.returns_filtered`. *Source:* [V S49]; [R S50]
- **mix.jazz_bigband.R3** [tool] Each horn section is one instrument in level: within a concerted passage no chair's stem is more than 4 dB over its section's lead chair. *Check:* `mix.section_balance`. *Source:* [V S12]; the 4 dB is hand-tuned.
- **mix.jazz_bigband.R4** [tool] Under a solo or a featured lead, the sum of the horn backgrounds is at least 6 dB under the soloist's stem; a voice or featured lead in the theme is 1 to 3 dB over the sum of the rest (an instrument lead +2.7 to +4.7 LU as the check reads it, converted from hand-tuned). *Check:* `mix.solo_backgrounds` (the soloist), `mix.lead_level` (the lead in the theme). *Source:* Mossman; [V S13]; [R S55]; the 6 dB is hand-tuned.
- **mix.jazz_bigband.R5** [tool] The level budget holds: track gain change plus section automation differs by at most 3 dB from the mix's starting balance (the first render since Mix began whose gains differ from the layers before mix, or the render or gains `mix.marks.start_balance` names; every track reaches Mix at the gains earlier steps left, usually 0 dB, so the first balance itself is not counted), unless the ledger names the track, the section and a measurement. *Check:* `mix.level_budget`. *Source:* [R S16]
- **mix.jazz_bigband.R6** [tool] The noise bed is under the band: the sweep at least 12 dB under the loudest pitched stem of its section, and no noise stem the loudest above 3 kHz in more than 30% of frames. *Check:* `clarity.noise_bed`. *Source:* [R S17]; untested here.
- **mix.jazz_bigband.R7** [tool] No single peak carries the premaster: the highest bar peak is at most 4 dB over the 95th percentile of bar peaks. *Check:* `mix.peak_outlier`. *Source:* [R S17]; raised to 4 dB because ensemble figures are meant to stand out [I]; hand-tuned.
- **mix.jazz_bigband.R8** [judge] A balance problem between sections is sent back to the arrangement before it is equalised: for each `clarity.lowmid_crowd` warning or masked horn section, the ledger records a Parts request (a register, a doubling, a chair laying out) or says why a mix move was the smaller change. *Source:* [R S40]; mix.general.R14.
- **mix.jazz_bigband.R9** [guide] Mix the sections first as three instruments, then the band. *Source:* [I].
- **mix.jazz_bigband.R10** [guide] Let the horns own 400 Hz-6 kHz and keep the guitar and piano small; in a tutti they are felt, not heard. *Source:* [R S3]; [I].
- **mix.jazz_bigband.R11** [guide] Do not brighten the brass to reach the curve; the trumpets at the high point supply it. *Source:* [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the target, the lead's and soloist's margins, the level budget, one room, the noise bed. Free: the balance inside the budget, pans, EQ, the room.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| mix.general.R1 | target `jazz_bigband`; ±4 dB per region; counted from 40 Hz up (see [master.md](master.md)) | [R S3]; [I] for the 40 Hz |
| mix.general.R2 | lead or soloist masked share at most 35%; the room return and the brush sweep are left out of the 90% test; chairs inside a concerted section are measured as the section's bus | [R S36]; [I] |
| mix.general.R3 | low-mid crowd limit 8 in tutti and shout, 4 elsewhere (as [parts.md](parts.md)) | hand-tuned; untested |
| mix.general.R4 | mono below 80 Hz; correlation at least 0.9 | [R S56; hand-tuned]|
| mix.general.R10 | return high-pass at least 200 Hz | [V S49]; [V S78] |
| mix.general.R11 | side minus mid between -14 and -6 LU; `warn` | [R S57]; [R S58]; hand-tuned |
| mix.general.R12 | `clarity.crest`: mid-region crest at least 5 dB in the peak sections; warn | [I S101; hand-tuned]: no big band track measured yet, so the combo's measured floor stands in (a dense tutti is not expected to read higher than a combo); 4.5 dB was heard as a fault. Replace with the first big band track's reading |

## Ledger block, additions

- **Decisions:** the stage plot; section bus settings; the room; each use of the level budget.
- **Open items:** balance requests to Parts; ear questions for the owner, with times.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.bus_comp` | sidechains; bus ratio and gain reduction | none; at most 3:1; at most 4 dB; error | [R S3]; hand-tuned | R1 |
| `mix.space_count`, `mix.returns_filtered` | returns; sends; return filters | at most 2; high-pass at least 200 Hz; warn | [R S3]| R2 |
| `mix.section_balance` (new) | per concerted passage: each chair's stem level against its lead chair's | at most 4 dB over; warn | hand-tuned | R3 |
| `mix.solo_backgrounds` | soloist stem against the sum of the other horn stems, per solo section | at least 6 dB; warn | hand-tuned | R4 |
| `mix.lead_level` | the lead instrument against the rest | +2.7 to +4.7 LU; warn | [R S17; converted from hand-tuned (the +1 to +3 dB voice figure applied]| R4 |
| `mix.level_budget` | track gain plus section automation against the mix's starting balance | at most 3 dB unless named; error | [R S16]| R5 |
| `clarity.noise_bed` | as in [palette.md](palette.md), per section | 12 dB; 30%; warn (untested here) | [R S36]| R6 |
| `mix.peak_outlier` | highest bar peak against the 95th percentile | at most 4 dB over; warn | [R S36]; hand-tuned | R7 |
| `spectrum.target_dev`, `clarity.masked_share`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.low_end_mono`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.width`, `clarity.crest`, `mix.eq_extreme`, `performance.loudness_span` | as shared, with the values above | see above | shared | shared R1-R13, R17 |
