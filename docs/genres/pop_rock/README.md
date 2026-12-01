# Pop rock (v2 genre config)

Genre id `pop_rock` (engine master configuration `rock`, EQ map `rock`). A band playing in a room: a played kit, bass guitar, double-tracked guitars, keys and a lead that sings; the song's shape comes from dynamics between sections. Written 2026-11-30 from the v1 brief `docs/POP_ROCK.md` (researched 2026-11, extended 2026-11-24/25) for the v2 build ([docs/V2.md](../../V2.md)). A flat genre: nothing is inherited.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified order (song first), the form sketch, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md), [palette.md](palette.md), [groove.md](groove.md), [parts.md](parts.md), [form.md](form.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | genre knowledge per step: rules `<step>.pop_rock.R<n>`, shared rules configured or overridden, checks needed |
| [review/](review/) | reviewer goals per step, derived from the `[judge]` rules |
| [reference.md](reference.md) | the whole v1 research, unchanged |

No `loop.md`: the genre does not use the Loop merge.

## Granularity: why this is its own genre, and what is a strand

- **Workflow:** the record-production model: Song first, then the band cast, the kit, the parts (with the bass), the form confirmed, the lead performed, sweetening ([workflow.md](workflow.md)). Verified this session on two producer accounts.
- **Measured targets:** `rock_2015` (408 tracks) with strand curves `rock_punk` and `rock_altpop`; -8.5 LUFS tested in the engine (PLR 7.5, LRA 4.0); tempo median 115-122 in every period 1995-2021; length medians 3:25-3:41; the lead at +0.2 dB over the band.

**Strands kept inside the genre:** `arena`, `punk`, `indie`, `altpop`, `folkpop`, `ballad`. The v1 research found the measurable differences are **between strands, not between periods**, and that they are small: every period and strand measured lies within about 4 dB of every other in every band (reference.md C). Loudness differs by period (the 1990s at -11) and is a master setting.

**A strand whose workflow differs:** the `altpop` / bedroom crossover is often track-first (a programmed beat or loop before the song) and its masters are far denser on the charts (-5.1 to -6.8 LUFS). Both tests of V2 2.3 lean toward a split, but its tag set is diluted with non-guitar indie pop, its loud masters are untested in the engine and no session exists. Kept as a strand with a workflow variant ([workflow.md](workflow.md)); **flagged for the owner or orchestrator**.

## What came from the v1 doc, and where it is now

| v1 section (`docs/POP_ROCK.md`) | Now in | Changed? |
|---|---|---|
| Configuration | brief.md (length, tempo, strands), song.md and form.md (form, section lengths), groove.md (meter), mix.md and master.md (loudness, dynamics, width, master) | the tempo check uses the measured middle half (95-135) and "typically 115-130"; v1's wider 100-150 was unsourced. "Role of the instrumental" is now the lead mode |
| The references | reference.md | kept as craft schools; under brief.general.R8 none is a target |
| Tempo and the kit | groove.md (the table and rules), palette.md (drum sound, tom tuning) | unchanged; the patterns stay marked as unsourced craft |
| Guitars; Bass and keys | parts.md (the table, R1-R7), palette.md (the pair, tones), performance.md (lead lines) | unchanged |
| Song form, and dynamics as the main tool | song.md (forms, lift tricks), form.md (order, lengths, the worked shape, lifts) | the worked 102-bar shape is kept as one example, with a warning not to copy it (form.general.R18) |
| Mixing and loudness | mix.md (R1, R2, R9), master.md | unchanged |
| The "vocal" role (instrumental) | melody.md (writing the sung line), performance.md (singing it on an instrument), palette.pop_rock.R5 | **changed:** v1's carrier was the wordless `vox`; v2's default is an instrument lead, and `vox` is a voice (opt-in). v1 itself found the `vox` buried and suggested a lead guitar or piano |
| Mixing the voice | mix.md (R1, R3, R4, R12), performance.md "Lead modes", melody.pop_rock.R4; chain and measurements whole in reference.md | applies in `voice` mode; the measured levels and wet-to-dry figures are also used for an instrument lead, marked [I] |
| Getting through depression; nearest wrong feelings | brief.pop_rock.R6; groove.pop_rock.R6, form.pop_rock.R5, R9, song.pop_rock.R8 use its tools; whole in reference.md | no longer a default: one brief's worked example |
| Engine mapping | the pool table below; reference.md | the v2 pool (`engine/genres/pop_rock/pool.json`) holds the instruments |
| Mastering (industry practice) | master.md; reference.md | unchanged; the `rock_modern` proposal stays superseded, as v1 says |
| What session 008 learned | palette.pop_rock.R2, R7; parts.pop_rock.R3; performance.pop_rock.R4; mix.md | unchanged |
| Layering and EQ carving | palette.md (band table), parts.md, mix.md (general moves, glue, slots); tables whole in reference.md; the map stays `engine/eqmaps.json` `rock` | "the engine has no buses yet" is out of date and marked in reference.md |
| Era assessment of the master target | master.md, mix.pop_rock.R5; whole in reference.md | unchanged |
| Eras, strands and the bleeding edge A-I | brief.md (strands, periods), palette.md and groove.md and parts.md (by period and strand), form.md (lengths, intros), master.md (F, H), palette.pop_rock.R9 (I); whole in reference.md | unchanged |
| Sources | reference.md | unchanged |

Also carried: [LESSONS.md](../../LESSONS.md) sessions 008 and 009, "Time feel as dramaturgy", "Fix low end by tuning", "Company, not victory", "Many feelings need one constant mechanism", "Put each feeling in time", and the remix-pass notes on 008 and 009 (the tonal layer on a ride, mono clarity and hard-panned guitars, gated loudness on a coda).

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) "pop_rock" (rankings by licence and content; the ranking from before the measurement of V2 8.4).

**What the pool plays** (`engine/genres/pop_rock/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `bass` (`bass.electric.growlybass`), `guitar_clean` (`guitar.electric.emily`), `piano` (`piano.grand.headroom`), `strings_pad` (`strings.ensemble.vsco`), `shaker` (`perc.shaker.vcsl`). Own synths: `kit`, `pad`, `keys`, `organ`, `acoustic_guitar`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: Emilyguitar, not FreePats' clean guitar (rated negative); Naked Drums plays but is rated weak as a kit (kick and hat fail the rise time; 2.4 GB of memory per kit track), so the kit stays own; the FreePats distorted guitar was rated negative (a sampled distorted guitar needs an amp stage and a cabinet response, and no cabinet IR library with an allowed licence was found).

| Role (EQ-map role) | Ranked candidates | Notes |
|---|---|---|
| drum kit (`kick`, `snare`, `perc`, `hats`, `cymbals`) | `naked_drums` > `drskit` > `muldjordkit` > `big_rusty` > `salamander_drumkit` > `own_synth` | a multi-microphone kit would also close engine gap I 4 (a kit heard through room and overheads); own: `kitkick`, `kitsnare`, `kittom`, `kithat`, `kitride`, `kitcrash` |
| electric bass (`bass`) | `growlybass` > `freepats_ebass` > `black_blue_basses` > `own_synth` | own: `ebass` |
| electric guitar, clean (`guitar`) | `freepats_eguitar` > `black_green_guitars` > `emilyguitar` > `own_synth` | own: `cleanguitar` |
| electric guitar, distorted (`guitar`) | `emilyguitar` > `freepats_eguitar` > `own_synth` | DI samples through the engine's amp, or own `eguitar` |
| acoustic guitar, steel (`acoustic`) | `own_synth` | no clean-licence set; own `acguitar` |
| piano (`keys`) | `salamander_grand` > `headroom_piano` > `own_synth` | |
| Hammond organ (`organ`) | `own_synth` > `freepats_organs` | additive synthesis is the instrument |
| tambourine, shaker (`perc`) | `vcsl` > `freepats_world_perc` > `own_synth` | |
| strings pad (`pad`) | `vsco2ce` > `own_synth` | |
| guitar cabinet IR | `own_synth` | not researched to a verified licence; the engine's cabinet stays |
| lead (`lead`) | a lead guitar from the rows above, the piano, or an own synth lead | bends and slides are missing on guitar (reference.md I 2) |

## Lead mode (V2 section 9)

- **`instrument` (default):** an instrument sings the melody: a lead guitar, a piano, a synth lead, with a second instrument doubling or answering late in the song. The wordless `vox` is a voice and is not used. The lead's level and wet-to-dry targets are the measured rock vocal figures, applied to an instrument (marked [I] in mix.md).
- **`vocal_ready`:** a song for a singer to add elsewhere: no lead instrument; the sung melody exported as `exports/guide_melody.mid` with a reference stem; the guitars keep their 1-2.6 kHz slot open and the 300 Hz-3 kHz window is watched in sections with the guide; fills and lead lines sit between the phrases.
- **`voice` (opt-in, experimental):** the voice replaces the instrument lead (instruments answer between phrases). reference.md "Mixing the voice" holds the researched chain, the measured level (-1 to +0.5 LU in a chorus), the wet-to-dry figures and the word-check procedure; expect 50-60% of words on a dense guitar chorus at best.

## Rule counts

| Step | [tool] | [judge] | [guide] | [judge] shared + genre |
|---|---|---|---|---|
| brief | 1 | 2 | 4 | 6 + 2 |
| song | 3 | 2 | 3 | 2 + 2 |
| harmony | 2 | 1 | 3 | 4 + 1 |
| melody | 4 | 1 | 3 | 4 + 1 |
| palette | 3 | 2 | 4 | 3 + 2 |
| groove | 5 | 1 | 4 | 3 + 1 |
| parts | 5 | 2 | 4 | 4 + 2 |
| form | 3 | 3 | 4 | 5 + 3 |
| performance | 4 | 2 | 3 | 6 + 2 |
| detail | 2 | 1 | 2 | 4 + 1 |
| mix | 5 | 2 | 7 | 4 + 2 |
| holistic | 1 | 0 | 2 | 4 + 0 |
| master | 5 | 1 | 4 | 3 + 1 |

110 rules. The Song reviewer applies song, harmony and melody goals together (4 + 5 + 5 across three docs); each doc stays at or under 8.

## Open issues

1. **The form sketch.** The Song step proposes the section order in its ledger and Form locks it later ([workflow.md](workflow.md)). It needs a place in the ledger shape and a reader in Groove and Parts. The alternative is to move Form before Groove for this genre; the evidence (arranging in pre-production, before tracking) would support that too.
2. **The `altpop` strand** as a workflow variant or its own genre (above).
3. **Harmony is thinly sourced in v1.** The harmony config is mostly the shared doc plus [I]; a pass over a chord-progression corpus for pop rock would give it measured content.
4. **Unsourced craft, kept and marked:** drum patterns, hat and ride usage, fills, half-time, the lift tricks, humanizing amounts, the ballad tempo range.
5. **Vocal figures applied to an instrument lead** (level, wet-to-dry, breath lengths) are transfers; the owner's ear on the first v2 pop rock track should confirm or move them.
6. **Not measured:** anything tonal after 2021; indie, folk-pop and ballad strands; the pop rock tag's loudness; a rock-only width figure.
7. **Engine gaps carried from v1** (reference.md I): one amp voicing, no bends or slides on the engine's own `eguitar` synth (bank guitars bend, scoop, fall, doit and vibrate on the pitch wheel and articulate per section since 2026-12-01: performance.md R7), no spring or tape echo, no two-microphone kit, no width by section, an untested denser master.
8. **New checks** to build and calibrate on sessions 008 and 009: `song.forms_and_sketch`, `song.first_chorus_time`, `harmony.forms_differ`, `melody.syllable_rate`, `palette.guitar_pair`, `groove.section_patterns`, `groove.playable_kit`, `groove.fill_density`, `parts.pair_differs`, `parts.bass_kick_lock`, `form.timing_marks`, `detail.sweetening_level`, `mix.stage`, `mix.lead_slot`, `mix.wet_dry`, `master.no_inversion`; shared with the other two genres: `groove.backbeat_share`, `palette.kick_sub_tuning`, `detail.dropout_depth`.
