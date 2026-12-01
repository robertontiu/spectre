# Chamber score: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). The lightest mix of any genre: balance comes from orchestration and dynamics, EQ is "gentle and broad, subtle tonal shaping, not frequency surgery". A masked part or an empty band goes back to Parts.

## Targets

| Item | Value | Source |
|---|---|---|
| Target curve | `chamberscore_ref` (`default`, `score`); `chamberscore_piano` (`piano`) | measured [R: master.md] |
| The curve is a loose guard | the middle half of the reference albums is 9-16 dB wide above 4 kHz | measured [R: master.md "Era assessment"] |
| Top end | falls away steeply above 2 kHz (12-29 dB under the mids at 4.4-5.3 kHz); no added air | measured [R: reference.md B] |
| EQ | broad moves of 1-2 dB, mostly on groups; presets of -1.5 dB cuts, no boosts | [R: below] |
| Bus dynamics | section buses compressed only if a section peaks badly; on the mix bus at most 2:1 with a slow attack and 1-2 dB of reduction; a limiter only to catch peaks | Beat Kitchen [R: below] |
| Space | one hall for the ensemble, sent pre-fader; two depths on purpose: the piano near, the strings behind it in the hall | Sound On Sound; Beat Kitchen [R: below] |
| Hall return | high-pass 200-300 Hz, low-pass 6-10 kHz | hand-tuned [R: EQ map below] |
| Mono | below 80 Hz (60 Hz or off in `piano`); keep the low side image | Sage Audio; the value is hand-tuned [R: reference.md "Configuration"] |

## Rules

- **mix.chamber_score.R1** [tool] No static EQ band moves more than 3 dB. *Check:* `mix.eq_extreme`, 3 dB. *Source:* "broad moves of 1-2 dB" [R: below]; 3 dB is hand-tuned.
- **mix.chamber_score.R2** [tool] The premaster lies within ±4 dB of the strand's target up to 4 kHz and within ±6 dB above it. The shared clause on a top-end deficit does not apply. *Check:* `spectrum.target_dev`. *Source:* the wide spread above 4 kHz [R]; both limits hand-tuned; warn.
- **mix.chamber_score.R3** [tool] Mix-bus and section-bus compression stay inside the glue limits: ratio at most 2:1, measured gain reduction at most 2 dB. *Check:* `mix.bus_compression` (new). *Source:* Beat Kitchen [R: below, "Glue"].
- **mix.chamber_score.R4** [tool] No pop loudness or width processing is in the mix layer: no upward multiband compression (`ott`), no clipper, no added air layer. *Check:* `mix.fx_allowed` (new: a per-genre deny list). *Source:* "*No* `ott`, `clip`, stacks of synths or air layers: orchestration and balance do the job" [R: below, "How to build it"].
- **mix.chamber_score.R5** [tool] The hall return has a high-pass at or above 200 Hz and a low-pass at or below 10 kHz. *Check:* `mix.returns_filtered`. *Source:* EQ map, hall row [R: below]; hand-tuned there.
- **mix.chamber_score.R6** [tool] Below 80 Hz the left-right correlation is at least 0.9 (`default`, `score`). *Check:* `mix.low_end_mono`, 80 Hz; off in `piano`. *Source:* [R: reference.md "Configuration", Low end and width]; the piano's bass strings are deliberately on one side in the piano strand [R: master.md E].
- **mix.chamber_score.R7** [judge] The quiet stays quiet: the ledger lists the track's quietest section and its level against the peak, no level ride or compression raises that section against the arrangement render, and every `clarity.lowmid_crowd` or empty-band warning is answered by a request to Parts or a stated reason, not by EQ. *Source:* "the arrangement should keep its quiet passages quiet ... and the master should not ride them up" [R: master.md E]; "The fix is orchestration, not EQ" [R: below, "Where Spectre stands"]. It makes shared mix.general.R14 and R17 specific.
- **mix.chamber_score.R8** [guide] Two rooms are allowed if the change of space means something (the childhood world and the adult present). *Source:* [R: below].
- **mix.chamber_score.R9** [guide] EQ boosts on `piano` at 4 kHz do nothing (the model has no energy there), and section gain automation also moves the previous section's tails. *Source:* LESSONS.md session 015 [R].
- **mix.chamber_score.R10** [guide] Strings on one bus with one broad cut, not a cut per part. *Source:* Beat Kitchen [R: below].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 (`spectrum.target_dev`) | R2 | hand-tuned |
| mix.general.R4 (`mix.low_end_mono`) | 80 Hz; off in `piano` | [R] |
| mix.general.R10 (`mix.returns_filtered`) | 200 Hz; low-pass at most 10 kHz | [R] |
| mix.general.R11 (`mix.width`) | no range set: a natural stereo stage; no measurement exists | [R: reference.md "Configuration"] |
| mix.general.R13 (`mix.eq_extreme`) | 3 dB | hand-tuned |

## Shared rules, overridden

- mix.general.R7: off. Reason: no measured level exists for an instrumental narrator against a chamber ensemble, and the balance is set by orchestration and dynamics; the lead's audibility is covered by `clarity.masked_share`. `mix.lead_level` is `"off"`.
- mix.general.R11: off. Reason: no width data for the genre, and the sources ask for a natural stage. `mix.width` is `"off"`.
- mix.general.R12: off. Reason: no crest minimum is measured; the genre's risk is too little level movement, not crushed transients, and R3 and R4 guard the processing. `clarity.crest` is `"off"`.

## Carried from v1: mixing and recording practice

### Mixing and recording practice
- **The piano close:** the neo-classical piano is close-miked, intimate and a little mechanical (felt, creaks, breath); keep it near and fairly dry, the narrator in the room with the listener.
- **Strings at a distance:** "relatively distant miking is the most common approach for a balanced sound"; a larger string group "needs space for the sound to integrate and become coherent", and a dry recording can be given "something a little longer and fuller to give some 'bloom'" ([Sound On Sound, Recording a string section](https://www.soundonsound.com/techniques/recording-string-section)). The piano near, the strings behind it in a hall: two depths, on purpose.
- **Struck colours** (glockenspiel, celesta, music box, vibraphone) carry most of the energy above 5 kHz in a sparse mix (the test: the `bell` lane was nearly all of the 8 kHz+ band). Treat their top as a casting decision (docs/LESSONS.md, 012): air for what is remembered and far, plainness for what is near; check them on the phone view.
- **One room, chosen.** The childhood world and the adult present can be two spaces (a bright room and the dry close piano) if the change of space means something.
- **No drum kit.** If a pulse is needed beyond the waltz: brushes, a light shaker, claps from a few hands (`handclap` with `clappers` 2-3), feet, never a backbeat.

## Carried from v1: EQ map, glue, where Spectre stands, how to build it

**EQ map** (the lightest of any genre: broad moves of 1-2 dB, mostly on groups):
| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Piano | 20-60 Hz (sub rumble only; its low octave is the bass here) | 200-500 Hz mud, 1-2 dB, when strings sit on it | 60-200 Hz body | iZotope EQ cheat sheet (piano) |
| Violins | about 200 Hz | harshness in 1-4 kHz, small | air above 10 kHz | Beat Kitchen; iZotope (orchestral strings) |
| Violas, celli | below 100 Hz (violas higher) | 200-500 Hz build-up: a broad 1-2 dB cut on the string *bus*, not per part | | Beat Kitchen; iZotope |
| Celesta, glockenspiel, vibraphone, music box | 250-500 Hz [H] | 3-5 kHz if they bite | their fundamentals; 8-12 kHz as a casting decision ("Mixing and recording practice") | [P] air layer; [M] this repo |
| Acoustic guitar, pizzicato | 70-100 Hz | 200-400 Hz | 1.5-2.5 kHz | iZotope (acoustic guitar) |
| Whistle, reed, wordless voice | 200-300 Hz [H] | 500 Hz-1.2 kHz nasal | 2-4 kHz | iZotope (vocals), applied |
| Hall reverb return | 200-300 Hz [H] (lower than in band genres: the hall is part of the low strings) | 300-600 Hz if it clouds | low-pass at 6-10 kHz | [P]; Beat Kitchen (one hall for the ensemble) |

**Glue** [S]: one hall reverb for the whole ensemble, sent pre-fader so the space stays constant; section buses compressed only if a section peaks badly; on the mix bus at most 2:1 with a slow attack and 1-2 dB of reduction; a limiter only to catch peaks (Beat Kitchen).

**Where Spectre stands** [M] (stems of session 015's tutti, rendered in memory, 2026-11-25; 10 sounding stems): seven sources within 10 dB of each other at 150-400 Hz (cello, piano, solo cello, violas, the reverb return, celesta, celli), the densest low-mid of the five tracks analysed, with the celli and the solo cello about half masked; six sources at 2-6 kHz; **only the glockenspiel above 6 kHz**. The fix is orchestration, not EQ: thin the 150-400 Hz doublings (one sustained source there at a time), move one of them up an octave, and let a string line or the room carry some of the air.

**How to build it in Spectre** (engine since 2026-11-25; docs/MANUAL.md "Production"). Set `"genre": "chamberscore"`: the lightest presets (-1.5 dB cuts, no boosts). Stacks are orchestral doublings:
- *Theme doubled*: `{"layers": [{"name": "piano", "inst": {"type": "piano"}, "role": "keys", "eq": "none"}, {"name": "glock", "inst": {"type": "glockenspiel", "hardness": 0.4}, "role": "bells", "octave": 2, "vel": 0.6, "gain_db": -4}]}`: the glockenspiel gives the attack and the top, the piano the body.
- *Strings on one bus*: violins, violas and celli (`strings_section`) with `"bus": "strings"` and a broad cut on the bus, not per part: `"buses": {"strings": {"fx": [{"type": "eq", "hz": 320, "gain_db": -1.5, "q": 0.7}]}}` (Beat Kitchen).
- *Two depths*: the piano near (a short `room` return or none), the strings behind it in a `hall` return (`predelay_ms` 20, `hpf` 220, `lpf` 8000). The hall stays the engine's: the bank's measured responses (Aachen AIR, a return of type `ir`) hold no concert hall, only rooms up to 0.84 s and a church, so the pool's `hall_reverb` is rated weak (librarian, 2026-12-01).
- *No* `ott`, `clip`, stacks of synths or air layers: orchestration and balance do the job.

Sources for these two sections: iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, How to achieve better separation in your mixes, Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, Q. What should I EQ to improve my muddy mixes?, Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes ; a professional trance producer's EQ map (2026; docs/genres/trance/); MusicBrainz search API and AcousticBrainz low-level data (CC0; https://acousticbrainz.org/), measured 2026-11-25; everything else in docs/PRODUCTION.md "Sources". Also: Thinkspace Education, Great mixing advice can ruin your orchestral mix: https://thinkspace.ac.uk/blog/great-mixing-advice-can-ruin-your-orchestral-mix/ ; Beat Kitchen, Orchestral mixing: https://beatkitchen.io/guides/orchestral/11-orchestral-mixing/

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.eq_extreme` | shared | 3 dB; warn | hand-tuned | R1 |
| `spectrum.target_dev` | shared | ±4 dB to 4 kHz, ±6 dB above; no top-deficit clause; warn | hand-tuned | R2 |
| `mix.bus_compression` (new) | ratio and measured gain reduction of bus and mix-bus compressors | at most 2:1; at most 2 dB; warn | Beat Kitchen [R] | R3 |
| `mix.fx_allowed` (new) | effect types in the mix layer against the genre's deny list | no `ott`, no clipper, no air layer; error | [R] | R4 |
| `mix.returns_filtered` | shared | high-pass at least 200 Hz; low-pass at most 10 kHz; warn | [R] | R5 |
| `mix.low_end_mono` | shared | 0.9 below 80 Hz; off in `piano`; warn | [R]; hand-tuned | R6 |
| `mix.lead_level`, `mix.width`, `clarity.crest` | shared | off | overrides | |
