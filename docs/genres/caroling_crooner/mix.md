# caroling_crooner: Mix

Genre config for [docs/steps/mix.md](../../steps/mix.md). Read that doc whole first. The mix of this record is built from the lead outward and keeps what a live session has: one shared space, the players' own dynamics, very little compression.

## How the reference mixes are built

From the one engineer's account of a crooner session that was opened [V: Humberto Gatica in Sound On Sound, "Inside Track: Michael Bublé"]:
- **Order.** "The first thing I do when I begin a mix is work on the vocal." Then the rhythm section, then "balancing the horns and saxophones, and the bones, and the strings", then reverbs and delays, then each group against the others.
- **Compression.** "A little bit" on the vocal; "the bass, the guitars and the piano a bit"; none on the brass ("the brass has to breathe"); "You don't hear what I do and compression is not needed"; "People, particularly when working in Pro Tools, put masses of compression on."
- **Space.** The room itself (a microphone "up at the balcony" and two more ambient pairs) plus "some outboard reverb from the live chambers at Capitol".
- **Placement.** The horns as they sat in the room: trombones left, saxes right, trumpets centre.
- **Session.** "Everything was recorded live, there were no overdubs"; "There was no click."

This is one engineer on one modern session. The mid-century records were made differently (mono or early stereo, a few microphones, the orchestra in one room with the singer) [R: docs/genres/caroling/reference/strands-and-masters.md]; strand `classic` narrows the image and darkens the top instead of copying that chain.

## The EQ map

`engine/eqmaps.json` holds it as the `caroling_crooner` map (tolerance 9 dB, the acoustic genres' value). The rhythm section, the lead and the return are the jazz research's rows; the bells, the brass and the wordless chorus are the caroling research's rows. A string section has **no sourced row** and gets no EQ check.

| Role | High-pass | Cut | Owns | Source |
|---|---|---|---|---|
| lead (instrument) / vocal | 100-140 Hz | 200-400 Hz (box) | 1-4 kHz; a voice also 7-10 kHz | White, SOS 2019, via docs/JAZZ.md [R] |
| bass (upright) | 35-40 Hz | 300-400 Hz; a dip near 2 kHz | 50-200 Hz; 800 Hz-1.5 kHz | Senior, SOS 2008; White 2019 [R] |
| kick (feathered) | 40 Hz | around 100 Hz if it booms against the bass | 60-80 Hz, soft | Senior 2008 [R]; bands hand-tuned |
| snare (brushes) | 100 Hz | 300-500 Hz | 150-250 Hz; 2-5 kHz | Senior 2008 [R]; hand-tuned |
| cymbals, hats | 150-200 Hz | around 175 Hz | 3-12 kHz | Senior 2008 [R] |
| guitar (archtop) | 75-100 Hz | above 2.6-5 kHz rolled off | 200 Hz-2 kHz | White 2019 [R] |
| keys (piano) | 60-80 Hz | 200-400 Hz under the lead | 500 Hz-4 kHz | iZotope via docs/JAZZ.md [R]; hand-tuned |
| bells (celesta, glockenspiel, chimes) | 300-500 Hz | 3-5 kHz if they bite | | iZotope EQ cheat sheet; Rossing, via docs/CAROLING.md [R] |
| brass | 150 Hz | 500-800 Hz | | via docs/CAROLING.md [R] |
| choir (wordless) | 100-250 Hz | 200-400 Hz; 500 Hz-1.2 kHz; 5-8 kHz | 2-5 kHz | via docs/CAROLING.md [R] |
| return | 200 Hz | 300-500 Hz; low-pass 4.8-8 kHz | n/a | Senior 2008; White 2019 [R] |

**Low end and top end.** The upright is the only low source; the kick never a sub. Mono below 80 Hz. The modern records measure full at 63-100 Hz (the revival curve is +1 to -0.5 dB there re 1 kHz) and open on top (-12.5 dB at 8 kHz); the classic reissues are lean (-6 to -9 dB at 63-80 Hz) and rolled off (-16 dB at 8 kHz, -33.5 at 16 kHz) [R: reference.md "Tonal balance"].

**The default mode sits a little darker than the target.** The target curve was measured on sung records. The instrumental records of the same sound and years (1991-2015) measure 2 to 3 dB lower from 2.5 to 10 kHz; the whole instrumental set 1 to 3 dB lower from 3 kHz up [R: reference.md "Tonal balance"]. The likely cause is the voice itself (sibilance and the presence a vocal is given) [I]. A premaster that is 2-3 dB under the target there, in `instrument` mode, is reported and not chased with a shelf.

## Glue

No sidechain, no pumping. A bus compressor at most 2:1 with a few dB on the loudest passages; per source: the lead 3:1-4:1 with up to about 4 dB, the bass 2:1-4:1 with about 3 dB, the drums light, the brass none [R: docs/JAZZ.md "Glue", "Mixing" (Senior; White); V: Gatica].

## Space

- **One shared room** that every instrument sends a little to; the return high-passed at 200 Hz [R: docs/JAZZ.md].
- **A chamber or plate for the lead**: longer and brighter than the room, with a pre-delay (the swing combo's voice plate: 2.8 s, 50 ms pre-delay [R: White via docs/JAZZ.md]). In `voice` mode keep the voice out of early reflections and send it only to the reverb [R: docs/MANUAL.md, via docs/genres/jazz_swing_combo/mix.md].
- The strings and the wordless chorus may sit deeper in the room than the rhythm section: they are the back of the picture [I].
- A room return is masked by its own source at any sane level; that reading is not a fault [R: sessions 026, 027 of the swing combo].

## Stereo (audience view)

Lead centre. Bass and drums centre (the brushes slightly off). Comper to one side, 30-40%. Strings spread wide, high strings left, low strings right; brass as in the session above (trombones left, trumpets centre); the celesta and the glockenspiel off-centre, opposite the comper; sleigh bells near the drums [V: Gatica for the horns; the rest hand-tuned]. **Strand `classic`:** narrow everything to about a third of these positions, or to mono, before the master [R: reference.md, "mono or early stereo"; hand-tuned amount].

## Levels

- A voice sits about +1 to +3 dB over the accompaniment (records: Gerdes & Siedenburg 2023, via docs/voice/GENERAL.md) [R]. An instrument lead is given the same place, up to +4 [hand-tuned]; as `mix.lead_level` reads it (K-weighted, gated), +2.7 to +5.7 LU (converted from hand-tuned: +1.7 LU between the two readings on instrument leads over the swing combo, sessions 022-028 [M, 2026-12-01]).
- The comper 6-10 dB under the lead [R: docs/JAZZ.md, hand-tuned there]. Pads under the comper while the lead sounds; fills at the comper's level or just over it [I].
- The handover's carrier comes up to within about 2 dB of where the lead was [I; hand-tuned].
- The seasonal colours are heard, not loud: a celesta note should be as present as a brush tap, not as the lead [I].
- The brush tap must not be the loudest thing in a section [R: session 022 of the swing combo].

## Rules

- **mix.caroling_crooner.R1** [tool] There is no sidechain ducking between instruments, and the mix bus compressor's ratio is at most 2:1 with at most 4 dB of gain reduction. *Check:* `mix.bus_comp`. *Source:* Gatica [V]; Senior, White via docs/JAZZ.md [R].
- **mix.caroling_crooner.R2** [tool] The mix has one shared room and at most one more space; every return is high-passed at 200 Hz or above. *Checks:* `mix.space_count`, `mix.returns_filtered`. *Source:* Gatica [V]; Senior, White [R].
- **mix.caroling_crooner.R3** [tool] The noise bed is under the lead in every section: the sweep at least 12 dB under the lead by stem level, and the brush tap never the loudest stem of a section. *Check:* `clarity.noise_bed`. *Source:* sessions 022, 023 of the swing combo [R].
- **mix.caroling_crooner.R4** [tool] The lead instrument is +2.7 to +5.7 LU over the sum of the rest in the sections it carries (K-weighted, gated). *Check:* `mix.lead_level`. *Source:* Gerdes & Siedenburg 2023 for a voice (+1 to +3) [R], applied to an instrument with a hand-tuned upper edge (+4); converted from hand-tuned to the K-weighted reading (+1.7 LU on sessions 022-028) [M]; the check warns.
- **mix.caroling_crooner.R5** [tool] The kick is not a low-end source: below 100 Hz the kick stem is at least 6 dB under the bass stem. *Check:* `clarity.low_end_owner`. *Source:* docs/JAZZ.md [R]; hand-tuned.
- **mix.caroling_crooner.R6** [tool] No single peak carries the premaster: the highest bar peak is at most 3 dB over the 95th percentile of bar peaks. *Check:* `mix.peak_outlier`. *Source:* sessions 023, 027 of the swing combo [R]; hand-tuned.
- **mix.caroling_crooner.R7** [tool] Dynamics on single sources stay light: no track compressor exceeds 4:1 or 4 dB of gain reduction. *Check:* `mix.track_comp`. *Source:* Gatica [V]; Senior, White [R].
- **mix.caroling_crooner.R8** [judge] The curve is not bought with noise or air: where the premaster is under the target at 2.5-12.5 kHz, the ledger records it (the static guard's cost, or the instrument lead's darker top), and no mix move opens the guard's filters, raises a noise stem or the sleigh bells, or adds a high shelf to the mix bus to close the gap. *Source:* docs/v2/control-run1-analysis.md 6 [R]; reference.md "Tonal balance" [R].
- **mix.caroling_crooner.R9** [judge] In strand `classic` the ledger states how the image was narrowed (pans, or a mono sum) and the width reading that resulted. Passes for the default strand. *Source:* reference.md [R]; the amount is hand-tuned.
- **mix.caroling_crooner.R10** [guide] Mix from the lead outward: the lead, then the rhythm section, then the brass and woodwinds, then the strings, then the spaces. *Source:* Gatica [V].
- **mix.caroling_crooner.R11** [guide] If a section's level is wrong, ask Parts or Performance to play it differently first. *Source:* session 027 of the swing combo [R].
- **mix.caroling_crooner.R12** [guide] Leave the brass and the strings uncompressed: "the brass has to breathe". *Source:* Gatica [V].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the glue's limits, the spaces, the lead's place, the low end's owner, the noise bed. Free: every balance below the lead, the stage plot, the EQ moves inside the map.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| mix.general.R1 | target `caroling_crooner` (strand `classic`: `caroling_crooner_classic`); ±4 dB per region; regions under 40 Hz not counted; in `instrument` mode a deficit of up to 3 dB at 2.5-10 kHz is reported, not failed | reference.md [R] |
| mix.general.R2 | lead masked share at most 35% (default); the room return and the brush sweep are left out of the "any stem over 90%" test | the swing combo's sessions [R] |
| mix.general.R3 | core roles as in [palette.md](palette.md); low-mid crowd limit 5 | [parts.md](parts.md) |
| mix.general.R4 | mono below 80 Hz; correlation at least 0.9 | docs/JAZZ.md [R]; hand-tuned |
| mix.general.R7 | as R4 of this file | above |
| mix.general.R10 | return high-pass at least 200 Hz | Senior; White [R] |
| mix.general.R11 | side minus mid between -16 and -8 LU; `warn`. No catalogue figure exists (AcousticBrainz has no stereo data); strand `classic` is expected below the range and says so in the ledger | hand-tuned |

## Ledger block, additions

- **Decisions:** the balance order; the spaces and who sends to which; the stage plot; for `classic`, how the image was narrowed.
- **Locked:** nothing new.
- **Open items:** arrangement problems sent back (a fill under the lead, a pad in the lead's octave); the top-end deficit and its cause.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.bus_comp` | sidechains; the bus compressor's ratio and gain reduction | none; 2:1; 4 dB; error | Gatica; Senior; White | R1 |
| `mix.space_count` | reverb returns | at most 2; warn | Gatica | R2 |
| `mix.returns_filtered` | return high-pass | at least 200 Hz; warn | Senior; White | R2 |
| `clarity.noise_bed` | sweep under the lead; the tap never the loudest stem | 12 dB; error | sessions 022, 023 | R3 |
| `mix.lead_level` | lead against the rest (K-weighted, gated) | +2.7 to +5.7 LU; warn | converted from hand-tuned (Gerdes & Siedenburg's voice figure applied; sessions 022-028) | R4 |
| `clarity.low_end_owner` | kick against bass below 100 Hz | 6 dB; warn | docs/JAZZ.md; hand-tuned | R5 |
| `mix.peak_outlier` | highest bar peak over the 95th percentile | at most 3 dB; warn | sessions 023, 027 | R6 |
| `mix.track_comp` | track compressors | at most 4:1, 4 dB; warn | Senior; White | R7 |
| `spectrum.target_dev`, `clarity.masked_share`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.low_end_mono`, `mix.mono_fold`, `mix.headroom`, `mix.section_contour`, `mix.width`, `clarity.crest`, `mix.eq_extreme`, `phone.top_end`, `ring.tone`, `performance.loudness_span` | as shared, with the values of "configured" | from 40 Hz; mono below 80 Hz; width -16 to -8 LU | shared; above | shared R1-R13, R17 |

## Sources

- [V] Sound On Sound, "Inside Track: Michael Bublé 'You're Nobody Till Somebody Loves You'" (URL and date in [reference.md](reference.md) "Sources").
- [R] docs/JAZZ.md "Layer roles and the EQ map", "Glue", "Mixing"; docs/CAROLING.md "Layering and EQ carving"; docs/genres/jazz_swing_combo/mix.md; docs/genres/caroling/reference/strands-and-masters.md; docs/voice/GENERAL.md; reference.md "Tonal balance"; docs/v2/control-run1-analysis.md 6.
