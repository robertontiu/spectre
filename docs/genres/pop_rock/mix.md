# Pop rock: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Evidence: [reference.md](reference.md) "Mixing and loudness", "Mixing the voice", "Layering and EQ carving" (EQ map, general moves, glue, where Spectre stands, how to build it), D and E (mixing moves), [LESSONS.md](../../LESSONS.md) sessions 008, 009 and the remix pass. The EQ map is `engine/eqmaps.json` `rock`.

## Rules

- **mix.pop_rock.R1** [tool] The lead sits inside the band: in choruses its loudness against the rest is **-1 to +0.5 LU**, in sparse verses up to +2 LU. For a solo-artist strand (`altpop`, `ballad`) the range is +1 to +3.5 LU. *Check:* `mix.lead_level`. *Source:* rock leads sit 0.2 dB over the accompaniment on average, pop 2.7 dB, solo rock artists 2.5 dB higher than bands (Gerdes & Siedenburg 2023); session 009 sat at -0.2 to +0.3 [R: reference.md "Mixing the voice", C]. Measured on voices; applying it to an instrument lead is [I]. The check reads K-weighted, gated loudness from the render's meta; a solo render's own wav is not a lead stem (the quick master's `sat` adds about 3.6 dB to a quiet signal: 029 read -0.8 to +0.2 LU that way where the stem was -3.9 to -2.6).
- **mix.pop_rock.R2** [tool] The stage: kick, snare, bass and lead within ±0.1 of centre; the rhythm-guitar pair at ±0.7 or wider; overall width (side minus mid) -11 to -7 LU. *Checks:* `mix.stage`, `mix.width`. *Source:* "Kick, snare, bass and lead are centred; double-tracked guitars hard left and right" [R: reference.md "Mixing and loudness"]; "aim width at -11 to -7 LU" [R: reference.md "Mastering", For Spectre]; chart mean -8.5 LU with alternative in the middle [R: same].
- **mix.pop_rock.R3** [tool] The guitars make room for the lead: the guitar bus carries a cut of 1.5-4 dB around 1-2.6 kHz while the lead plays, and the lead's masked share in choruses is at most 35%. *Checks:* `mix.lead_slot`, `clarity.masked_share`. *Source:* 2.5 dB out of the guitars at 2.5 kHz, measured in the blend study; "some 1k or 2k out of the guitars or keyboards" (Ken Andrews, Sound On Sound) [R: reference.md "Mixing the voice"]; the lead's 35% is the shared hand-tuned value. `--clarity` sums to mono and reads stems before buses, so hard-panned guitars read as masked: read the bus [R: LESSONS.md remix pass].
- **mix.pop_rock.R4** [tool] The lead is not wetter than its band by much: the lead's reverb return sits 12-15 dB under its dry signal in choruses, and no more than 10 dB wetter than the band's own wet-to-dry ratio. *Check:* `mix.wet_dry`. *Source:* a lead 14 dB wetter than its band was heard as "reverb a bit too loud"; send 0.16-0.20 gave 12.5-14.5 dB under the dry voice; the band's reverb sat 20-23 dB under [R: reference.md "Mixing the voice", the note on session 009]; the 10 dB bound is hand-tuned from those two.
  *Retro (029-clockwork, P1):* This range bounds a lead that has a reverb of its own; it is not a target and not a space concept. Settle mix.general.R16 first: the lead's sends stay at or under those of the sources the concept puts behind it unless the brief's own words ask for distance, and the ledger's space line gives the lead's and the band's wet-to-dry figures side by side. A lead left drier than this range for that reason goes under Open items with both figures.
- **mix.pop_rock.R5** [tool] The low mids hold the body without a crowd: the premaster's 100-500 Hz region is within +3 dB of the target, and at most 4 sources lie within 10 dB at 150-400 Hz. *Checks:* `spectrum.target_dev`, `clarity.lowmid_crowd`. *Source:* "add 150-270 Hz body to guitars and bass plus a low organ floor until the master asks under +3 dB at 100-500 Hz" [R: LESSONS.md session 009]; Spectre's masters were 1.5-3 dB heavy at 97-510 Hz against 2015-21 [R: reference.md "Era assessment"]; five sources in 009 [R: "Where Spectre stands"].
- **mix.pop_rock.R6** [judge] The mix keeps the song's dynamics and says how: the ledger lists the level of the bass and of the band bus per section where they are automated, and no bus compressor or limiter is set so that a verse measures louder than the chorus after it. *Source:* "Keep the verse-to-chorus contrast; don't crush it"; "dynamic inversions, where limiting makes verses louder than choruses" (iZotope 2025); "automate the bass down in sparse sections" [R: reference.md "Mixing and loudness", "Mastering"; LESSONS.md session 009].
- **mix.pop_rock.R7** [judge] Every band member has a slot: the ledger gives each of the pair, the bass, the keys and the lead a register band and a position, and no member is more than 90% masked in the last chorus without a queued request to Parts. *Source:* "The voice is carved well; what is under it has no slots of its own"; the organ 98% masked, "in effect absent" [R: reference.md "Where Spectre stands"]; mix.general.R14 [R].
- **mix.pop_rock.R8** [guide] General moves: a 70 Hz, 12 dB/octave high-pass on most sources except kick and bass; decide which of two clashing sources matters, a small boost on it and a small cut on the other; a keyed dynamic EQ in place of broadband ducking. *Source:* [R: reference.md "EQ map", General moves (Houghton, Sound On Sound 2022)].
- **mix.pop_rock.R9** [guide] Guitars and bass fight at 100-300 Hz: the bass gets the bottom, the guitars 300 Hz-3 kHz. Kick and bass lock in time. *Source:* [R: reference.md "Mixing and loudness"].
- **mix.pop_rock.R10** [tool] Glue: the kit on one bus (`comp` 2:1, a little `sat`, `clip` 1 dB) with one shared room return; both guitars on one bus with a little compression (2:1, 2-3 dB); light mix-bus compression (2:1, 1-2 dB) is the rock norm. No bus compressor goes past 2:1 or takes more than 3 dB, except a drum-only bus: up to 4:1 moving up to 5 dB. *Check:* `mix.bus_compression`. *Source:* [R: reference.md "Glue", "How to build it in Spectre"]; "4:1 and 2:1 drum compression moving 4-5 dB" (CLA, Sound On Sound 2007) [R: reference.md D, Drum sound]. The 3 dB ceiling is the top of the guitar bus's 2-3 dB; the mix bus's 1-2 dB is reported, not judged, since the engine's mix-bus glue is the master's.
- **mix.pop_rock.R11** [guide] A mix order that worked: tame the kick's head by amount, then add 150-270 Hz body, then automate the bass down in sparse sections, then the lead's slot and ring. *Source:* [R: LESSONS.md session 009].
- **mix.pop_rock.R12** [guide] Density instead of level for the lead: saturation after the compressor, a little more in the last chorus; a quiet wide double; space from a plate-length reverb (1.15-1.4 s), pre-delay 60-80 ms, and a slap of about 100 ms without feedback in place of more reverb. With a voice, the chain is in reference.md "Mixing the voice". *Source:* [R: reference.md "Mixing the voice" (Andrews; King; Paul White)].
- **mix.pop_rock.R13** [guide] Tape and grit as period colour: saturation on drums and lead for the 2020s; `tape` on the mix for the analogue strand; dry and hard for the 2000s. *Source:* [R: reference.md D, G 4, 8].
- **mix.pop_rock.R14** [guide] Engine notes: a `chorus` fx on a lead costs about 2.7 dB; body EQ on `ebass` raises its RMS about 8 dB; `sat` after a high shelf on the snare brings the wire fizz back; a 3 ms compressor kills the snare's crack. *Source:* [R: LESSONS.md sessions 008, 009].

## Rule room

**Fixed 50% / free 50%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target by strand: `rock_2015` (default), `rock_punk`, `rock_altpop`; ±4 dB per region, and R5's +3 dB at 100-500 Hz | measured curves, reference.md "Era assessment", B |
| mix.general.R4 | mono point 120 Hz | engine default (hand-tuned); "no measurement separates the strands" |
| mix.general.R7 | see R1 | Gerdes & Siedenburg |
| mix.general.R10 | return high-pass at least 200 Hz, low-pass 6-12 kHz | reference.md "EQ map" |
| mix.general.R11 | -11 to -7 LU | reference.md "Mastering" |
| mix.general.R12 | mid crest at least 6 dB in the chorus | hand-tuned (4.5 dB was a fault: LESSONS.md) |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.lead_level` | lead against the rest, per section, K-weighted gated loudness (`range_by_kind`) | choruses -1 to +0.5 LU; verses -1 to +2; other kinds not judged; solo-artist strands +1 to +3.5 in every section; warn | Gerdes & Siedenburg; session 009; the verses' -1 floor hand-tuned | R1 |
| `mix.stage` (new) | pan of kick, snare, bass, lead; pan distance of the guitar pair | centre ±0.1; pair at least ±0.7; warn | reference.md | R2 |
| `mix.width` | side minus mid | -11 to -7 LU; warn | reference.md "Mastering" | R2 |
| `mix.lead_slot` (new) | an EQ cut on the guitar bus or tracks at 1-2.6 kHz | 1.5-4 dB present while the lead plays; warn | blend study; Andrews | R3 |
| `clarity.masked_share` | lead in choruses (read on buses) | at most 35%; any stem over 90% fails | shared | R3 |
| `mix.wet_dry` (new) | lead reverb return against its dry signal; against the band's wet-to-dry ratio | 12-15 dB under; at most 10 dB wetter than the band; warn | session 009 measurements; hand-tuned | R4 |
| `mix.bus_compression` | ratio of every bus compressor; its gain reduction, measured in a window render of the loudest section | at most 2:1 and 3 dB; a drum-only bus 4:1 and 5 dB; warn | reference.md "Glue", "How to build it"; CLA (SOS 2007) | R10 |
| `spectrum.target_dev` | 100-500 Hz of the premaster | at most +3 dB over the target; ±4 elsewhere; warn | LESSONS.md 009 | R5 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz | at most 4; warn | shared | R5 |
| `clarity.role_empty`, `mix.low_end_mono`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `clarity.crest`, `mix.eq_extreme` | as shared, values in the configured table | | | mix.general |
