# Joc țigănesc (`joc_tiganesc`): the v2 genre

Romanian lăutar wedding dance music: the *joc țigănesc* (Romani dance tune) with a solo violin over guitar, bass and percussion. Converted to v2 on 2026-11-30 from [docs/JOC_TIGANESC.md](../../JOC_TIGANESC.md) (v1, researched 2026-11-24/25 for session 010), which stays in place until v2 is merged. A flat genre: it inherits from no other ([V2.md](../../V2.md) 2.3). The wider Romanian folk vocabulary is in docs/ROMANIAN.md, which belongs to the `romanian` genre's conversion; this genre cites it and does not depend on it at run time.

The engine key for the master settings stays `joc` (engine/genres.json); the v2 genre id is `joc_tiganesc`.

## Index

| Step | Knowledge | Reviewer | Notes |
|---|---|---|---|
| Workflow | [workflow.md](workflow.md) | | order, verification of the V2 row, the merged step, who owns the variation, priority, lead modes |
| 1 Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | the dance's function, the tempo plan, strands |
| 2 Palette (light) | [palette.md](palette.md) | [review/palette.md](review/palette.md) | casting the band; own `violin` and `cimbalom` |
| 3 Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | first musical step; the plain strains |
| 4 Harmony | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | conventional accompaniment harmony |
| 5 Groove (merged with Parts) | [groove.md](groove.md) | [review/groove.md](review/groove.md) | drums, the band's time |
| 5 Parts (merged with Groove) | [parts.md](parts.md) | [review/parts.md](review/parts.md) | the țiitură, the bass, doublings |
| 6 Form | [form.md](form.md) | [review/form.md](review/form.md) | rounds and the tempo climb |
| 7 Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | **the main step** |
| Detail | [detail.md](detail.md) (skipped) | | |
| 10 Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | |
| 11 Holistic | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | nothing genre-specific |
| 12 Master | [master.md](master.md) | [review/master.md](review/master.md) | settings per strand |

Reference files (the v1 knowledge, carried verbatim):

| File | Holds |
|---|---|
| [reference/tradition.md](reference/tradition.md) | what "joc țigănesc" is; who plays it; the wedding; nearest wrong feelings; where the joc sits among regions and scenes |
| [reference/violin-idiom.md](reference/violin-idiom.md) | the lăutar violin (technique, ornaments, what separates the real thing from a cliché); the analysis of the reference score |
| [reference/band-and-patterns.md](reference/band-and-patterns.md) | instruments and roles; "chitară rece"; harmony and scales; rhythm patterns per instrument; engine mapping; what session 010 learned |
| [reference/voice-mode.md](reference/voice-mode.md) | vocals; mixing the voice |
| [reference/mix-and-master.md](reference/mix-and-master.md) | configuration; the mastering decision; layering and EQ map; era assessment; master settings per scene; all sources |

## Granularity: why this is its own genre

Both tests of V2 2.3 hold against its nearest neighbour, `romanian` (folk material in trap).
- **Workflow:** an acoustic dance band with no beat grid to fold into: Melody → Harmony → the țiitură (Groove and Parts as one) → Form → Performance, with Performance the main step and Detail skipped. The folk-for-trap genres run Melody → Palette → Groove (trap drums and 808) → Form → Parts → Performance → Detail.
- **Measured targets:** its own curve (`joc_taraf`), -13 LUFS against the -11 of the fusion and hip hop targets, 7-12 dB darker above 5 kHz than `ro_fusion` [R: reference/mix-and-master.md; docs/MASTERING.md].

**Two strands became genres (2026-12-01).** The brass fanfare and the Transylvanian string band are the genres [`fanfare`](../fanfare/README.md) and [`transylvania_strings`](../transylvania_strings/README.md); this genre's strand list no longer names them, and `--genre joc --strand fanfare|transylvania_strings` stay as v1 aliases that master as those genres. What was flagged before the split: `taraf` and `wedding_band` share this workflow. `fanfare` (a brass lead; none of the violin rules apply) and `transylvania_strings` (a *slow* csárdás by a string trio with no percussion: "this brief's tempo doesn't apply") differ in ensemble, tempo and accompaniment, and each has its own measured or proxy target. By the granularity rule they are candidates for their own genres. They are kept as strands here because v1 has only master settings for them and no workflow knowledge; a brief that asks for either should be treated as outside this genre's rules until that research exists (open issue 1).

## What came from the v1 doc, and where it went

| v1 section (JOC_TIGANESC.md) | v2 place | Verbatim copy |
|---|---|---|
| Intro | this README | reference/tradition.md |
| Configuration table | brief.md (length, tempo), groove.md (metre and feel), form.md (form, rate of change), mix.md and master.md (loudness, dynamics, tonal balance, low end, width) | reference/mix-and-master.md |
| "The mastering decision" | master.md | reference/mix-and-master.md |
| "What 'joc țigănesc' is" | brief.md, workflow.md | reference/tradition.md |
| "The violin: what an expert will listen for" | performance.md (the whole section); melody.md (what stays out of the melody) | reference/violin-idiom.md |
| "Instruments and roles in a modern wedding band" | palette.md, groove.md, parts.md | reference/band-and-patterns.md |
| "Chitară rece" | brief.joc_tiganesc.R3, palette.joc_tiganesc.R5, mix.joc_tiganesc.R4 | reference/band-and-patterns.md |
| "Harmony and scales" | melody.md (mode), harmony.md (chords, cadences) | reference/band-and-patterns.md |
| "Rhythm patterns per instrument" | groove.md (drums, claps), parts.md (bass, guitar), melody.md (the violin's cells) | reference/band-and-patterns.md |
| "The reference score: what it teaches" | melody.md (grammar), performance.md (graces, bowing), harmony.md (implied harmony) | reference/violin-idiom.md |
| "The wedding" | brief.md | reference/tradition.md |
| "Nearest wrong feelings" | brief.joc_tiganesc.R4, palette.md (nearest wrong sounds), groove.joc_tiganesc.R2, performance.joc_tiganesc.R13 | reference/tradition.md |
| "Vocals", "Mixing the voice" | workflow.md "Lead modes"; parts.md and performance.md "Voice mode"; mix.joc_tiganesc.R3, R8 | reference/voice-mode.md |
| "Engine mapping" | palette.md, performance.md (articulation marks), form.md (tempo ramps) | reference/band-and-patterns.md |
| "What session 010 learned" | brief.joc_tiganesc.R3, groove.joc_tiganesc.R6, palette.joc_tiganesc.R5, performance.joc_tiganesc.R1, R3, R4, mix.md | reference/band-and-patterns.md |
| "Layering and EQ carving" | palette.md (roles), parts.md (doublings), mix.md (EQ map, glue) | reference/mix-and-master.md |
| "Era assessment" | master.md, mix.md | reference/mix-and-master.md |
| "Where the joc sits" (regions table) | brief.md (strands) | reference/tradition.md |
| "Master settings per scene" | master.md | reference/mix-and-master.md |
| "Sources" | cited through the reference files | reference/mix-and-master.md |
| LESSONS.md, session 010 and "Across genres" (010) | brief.md, melody.md, form.md, performance.md, palette.md, mix.md | (stays in LESSONS.md) |
| MASTERING.md, joc rows | master.md | (stays in MASTERING.md) |

Every line of JOC_TIGANESC.md is in one of the reference files (checked mechanically when they were written). Nothing was left unplaced.

**What was changed, and why**

| Change | Reason |
|---|---|
| The bass is cast on a sampled double bass first (v1: `ebass`, a bass guitar) | the bank now has one (`meatbass`), and a string bass is the taraf's own instrument; `ebass` stays as the fallback |
| Melody holds plain strains only; every ornament and bowing mark moved to Performance | V2 2.1: two crafts, two steps. v1 wrote them together |
| Harmony's chord-fit threshold lowered to 50% and "one harmonisation per strain" made a rule | new source: Rădulescu 1993 (the harmony aims at the stable points only; one formula per piece) |
| "One țiitură" made a mechanical rule | the same source, and session 010's own finding |
| The premaster may no longer peak above 0 dBFS (010's did, and "the master coped") | the shared mix rule (mix.general.R6) |
| A voice does not replace the violin in voice mode | the research contradicts V2 section 9 for this genre; flagged in workflow.md, the owner decides |
| Master default -13 (v1's Configuration table showed -11) | decided by the owner on 2026-11-26 from the measured -13.1; the Configuration rows of the v1 doc and reference/mix-and-master.md now show -13 (2026-12-01) |

## Instrument roles and the librarian's candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 ("joc_tiganesc"), 4 and 5.

**What the pool plays** (`engine/genres/joc_tiganesc/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `bass` (`bass.upright.meatbass.pizz`), `darbuka` (`perc.darbuka.vcsl`). Own synths: `lead`, `afterbeat`, `accordion`, `cimbalom`, `drum`, `toba`, `snare`, `dancers`, `snaps`, `clarinet`, `contra`, `calls`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The VSCO solo violin was rated negative as the primaș lead, the button accordion and the VSCO clarinet weak; no clean-licence cimbalom exists; the nylon guitar is rated positive in latin_pop but the afterbeat keeps the own `acguitar` by the librarian's ranking.

| Role | Ranked candidates | Note |
|---|---|---|
| violin, primaș lead | `own_synth` (`violin`) > `vsco2ce` > `iowa_mis` | the sample has no legato, portamento or ornaments; keep the synth for the lead, samples for pizzicato and section work |
| accordion | `freepats_accordion` > `musescore_general` | 7 MB, single dynamic; the engine also has an own `accordion` (not ranked by the librarian) |
| țambal, cimbalom | **`own_synth` (`cimbalom`)** > `musescore_general` | **no acceptable third-party sample** (paid libraries or unclear licences only); the GM dulcimer is a weak stand-in and is not used (palette.joc_tiganesc.R3) |
| double bass | `meatbass` > `vsco2ce` > `iowa_mis` | pizzicato with round robins |
| guitar, afterbeat | `own_synth` (`acguitar`) > `freepats_nylon` > `shinyguitar` | the only free nylon guitar "admits poor recording conditions" |
| clarinet | `vsco2ce` > `iowa_mis` > `freepats_misc` | colour, or the lead of today's Muntenian bands |
| viola, contră | `own_synth` > `iowa_mis` | Transylvanian accompaniment |
| tobă, darbuka | `own_synth` > `vcsl` > `freepats_world_perc` | |
| cobza, taragot | own synths or stand-ins (nylon guitar, clarinet) | none available |
| claps, snaps | own `handclap`, `snap` | not ranked by the librarian |

## Lead modes (V2 section 9)

- **`instrument` (default):** the violin. This is the genre as researched.
- **`vocal_ready`:** the band without the violin, and a guide melody. The strains are violin writing and are not singable as they stand, so the guide is a plainer line in a voice's range; said in the brief.
- **`voice` (experimental, opt-in):** sung words. The research says the voice over a dance is a shout or a call and the violin leads, so the genre sets `voice_keeps_lead` (workflow.json): the violin keeps the dance and worded calls, shouts and, at most, the slow opening go to the voice ([workflow.md](workflow.md) "Lead modes").
- **Wordless calls and shouts** are instruments (owner decision 2026-12-01): `vox: "instrument"`, allowed in every mode, never the lead.

## Open issues

1. **Closed 2026-12-01: strands `fanfare` and `transylvania_strings`** are genres of their own (`fanfare`, `transylvania_strings`) and left this genre's strand list; their v1 master names stay as aliases.
2. **Voice mode contradicts V2 section 9** (above). Needs the owner's decision.
3. **The cimbalom is an own synth** and has never been compared against a reference recording in a blind A/B (V2 8.4 asks the owner's ear for own synths). The same holds for `violin` as a lăutar lead, though session 010 was approved with it.
4. **No pan flute (nai)** exists as sample or synth; cobza and taragot are stand-ins.
5. **The master target stands on one band** (Taraf de Haïdouks, 103 recordings, 1993-2015); today's wedding bands are unmeasured (`ro_fusion` is a proxy); the folk curve of Pestana et al. was never extracted. True peak, LRA, PLR and width of lăutar releases are unmeasured: the LRA, PLR and width thresholds are hand-tuned.
6. **The term has no fixed definition** in the sources: "treat it as a performers' label". The reference score is one simplified teaching part; the thresholds derived from it (grace placement, ornament density floor, strain lengths, scale membership) are hand-tuned starting values.
7. **Microtonal intonation** (leading tones pulled up, the wide augmented second) is described in the sources; whether the engine's `violin` accepts per-note pitch offsets is not documented.
8. **No Groove + Parts merge doc** exists in the shared library; the merge is described in workflow.md.
9. **New thresholds have not been run on a track.** Session 010 predates the layers; running the new checks on it would calibrate them (its guitar chop never changed, its violin has graces on beats).
10. **Rădulescu 1993 was read through a summarising fetch** with quotations, not page by page; the quotations are as returned. The claims taken from it are general (melody first, one formula per piece, cadence on the tonic) and agree with v1's sources.
