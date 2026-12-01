# Contemporary jazz: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Two pictures, one per strand. The rhythm-section EQ rows are carried from the v1 jazz research ([reference.md](reference.md) "EQ map", "Mixing"), which was made for a vocal swing combo; what this genre's records measurably do differently is the low end and, in the `groove` strand, the top.

## The picture, by strand

**`acoustic` (default): close, clear, in a designed space.**
- An engineer of several hundred records for the label most associated with this sound describes close microphones (two inside the piano "on a stand, so they are quite close"), room microphones recorded but usually not used in the mix ("sometimes I just end up with a close mic and I'll use reverbs instead"), several reverb units with different rooms, compression used sparingly (he finds much current music so compressed that it tires the listener), and no mastering stage beyond level matching: "the mix is the master" [V: Tape Op 91, interview with Jan Erik Kongshaug].
- So: every instrument close and defined, one or two reverbs chosen for the track (a room, and a longer plate or hall for the piano or the lead), very little compression.
- **More low end than a swing record.** The measured curve has 6-9 dB more at 63-100 Hz than the vocal swing combo's [R: reference.md "Tonal balance"]: the bass is big and the kick is a real voice, not a feathered pulse.

**`groove`: the same group, produced.**
- A mixer of one of the reference bands describes per-microphone EQ and compression on the drums, a drum bus with a glue stage and EQ, a transient shaper to clean bleed for "a cleaner, punchier sound", the bass recorded direct and re-amped, convolution halls for size, a mix bus chain of "a mix bus compressor, EQ, and limiter" (the limiter normally removed before mastering), and **automation as the central tool** because the music moves between long solos, quiet piano parts and loud driving sections [V: SonicScoop, on Nic Hard and Snarky Puppy; one mixer, one live project].
- Measured: 3.5-5.5 dB brighter than the acoustic strand from 2 kHz up, and 3-6.5 dB more below 50 Hz [R: reference.md].

**Both strands.**
- **Stereo placement** as a small group on a stage: drums centre with narrowed overheads, bass centre, piano spread narrow or to one side, the lead centre [R: reference.md "Mixing", from Senior 2008; hand-tuned positions there].
- **Levels.** The lead 0 to +3 dB over the sum of the rest in theme sections by the earlier unweighted stem reading, +1.7 to +4.7 LU as `mix.lead_level` reads it (K-weighted, gated; converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders, +1.7 LU on the combo's sessions 022-028 [M, 2026-12-01]; v1's measured figure is for a lead voice: +1 to +3 dB, Gerdes & Siedenburg 2023). The ostinato carriers (bass, left hand) are heard as one voice.
- **Timing is the composition's**: nothing is aligned or shifted in the mix (R3).

## EQ map

Rhythm-section rows: the v1 `jazz` map (engine/eqmaps.json, tolerance 9 dB) [R: reference.md "EQ map", with a source per row]. Rows for `lead`, `ep`, `pad`, `perc` and the electric bass are new and hand-tuned (README open issue 4). The map is `jazz_contemporary` in engine/eqmaps.json (one `bass` row covers upright and electric: the electric's 700 Hz edge widens the upright's 800 Hz band): set the mix layer's `genre` to `jazz_contemporary` for `eq: auto` to use it.

| Role | High-pass | Cut or control | Owns | Source |
|---|---|---|---|---|
| `bass` (upright) | 35-40 Hz | -1 to -2 dB at 300-400 Hz, a dip near 2 kHz | 60-200 Hz, 800 Hz-1.5 kHz | Senior 2008; White 2019 [R] |
| `bass` (electric) | 30-35 Hz | 200-300 Hz if it clouds the piano | 50-150 Hz, 700 Hz-1 kHz (the note's edge) | **hand-tuned**; direct and re-amped in the one source read [V: SonicScoop] |
| `kick` | 35-40 Hz | a notch near 100 Hz if it booms against the bass (Senior) | 50-80 Hz, the beater 2-4 kHz | Senior 2008 [R]; a fuller kick than v1's is supported by the measured low end; bands hand-tuned |
| `snare` | 100 Hz | 300-500 Hz | 150-250 Hz body, 2-5 kHz | Senior 2008; hand-tuned in v1 |
| `ride` (cymbals, hi-hat, overheads) | 150-200 Hz | around 175 Hz; a gentle shelf of -2.5 dB from 2.5 kHz if harsh | 3-12 kHz | Senior 2008 [R] |
| `piano` | 40-60 Hz when it carries the ostinato; 60-80 Hz otherwise | 200-400 Hz under the lead | 80 Hz-4 kHz | iZotope; hand-tuned (v1's row had the high-pass at 60-80 Hz for a comping piano) |
| `guitar` | 75-100 Hz | 200-300 Hz if boomy; a dark archtop rolled off above 2.6 kHz (White), an electric left open | 200 Hz-3 kHz | White 2019 [R]; the electric is hand-tuned |
| `lead` (horn, vibraphone) | 100-150 Hz | 200-400 Hz if boxy | 400 Hz-4 kHz | **hand-tuned** |
| `ep` | 80-100 Hz | 200-400 Hz against the piano | 300 Hz-3 kHz | **hand-tuned** |
| `pad` | 150-200 Hz | wherever the piano and lead live | whatever is empty; width | **hand-tuned**; palette.general.R12 |
| `perc` | 200 Hz and up, by instrument | | 2-10 kHz | **hand-tuned** |
| reverb return | 150-200 Hz | -2 dB at 4.8 kHz | | Senior 2008; White 2019 [R] |

## Shared rules, configured

| Rule | `acoustic` | `groove` | Source |
|---|---|---|---|
| mix.general.R1, target | `jazz_contemporary_acoustic`, ±4 dB per region | `jazz_contemporary_groove`, ±4 dB | measured, see [master.md](master.md) |
| mix.general.R2, lead masked share | at most 35% (shared) | the same | shared, hand-tuned |
| mix.general.R4, mono point | 80 Hz | 100 Hz | v1's 80 Hz (hand-tuned) [R]; 100 Hz for the strand with measured energy below 50 Hz, hand-tuned |
| mix.general.R7, lead level | 0 to +3 dB | the same | hand-tuned; Gerdes & Siedenburg for voices |
| mix.general.R9, section contour | within 1.5 LU (shared): the arc is the form's | the same | shared |
| mix.general.R10, returns | high-pass at least 150 Hz; at most 3 reverb or delay returns | the same | Kongshaug uses several reverbs [V]; Senior, White [R]; the count is hand-tuned |
| mix.general.R11, width | unmeasured; warn outside -16 to -8 LU | warn outside -14 to -6 LU | hand-tuned; [R: MASTERING.md "Stereo width" for the scale] |
| mix.general.R12, crest | mid-region crest in the peak section at least 10 dB | at least 8 dB | dynamic complexity 5.5 and 4.9 [R: reference.md]; both values hand-tuned |
| mix.general.R13, EQ extreme | at most 4 dB per band on acoustic sources | 6 dB (shared) | v1 sources' moves are 1-3 dB except two notches [R]; hand-tuned |
| mix.general.R17 | compression may not reduce the lead's phrase span below 6 LU ([performance.md](performance.md)) | the same | this config |

## Rules

- **mix.jazz_contemporary.R1** [tool] Mix-bus dynamics stay inside the strand's limit. `acoustic`: no sidechain or ducking; a bus compressor of at most 2:1 with at most 3 dB of gain reduction; no bus limiter doing more than catching peaks (1 dB). `groove`: a bus compressor of at most 4:1 with at most 4 dB; a drum-bus compressor is allowed; any limiter on the mix bus is removed or bypassed in the premaster. *Check:* `mix.bus_dynamics`. *Source:* acoustic: compression used sparingly, "the mix is the master" [V: Tape Op 91]; Senior 2008 and White 2019 [R: reference.md "Glue"]. groove: a mix bus compressor, EQ and limiter, the limiter removed before mastering [V: SonicScoop]. All numbers are hand-tuned inside those descriptions.
- **mix.jazz_contemporary.R2** [tool] The bass and the instrument that doubles its ostinato do not mask each other: the doubling part's masked share against the bass, and the bass's against it, are each at most 50% in the sections where both play. *Check:* `clarity.masked_share`. *Source:* masked share [R: PRODUCTION.md 2]; the 50% limit is hand-tuned between the shared 35% (lead) and 90% (any stem).
- **mix.jazz_contemporary.R3** [tool] No track is time-aligned, delayed or nudged in the mix by more than 1 ms against its layer's placement. *Check:* `mix.timing_untouched`. *Source:* the grouping and the cycles are the composition; "do not 'fix'" placements [R: reference.md "Mixing", time alignment].
- **mix.jazz_contemporary.R4** [guide] Ride levels: bring the soloist up 2-4 dB, pull the comping back under a quiet theme, let the last section run 1-2 dB hotter. Automation, not compression, carries the arc. *Source:* [V: SonicScoop]; White 2019 [R].
- **mix.jazz_contemporary.R5** [guide] If the left hand and the bass blur, send it back to Parts for an octave (mix.general.R14); EQ will only thin one of them. *Source:* [R: PRODUCTION.md 2, point 1].
- **mix.jazz_contemporary.R6** [guide] Choose reverbs per track, and keep the ostinato's carriers drier than the lead: the cell's attacks are the meter. *Source:* [V: Tape Op 91]; palette.jazz_contemporary.R2; [I].
- **mix.jazz_contemporary.R7** [guide] In the `groove` strand a transient shaper on the drums is in the idiom; a sidechain pump on the pad is not, unless the brief asks for it. *Source:* [V: SonicScoop]; [I].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: bus dynamics inside the strand's limit, the bass and the part that doubles its ostinato unmasked, the played timing left intact. Free: the balance, the pans, the space, the EQ. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.bus_dynamics` (new; shared with `jazz_cool`) | sidechain or ducking present; mix-bus compressor ratio and largest gain reduction; mix-bus limiter gain reduction in the premaster | acoustic: none, 2:1, 3 dB, 1 dB. groove: 4:1, 4 dB, limiter bypassed; error | Tape Op 91; SonicScoop; values hand-tuned | R1 |
| `clarity.masked_share` | bass against its doubling and the reverse; the lead; any stem | 50%; 35%; 90% | hand-tuned; shared | R2; mix.general.R2 |
| `mix.timing_untouched` (new; shared with `jazz_cool`) | per track: mix-layer delay or alignment offset | at most 1 ms; error | reference.md | R3 |
| `spectrum.strand_target_dev` (`spectrum.target_dev` off) | premaster against the strand's curve (`jazz_contemporary_acoustic` or `_groove`) | ±4 dB per region; warn | shared | mix.general.R1 |
| `mix.low_end_mono` | below 80 Hz (acoustic), 100 Hz (groove) | at least 0.9; error | hand-tuned | mix.general.R4 |
| `mix.lead_level` | lead against the rest in theme sections | +1.7 to +4.7 LU; warn | converted from hand-tuned (sessions 022-028) | mix.general.R7 |
| `mix.returns_filtered` | high-pass per return | at least 150 Hz; warn | hand-tuned | mix.general.R10 |
| `mix.return_count` | number of returns | at most 3; warn | hand-tuned | mix.general.R10 |
| `mix.width` | side minus mid | -16 to -8 LU (acoustic); -14 to -6 LU (groove); warn | hand-tuned, unmeasured | mix.general.R11 |
| `clarity.crest` | mid-region crest in the peak section | 10 dB (acoustic); 8 dB (groove); warn | hand-tuned | mix.general.R12 |
| `mix.eq_extreme` | largest static EQ move per band | 4 dB (acoustic); 6 dB (groove); warn | hand-tuned | mix.general.R13 |
| `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `performance.loudness_span` | as shared | shared | shared | mix.general |

## Sources

[V] Tape Op 91, "Jan Erik Kongshaug": https://tapeop.com/interviews/91/jan-erik-kongshaug ; SonicScoop, "Mix Analysis: How Nic Hard Mixed 'Shofukan' by Snarky Puppy": https://sonicscoop.com/?p=59449 . [R] [reference.md](reference.md) "EQ map", "Glue", "Mixing", "Tonal balance"; docs/PRODUCTION.md 2; docs/MASTERING.md "Stereo width".
