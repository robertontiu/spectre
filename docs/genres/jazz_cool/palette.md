# Cool jazz: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). In this genre Palette is a **full** step ([workflow.md](workflow.md)): the casting decides what Parts can write.

## What the step decides here

1. **Who carries lines.** Cool jazz ensembles have three to eight players (nine in the nonet) and often add instruments that are unusual in jazz: flute, French horn, oboe, cello, flugelhorn, vibraphone, tuba [V: Carnegie Hall "Cool Jazz"; Wikipedia "West Coast jazz"].
2. **Who pairs with whom.** The nonet was built around paired instruments: trumpet with alto (the melody), trombone with French horn (the harmonies), baritone with tuba (the counterpoint), over piano, bass and drums [V: Wikipedia "Birth of the Cool", on "Move"]. Pair by register and by how well two tones fuse.
3. **Piano or no piano.** Some groups left out the piano, guitar or any chordal instrument, which gave a more open, freer sound [V: "West Coast jazz"]. `chordal: none` moves the whole harmony into the bass and the horn lines ([parts.md](parts.md) R9).
4. **The tone of every instrument.** Light, soft, little or no vibrato, middle register: "softer tonal colors" [V: Carnegie Hall]; "moderate volume ... low vibrato" [V: Columbia Jazz Glossary]; Lee Konitz "used almost no vibrato"; Mulligan learned "the art of underblowing" from Thornhill, and Davis wanted the instruments "to sound like human voices singing" [V: Wikipedia "Cool jazz", "Birth of the Cool"].

## Roles and the pool

**What the pool plays** (`engine/genres/jazz_cool/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `upright_bass` (`bass.upright.meatbass.pizz`), `kit` (`kit.jazz.virtuosity`), `archtop_guitar` (`guitar.archtop.shinyguitar`), `trumpet` (`trumpet.vsco.open`), `french_horn` (`horn.vsco.sus`), `tuba` (`tuba.wartuba`), `flute` (`flute.vsco`), `baritone_sax` (`sax.baritone.bear`). Own synths: `lead_alto_sax`, `lead_tenor_sax`, `trombone`, `vibraphone`, `kit_brushes`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking below: the Headroom piano plays, not the Salamander (rated weak against the own `jazzpiano`). The harmon-muted trumpet has real samples (`trumpet.vsco.harmon`, playable by `def`) but no legal reference to measure against, so it is rated weak and stays under `wanted`; the trombone and the vibraphone were rated weak. The room keeps the engine reverb: the Aachen AIR rooms (T20 0.24-0.84 s) are in the bank as `ir` definitions and play through a return of type `ir` (docs/MANUAL.md "Bank instruments"), but none is the room of about 3 s the jazz mix describes, so `room_reverb` is rated weak.

Below are the roles and the librarian's ranked candidates ([instrument-research.md](../../v2/instrument-research.md) section 3, `jazz_cool`; the research ranking from licence, content and reviews, before the measurement). `own_synth` first means the engine's own instrument is expected to stay.

| Role (EQ-map role) | Ranked candidates | Note |
|---|---|---|
| piano (`piano`) | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` | optional; at most one comper (R1) |
| upright bass (`bass`) | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` | pizzicato; core role |
| drum kit, sticks (`kick`, `snare`, `ride`) | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` | a jazz kit; core role (the ride or the brushes carry the time) |
| drum kit, brushes (`snare`) | `swirly_drums` > `drskit` > `own_synth` | the only free library with real brush stirs is a punk/indie kit by design: audition it against the own synth |
| archtop guitar (`guitar`) | `shinyguitar` > `black_green_guitars` > `own_synth` | optional comper or second line |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` | small rooms suit the "one room" sound |
| trumpet, harmon mute (`lead` or `horn`) | `vsco2ce` > `own_synth` | |
| trumpet, open (`lead` or `horn`) | `vsco2ce` > `iowa_mis` > `own_synth` | ranking taken from the swing combo's "lead trumpet" row: the librarian's `jazz_cool` table lists only the muted trumpet |
| lead alto sax (`lead` or `horn`) | `own_synth` > `mtg_solo_sax` > `weresax` > `iowa_mis` | the samples have 2 velocity layers and no legato; the engine `sax` models slurs, subtone and late vibrato |
| lead tenor sax (`lead` or `horn`) | `own_synth` > `mtg_solo_sax` > `vcsl` | as above |
| baritone sax (`horn`) | `bear_sax` > `mtg_solo_sax` | `bear_sax` has subtone |
| French horn (`horn`) | `vsco2ce` > `iowa_mis` | |
| tuba (`horn`) | `war_tuba` > `vsco2ce` > `iowa_mis` | a melodic low voice here, not the bass |
| trombone (`horn`) | `vsco2ce` > `iowa_mis` | |
| vibraphone (`lead` or `horn`) | `vcsl` > `iowa_mis` > `own_synth` | motor off or slow |
| flute (`horn`) | `vsco2ce` > `iowa_mis` | |
| flugelhorn (`lead`) | `own_synth` | no free library; a soft trumpet stands in [R: instrument-research.md section 4] |

Gaps the librarian reported that matter here: no legato or scoops on any sampled horn; no true section recordings (pairs are built from solo instruments); VSCO 2 CE has no legato. Samples are dry (Iowa is anechoic): they need the room.

**EQ-map roles.** The v1 `jazz` map has `voice`, `bass`, `kick`, `snare`, `ride`, `guitar`, `piano` [R: reference.md "EQ map"]. This config uses `lead` for the head-carrying instrument and `horn` for every other wind and the vibraphone when it plays lines. Both are new roles: see [mix.md](mix.md) and README open issue 4.

**Core roles** for `clarity.role_empty`: `bass`, `ride` (or brushes on `snare`), `lead`.

## Nearest wrong sounds (palette.general.R10 reads this list)

Carried from v1 [R: reference.md "Nearest wrong sounds"] and extended for this genre:
- a bright, loud lead trumpet in the high register; a honking, growling or altissimo tenor (that is the swing-era or R&B tenor, the opposite pole) [V: Carnegie Hall: middle registers, soft tone; I for the examples];
- wide, constant vibrato on any wind;
- a loud, pop-compressed kick, or a snare backbeat on 2 and 4;
- an electric bass or a sustained bass synth;
- a big hall: the group is in a room;
- an electric piano or synth pad (that reads as fusion or as `jazz_contemporary`) [I];
- two chordal instruments comping at once.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles `bass`, `ride` (or brushes), `lead`; in `vocal_ready` mode `lead` is not required | [I] |
| palette.general.R5, sub line | 100 Hz; low-end roles: `bass` only. The kick is a feathered pulse, not a low-end source | [R: reference.md "Low end and top end"]; 100 Hz hand-tuned |
| palette.general.R6 | as shared (lead bite 700 Hz-4 kHz within 12 dB) | hand-tuned (shared) |
| palette.general.R8 | applies to brushes and cymbals: a synthesized brush sweep is noise | [R: LESSONS.md "The top end is where synthesized noise gives itself away"] |

## Rules

- **palette.jazz_cool.R1** [tool] At most one instrument is cast as the comper (`function: comp`), and the palette declares `chordal` as `piano`, `guitar`, `vibraphone` or `none`. A second chordal instrument, if cast, is declared a line instrument (the vibraphone beside a piano). *Check:* `palette.cast`. *Source:* two compers at once clash [R: reference.md "Why one comper" (Levine)]; the pianoless group [V: Wikipedia "West Coast jazz"].
- **palette.jazz_cool.R2** [tool] The cast has 3 to 9 players, including an upright bass and a drum kit, unless the brief's `deviation` names a smaller group. *Check:* `palette.cast`. *Source:* three to eight players [V: Carnegie Hall]; the nonet [V: "Birth of the Cool"]. The drummerless trio (Jimmy Giuffre) exists and is the deviation case [B].
- **palette.jazz_cool.R3** [judge] For every wind instrument the palette names the articulation or preset that gives a sustained note without vibrato and a soft attack, or states that the definition has none and which control stands in. *Source:* little or no vibrato, soft tone [V: Carnegie Hall; Columbia Jazz Glossary; Wikipedia "Cool jazz"].
- **palette.jazz_cool.R4** [judge] Where two or more line instruments are cast, the palette states the pairs or the order of voices from top to bottom (who doubles or harmonises whom), so that Parts receives a plan and not a list. *Source:* paired instruments [V: "Birth of the Cool"].
- **palette.jazz_cool.R5** [guide] Cast for blend, not contrast: neighbours in register, similar attack. This reverses palette.general.R12 inside a horn pair (contrast still holds between the horns and the rhythm section). *Source:* Gioia's description of the nonet blending horn voices "like a choir" rather than pitting them against each other [V: "Birth of the Cool"].
- **palette.jazz_cool.R6** [guide] Prefer the instrument whose soft dynamic layer is good over the one with more layers at forte. Most of the track is played at piano to mezzo-forte. *Source:* "moderate volume" [V: Columbia Jazz Glossary]; [I].
- **palette.jazz_cool.R7** [guide] Brushes are the default for heads and ballads; sticks on the ride for solos at medium tempo and above. Mallets on toms and cymbals are a colour of the chamber groups. *Source:* [R: reference.md "Per player"]; Chico Hamilton's "subtle rhythmic control" in a chamber-like group [V: Wikipedia "Cool jazz"]; the mallets are [B].
- **palette.jazz_cool.R8** [guide] A harmon-muted trumpet close to the microphone is this genre's most recognisable single sound; use it for the head only if the brief's feeling is intimate. *Source:* [B: the Davis recordings of the 1950s]; [I].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: at most one comper and a declared `chordal`, 3 to 9 players with an upright bass and a kit, a soft, vibrato-less sustained articulation named for every wind, the order of the line voices. Free: which instruments, which pairs, every tone setting. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- palette.general.R12: off inside a declared horn pair. Reason: the genre's ensemble sound is fused pairs (palette.jazz_cool.R5). It stays on everywhere else. Source: "Birth of the Cool" [V].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.cast` (new) | number of players; presence of `bass` and a drum kit; number of instruments with `function: comp`; `chordal` field present and one of four values | 3-9 players; at most 1 comper; error | Carnegie Hall; Levine via reference.md | R1, R2 |
| `palette.in_pool`, `palette.roles_declared` | as shared | error | shared | palette.general.R1, R2 |
| `clarity.role_empty` | core roles `bass`, `ride`, `lead` in the fullest loop | error | this config | palette.general.R3 |
| `clarity.stack_overlap` | as shared; a declared horn pair counts as one stack whose layers may share a region | warn | shared; exemption [I] | palette.general.R4 |
| `clarity.low_end_owner` | non-`bass` stems at least 12 dB down below 100 Hz | warn | hand-tuned | palette.general.R5 |
| `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared | shared | palette.general.R6-R8 |

## Sources

[V] Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary "cool jazz"; Wikipedia "Cool jazz", "Birth of the Cool", "West Coast jazz" (URLs in [workflow.md](workflow.md)). [R] docs/v2/instrument-research.md sections 3-5; [reference.md](reference.md); docs/LESSONS.md. [B] the recordings named.
