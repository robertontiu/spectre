# Fanfare: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Measurements: [reference.md](reference.md) section 4. **No source on mixing a village brass band was read**: what this file fixes comes from the catalogue measurements and the shared rules; everything else is marked [I] and left as guidance. The EQ map engine/eqmaps.json `fanfare` is borrowed and hand-tuned (the `joc` map plus the `caroling` brass row; README "Open issues" 4): `clarity`'s role checks and `eq: auto` read it as a starting point, not as a source.

## What the records measure [R: reference.md section 4]

| Quantity | The band's own albums (77 tracks, 1998-2016) | Reading |
|---|---|---|
| Tonal balance | curve `fanfare_band`: flat within 1 dB from 160 Hz to 1.25 kHz; +2 dB at 80-100 Hz; -8.5 at 50 Hz and -17 at 40 Hz; -5 at 4 kHz, -11.5 at 8 kHz, -18.5 at 12.5 kHz | a low end made by tubas and one big drum, with nothing under 50 Hz; a bright top for an acoustic band |
| Against the string taraf (`joc_taraf`) | 3-5.5 dB brighter from 3 kHz up; 0.5-3 dB lighter at 100-630 Hz | brass and reeds, less body |
| Against the amplified urban band (`ro_fusion`) | 3.5-7 dB darker from 5 kHz up; 6.5 dB and more lighter at 63 Hz and below | no kit, no bass guitar, no electronics |
| Spread between tracks | 2-3 dB at 400 Hz-2 kHz; 5-8 dB from 3 kHz up | the top end varies widely between records: read deviations there loosely |
| Est. loudness | -12.2 LUFS (middle half -13.7 to -11.2) | |
| Dynamic complexity | 3.2 (middle half 2.7 to 4.0) | as steady as a pop master: a loud, even band |

Width, true peak, LRA and PLR are not measured (AcousticBrainz has none of them).

## Rules

- **mix.fanfare.R1** [tool] The premaster's spectrum is held against `fanfare_band`: region deviations within the shared limit from 40 Hz up. *Check:* `spectrum.target_dev`. *Source:* the measured curve [R: reference.md section 4]; the 40 Hz floor because the curve below it rests on the smoothness term (about ±3 dB).
- **mix.fanfare.R2** [tool] The low end belongs to the tubas and the big drum: below 150 Hz no other stem carries energy within 12 dB of them. *Check:* `clarity.low_end_owner`. *Source:* palette.fanfare.R2; the measured low end [R].
- **mix.fanfare.R3** [guide] Do not darken the band to make it "sit": a top end 3-5.5 dB above the taraf's is the instrument family, and the curve already says how much. *Source:* reference.md section 4, finding 3 [R].
- **mix.fanfare.R4** [guide] Do not build a sub: the curve is 8.5 dB down at 50 Hz and 17 at 40. A tuba's and a drum's weight is at 63-100 Hz. High-pass the horns and reeds, not the tubas. *Source:* the curve [R].
- **mix.fanfare.R5** [guide] One short room for the whole band, the lead a little nearer than the sections; no long tail. *Source:* [I]; palette.fanfare.R6.
- **mix.fanfare.R6** [guide] Light bus compression is in character: the records are steady (dynamic complexity 3.2), and one village record is described as "rather compressed". Keep the drum's attack. *Source:* reference.md section 4 [R]; [V: SL31].
- **mix.fanfare.R7** [guide] Place the sections as a band stands: the lead and the reeds near the centre, trumpets and horns to the sides, tubas and drum in the centre. *Source:* [I].
- **mix.fanfare.R8** [guide] A masked afterbeat horn is an arrangement fact (its octave, its length), not an EQ job: send it back to Parts (mix.general.R14). *Source:* shared rule; [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the target curve, the low-end owners, mono below 120 Hz, headroom. Free: the balance inside the hierarchy, the room, the placement.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target `fanfare_band` (engine genre `fanfare`); regions under 40 Hz not counted | measured; curve uncertainty |
| mix.general.R2 | the lead's masked share at most 35% (shared); doublings of the lead by other horns raise it by construction: name them in the ledger (mix.general.R14 then does not send them back) | shared; parts.fanfare.R3 |
| mix.general.R3 | core roles `lead`, `brass`, `bass`, `kick` | [palette.md](palette.md) |
| mix.general.R4 | mono below 120 Hz | carried over from the joc settings; hand-tuned (no scene-specific source) |
| mix.general.R7 | the lead's level: no genre range set (unmeasured); the shared check reports only | hand-tuned gap |
| mix.general.R10 | returns high-passed at 150 Hz or above (shared) | shared |
| mix.general.R11 | side minus mid between -16 and -8 LU | hand-tuned (no width data) |

## Ledger block, additions

- **Decisions:** the hierarchy (lead, the tune's doublings, afterbeat horns, tubas, drum); the room; the placement.
- **Open items:** arrangement problems sent back to Parts.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | premaster against `fanfare_band`, per region | shared limit; from 40 Hz; warn | measured curve | R1; mix.general.R1 |
| `clarity.low_end_owner` | energy below 150 Hz per stem | low roles `bass`, `kick`; warn | measured curve; hand-tuned | R2 |
| `mix.low_end_mono` | correlation below the mono point | 120 Hz; error | hand-tuned | mix.general.R4 |
| `mix.width` | side minus mid | -16 to -8 LU; warn | hand-tuned | mix.general.R11 |
| `clarity.masked_share`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `mix.lead_level`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `clarity.crest`, `mix.eq_extreme`, `performance.loudness_span` | as shared | shared | shared | mix.general |

## Sources

[R] reference.md section 4 (catalogue measurements); engine/targets.json (`fanfare_band`, `joc_taraf`, `ro_fusion`); engine/genres.json (`fanfare`). [V] SL31.
