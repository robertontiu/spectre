# Ukrainian folk for trap (genre `ukrainian`)

Ukrainian traditional material as the foundation of a trap beat: a folk tune or a theme in a named regional idiom, folk instruments in the lead and in the band, and a half-time kit with an 808 around them. Converted to v2 on 2026-11-30 from the v1 brief `docs/UKRAINIAN.md` (its session: 005 (140 bpm half-time, E Ukrainian Dorian, 3:01, -10.5 LUFS, `--genre hiphop`)). Conventions: [docs/steps/README.md](../../steps/README.md); spec: [docs/V2.md](../../V2.md).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, loop-backs, where the bass lives, the tie-breaker, the manifest |
| [brief.md](brief.md), [melody.md](melody.md), [palette.md](palette.md), [harmony.md](harmony.md), [groove.md](groove.md), [form.md](form.md), [parts.md](parts.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step, in workflow order |
| [review/](review/) | the reviewer doc of each step (only the `[judge]` rules, as goals) |
| [reference.md](reference.md) | the v1 research, carried whole; opened by section, on demand |

## Rules per step

| Step | [tool] | [judge] | [guide] | judge goals with the shared doc |
|---|---|---|---|---|
| brief | 2 | 3 | 4 | 9 |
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
- **Measured targets: thin.** The electro-folk set (n 23, 2014-2022) is within 3.5 dB of `hiphop_2015` in every band, so the default strand has **no** target of its own. The acoustic ethno-fusion set (`ua_dakhabrakha`, 48 tracks of one act) differs by 6-7.4 dB at 6.4-12 kHz, but it is a stop-gap and belongs to a strand whose workflow is not verified.
- **Workflow: partly.** Against hip hop's row the folk material comes first: supported for this scene, less firmly than for the other two ([workflow.md](workflow.md)). Against the Romanian and Latvian rows the order is the same.
- **Idiom.** Modes by region and layer, the textures that close to a unison, the kolomyika and the dumy, the instruments: its own, and they fill the step configs.
- **Honest reading:** by the letter of V2 2.3 this genre's separate standing rests on idiom and on a thin stop-gap target, not on a verified different workflow. It is kept as its own genre because V2 section 11 converts every existing genre and the idiom cannot be shared with another genre (genres are flat). Flagged in "Open issues" 2.

## What came from the v1 doc, and where it is

| v1 section (docs/UKRAINIAN.md) | Where it is now |
|---|---|
| The modern reference | workflow.md; brief.md; palette.md |
| Instruments (and their engine names) | palette.md (roles, stand-ins); this file (pool); performance.md (the white voice on instruments) |
| Modes and harmony | melody.md (modes by region and layer); harmony.md (with the correction on open fifths) |
| Rhythms | groove.md; melody.md (kolomyika, hopak); performance.md (dumy, laments) |
| For the anti-war statement (session 005) | brief.md (drifts, neutrality); groove.md, form.md (guides) |
| The dimensions; the shared core | brief.md (the subdivision); melody.md (cadence, text metre, forms), parts.md, form.md (acceleration) |
| Per region; kobzar and lirnyk tradition | reference.md (whole, read on demand); distilled in parts.md (textures), melody.md, performance.md (ornaments) |
| Timeline and scenes; current practice | reference.md; brief.md (the default); palette.md (stand-ins, gaps) |
| Mastering per subdivision | master.md; mix.md |
| MASTERING.md (Ukrainian sets), LESSONS.md (session 005, remix pass) | master.md, mix.md; the guides of the step files |

Everything in the v1 brief is in [reference.md](reference.md) unchanged, so nothing is lost; the step configs distil it into rules and cite it by section title.

## What changed against v1, and why

- **Voices to instruments.** The v1 research is written around voices (singers, choirs, shouted couplets). Under V2 section 9 the lead is an instrument unless the prompt asks otherwise, so the vocal forms are carried as forms (call and answer, drone, upper line) and their voices as an opt-in ([performance.md](performance.md) "Lead modes"). Nothing about the voices is deleted: it is in reference.md.
- **Engine names to pool roles.** v1 maps each folk instrument to a v1 engine instrument; v2 casts from the genre pool, third-party first where the librarian found something acceptable (V2 8.2). The v1 names are kept in the pool table below.
- **"The engine synthesises every sound"** no longer holds for instruments (V2 8.1); it still holds for recordings of people and performances, which are never material ([palette.md](palette.md)).
- **The trap side is copied in, not referenced.** v1 called the beat side "a separate brief" (docs/CRAFT.md, docs/HIPHOP.md). Genres are flat in v2 (V2 2.3), so the trap bounds this genre needs (tempo, backbeat, 808, form, EQ map, master) are stated in its own configs, seeded by copy.
- **The master configuration gets strands of its own.** v1 mastered these tracks through `--genre hiphop` (and the Romanian scenes through `--genre joc --strand ...`). The strand table in [master.md](master.md) collects the same settings under this genre; no value is changed. engine/genres.json `ukrainian` (2026-12-01) carries the table's strand names, each pointing to the genre and strand that masters it, so `studio.py master --genre ukrainian --strand <name>` and `master.settings_from_genre` read the names of master.md.
- **Stacked or parallel open fifths and fourths** are not the documented village texture (v1's own correction of 2026-11-25). [parts.md](parts.md) and [harmony.md](harmony.md) follow the correction.
- **The augmented second is regional** (Carpathian and duma colour), not "the most striking feature" of all Ukrainian folk music (v1's own qualification). The mode rule in [melody.md](melody.md) follows it.
- **The kolomyika as a drum grouping** (4+4+6 accents) is this config's application of a syllable count; the sources give no drum pattern. Marked [I] in [groove.md](groove.md).

## Instrument roles and pool candidates

The ranking is the librarian's ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; licences verified there). `engine/genres/ukrainian/pool.json` (librarian, 2026-12-01). Folk instruments with no acceptable third-party samples stay on own synthesis or declared stand-ins (the same report, section 4).

**What the pool plays** (`engine/genres/ukrainian/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: . Own synths: `sopilka`, `violin`, `tsymbaly`, `bandura`, `kobza`, `trembita`, `lira`, `duda`, `accordion`, `kit`, `pluck`, `keys`, `pad`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. No role is sampled: the VCSL soprano recorder (sopilka), the button accordion, the FreePats bagpipe (duda) and jaw harp (drymba) and the VCSL frame drums were rated weak or could not be measured, and the VSCO solo violin negative; no clean-licence tsymbaly, bandura, trembita or lira exists. The table is the librarian's research ranking, from before the measurement.

| Role | Ranked candidates (librarian) | v1 engine name | Note |
|---|---|---|---|
| trap 808 and drums | `own_synth` | `808`, trap kits | |
| bandura, kobza | `own_synth` > `vcsl` > `etherealwinds_harp` | `cimbalom` (damp 0.5-0.8), `pluck`, bright `oud` | no bandura exists anywhere; a plucked psaltery or a folk harp is the nearest third-party stand-in |
| tsymbaly | `own_synth` > `musescore_general` | `cimbalom` (good) | |
| sopilka, floyara | `vcsl` > `freepats_misc` | `nai` (bright, chiffy) or `ney` | a recorder stands in; no overblown register, no telenka |
| trembita | `own_synth` | `trembita` | natural harmonics only |
| lira (hurdy-gurdy) | `own_synth` | `lira` (long notes as drones, `buzz` for the trompette) | |
| drymba (jew's harp) | `freepats_misc` | none (missing in v1) | |
| violin (skrypka) | `own_synth` > `vsco2ce` > `iowa_mis` | `fiddle`, `violin` | the synth's idiom is the lăutar one; a Hutsul-style bowing is missing |
| bayan, accordion | `freepats_accordion` > `musescore_general` | none (missing in v1) | |
| duda, koza (bagpipe) | `freepats_misc` | `dudas` approximates | |
| bubon (frame drum) | `vcsl` | `tom`, `darbuka` doum, shakers, claps | a buben with jingles is missing |
| basolia (three-string bass) | not ranked | `bass` | a part, where cast |

## Lead mode (V2 section 9)

Default: an instrument lead (sopilka or violin) that carries the white voice's character: straight, open, forward. `vocal_ready`: no lead; a guide melody in the documented upper-voice register. `voice`: opt-in, but **no voicebank sings Ukrainian and no language profile exists**: wordless lines only, and no Lotte V voice for words in a statement track. Details and sources: [performance.md](performance.md) "Lead modes".

## Open issues

1. **No voicebank sings Ukrainian, and docs/voice/languages/ has no `uk` profile.** `voice` mode can only be wordless.
2. **Granularity:** the genre's separate standing is thin by V2 2.3 ("Granularity basis"). The `ethno_acoustic` strand has a stop-gap target and an unverified workflow. Decision for the owner.
3. **The workflow after Melody is inferred**, and Melody-first rests on descriptions of the scene, not on a producer's account ([workflow.md](workflow.md)).
4. **Missing instruments** (v1's list): a bandura of its own, a sopilka with its overblown register and the telenka, drymba, buben with jingles, accordion or bayan, duda, a Hutsul-style bowed fiddle; no hard, shouting or "white" voice, no male bass. The librarian ranks third-party candidates for sopilka (a recorder), drymba, bayan, duda and the frame drum (not yet evaluated by A/B).
5. **Thin regions:** Slobozhanshchyna, Boyko and Bukovina specifics; no tempo is given by any source read.
6. **Nothing measures 2023-2026**; the electro-folk and ethno sets are small and dominated by one or two acts; true peak, PLR, LRA and width are unmeasured.
7. **Hand-tuned bounds to calibrate:** the lead-level range, the ornament band, the mode-fit and cell-presence shares, the ritual-layer span, the PLR and LRA bounds.
8. **Wordless voices** (`vox2`, `choir`) as sound: **resolved** by the owner's decision of 2026-12-01 (V2 section 9): instruments (`vox: "instrument"`), allowed in every mode, never the lead. Sung words stay voice mode (opt-in).
9. **Sources the v1 doc cites that could not be reopened** are listed in [workflow.md](workflow.md) "Sources".

## Sources

Per file. The v1 research's own source lists are in [reference.md](reference.md); what this conversion verified or could not open is in [workflow.md](workflow.md) "Sources".
