# Contemporary jazz: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). A **light** step ([workflow.md](workflow.md)): the writing carries the genre; the sounds are a small acoustic group, or the same group with electric colours.

## Roles and the pool

**What the pool plays** (`engine/genres/jazz_contemporary/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `upright_bass` (`bass.upright.meatbass.pizz`), `kit` (`kit.jazz.virtuosity`), `archtop_guitar` (`guitar.archtop.shinyguitar`), `electric_piano` (`ep.rhodes.jrhodes3d`), `electric_bass` (`bass.electric.growlybass`), `electric_guitar_clean` (`guitar.electric.emily`), `shaker` (`perc.shaker.vcsl`), `cowbell` (`perc.cowbells.vcsl`). Own synths: `lead_sax`, `synth_pad`, `kit_brushes`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking below: the Headroom piano plays, not the Salamander (rated weak against the own `jazzpiano`); Growlybass, not FreePats' electric bass (rated negative: nothing sounds above A2); Emilyguitar, not FreePats' clean guitar (rated negative); the brushes stay own (Swirly Drums rated weak). The room keeps the engine reverb: the Aachen AIR rooms (T20 0.24-0.84 s) are in the bank as `ir` definitions and play through a return of type `ir` (docs/MANUAL.md "Bank instruments"), but none is the room of about 3 s the jazz mix describes, so `room_reverb` is rated weak.

Below are the roles and the librarian's ranked candidates ([instrument-research.md](../../v2/instrument-research.md) section 3, `jazz_contemporary`; the research ranking from licence, content and reviews, before the measurement). `own_synth` first means the engine's own instrument is expected to stay.

| Role (EQ-map role) | Ranked candidates | Strand | Note |
|---|---|---|---|
| piano (`piano`, or `lead`) | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` | both | usually the centre of the group: ostinato in the left hand, theme in the right |
| upright bass (`bass`) | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` | acoustic | pizzicato; carries the ostinato |
| electric bass (`bass`) | `freepats_ebass` > `growlybass` > `black_blue_basses` > `own_synth` | groove | |
| drum kit, sticks (`kick`, `snare`, `ride`) | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` | both | a jazz kit played with more weight than in swing |
| drum kit, brushes (`snare`) | `swirly_drums` > `drskit` > `own_synth` | acoustic | ballad sections |
| archtop guitar (`guitar`) | `shinyguitar` > `black_green_guitars` > `own_synth` | acoustic | |
| electric guitar, clean (`guitar`) | `black_green_guitars` > `freepats_eguitar` > `emilyguitar` > `own_synth` | both | |
| electric piano (`ep`) | `jrhodes3d` > `greg_sullivan_ep` > `own_synth` | groove | |
| lead sax (`lead`) | `own_synth` > `mtg_solo_sax` > `weresax` > `vcsl` | both | samples have 2 velocity layers and no legato; the engine `sax` stays for leads |
| synth pad (`pad`) | `own_synth` | groove | |
| aux percussion (`perc`) | `vcsl` > `freepats_world_perc` | both | shakers, frame drum, bells |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` | both | |

Not in the librarian's table for this genre: trumpet and vibraphone as leads (the swing combo's rows give `vsco2ce` > `iowa_mis` > `own_synth` and `vcsl` > `iowa_mis` > `own_synth`). A request to the librarian if a brief needs them.

**EQ-map roles.** v1's `jazz` map has `voice`, `bass`, `kick`, `snare`, `ride`, `guitar`, `piano` [R: reference.md "EQ map"]. This config adds `lead`, `ep`, `pad` and `perc`: [mix.md](mix.md), README open issue 4.

**Core roles** for `clarity.role_empty`: `bass`, `kick` or `ride` (the pulse), `piano` or `lead` (whoever has the theme).

## Nearest wrong sounds (palette.general.R10 reads this list)

- a programmed drum machine or trap hats as the kit (that is jazz-hop: [R: reference.md "Bleeding edge"]);
- a glossy digital electric piano with chorus, a soprano saxophone in a long reverb (smooth jazz) [I];
- vinyl crackle and tape wobble laid over the group (lo-fi) [I];
- a feathered, inaudible kick and a ride that only plays the swing pattern, in a straight-eighth piece (the swing combo's kit in the wrong genre) [I];
- in the `acoustic` strand: any synth, electric bass or electric piano, unless the brief asks;
- reverb as a wash that hides the ostinato's attacks.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles as above; in `vocal_ready` mode `lead` is not required | [I] |
| palette.general.R5, sub line | acoustic: 100 Hz, low-end roles `bass` and `kick`. groove: 150 Hz (shared), low-end roles `bass`, `kick`, `sub` | the measured low end: both strands carry 8-10 dB more at 63-100 Hz than the vocal swing combo, the groove strand 6.5 dB more at 31.5 Hz than the acoustic [R: reference.md "Tonal balance"]; the lines are hand-tuned |
| palette.general.R6 | as shared | hand-tuned (shared) |

## Rules

- **palette.jazz_contemporary.R1** [tool] The cast has 3 to 6 players including a bass (upright or electric) and a drum kit, unless the brief's `deviation` names another line-up. In the `acoustic` strand no instrument with the role `ep`, `pad`, `sub` or an electric bass is cast unless the brief names it. *Check:* `palette.cast`. *Source:* the reference lists by strand [R: reference.md]; the limits are hand-tuned.
- **palette.jazz_contemporary.R2** [judge] The palette names the instrument or instruments that will carry the ostinato and, for each, the articulation that gives a defined attack (a piano's lower register played detached, pizzicato bass, a muted guitar). A cast whose only ostinato carrier is a sustained or slow-attack sound fails. *Source:* strong cues from drums and bass let a listener find the meter again [V: Orco]; [I] for the floor.
- **palette.jazz_contemporary.R3** [guide] One changed sound is enough to mark the strand or the track: a damped or prepared piano register, an electric piano for one section, a bass played with the bow in the intro. Bands in this idiom limit themselves to what the group can play live. *Source:* [V, search result text only: Relix and Electronic Sound on GoGo Penguin; workflow.md]; palette.general.R18.
- **palette.jazz_contemporary.R4** [guide] Choose a kit and tuning that carry a backbeat and a ride pattern alike: a 20" kick with some weight, a snare that speaks at low velocity. *Source:* the drum layer is most often a 2/4 or 4/4 backbeat [V: Schumann 2.8]; a "light, airy, ride cymbal based feel" with "a possible suggestion of a backbeat" [V: Cruise Ship Drummer 2012]; [I].
- **palette.jazz_contemporary.R5** [guide] The piano's low register and the bass will share the ostinato: check their pair on the stack view before anything else and decide who owns 60-120 Hz. *Source:* palette.general.R15; PRODUCTION.md 2 [R].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: 3 to 6 players with a bass and a kit, no electric roles in the `acoustic` strand, the ostinato's carrier named with an articulation that has a defined attack. Free: which instruments, the electric colours of the `groove` strand, every tone setting. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.cast` (new; shared with `jazz_cool`) | number of players; presence of a bass and a drum kit; roles not allowed for the strand | 3-6 players; no `ep`, `pad`, `sub` or electric bass in `acoustic` unless named in the brief; error | this config | R1 |
| `palette.in_pool`, `palette.roles_declared` | as shared | error | shared | palette.general.R1, R2 |
| `clarity.role_empty` | core roles in the fullest loop | error | this config | palette.general.R3 |
| `clarity.low_end_owner` | non-low-end stems below the strand's sub line (100 Hz, bass and kick; `groove`: 150 Hz, bass, kick and sub, in `strands.groove`) | at least 12 dB down; warn | hand-tuned | palette.general.R5 |
| `clarity.stack_overlap`, `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared | shared | palette.general |

## Sources

[V] Orco 2025; Schumann; Cruise Ship Drummer 2012 (URLs in [workflow.md](workflow.md) and [reference.md](reference.md)). [R] docs/v2/instrument-research.md sections 3-5; [reference.md](reference.md); docs/PRODUCTION.md 2.
