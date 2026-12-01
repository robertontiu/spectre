# Romanian folk for trap (genre `romanian`)

Romanian traditional material as the foundation of a trap beat: a folk tune or a theme in a named regional idiom, folk instruments in the lead and in the band, and a half-time kit with an 808 around them. Converted to v2 on 2026-11-30 from the v1 brief `docs/ROMANIAN.md` (its session: 004 "Tura" (144 bpm half-time, E "Romanian minor", 2:43, -10.5 LUFS, `--genre hiphop`)). Conventions: [docs/steps/README.md](../../steps/README.md); spec: [docs/V2.md](../../V2.md).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, loop-backs, where the bass lives, the tie-breaker, the manifest |
| [brief.md](brief.md), [melody.md](melody.md), [palette.md](palette.md), [harmony.md](harmony.md), [groove.md](groove.md), [form.md](form.md), [parts.md](parts.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step, in workflow order |
| [review/](review/) | the reviewer doc of each step (only the `[judge]` rules, as goals) |
| [reference.md](reference.md) | the v1 research, carried whole; opened by section, on demand |
| [anthem.md](anthem.md) | the national anthem as a given tune: verified melody, engine blocks, law, sources (the v1 section, carried whole) |

## Rules per step

| Step | [tool] | [judge] | [guide] | judge goals with the shared doc |
|---|---|---|---|---|
| brief | 2 | 3 | 5 | 9 |
| melody | 2 | 3 | 4 | 7 |
| palette | 3 | 2 | 3 | 5 |
| harmony | 2 | 1 | 2 | 5 |
| groove | 5 | 1 | 4 | 4 |
| form | 2 | 0 | 4 | 5 |
| parts | 2 | 2 | 2 | 6 |
| performance | 3 | 2 | 4 | 8 |
| detail | 1 | 1 | 2 | 5 |
| mix | 5 | 0 | 3 | 4 |
| holistic | 0 | 0 | 0 | 4 |
| master | 4 | 0 | 2 | 3 |

## Granularity basis

V2 2.3 makes a style its own genre when the research shows a different workflow or different measured targets.
- **Measured targets: yes.** Romanian fusion records have their own measured curve: `ro_fusion` (138 tracks, 6 artists, 1997-2022) matches `hiphop_2015` within 2 dB from 160 Hz up but carries 1.5-8.5 dB less at 31.5-80 Hz, at an estimated -10.9 LUFS; the acoustic scenes measure far apart from it (taraf: [master.md](master.md); the fanfare: the genre `fanfare`; the Transylvanian string band: the genre `transylvania_strings`).
- **Workflow: partly.** Against hip hop's row (`B → Loop[P+H+M] ⇄ G → ...`) the folk material comes first and is found, not invented in the loop: verified for this scene ([workflow.md](workflow.md)). Against the Latvian and Ukrainian rows the order is the same; this genre adds the X → M loop-back.
- **Idiom.** Its modes, aksak cells, band roles and ornament practice are its own and fill the step configs.
- **What does not belong here.** The acoustic Muntenian taraf dance is the genre `joc_tiganesc`. The Moldavian brass band is the genre `fanfare` (split out on 2026-12-01: [../fanfare/README.md](../fanfare/README.md)). The Transylvanian village string band (violin, contră, bowed bass) is the genre `transylvania_strings` (split out on 2026-12-01: [../transylvania_strings/README.md](../transylvania_strings/README.md)). The scenes that remain as master strands only are listed in "Open issues" 2.

## What came from the v1 doc, and where it is

| v1 section (docs/ROMANIAN.md) | Where it is now |
|---|---|
| The reference: Subcarpați | workflow.md (the scene's method); brief.md (foundation, never decoration) |
| Two layers of Romanian folk | melody.md (the doina shape), harmony.md, performance.md (free forms) |
| Instruments (and their engine names) | palette.md (roles, stand-ins); this file (pool) |
| Rhythms | groove.md (with the geampara correction) |
| Scales and modes | melody.md (with the regional correction) |
| For the hustle (session 004) | brief.md (drifts); groove.md, form.md, performance.md (guides) |
| The two dimensions; the shared core | brief.md (the subdivision); melody.md, parts.md, performance.md, form.md |
| Regions; scenes and eras | reference.md (whole, read on demand); distilled in palette.md, harmony.md, parts.md, melody.md |
| Rhythm cells per subdivision | groove.md (the whole table) |
| Mastering by subdivision | master.md (every setting and finding); mix.md |
| Current practice (2023-2026) | brief.md (the default; item 8), palette.md (stand-ins, gaps), this file (missing instruments) |
| Contradictions with the earlier briefs | melody.md (mode rule), groove.md (3-3-2), master.md; "What changed" below |
| Anthem: "Deșteaptă-te, române!" | anthem.md (whole); melody.md, brief.md, harmony.md, form.md (rules) |
| docs/voice/languages/ro.md | stays where it is; performance.md "Lead modes" points to it |
| MASTERING.md (Romanian sets), LESSONS.md (sessions 004, 010, 011, 021, remix pass) | master.md, mix.md; the guides of the step files |

Everything in the v1 brief is in [reference.md](reference.md) (and [anthem.md](anthem.md)) unchanged, so nothing is lost; the step configs distil it into rules and cite it by section title.

## What changed against v1, and why

- **Voices to instruments.** The v1 research is written around voices (singers, choirs, shouted couplets). Under V2 section 9 the lead is an instrument unless the prompt asks otherwise, so the vocal forms are carried as forms (call and answer, drone, upper line) and their voices as an opt-in ([performance.md](performance.md) "Lead modes"). Nothing about the voices is deleted: it is in reference.md.
- **Engine names to pool roles.** v1 maps each folk instrument to a v1 engine instrument; v2 casts from the genre pool, third-party first where the librarian found something acceptable (V2 8.2). The v1 names are kept in the pool table below.
- **"The engine synthesises every sound"** no longer holds for instruments (V2 8.1); it still holds for recordings of people and performances, which are never material ([palette.md](palette.md)).
- **The trap side is copied in, not referenced.** v1 called the beat side "a separate brief" (docs/CRAFT.md, docs/HIPHOP.md). Genres are flat in v2 (V2 2.3), so the trap bounds this genre needs (tempo, backbeat, 808, form, EQ map, master) are stated in its own configs, seeded by copy.
- **The master configuration gets strands of its own.** v1 mastered these tracks through `--genre hiphop` (and the Romanian scenes through `--genre joc --strand ...`). The strand table in [master.md](master.md) collects the same settings under this genre; no value is changed. engine/genres.json `romanian` (2026-12-01) carries the table's strand names, each pointing to the genre and strand that masters it, so `studio.py master --genre romanian --strand <name>` and `master.settings_from_genre` read the names of master.md.
- **Dorian #4 is not "the" Romanian scale.** The first v1 brief gave it as such; the granularity research corrected it (a Bihor, southern and lăutar trait). The mode rule in [melody.md](melody.md) follows the research.
- **3-3-2 is not geampara.** Geampara is short-short-long (2+2+3); 3-3-2 is named as a 4/4 approximation of an aksak feel ([groove.md](groove.md)).
- **"Percussion is essential"** holds for Muntenian, Moldavian and Maramureș bands and for wedding bands, not for the Transylvanian string trio ([palette.md](palette.md) "Nearest wrong sounds"; the trio itself is the genre `transylvania_strings`).

## Instrument roles and pool candidates

The ranking is the librarian's ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; licences verified there). `engine/genres/romanian/pool.json` (librarian, 2026-12-01). Folk instruments with no acceptable third-party samples stay on own synthesis or declared stand-ins (the same report, section 4).

**What the pool plays** (`engine/genres/romanian/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `brass` (`trumpet.vsco.open`), `double_bass` (`bass.upright.meatbass.pizz`), `darbuka` (`perc.darbuka.vcsl`). Own synths: `violin_lead`, `cimbalom`, `accordion`, `nai`, `fluier`, `cimpoi`, `cobza`, `clarinet`, `toba`, `kit`, `pluck`, `keys`, `pad`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: the brass colour plays the VSCO 2 CE trumpet (`trumpet.vsco.open`, rated positive); the VSCO solo violin and the VCSL recorders (fluier) were rated negative, the button accordion, the VSCO clarinet and the FreePats bagpipe (cimpoi) weak; no clean-licence cimbalom or cobza exists. The table is the librarian's research ranking, from before the measurement.

| Role | Ranked candidates (librarian) | v1 engine name | Note |
|---|---|---|---|
| trap 808 and drums | `own_synth` | `808`, trap kits | no drum-machine sample set with a stated clean licence was found |
| violin lead | `own_synth` > `vsco2ce` > `iowa_mis` | `violin` (lăutar articulations), `fiddle` | keep the synth for leads (the samples have no legato, portamento or ornaments); samples for pizzicato and section work |
| țambal (cimbalom) | `own_synth` > `musescore_general` | `cimbalom` | no clean third-party cimbalom; the GM dulcimer is a weak stand-in |
| accordion | `freepats_accordion` > `musescore_general` | none (missing in v1) | |
| nai (pan flute) | `musescore_general` | `nai` (a setting of the generic wind model) | **gap:** see "Open issues" 1 |
| fluier, caval (pipes) | `vcsl` > `freepats_misc` | `ney` played low, `nai` with more breath | a recorder stands in; no overtone flute (tilincă) |
| cobza | `own_synth` > `freepats_nylon` | `oud`, bright, damped | no cobza exists anywhere: a stand-in, to be declared |
| clarinet, taragot | `vsco2ce` > `iowa_mis` > `freepats_misc` | none | a clarinet stands in for the taragot |
| double bass | `meatbass` > `vsco2ce` | none (`ebass`, `cello` approximate) | a part, where cast |
| fanfare brass | `vsco2ce` > `war_tuba` > `iowa_mis` | none | no true section recordings: build from solo samples. Brass as a colour in a fusion track; the brass band itself is the genre `fanfare` |
| tobă, dobă, darbuka | `own_synth` > `vcsl` > `freepats_world_perc` > `swirly_drums` | `tom`, `darbuka`, claps, stomps | |
| cimpoi (bagpipe) | not ranked for this genre (`freepats_misc` is ranked for the Latvian and Ukrainian bagpipes) | `dudas` as a stand-in | |
| contră, zongoră, bucium, an arranger keyboard | not ranked | `viola`, `acguitar`, none, `organ` / `polysynth` | missing as instruments (v1 list, below) |

## Lead mode (V2 section 9)

Default: an instrument lead, the folk violin first. `vocal_ready`: no lead; a guide melody. `voice`: opt-in, replacing the instrument lead; Romanian words only through `hanami-ro` (approved by ear, 2026-11-26), never in a political track or with the anthem; docs/voice/languages/ro.md is the language profile. Details and sources: [performance.md](performance.md) "Lead modes".

## Open issues

1. **The nai has neither an acceptable sample nor an own synth.** The librarian found only the General MIDI pan-flute preset (MIT; `musescore_general`) and an amateur SF2 behind a login; and no dedicated own model exists: the engine's `nai` is a setting of the generic wind model it shares with `ney` (engine/instruments.py), which session 004 used. The nai is one of the tradition's lead instruments (the classic southern taraf, the folk orchestra). To do: build a nai model or find a clean sample set, and A/B it. Until then a nai line is a declared stand-in ([palette.md](palette.md)), and engine/genres/romanian/pool.json lists the nai under `wanted`. The engine's cimbalom synth (`cimbalom`) has never been ear-tested either; it is flagged in the pool, not judged.
2. **Scenes that are probably genres.** `fanfare` is a genre of its own since 2026-12-01 (the owner's decision; [../fanfare/README.md](../fanfare/README.md)) and is no longer a strand here. `transylvania_strings` is a genre of its own since 2026-12-01 as well (the owner's decision, "Split now"; [../transylvania_strings/README.md](../transylvania_strings/README.md)): its workflow, its kontra rhythms and its own reference list are there, and it is no longer a strand here. The taraf dance is `joc_tiganesc`. The strands `wedding_band`, `acoustic_unmeasured` and `urban_period` are still carried for their master settings only.
3. **`translate` for Romanian fusion: decided 0.3** (2026-12-01, hand-tuned; [master.md](master.md)): the measured curve is lighter below 80 Hz and has no dominant 808. engine/genres.json `hiphop.master_by_strand.ro_fusion` now carries it, as `joc`'s `fusion` strand did. Still unsourced: an A/B on laptop speakers would settle it.
4. **Aksak melodies fit the engine only approximately**: melodic notes sit on sixteenths of a four-beat bar; drum and chord patterns take any grid (v1's gap 10, still open).
5. **The workflow after Melody is inferred** ([workflow.md](workflow.md)).
6. **Missing instruments, ranked by how many subdivisions need them** (v1's list): accordion; clarinet, taragot, saxophone; brass; double bass; contră; zongoră; pipes and bucium; an arranger keyboard; a Romanian singing voice and shouted couplets; aksak melodic grids. The librarian now ranks third-party candidates for accordion, clarinet, double bass and brass (not yet evaluated by A/B); the rest are open.
7. **Nothing measures 2023-2026** (AcousticBrainz ends in 2022); true peak, PLR, LRA and width are unmeasured for every Romanian set.
8. **Hand-tuned bounds to calibrate:** the lead-level range, the ornament band, the mode-fit and cell-presence shares, the PLR and LRA bounds.
9. **Shouts and wordless voices** (strigături as a rhythmic layer; `vox2`): **resolved** by the owner's decision of 2026-12-01 (V2 section 9): wordless shouts and voices are instruments (`vox: "instrument"`), allowed in every mode and never the lead; sung words are voice mode (opt-in, `hanami-ro`).
10. **The manea (kyuchek) pattern** was not found in a source (v1's gap, still open).

## Sources

Per file. The v1 research's own source lists are in [reference.md](reference.md) and [anthem.md](anthem.md); what this conversion verified or could not open is in [workflow.md](workflow.md) "Sources".
