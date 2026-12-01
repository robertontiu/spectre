# Joc țigănesc: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). A **light** step: casting the band, right after Brief ([workflow.md](workflow.md), change 1). Background: [reference/band-and-patterns.md](reference/band-and-patterns.md) ("Instruments and roles", "Chitară rece", "Engine mapping"), [reference/mix-and-master.md](reference/mix-and-master.md) ("Layer roles").

## The band

| Role | Instrument (default strand `taraf`) | Bank / engine | Note |
|---|---|---|---|
| `lead` | violin (the primaș) | **own synth `violin`** first (`vsco2ce`, `iowa_mis` after) | the sampled solo violin has no legato, portamento or ornaments; the synth is controllable (graces, mordents, trills, false trills, slides, falls, double stops, `cold`) [R: docs/v2/instrument-research.md 5] |
| `afterbeat` | guitar chops (the țiitură; the cobza's job in older tarafs) | own `acguitar` (nylon by default, `chop`) > `freepats_nylon` > `shinyguitar` | dry by design |
| `afterbeat` (other) | accordion; țambal (cimbalom) | `freepats_accordion` > `musescore_general`; **own synth `cimbalom`** | **the cimbalom has no acceptable third-party sample** (only paid libraries or unclear licences; the GM "Dulcimer" is a weak stand-in) [R: instrument-research.md 4] |
| `bass` | double bass (v1 used `ebass`, a bass guitar, fingers) | `meatbass` > `vsco2ce` > `iowa_mis`; own `ebass` | the sampled double bass is new in v2: a string bass is the taraf's own instrument [R: reference/tradition.md] |
| `drum` | tobă (boom, cinel, both, rim); tobă mică (snare) | own `toba` > `vcsl` > `freepats_world_perc`; `kitsnare` | percussion is essential |
| `dancers` | handclaps, finger snaps | own `handclap`, `snap` | they are the room |
| `colour` | darbuka (modern wedding colour); clarinet; second violin or viola (contră) | own `darbuka`; `vsco2ce` > `iowa_mis` > `freepats_misc`; own `violin`/`viola` | not in the plain `taraf` casting unless the brief asks |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R2, roles | `lead`, `afterbeat`, `bass`, `drum`, `dancers`, `colour`, `shadow` (a doubling of the lead), `room`, `call` (wordless) | [R: mix-and-master.md "Layer roles"]; names are a proposal |
| palette.general.R3, core roles | `lead` (not in `vocal_ready`), `afterbeat`, `bass`, `drum` | "the violin leads throughout; guitar and bass hold the dance; percussion carries the dancers' feet" [R: Configuration, Role] |
| palette.general.R5, sub line | 120 Hz; below it only `bass` and the tobă's boom | [R: Configuration, "Low end and width"] |
| palette.general.R10, nearest wrong sounds (`taraf`) | a synthesizer sheen or pad; a drum machine; an electric violin; chorus or long reverb on everything; fanfare brass (trumpets, tuba); a sobbing, vibrato-on-everything violin tone | [R: reference/tradition.md "Nearest wrong feelings"] |

## Rules

- **palette.joc_tiganesc.R1** [tool] In strand `taraf` every instrument is acoustic: no synthesizer, drum machine, electric guitar or electric violin, and no layer with the role `pad`, `air` or `sub`. *Check:* `palette.in_pool` (the pool lists instruments per strand) and `palette.roles_declared` (forbidden roles). *Source:* the dry acoustic reading of the brief's sound; "no `ott`, no `clip`, no air layer" [R: band-and-patterns.md "Chitară rece"; mix-and-master.md "How to build it"].
- **palette.joc_tiganesc.R2** [tool] There is exactly one `bass` instrument, and nothing else but the tobă's boom has energy below 120 Hz. *Check:* `palette.roles_declared` (count) and `clarity.low_end_owner`. *Source:* "one bass ... the only low instrument besides the drum" [R: mix-and-master.md "Layer roles"].
- **palette.joc_tiganesc.R3** [tool] A țambal role is cast on the own `cimbalom` synth, not on a General MIDI dulcimer or another stand-in. *Check:* `palette.in_pool` (the pool has no other entry for the role). *Source:* [R: instrument-research.md 4]; owner note 2026-11-30.
- **palette.joc_tiganesc.R4** [judge] Stacks are doublings of the lead, not built sounds: any second layer on the lead is declared a `shadow` (a second violin, the țambal or the accordion at the third, sixth or octave) and the palette says in which part of the form it is meant to sound. A lead stack with a layer that supplies "width", "air" or "body" fails. *Source:* "the 'layers' of the lead are doublings"; "use it only where the tune climbs" [R: mix-and-master.md "Layer roles", "How to build it"].
- **palette.joc_tiganesc.R5** [judge] The violin's tone is stated against the brief's sound world: for the dry acoustic reading the palette gives the `cold` setting and says how the "wide, slow vibrato" on long notes is kept; a fully cold violin (`cold` 1) with that vibrato lost, on a `taraf` brief, fails unless the brief asks for it. *Source:* "a fully cold violin loses the wide, slow vibrato that defines the lăutar sound, so somewhere around 0.3-0.6 keeps both" [R: band-and-patterns.md]; session 010 used 0.45 [R].
- **palette.joc_tiganesc.R6** [guide] Few sources, each whole: five dry instruments and one shared room make the band. *Source:* [R: mix-and-master.md "An acoustic band is not carved like a synth mix"].
- **palette.joc_tiganesc.R7** [guide] The afterbeat instrument is chosen for its chop: short, damped, percussive. Accordion or țambal can double it for width and sustain in the hot rounds. *Source:* [R: mix-and-master.md "Layer roles"].
- **palette.joc_tiganesc.R8** [guide] Tune the tobă away from the bass's notes at the source. *Source:* [R: band-and-patterns.md "What session 010 learned"]; palette.general.R15.
- **palette.joc_tiganesc.R9** [guide] The room is a choice of world: a short small room for the dry taraf; the long plate the lăutari themselves ask for ("opened" the sound) for a studio or wedding-band reading. *Source:* Stoichiță 2024 [R: reference/voice-mode.md "The space musicians ask for"].
- **palette.joc_tiganesc.R10** [guide] Engine quirks of the own synths: the tobă's `rim` stroke defaults about 18 dB low; `dark` and `bow_noise` barely change the violin above 10 kHz. *Source:* [R: LESSONS.md, 010].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: an all-acoustic band in strand `taraf`, exactly one bass and a low end left to it and the tobă, the țambal on the own `cimbalom` synth, second layers on the lead declared as shadows, the violin's tone stated against the brief. Free: who is in the band, the tone settings, where a shadow is used. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- palette.general.R13 (movement in the sound): not used. Reason: the band's life is in the playing. Source: [R: mix-and-master.md].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.in_pool` | per-strand instrument lists; the țambal role resolves only to own `cimbalom` | error | instrument-research.md | R1, R3 |
| `palette.roles_declared` | forbidden roles `pad`, `air`, `sub` (strand `taraf`); exactly one `bass` | error | reference | R1, R2 |
| `clarity.low_end_owner` | energy below 120 Hz outside `bass` and the tobă | at least 12 dB down; warn | shared; reference | R2 |
| `clarity.role_empty` | core roles as configured | error | this config | palette.general.R3 |
| `clarity.stack_overlap`, `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared | shared | palette.general |

## Sources

[R] reference/band-and-patterns.md, reference/mix-and-master.md, reference/tradition.md, the former reference/voice-mode.md (in git history); docs/v2/instrument-research.md 3-5; docs/LESSONS.md (010).
