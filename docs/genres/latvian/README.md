# Latvian folk for trap (genre `latvian`)

Latvian traditional material as the foundation of a trap beat: a folk tune or a theme in a named regional idiom, folk instruments in the lead and in the band, and a half-time kit with an 808 around them. Converted to v2 on 2026-11-30 from the v1 brief `docs/LATVIAN.md` (its session: 006 "Līdz rītam" (136 bpm half-time with a triplet sway, G Dorian, 2:52, -10.5 LUFS, `--genre hiphop`)). Conventions: [docs/steps/README.md](../../steps/README.md); spec: [docs/V2.md](../../V2.md).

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
| harmony | 2 | 1 | 3 | 5 |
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
- **Measured targets: thin.** The default strand masters on `hiphop_2015`. The band-led folk-pop set (`lv_folk_nometal`, 26 tracks of two acts, 4% lossless) is 4-5 dB darker above 6 kHz and 3.4 dB lighter at 32-97 Hz, but it is a stop-gap and belongs to a strand whose workflow is not verified.
- **Workflow: partly.** Against hip hop's row the folk song comes first, then the style, then the multipart texture, and only then the arrangement: verified for this scene from the group's own account ([workflow.md](workflow.md)). Against the Romanian and Ukrainian rows the order is the same; this genre names the texture in Harmony.
- **Idiom.** The daina, the recited style, call, repeat and drone, the half part, the kokle: its own, and they fill the step configs.
- **Honest reading:** by the letter of V2 2.3 this genre's separate standing rests on idiom, on one verified difference in order against hip hop, and on a thin stop-gap target. It is kept as its own genre because V2 section 11 converts every existing genre and the idiom cannot be shared (genres are flat). Flagged in "Open issues" 2.

## What came from the v1 doc, and where it is

| v1 section (docs/LATVIAN.md) | Where it is now |
|---|---|
| The tradition (dainas, drone singing, choirs) | melody.md (the daina); parts.md (the drone and the roles); reference.md |
| Instruments (and their engine names) | palette.md (roles, stand-ins); this file (pool) |
| Modes and rhythm | melody.md; groove.md |
| Revolution: the Singing Revolution | brief.md (drifts, neutrality); form.md (endurance) |
| The modern reference | workflow.md; reference.md |
| What session 006 learned | groove.md, palette.md, parts.md, mix.md, form.md, detail.md |
| The dimensions; the shared core | brief.md (the subdivision); melody.md, parts.md |
| Per region; metre and mode across regions | reference.md (whole, read on demand); distilled in parts.md (textures), harmony.md (drone types), melody.md |
| Timeline and scenes; current practice | reference.md; brief.md (the default); palette.md (wrong sounds, gaps) |
| Mastering per subdivision | master.md; mix.md |
| MASTERING.md (Latvian set), LESSONS.md (session 006, remix pass) | master.md, mix.md; the guides of the step files |

Everything in the v1 brief is in [reference.md](reference.md) unchanged, so nothing is lost; the step configs distil it into rules and cite it by section title.

## What changed against v1, and why

- **Voices to instruments.** The v1 research is written around voices (singers, choirs, shouted couplets). Under V2 section 9 the lead is an instrument unless the prompt asks otherwise, so the vocal forms are carried as forms (call and answer, drone, upper line) and their voices as an opt-in ([performance.md](performance.md) "Lead modes"). Nothing about the voices is deleted: it is in reference.md.
- **Engine names to pool roles.** v1 maps each folk instrument to a v1 engine instrument; v2 casts from the genre pool, third-party first where the librarian found something acceptable (V2 8.2). The v1 names are kept in the pool table below.
- **"The engine synthesises every sound"** no longer holds for instruments (V2 8.1); it still holds for recordings of people and performances, which are never material ([palette.md](palette.md)).
- **The trap side is copied in, not referenced.** v1 called the beat side "a separate brief" (docs/CRAFT.md, docs/HIPHOP.md). Genres are flat in v2 (V2 2.3), so the trap bounds this genre needs (tempo, backbeat, 808, form, EQ map, master) are stated in its own configs, seeded by copy.
- **The master configuration gets strands of its own.** v1 mastered these tracks through `--genre hiphop` (and the Romanian scenes through `--genre joc --strand ...`). The strand table in [master.md](master.md) collects the same settings under this genre; no value is changed. engine/genres.json `latvian` (2026-12-01) carries the table's strand names, each pointing to the genre and strand that masters it, so `studio.py master --genre latvian --strand <name>` and `master.settings_from_genre` read the names of master.md.
- **"Even metres only"** was qualified in v1 itself (free and shifting metres are documented): [melody.md](melody.md) and [groove.md](groove.md) carry the qualification.
- **The triplet sway** is a device of session 006, not a documented folk rhythm; [groove.md](groove.md) says so.
- **Harmony names the texture.** The scene builds the vocal harmonies before the arrangement, so the light Harmony step also names the drone type and texture for Parts ([workflow.md](workflow.md)).

## Instrument roles and pool candidates

The ranking is the librarian's ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; licences verified there). `engine/genres/latvian/pool.json` (librarian, 2026-12-01). Folk instruments with no acceptable third-party samples stay on own synthesis or declared stand-ins (the same report, section 4).

**What the pool plays** (`engine/genres/latvian/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: . Own synths: `kokle`, `dudas`, `drone`, `stabule`, `violin`, `giga`, `taure`, `accordion`, `toba`, `kit`, `pluck`, `keys`, `pad`, `808`, `tridekšnis`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. No role is sampled: the FreePats bagpipe (dūdas), the button accordion, the FreePats jaw harp (vargans) and the VCSL frame drums were rated weak or could not be measured, and the VCSL recorders (stabule) negative; no clean-licence kokle exists. The table is the librarian's research ranking, from before the measurement.

| Role | Ranked candidates (librarian) | v1 engine name | Note |
|---|---|---|---|
| trap 808 and drums | `own_synth` | `808`, trap kits | |
| kokle | `own_synth` > `vcsl` > `etherealwinds_harp` | `kokle` (strums with `damped`; one type only) | no kokle sample exists; a plucked psaltery or folk harp is the nearest stand-in |
| dūdas (bagpipe) | `freepats_misc` > `musescore_general` | `dudas` (with `drone`) | |
| stabule (pipe) | `vcsl` > `freepats_misc` | `nai` or `ney` | a recorder stands in |
| violin | `own_synth` > `vsco2ce` > `iowa_mis` | `violin`, `fiddle` | |
| accordion (garmoška) | `freepats_accordion` > `musescore_general` | none (missing in v1) | |
| trīdeksnis | `own_synth` > `vcsl` | `tridksnis` | |
| frame drum (sietiņš, bubins), bungas | `vcsl` | `tom`, `toba` | tree-trunk drums are missing |
| taure, ganurags (horns) | not ranked | `trembita` (shorter, brighter) | a stand-in, to be declared |
| ģīga (bowed zither), vargans (jew's harp) | not ranked (`freepats_misc` is ranked for the Ukrainian jew's harp) | `fiddle` or `lira`; none | missing |
| drone and group as sound | not ranked (the choir role is `own_synth` elsewhere) | `choir`, `vox2` | wordless voices: see "Lead mode" and "Open issues" |

## Lead mode (V2 section 9)

Default: an instrument lead (kokle, stabule, dūdas), with the call, repeat and drone given to instruments. `vocal_ready`: no lead; the caller's line as the guide. There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). Details and sources: [performance.md](performance.md) "Lead modes".

## Open issues

1. **Closed 2026-12-01: no `voice` mode.** Voice work was dropped (Spectre makes instrumentals only); the call, repeat and drone stay on instruments (and a wordless `vox2` or `choir` drone).
2. **Granularity:** the genre's separate standing is thin by V2 2.3 ("Granularity basis"). The `folkpop_band` strand has a stop-gap target and an unverified workflow. Decision for the owner.
3. **Wordless `choir` and `vox2` for the drone and the group:** v1 used them as the heart of session 006. **Resolved** by the owner's decision of 2026-12-01 (V2 section 9): a wordless synthesized voice is an instrument (`vox: "instrument"`), allowed in every mode and never the lead. The drone and the group may use them by default ([performance.md](performance.md) "Lead modes"; engine/genres/latvian/pool.json).
4. **The workflow after the texture is inferred** ([workflow.md](workflow.md)).
5. **Missing instruments** (v1's list): vargans, ģīga, stabule and shepherd's pipes as their own models, a short horn for taure and ganurags, bungas and tree-trunk drums, a second kokle type, accordion, mandolin, clarinet; no hard, penetrating high folk voice. The librarian ranks third-party candidates for dūdas, stabule (a recorder), accordion and the frame drum (not yet evaluated by A/B).
6. **Thin data:** Zemgale; the catalogue set (26 tracks, two acts, to 2020); shifting metres rest on liner notes. 5/8 and 7/8 bars are not native to the pattern bar.
7. **Nothing measures 2022-2026**; true peak, PLR, LRA and width are unmeasured.
8. **Hand-tuned bounds to calibrate:** the lead-level range, the ornament band, the melody span per style, the 315 Hz limit, the PLR and LRA bounds.

## Sources

Per file. The v1 research's own source lists are in [reference.md](reference.md); what this conversion verified or could not open is in [workflow.md](workflow.md) "Sources".
