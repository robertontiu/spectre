# Pop rock: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). The EQ map is `engine/eqmaps.json` `rock`. Source ids resolve in the genre's README.

## The EQ map

Starting points per source, not settings [R S14, S15, S24]; a cut you cannot hear a reason for is not made.

| Source | High-pass | Cut | Emphasise |
|---|---|---|---|
| Kick | 30-40 Hz | 200-500 Hz (box) | 60-80 Hz weight, 100-200 Hz knock, 1-5 kHz beater |
| Snare | 80 Hz | 300-500 Hz, 400-700 Hz, 0.9-1.5 kHz (ring) | 150-250 Hz body, 2-3.5 kHz crack, 8 kHz and up wires |
| Toms | 50-60 Hz | 250-600 Hz | 60-120 Hz, 0.8-1.5 kHz attack |
| Cymbals, hats | 150 Hz and up (hats 300-500) | about 4 kHz (hats 3-7 kHz) harshness | 8-12 kHz air |
| Bass | 30-40 Hz | 300-500 Hz | 40-120 Hz, 0.8-1 kHz definition |
| Driven guitars | 100 Hz | 200-300 Hz mud, 3-6 kHz fizz | 300 Hz-1.5 kHz body (the engine's `eguitar` is thin at 100-300 Hz: cut there only on a guitar that has it) |
| Clean, acoustic guitars | 70-100 Hz | 200-400 Hz | 1.5-2.5 kHz, 8-12 kHz |
| Piano | 60 Hz (100-200 in a full band) | 200-500 Hz | 2-5 kHz |
| Organ, pads | 150-250 Hz | 200-500 Hz | 1-3 kHz |
| Returns | 200-500 Hz | 300-600 Hz | low-pass 6-12 kHz |

## Rules

- **mix.pop_rock.R1** [tool] The lead instrument sits inside the band: its loudness against the rest is **-3 to +1 LU** in choruses and -4 to +2 LU in verses; for a solo-artist strand (`altpop`, `ballad`) -1 to +2 LU in every section. No study measures a lead guitar's level, so the range is the measured lead-vocal figures, as practitioners treat a lead guitar that carries the melody exactly like a lead vocal [R S22]. *Check:* `mix.lead_level` (BS.1770 gated loudness of the render's K-weighted envelopes). *Source:* on 62 pop and rock multitracks, plain BS.1770, the voice sits -3.6 LU under the whole mix (SD 1.3), which is -1.1 LU against the rest, -3.2 to +1.6 within one SD [R S11]; rock leads 0.2 dB over the accompaniment, pop 2.7, solo artists 1.5-3.5 higher, A-weighted [R S10]; A-weighting reads a lead 2.4-3.1 dB higher against the band than K in Spectre's choruses, so rock is about -2.8 LU here [R M6]; a published Spectre band track reads -0.4 to +0.1 LU in its choruses and -3.7 to -1.4 in its verses [R M6]. The verse range has no source of its own: its floor is that track's verses, its top the +1 SD of [R S11]. A solo render's own wav is not a lead stem: the quick master's `sat` adds about 3.6 dB to a quiet signal (a lead read -0.8 to +0.2 LU that way where the stem was -3.9 to -2.6) [R M7].
- **mix.pop_rock.R2** [tool] The stage: kick, snare, bass and lead within ±0.1 of centre; the rhythm-guitar pair at ±0.7 or wider; overall width (side minus mid) -11 to -7 LU. *Checks:* `mix.stage`, `mix.width`. *Source:* kick, snare, bass and lead centred, double-tracked guitars hard left and right (craft; [R S27, S30]); width -11 to -7 LU around the chart mean of -8.5 LU, alternative in the middle of the genres [R S8].
- **mix.pop_rock.R3** [tool] The guitars make room for the lead: the guitar bus carries a cut of 1.5-4 dB around 1-2.6 kHz while the lead plays, and the lead's masked share in choruses is at most 35%. *Checks:* `mix.lead_slot`, `clarity.masked_share`. *Source:* 2.5 dB out of the guitars at 2.5 kHz [R M5]; some 1k or 2k out of the guitars or keyboards [R S20]; the lead's 35% is the shared hand-tuned value. `--clarity` sums to mono and reads stems before buses, so hard-panned guitars read as masked: read the bus [R M4].
- **mix.pop_rock.R4** [tool] The lead is not wetter than its band by much. The lead is compared with the band first: a lead no wetter than its band passes (mix.general.R16). Where the lead is wetter, or the brief asks for distance (record it as `marks.lead_distance` in the mix layer, the brief's words), its returns sit 12-15 dB under its dry signal in the peak section and no more than 10 dB wetter than the band's own wet-to-dry ratio. The check measures, not estimates: two window renders of the peak section, one with only the lead's sends and one with only the band's, K-weighted gated loudness of dry against returns. The same range holds for a voice and an instrument lead. *Check:* `mix.wet_dry`. *Source:* a lead 14 dB wetter than its band was heard as reverb a bit too loud; send 0.16-0.20 gave 12.5-14.5 dB under the dry voice; the band's reverb sat 20-23 dB under [R M6]; for any source, every mix whose reverb sat at -9 LU or more against the dry mix was heard as too reverberant and -14 LU was preferred [R S13]; the check reads a published sung lead 13.8 dB under, so K-weighting needs no conversion [R M6]; the 10 dB bound is hand-tuned from those figures.
  *Note:* This range bounds a lead that has a reverb of its own; it is not a target and not a space concept. Settle mix.general.R16 first: the lead's sends stay at or under those of the sources the concept puts behind it unless the brief's own words ask for distance, and the ledger's space line gives the lead's and the band's wet-to-dry figures side by side. A lead left drier than this range for that reason goes under Open items with both figures.
- **mix.pop_rock.R5** [tool] The low mids hold the body without a crowd: the premaster's 100-500 Hz region is within +3 dB of the target, and at most 4 sources lie within 10 dB at 150-400 Hz. *Checks:* `spectrum.target_dev`, `clarity.lowmid_crowd`. *Source:* add 150-270 Hz body to guitars and bass plus a low organ floor until the master asks under +3 dB at 100-500 Hz [R M4]; Spectre's masters were 1.5-3 dB heavy at 97-510 Hz against the 2015-21 target [R M8]; five sources in one published chorus [R M5].
- **mix.pop_rock.R6** [judge] The mix keeps the song's dynamics and says how: the ledger lists the level of the bass and of the band bus per section where they are automated, and no bus compressor or limiter is set so that a verse measures louder than the chorus after it. *Source:* keep the verse-to-chorus contrast, do not crush it (craft); dynamic inversions, where limiting makes verses louder than choruses [R S7]; automate the bass down in sparse sections [R M4].
- **mix.pop_rock.R7** [judge] Every band member has a slot: the ledger gives each of the pair, the bass, the keys and the lead a register band and a position, and no member is more than 90% masked in the last chorus without a queued request to Parts. *Source:* the lead carved well while what is under it has no slots of its own; an organ 98% masked, in effect absent [R M5]; mix.general.R14.
  *Retro (031-crawl-out, P3):* "Every band member" is every track that sounds in the song, not only the four kinds named: a third guitar or a second keyboard gets its own band and position, and the kit one line for its pieces' positions (their bands are the table's above). Keep it to one ledger line of `track band position` entries, as set or as measured on the stems.
- **mix.pop_rock.R8** [guide] General moves: a 70 Hz, 12 dB/octave high-pass on most sources except kick and bass; decide which of two clashing sources matters, a small boost on it and a small cut on the other; a keyed dynamic EQ in place of broadband ducking. *Source:* [R S15].
- **mix.pop_rock.R9** [guide] Guitars and bass fight at 100-300 Hz: the bass gets the bottom, the guitars 300 Hz-3 kHz. Kick and bass lock in time. *Source:* craft, unsourced.
- **mix.pop_rock.R10** [tool] Glue: the kit on one bus (`comp` 2:1, a little `sat`, `clip` 1 dB) with one shared room return; both guitars on one bus with a little compression (2:1, 2-3 dB); light mix-bus compression (2:1, 1-2 dB) is the rock norm. No bus compressor goes past 2:1 or takes more than 3 dB, except a drum-only bus: up to 4:1 moving up to 5 dB. *Check:* `mix.bus_compression`. *Source:* bus glue as the rock norm [R S15, S16]; 4:1 and 2:1 drum compression moving 4-5 dB [R S27]. The 3 dB ceiling is the top of the guitar bus's 2-3 dB; the mix bus's 1-2 dB is reported, not judged, since the engine's mix-bus glue is the master's.
- **mix.pop_rock.R11** [guide] A mix order that worked: tame the kick's head by amount, then add 150-270 Hz body, then automate the bass down in sparse sections, then the lead's slot and ring. *Source:* [R M4].
- **mix.pop_rock.R12** [guide] Density instead of level for the lead: saturation after the compressor, a little more in the last chorus; a quiet wide double; space from a plate-length reverb (1.15-1.4 s), pre-delay 60-80 ms, and a slap of about 100 ms without feedback in place of more reverb. *Source:* [R S20, S21, S22].
- **mix.pop_rock.R13** [guide] Tape and grit as period colour: saturation on drums and lead for the 2020s; `tape` on the mix for the analogue strand; dry and hard for the 2000s. *Source:* [R S7, S29, S30, S31].
- **mix.pop_rock.R14** [guide] Engine notes: a `chorus` fx on a lead costs about 2.7 dB; body EQ on `ebass` raises its RMS about 8 dB; `sat` after a high shelf on the snare brings the wire fizz back; a 3 ms compressor kills the snare's crack. *Source:* [R M3, M4].
- **mix.pop_rock.R15** [tool] The lead stands in front of the kit: in every section it plays, the lead is at least 3 LU over the drums (the kit bus, after its glue). With R1 this places the drums behind the lead and the lead inside the band. A fail is fixed first on the kit bus (its level, then its clip and saturation, which raise its density), then on the lead within R1. *Check:* `mix.front_back`. *Source:* in 64 mixes of 8 songs the lead vocal sat -2.65 ± 1.52 LU and the drums' sum about -9.1 LU against the mix, so about 6.4 LU over the drums; 3 LU is that mean less about two of the vocal's SD, rounded down [R S12]. Measured on sung leads; for an instrument lead it is [I]. A Spectre track at -1.1 to +1.5 LU drew a listener's request for the percussion further back [R M7].
- **mix.pop_rock.R16** [tool] One room for the band, the lead included: the kit, the guitars and the keys share one room return (the kit's room of R10), the lead feeds it with a small send beside its plate and slap, and the returns together sit -20 to -9 LU under the dry mix (about -14 LU desirable). The plate stays plate-length, 1.15-1.4 s (R12); a longer plate on the lead alone is a second space. *Check:* `mix.shared_space`. *Source:* relative reverb loudness [R S13]; a shared send reconnects tracks [R S16]; one room for the kit, depth from pre-delay and high cut [R S17]; a Spectre track with returns at -28.5 LU and the lead in a plate (T30 1.9 s), slap and throw but not in the room was heard as different acoustic spaces [R M7].
- **mix.pop_rock.R17** [tool] Distorted guitars do not fold: every guitar amp and drive stage stays at or under -10 dB ANMR. A fail is fixed by less drive or less input level into the amp, and brightness after the amp, not before. *Check:* `mix.aliasing`. *Source:* [R S18]; power chords through a `cleanguitar` amp at drive 3.0 read -6.8 dB ANMR (triads at drive 2.2 -11.8, a lead chain -31.7, a kit bus -23.4) [R M7].
- **mix.pop_rock.R18** [guide] A distorted third is rough by itself: distortion adds intermodulation products between the notes of a chord, and for a major or minor third these fall off the harmony, which is one reason rock plays fifths and octaves under heavy gain and saves the third for a clean or lightly driven part. *Source:* [B S19], existence and thesis only; not measured here.

## Rule room

**Fixed 50% / free 50%**, as shared (tested there).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target by strand: `rock_2015` (default), `rock_punk`, `rock_altpop`; ±4 dB per region, and R5's +3 dB at 100-500 Hz; the target deviation and the trial master's EQ limits counted from 50 Hz: refitting rock_2015 from its catalogue with the unreliable under-32 Hz Bark band left out moves its 31.5 and 40 Hz by 7.3 and 4.2 dB on the lossless files (8.6 and 5.0 on all 442), more than the EQ's +4 dB boost; 50 Hz moves 1.4 dB. Bands under it at the limit are reported, not counted (master.md) | [R M1, M8, M9] |
| mix.general.R4 | mono point 120 Hz | engine default (hand-tuned); no measurement separates the strands |
| mix.general.R7 | see R1 | [R S10] |
| mix.general.R10 | return high-pass at least 200 Hz, low-pass 6-12 kHz | [R S14] |
| mix.general.R11 | -11 to -7 LU | [R S8] |
| mix.general.R12 | mid crest at least 6 dB in the chorus | hand-tuned (4.5 dB was heard as a fault [R M4]) |
| mix.general.R27 | the lead at least 3 LU over the drums in every section it plays (R15) | [R S12]; the mean less about two SD |
| mix.general.R28 | RRL -20 to -9 LU; the lead feeds the shared room (R16) | [R S13]; [R S16, S17] |
| mix.general.R29 | at most -10 dB ANMR, as shared (R17) | [R S18] |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.lead_level` | lead against the rest, per section, K-weighted gated loudness (`range_by_kind`) | choruses -3 to +1 LU; verses -4 to +2; other kinds not judged; solo-artist strands -1 to +2 in every section; the instrument lead (the vocal figures applied); warn | [R S10, S11]; [R M6] | R1 |
| `mix.stage` (new) | pan of kick, snare, bass, lead; pan distance of the guitar pair | centre ±0.1; pair at least ±0.7; warn | craft; hand-tuned | R2 |
| `mix.width` | side minus mid | -11 to -7 LU; warn | [R S8] | R2 |
| `mix.lead_slot` (new) | an EQ cut on the guitar bus or tracks at 1-2.6 kHz | 1.5-4 dB present while the lead plays; warn | [R M5]; [R S20] | R3 |
| `clarity.masked_share` | lead in choruses (read on buses) | at most 35%; any stem over 90% fails | shared | R3 |
| `mix.wet_dry` | measured in the peak section (window renders with only the lead's, then only the band's sends; K-weighted gated loudness): the lead's returns under its dry signal, against the band's | passes where the lead is no wetter than the band; else (or with `marks.lead_distance`) 12-15 dB under and at most 10 dB wetter than the band, for a voice or an instrument lead; warn | [R M6]; [R S13]; hand-tuned bound | R4 |
| `mix.bus_compression` | ratio of every bus compressor; its gain reduction, measured in a window render of the loudest section | at most 2:1 and 3 dB; a drum-only bus 4:1 and 5 dB; warn | [R S15, S16, S27] | R10 |
| `spectrum.target_dev` | 100-500 Hz of the premaster | at most +3 dB over the target; ±4 elsewhere; warn | [R M4] | R5 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz | at most 4; warn | shared | R5 |
| `mix.front_back` | the lead minus the drums (their kit bus), per section, K-weighted gated loudness | at least +3 LU; warn | [R S12]; [I] for an instrument lead | R15 |
| `mix.shared_space` | relative reverb loudness; the band's share in the common reverb; the lead in it | RRL -20 to -9 LU; share at least 0.6; the lead required; warn | [R S13]; [R S16, S17]; share hand-tuned | R16 |
| `mix.aliasing` | each drive, sat and amp stage, as the engine runs it (oversampled) against 32x, ANMR | at most -10 dB; warn | [R S18] | R17 |
| `clarity.role_empty`, `mix.low_end_mono`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `clarity.crest`, `mix.eq_extreme` | as shared, values in the configured table | | | mix.general |
