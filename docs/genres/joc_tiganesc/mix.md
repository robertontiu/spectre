# Joc țigănesc: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Background, the full EQ map and its sources: [reference/mix-and-master.md](reference/mix-and-master.md) ("Layering and EQ carving", "Era assessment"). The voice reference (reference/voice-mode.md) was removed on 2026-12-01 with voice work; citations to it point into git history.

## How this band is mixed

- **An acoustic band is not carved like a synth mix.** Giving each instrument its own slot "breaks up the natural blend"; EQ is "gentle and broad"; what sounds muddy is usually balance or arrangement (Thinkspace) [R]. Few sources, each whole; high-pass only what has no business in the bass; cuts of 1-3 dB, wide. No source specific to mixing lăutar bands was found: the map applies general acoustic guidance and is hand-tuned.
- **Glue:** one shared short room or plate, sent from every instrument in different amounts, "is what makes five dry sources one band"; a gentle band-bus compressor (2:1, 1-2 dB) at most [R; hand-tuned].
- **Two tastes of space.** The dry ("rece") reading: a short small room, no delay (session 010). The lăutari's own studio taste: a plate "with a long audible tail" that "opened" the sound, `size` 0.6-0.75 (1.4-2.1 s) [R: voice-mode.md, Stoichiță 2024]. The brief's sound world decides.
- **Body comes from the sources:** the guitar's body EQ, the bass's drive for harmonics, the tobă tuned and notched away from the bass's notes [R: reference/band-and-patterns.md "What session 010 learned"].
- **The dry band's top end is naturally low:** in 010 it stayed 5-6 dB under the then-borrowed curve above 10 kHz, "and that is the band, not a fault". The measured taraf is darker still [R].
- **Centre and width:** bass and tobă in the centre, mono below 120 Hz; avoid "an excessively wide stereo image" [R: Configuration].

**EQ map** (starting ranges; all hand-tuned applications of general guidance):

| Instrument | High-pass | Cut / control | Emphasise |
|---|---|---|---|
| Violin | 180-200 Hz (its lowest note, G3, is 196 Hz) | 200-500 Hz only if boxy with the guitar; a small narrow cut somewhere in 1-4 kHz for harshness | 2-4 kHz so it leads; air above 10 kHz |
| Acoustic guitar (chops) | 100-120 Hz | 200-400 Hz mud | 1.5-2.5 kHz; 8-12 kHz sparingly |
| Bass | 30-40 Hz | 300-500 Hz mud | 40-120 Hz; 800 Hz-1 kHz definition |
| Tobă, boom | 30-40 Hz | 200-500 Hz boxiness | 60-80 Hz, 100-200 Hz knock |
| Tobă cymbal | 150-500 Hz | about 4 kHz | 8-12 kHz |
| Snare (tobă mică) | 80-120 Hz | 300-700 Hz | 150-250 Hz body, 2-3.5 kHz |
| Cimbalom | 100-150 Hz | 200-400 Hz | 2-5 kHz hammer, 8-12 kHz |
| Accordion | 100-150 Hz | 300-600 Hz; reediness at 1-3 kHz against the violin | 1-3 kHz when it leads |
| Claps, snaps | 200-300 Hz | 400-800 Hz | 1-2 kHz, 2-8 kHz |
| Reverb return | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1, `spectrum.target_dev` | against the strand's target ([master.md](master.md)); `warn` only; a deficit above 6.4 kHz of up to 6 dB is accepted for strand `taraf` | the lăutar recordings spread 8-11 dB (middle half) above 6.4 kHz; 010's top [R] |
| mix.general.R4, mono point | 120 Hz | [R] |
| mix.general.R6, headroom | as shared (premaster true peak at most -1 dBTP). Session 010's premaster peaked at +3 to +4.6 dBFS and "the master coped"; v2 does not allow that | [R: LESSONS.md, 010]; shared rule |
| mix.general.R7, lead level | the violin -7.5 to +1.5 LU against the sum of the band in the sections it plays (K-weighted, gated) | no measured figure for folk; "the violin leads" [R]; measured on the published session 010, the only joc track: its rounds -7.3 to -4.0 LU, the rara -2.9, the prelude +1.1 [M, 2026-12-01]. The earlier hand-tuned 1-4 LU (unweighted) read -9.4 to -3.9 on 010, outside its own range; converted (+2.2 LU on 010) it would be 3.2-6.2, which no section of 010 reaches, so the approved track decides; one track, so warn |
| mix.general.R10, returns | high-pass at least 200 Hz; low-pass 6-12 kHz | [R: EQ map] |
| mix.general.R11, width | side minus mid at most -8.5 LU (no wider than the 2024 chart average) | "avoid an excessively wide stereo image"; chart average -8.5 LU [R: Configuration]; using the chart average as the upper limit is hand-tuned |
| mix.general.R12, crest | no minimum set | unmeasured |
| mix.general.R13, EQ limit | 3 dB per band on every instrument | "cuts of 1-3 dB, wide" [R] |

## Rules

- **mix.joc_tiganesc.R1** [tool] No `ott`, no clipper, no multiband compressor, no added air layer; the band bus compressor is at most 2:1 with at most 2 dB of gain reduction. *Checks:* `mix.dynamics_light` (new; reads the mix layer), `mix.bus_gr` (new; the bus's gain-reduction trace on a window render of the loudest section). *Source:* "No `ott`, no `clip`, no air layer"; 2:1 and 1-2 dB (Beat Kitchen) [R: mix-and-master.md "Glue", "How to build it"].
- **mix.joc_tiganesc.R2** [tool] One space for the band: every instrument sends to the same single return, and no second reverb or delay return is active (strand `taraf`: no delay at all). *Check:* `mix.one_space` (new). *Source:* "one shared short room or plate for the whole band"; "one short `room` return sent from every instrument (no hall)" [R].
- **mix.joc_tiganesc.R3** [tool] A wordless call or shout sits under the violin: the call stems are 3-6 LU under the violin stem in the sections where both sound. *Check:* `mix.lead_level`, applied to the `call` role against the lead. *Source:* hand-tuned (in the voice-mode reference's "Starting chains", removed 2026-12-01 with voice work, in git history).
- **mix.joc_tiganesc.R4** [judge] The space matches the brief's sound world, and the ledger says which of the two tastes it is: for the dry acoustic reading a short room with small sends and no long tail; for the studio or wedding-band reading a plate of about 1.4-2.1 s. A `taraf` brief described as dry with a long plate on everything, or the reverse with no reason, fails. *Source:* [R: band-and-patterns.md "Chitară rece"; voice-mode.md, Stoichiță 2024]. (Read with mix.general.R16.)
- **mix.joc_tiganesc.R5** [guide] Do not brighten the band, or a voice, to meet a curve. Where the top sits under the target, say so and leave it. *Source:* [R: LESSONS.md, 010; voice-mode.md "Mastering"].
- **mix.joc_tiganesc.R6** [guide] If the low mids are thick, the cause is usually the guitar's body against the bass and the tobă's knock: change the tuning or the voicing before cutting. The measured taraf is 4-5 dB leaner at 125-250 Hz than a pop-rock mix. *Source:* [R: "Era assessment"]; mix.general.R20.
- **mix.joc_tiganesc.R7** [guide] Pan like a band on a small stage: violin just off centre, guitar to one side, claps and calls off-centre "like a dancer in the room", bass and drum in the middle. *Source:* [R: Configuration; voice-mode.md]; the layout is [I].
- **mix.joc_tiganesc.R8** [guide] A wordless call has nothing to transcribe: measure its level against the band and look at the violin's phrase peaks to see that the call sits in the gaps. *Source:* [R: voice-mode.md "How to check"].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: light dynamics with no clipper, multiband or added air, one space for the band, calls 3-6 LU under the violin, a space that matches the brief's sound world. Free: the balance, the EQ, the size of the room inside the chosen taste. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.dynamics_light` (new) | presence of `ott`, clipper, multiband; bus compressor ratio | none; at most 2:1; warn | reference (Beat Kitchen) | R1 |
| `mix.bus_gr` (new) | the bus compressor's gain reduction (99th percentile, 10 ms frames) | at most 2 dB; warn | reference (Beat Kitchen) | R1 |
| `mix.one_space` (new) | returns in use; every instrument's send target | one return; warn | reference | R2 |
| `mix.lead_level` | violin against the rest; `call` stems against the violin | -7.5 to +1.5 LU; calls 3-6 LU under; warn | measured (session 010); calls hand-tuned | mix.general.R7; R3 |
| `spectrum.target_dev` | against the strand's curve | warn only; up to 6 dB deficit above 6.4 kHz accepted (`taraf`) | reference | mix.general.R1 |
| `mix.width` | side minus mid | at most -8.5 LU; warn | reference; hand-tuned | mix.general.R11 |
| `mix.eq_extreme` | per-band gain | at most 3 dB; warn | reference | mix.general.R13 |
| `mix.low_end_mono` | below 120 Hz | at least 0.9; error | reference | mix.general.R4 |
| `mix.returns_filtered` | high-pass at least 200 Hz; a low-pass | warn | reference | mix.general.R10 |
| `clarity.crest` | | off | unmeasured | mix.general.R12 |
| `clarity.masked_share`, `clarity.lowmid_crowd` (more than 3), `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour` | as shared | shared | shared | mix.general |

## Sources

[R] reference/mix-and-master.md; reference/band-and-patterns.md; the former reference/voice-mode.md (in git history); docs/LESSONS.md (010).
