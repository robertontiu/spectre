# Chamber score: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). **A light step, after Parts** ([workflow.md](workflow.md)). The family of instruments was named in the brief and the roles were assigned by Parts; Palette chooses, for each role, the source from the pool, its articulation set and its preset, and auditions the fullest section. It may not change a role or a note: if the chosen source cannot play a part as written, it queues Parts. In the `piano` strand the step is not light: the piano, its felt and its distance are most of the record. Source ids resolve in the genre's README.

**Nearest wrong sounds** (for shared palette.general.R10; derived from the wrong feelings in [brief.md](brief.md), [I] where marked):
- ukulele, whistling, glockenspiel and handclaps used as cuteness (the twee ad) [R S8];
- a detuned music box over minor chords (reads as creepy, not tender) [I];
- a drum kit or a backbeat [R S1, M2];
- a synth pad standing in for strings (low strings read as a synth pad on a past track) [R M6];
- an 808-like bass added to chase the curve's sub [R M4].

## Rules

- **palette.chamber_score.R1** [judge] Acoustic instruments, or samples and models standing in for them, carry the music: no synthesizer is the lead or carries the theme, and any synth layer is named in the ledger as colour or sketch. *Source:* [R S25, M2] (brief.md "The shared core" 1).
- **palette.chamber_score.R2** [judge] Where a role is cast on a stand-in the mapping below rates weak, approximate or missing (the close piano, whistle, harp, ukulele, free reeds), the ledger says so under open items and names what was checked soloed. *Source:* the approximations are judged soloed ("Engine mapping" below).
- **palette.chamber_score.R3** [tool] Every part's notes fit the chosen source: its range, its longest note and its articulations exist in the definition. *Check:* `parts.range`, re-run here against the chosen definitions (and the definition's note-length ceiling). *Source:* the piano's notes are capped at 6 s and click on a long final chord [R M5]; pool definitions.
- **palette.chamber_score.R4** [guide] The top of the struck colours (glockenspiel, celesta, music box, vibraphone) is a casting decision: air for what is remembered and far, plainness for what is near. Choose mallet hardness and register for it. *Source:* [R M5, M6] (mix.md "Mixing and recording practice").
- **palette.chamber_score.R5** [guide] Choose the articulation set with the instrument: pizzicato, spiccato, legato and the swelling long bow for strings; `felt` for the piano. *Source:* "Engine mapping" below; shared palette.general.R16.
- **palette.chamber_score.R6** [guide] Noise is character only in the `piano` strand (creaks, hammers, pedal, breath belong there); none is wanted in a score. *Source:* [R S22, M2]. The engine has no mechanism noise.

## Shared rules, overridden

- palette.general.R5: off. Reason: an acoustic genre; the piano's low octave and the celli are the bass, and the low side image is kept ("Don't mono the low end of the side image as you might on other genres", [R S15]). `clarity.low_end_owner` is `"off"`.
- palette.general.R6: applies except for leads whose role is `bells` (glockenspiel, celesta, music box), for which `palette.lead_bite` is n/a (its `skip_roles` param; a warning for every other lead). Reason: their fundamentals lie above the 700 Hz-4 kHz band by register; a glockenspiel tune "reads dull by register alone" on the phone view [R M5].
- palette.general.R8: warn only. Reason: the same register effect misreads struck leads on `phone.top_end`; there are no noise instruments here. `phone.top_end` is `"warn"`.

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | core roles: `keys` or `lead` or `bells`; `strings` or `low-strings` or `acoustic` | eqmaps.json `chamberscore` |
| palette.general.R1 (`palette.in_pool`) | roles come from Parts; definitions from the pool | V2 8.3 |

## Engine mapping

What the pool plays (`engine/genres/chamber_score/pool.json`; the ratings and the measured reasons are there and in the README): sampled `piano`, `strings_section`, `flute`, `oboe`, `horn`, `contrabass`, `solo_cello`, `glockenspiel` and `harp`; own synths for `clarinet`, `bassoon`, `vibraphone`, `solo_violin`, `solo_viola` and `celesta`. The pool's `wanted` lists the woodwinds, the hall and the solo violin as weak.

Other colours of the idiom, from the engine (docs/MANUAL.md "Chamber score instruments", "Orchestra and trailer"):
| Need | Engine | Quality |
|---|---|---|
| piano, felted | the own `piano` with `felt` 0-1 (notes capped at 6 s) as the pool's fallback | the sampled grand is the narrator; the own model is soft and thin in close-up, with no pedal resonance |
| music box | `musicbox` (sine plus two decaying partials, fixed 2.5 s) | usable; no decay or brightness params, no winding slowdown |
| pizzicato | `strings_section` with `"pizz": true` or `/pz`; `cello`, `viola`, `violin` `/pz` | good |
| the swell | `strings_section` `"bow_env": "swell"`; the `horn`; `suscymbal`; `timpani` | good |
| acoustic guitar | `acguitar` (nylon or steel, strums, `chop`) | good |
| accordion, harmonium | `accordion` (built 2026-11-26) | an accordion; no harmonium or melodica |
| ukulele | `acguitar` nylon, high register | approximate: a full-size body, no re-entrant tuning |
| whistle | `nai` with low `breath`, `sine` | approximate: a pan flute, not lips; no whistled scoops: the weakest link |
| wordless colour | `vox2`, `vox2choir`, `choir` | usable as a wordless colour |

**Still missing:** toy piano, a real ukulele, a whistle, melodica, marimba, brushes, piano mechanism noise (hammers, dampers, pedal, creaks), a concert-hall response (the measured responses in the bank stop at rooms and a church, so the hall stays the engine's). The producer works with the approximations and judges each soloed.

## Current practice (2024-2026)

For a brief that asks for the newest sound; dated sources, nothing measured after 2022.
| # | Element | Source | Engine |
|---|---|---|---|
| 1 | The composer's piano as narrator, minimal and close, without much extra instrumentation | [R S24] | yes: the sampled `piano` |
| 2 | Felt and the mechanism as sound: felt on the hammers, mics inside the piano, creaks, pedal and breath kept | [R S22] | partly: `felt` on the own piano, `lofi` dust and wow; no mechanism noise |
| 3 | A hybrid ensemble: samples for the body, a few live soloists as recurring voices | [R S25] | yes: `strings_section` for the body, solo strings for the voices |
| 4 | Electronic sketch, acoustic finish: looping sketches orchestrated later; strings, marimba, balafon, a homemade gamelan | [R S25] | partly: no marimba or balafon |
| 5 | One family of instruments chosen for the story: wood only; no exotic clichés for nature; a single processed harmonium motif | [R S23, S25] | partly: guitar, `cimbalom`, `harp`, `accordion`, struck colours; no mandolin or recorder |
| 6 | Small, transparent orchestration: every instrument heard | [R S23] | yes (the producer's choice) |
| 7 | Minimalist cells that repeat and shift | [R S24, S4] | yes |
| 8 | Two depths: the close piano, the ensemble in a hall | [R S18] | yes: returns with pre-delay and filters |
| 9 | A dynamic master: dynamic complexity about 6-7, PLR 14 or more, mild peak limiting only | [R M2, S15] | yes: `dynamics` keep ([master.md](master.md)) |
| 10 | A tonal target by strand | [R M3] | yes: `chamberscore_ref`, `chamberscore_piano` |
| 11 | A spatial (Atmos) album version beside the stereo one | [R S18] | no (stereo only) |
| 12 | Brass for the big swell on the large features | [R S25] | yes: the `horn` |
| 13 | Length: standalone 3:00-4:30 (piano strand 3:47); cues 2:20-2:30 | [R M1, M2] | yes |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.range` | shared; re-run against the chosen definitions, with their note-length ceiling | error | pool definitions; [R M5] | R3 |
| `clarity.low_end_owner` | shared | off | [R S15] | override |
| `palette.lead_bite` | shared | off for `bells` leads | [R M5] | override |
| `phone.top_end` | shared | warn | [R M5] | override |
