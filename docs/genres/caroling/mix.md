# Caroling: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Background and the full EQ map: [reference/mixing-and-layering.md](reference/mixing-and-layering.md). Voice mode: [reference/voice-mode.md](reference/voice-mode.md) and [docs/voice/MIXING.md](../../voice/MIXING.md).

## How this genre is mixed

- **The ensemble is one stack and is not carved apart.** Slot-by-slot EQ "breaks up the natural blend of sections"; EQ is "gentle and broad" (1-3 dB), and mud is usually balance or voicing (Thinkspace) [R]. A choir is recorded as one group at a distance and compressed, if at all, as a group; the instrumental choir is treated the same way.
- **One space, chosen by the place.** The distance sets the balance of direct and reverberant sound [R: Sound On Sound].

| Place | Reverb (engine `mix.reverb` / returns) | Source |
|---|---|---|
| doorstep, street in snow | dry and close, short reflections, no long tail: `send_reverb` 0.08-0.15 into `size` 0.25-0.35 (0.8-0.9 s; the engine's reverb cannot go under about 0.7 s) | fresh snow absorbs like acoustic panels (NRC 0.89) [R: Acentech]; settings hand-tuned. The bank's measured small rooms (`ir.room.air.meeting` 0.24 s, `ir.room.air.office` 0.53 s) go under the engine's limit, but no doorstep or street response exists and none is rated for this role |
| parlour | as the doorstep; `room` on wordless or instrumental lines only | hand-tuned |
| hall | sends 0.2-0.3 into `size` 0.6-0.75 (1.4-2.1 s), pre-delay 60-80 ms | singers preferred 1.77 s over 4.79 s and over dry [R: Fischinger et al.]; hand-tuned |
| church | `size` 0.85 (3 s); one `hall` return with `predelay_ms` 20-30, `hpf` 250, `lpf` 7000. Or the measured nave: a return `{"type": "ir", "role": "church_reverb"}` convolving the pool's `ir.church.air.aula` (Aula Carolina, Aachen AIR, T20 3.37 s; `ir.church.air.aula.far` 5 s), with the same `predelay_ms`, `hpf` and `lpf` set (an `ir` return has no filters by default; docs/MANUAL.md "Bank instruments") | a documented choir mix used a hall tail of 2.66 s [R: Sound On Sound]; brass and organ carols are recorded in churches [R: strands-and-masters.md, room row] |

In v1 the church setting was reserved for wordless lines or a closing chord because a long tail fills the gaps consonants make. **With no words in the default mode that limit falls away**: an instrumental `choir` or `brass` strand may sit in the church throughout. (Changed 2026-11-30; reason: the limit was about intelligibility [R: voice-mode.md].)

- **Seating.** A small group in a line: the tune left of centre, the alto right, lower parts between and outside, doublings wider; the bass in the centre [R: voice-mode.md "Width", carried to instruments: I]. Low instruments on one `low` bus.
- **The top is carried by the bells** and the organ's upper stops, not by shelves [R: voice-mode.md "Mastering"].
- **The low end is the arrangement's**: an organ pedal, a tuba, a cello. Do not add sub to meet a curve [R: strands-and-masters.md "The mastering decision"].

**EQ map, instrumental rows** (starting ranges; the full table with sources is in the reference):

| Instrument | High-pass | Cut / control | Emphasise |
|---|---|---|---|
| Handbells, glockenspiel | 300-500 Hz | harsh partials at 3-5 kHz | fundamental and third harmonic; 8-12 kHz shimmer |
| Brass (chorale) | 150 Hz | 500-800 Hz boxiness; 1-5 kHz harshness | 5 kHz up only if it must speak |
| Organ manuals | 100-150 Hz | 200-500 Hz under the tune | reeds at 1-3 kHz to fill a presence gap |
| Organ pedal, cello bass | 30-40 Hz | 200-400 Hz | 60-200 Hz body |
| Piano | 60 Hz | 200-500 Hz mud | 60-200 Hz body |
| Sleigh bells | 1-2 kHz | 5-8 kHz | 8-12 kHz, quiet |
| Reverb return | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1, `spectrum.target_dev` | against the strand's target ([master.md](master.md)); `warn` only, and no deficit below 200 Hz or above 5 kHz is an error | the targets are loose guards: the reference albums differ by 15-18 dB at both ends [R: strands-and-masters.md "Era assessment"] |
| mix.general.R4, mono point | 120 Hz | [R: Configuration] |
| mix.general.R7, lead level | the tune +1.2 to +4.2 LU against the rest (K-weighted, gated); the tune 2-3 dB over each lower part | v1's value for the worded line (0-3 LU), kept for the instrument lead; "no published choir figure" [R: voice-mode.md "Level"; voice/MIXING.md "No soloist by accident"]; converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders (+1.2 LU, median over the sections of the published session 012 where its tune sounds through, 0.6-3.7) [M, 2026-12-01] |
| mix.general.R10, returns | high-pass at least 200 Hz; low-pass 6-12 kHz | [R: EQ map, reverb return] |
| mix.general.R11, width | no measured value (the catalogue data are mono): "a wide but natural stereo picture"; default range of the shared doc, `warn` | [R: Configuration]; unmeasured |
| mix.general.R12, crest | no minimum set (no transient-led sources but bells) | unmeasured |
| mix.general.R13, EQ limit | 3 dB per band on the four parts and their bus; 6 dB elsewhere | "gentle, broad moves of 1-3 dB" [R] |
| mix.general.R16, the space | the table above: the stated place and the reverb settings must agree | [R] |

## Rules

- **mix.caroling.R1** [tool] No boost below 200 Hz on any track, bus or the mix; no sub or bass-enhancement layer is added in the mix. *Check:* `mix.low_boost` (new; off for `acappella` in the strands block). *Source:* "no low-end boosts"; `max_low_boost_db` 0 [R: strands-and-masters.md "Era assessment", adopted 2026-11-25]. Strand `acappella` (voice mode) is exempt.
- **mix.caroling.R2** [tool] Dynamics processing is light and on the group: no compressor above 2:1 on a single part, no multiband compressor, clipper or `ott` anywhere; the ensemble bus may take up to about 6 dB off peaks. *Checks:* `mix.dynamics_light` (new; reads the mix layer), `mix.bus_gr` (new; the bus compressor's gain reduction on a window render of the loudest section). *Source:* "about 6 dB of compression on the vocal subgroup's peaks"; "no compressor on a carol voice, or 2:1 at most" [R: Sound On Sound; voice-mode.md]; "nothing on single voices that the others don't get" [R: Glue].
- **mix.caroling.R3** [tool] The four parts share one space: within a section their sends go to the same return and differ by no more than 0.1, and one return is active per section. *Check:* `mix.one_space` (new). *Source:* "one space for everything"; "one reverb send for all carolers" [R]; the 0.1 is hand-tuned.
- **mix.caroling.R4** [tool] In `voice` mode, lines with words are understood: on the quick master of the bars that carry words, at least 75% of the line's words are transcribed in order, on the mix. *Check:* `voice.words_heard` (new; voice mode only; Whisper small.en, a heavy job: wait for a slot with `tools/remix/waitfree.sh whisper`). *Source:* the procedure and the numbers of session 012 (2 of 8 as released; 7-8 of 8 after the fixes) [R: voice-mode.md "How to check", "Diagnosis"]; 75% is hand-tuned between them; one word of difference is noise.
- **mix.caroling.R5** [judge] The top end is not manufactured: the ledger lists no high-shelf boost above 4 dB on any part, and where the check results show a deficit above 5 kHz against the target, the ledger either names the arrangement source that carries the top (bells, organ upper stops) or accepts the deficit with that reason. *Source:* "do not make up the difference with shelves ... accept a top-end note in the master report"; session 012's +11 dB shelves did not help [R: voice-mode.md "Mastering", "Diagnosis" item 7].
- **mix.caroling.R6** [guide] Balance by orchestration first (who plays, in which octave); EQ last and broad. *Source:* mix.general.R23; [R].
- **mix.caroling.R7** [guide] A change of place is one move on the whole ensemble (the return, a low-pass on the instrument behind the door), never a different room per part. Filter the instrument behind the door, not the lead. *Source:* [R: voice-mode.md "Diagnosis" item 4, the door-bar filter].
- **mix.caroling.R8** [guide] In `voice` mode use the starting chain and the fixes of the reference in their order: clear voices on words, aligned, a rest before the line, small sends into a small room, the short EQ chain (high-pass 110 Hz, a small 800-850 Hz dip, one 3-4 dB shelf at 8 kHz). The engine has no de-esser: every dB of shelf is paid in sibilance. *Source:* [R: voice-mode.md].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: no boost below 200 Hz, light dynamics on the group, one space per section, understood words in `voice` mode, a top end that is not manufactured. Free: the balance of the parts, the size and level of the space, every other EQ move. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.low_boost` (new) | any eq or lowshelf boost below 200 Hz (role presets included) on a track, bus or the mix; a sub layer | 0 dB (error); acappella exempt | reference | R1 |
| `mix.eq_extreme` | per-band limit on the parts | 3 dB (warn) | reference | mix.general.R13 |
| `mix.dynamics_light` (new) | compressor ratios per track; presence of multiband, clipper or `ott` | at most 2:1 per part; none; warn | Sound On Sound via reference | R2 |
| `mix.bus_gr` (new) | the bus compressor's gain reduction (99th percentile, 10 ms frames) on the loudest section | about 6 dB; warn | Sound On Sound via reference | R2 |
| `mix.one_space` (new) | per section: returns in use; spread of the four parts' sends | one return; spread at most 0.1; warn | hand-tuned | R3 |
| `voice.words_heard` (new, voice mode) | share of a worded line's words transcribed in order (mix, and voices alone as context) | at least 75%; warn | session 012 | R4 |
| `spectrum.target_dev` | against the strand's curve | warn only | reference | mix.general.R1 |
| `mix.lead_level` | the tune against the rest; the tune against each lower part | +1.2 to +4.2 LU; 2-3 dB; warn | converted from hand-tuned (session 012) | mix.general.R7 |
| `mix.low_end_mono` | below 120 Hz | at least 0.9; error | reference | mix.general.R4 |
| `mix.returns_filtered` | high-pass at least 200 Hz; a low-pass | warn | reference | mix.general.R10 |
| `clarity.crest` | | off | unmeasured | mix.general.R12 |
| `clarity.masked_share`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.width` | as shared | shared | shared | mix.general |

## Sources

[R] reference/mixing-and-layering.md; reference/voice-mode.md; reference/strands-and-masters.md; docs/voice/MIXING.md.
