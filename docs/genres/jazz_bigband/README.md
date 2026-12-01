# jazz_bigband

A written chart for a big band or a crooner's orchestra: sax, trumpet and trombone sections over a rhythm section, backgrounds, solis and a shout chorus. A flat genre: it inherits from no other. Where it shares knowledge with `jazz_swing_combo` (the swing measurements, the rhythm section, the static guard), that knowledge is copied into this genre's files.

Written 2026-11-30 from the v1 jazz brief strand B (v1, researched 2026-11-28), the v1 mastering guide, and web sources on big-band arranging and drumming opened in this session. Evidence labels as in [docs/steps/README.md](../../steps/README.md); the v1 jazz brief's [M] and [S] items are cited as "[R: the v1 jazz brief]" and were not re-opened; its [H] is "hand-tuned".

**Status: researched, never produced.** v1 ruled this strand out ("the engine has only section brass, no sax section and no shout-chorus writing", the v1 jazz brief "Strands"). No Spectre track exists in the genre, so every hand-tuned threshold here is untested, and several are copied from combo sessions.

## Index

| Step | Knowledge config | Reviewer goals | Runs? |
|---|---|---|---|
| workflow | [workflow.md](workflow.md) | | |
| Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | yes |
| Palette | [palette.md](palette.md) | [review/palette.md](review/palette.md) | yes, light |
| Song (merge) | [song.md](song.md) | [review/song.md](review/song.md) | yes; first musical step |
| Harmony | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | inside Song |
| Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | inside Song |
| Form | [form.md](form.md) | [review/form.md](review/form.md) | yes (the chart's plan) |
| Parts | [parts.md](parts.md) | [review/parts.md](review/parts.md) | yes: the main step, before Groove |
| Groove | [groove.md](groove.md) | [review/groove.md](review/groove.md) | yes (drums set up the figures) |
| Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | yes |
| Detail | [detail.md](detail.md) | [review/detail.md](review/detail.md) | **skipped** |
| Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | yes |
| Holistic pass | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | rare |
| Master | [master.md](master.md) | [review/master.md](review/master.md) | yes |

Order: B → (P) → Song[H+M] → F → A → G → X → Mix → Holistic → Master. No step doc is replaced.

## Why this is its own genre (V2 2.3)

Both tests of the granularity rule are met (producer-workflow.md 8) [R]:
- **Workflow:** score-first. "In contrast to the typical jazz emphasis on improvisation, big bands relied on written compositions and arrangements" [V: Wikipedia "Big band"]. The arranger plans the form, then writes every part; the drums follow the written figures; solos are slots ([workflow.md](workflow.md)).
- **Measured targets:** its own curve (`jazz_bigband`), loudness (est. -11.8 LUFS against -13.8), length (3:31 against 4:03) and dynamics (dynamic complexity 5.2 against 6.1) [R: the v1 jazz brief].

## Where it comes from

Carried from the v1 jazz brief "The tradition and the timeline" [R; sources as labelled there].

Swing became jazz's dance music in the 1930s: the Basie, Ellington and Goodman big bands, with Ella Fitzgerald, Billie Holiday and Frank Sinatra singing in front of them. The rhythm section's "four" (Freddie Green's quarter-note guitar, Walter Page's walking bass, Jo Jones moving the time from the snare to the hi-hat) is still the grammar of swing. Count Basie's early band "is known for its many head arrangements ... worked out by the players themselves"; "most arrangements for big bands, however, were written down and credited to a specific arranger", such as Sammy Nestico and Neal Hefti for Basie's later bands [V: Wikipedia "Head arrangement"].

| Period | Why the boundary is here | What defines it | Source |
|---|---|---|---|
| **1930-1945, the swing era** | big bands are dance music; the recording is one or two microphones | section riffs, shout choruses, a rhythm section in four; singers in front of the band | Wikipedia "Swing music" |
| **1945-1965, the classic vocal records** | the LP, magnetic tape; Ella, Sarah Vaughan, Sinatra with Nelson Riddle | studio orchestras behind singers; Capitol's studio sound; *Ella Wishes You a Swinging Christmas* (1960, with Frank De Vol's orchestra) | Wikipedia "Bebop", "Hard bop" (as labelled in the v1 jazz brief) |
| **1965-2000** | the repertory movement (Wynton Marsalis, the Lincoln Center orchestra); Harry Connick Jr. | acoustic swing as a heritage idiom; the CD-era sound: close, clean, wide | Wikipedia "Neotraditionalist jazz" |
| **2000-2012, the crooner revival** | Michael Bublé (2003-), Jamie Cullum: jazz singing sold as pop | big-band arrangements mastered near pop levels (-9 to -10 LUFS on *Christmas* 2011) | catalogue (measured); the v1 caroling brief |
| **2011-2017: this genre's default set** | Bublé, Bennett & Gaga, MacFarlane, Porter's *Nat King Cole & Me* | a singer in front of a big band or a studio orchestra | catalogue (measured) |

**v1 strand B** (the v1 jazz brief "Strands"): "a singer in front of a big band or a studio orchestra (Bublé, Bennett & Gaga, MacFarlane, Porter's *Nat King Cole & Me*)"; voice, 4-5 saxes, 4 trumpets, 4 trombones, rhythm section, sometimes strings; 5 albums, 67 tracks: 3:31, -11.8. **v1 strand C** (jazz Christmas) applied strands A and B to Christmas songs and was measured together with B; it is the `xmas` variant here and in `jazz_swing_combo`.

## Catalogue measurements

Carried from the v1 jazz brief [R, measured there on 2026-11-28]. Method: `data/catalogue_references.json` (`albums.jazz`), MusicBrainz releases, AcousticBrainz low-level data, `tools/catalogue_stats.py albums jazz`, `tools/refcurve.py catalogue` (`targets.jazz_bigband`). AcousticBrainz holds nothing after 2021; its tempo estimates are unreliable on swing and are folded to 80-240; est. LUFS = -23.7 - ReplayGain (±1-2 dB).

| strand | album (MusicBrainz release) | tracks (with AcousticBrainz data) | median length (middle half) | tempo median (range) | est. LUFS median (range) | minor keys |
|---|---|---|---|---|---|---|
| B bigband | Michael Bublé, *To Be Loved* (2013, ad584957) | 17 (17) | 3:26 (2:58 to 3:37) | 131 (91 to 151) | -8.8 (-18.3 to -6.6) | 1/17 |
| B bigband | Tony Bennett & Lady Gaga, *Cheek to Cheek* (2014, 765f7222) | 11 (11) | 3:13 (2:15 to 4:00) | 117 (91 to 155) | -10.2 (-13.0 to -9.2) | 2/11 |
| B bigband | Seth MacFarlane, *Music Is Better Than Words* (2011, 7c58beff) | 14 (13) | 3:34 (2:59 to 4:14) | 126 (88 to 155) | -11.8 (-15.8 to -9.9) | 4/13 |
| B bigband | Gregory Porter, *Nat King Cole & Me* (2017, dede8a53) | 15 (15) | 4:18 (3:40 to 4:31) | 126 (90 to 162) | -16.1 (-20.1 to -14.2) | 4/15 |
| B bigband | Michael Bublé, *Nobody but Me* (2016, a48249e9) | 10 (10) | 3:24 (3:17 to 3:39) | 117 (94 to 164) | -17.9 (-18.7 to -9.9) | 0/10 |
| C xmas | Michael Bublé, *Christmas* (2011, a8e3dc79) | 16 (16) | 3:32 (2:52 to 3:51) | 133 (83 to 166) | -10.1 (-20.2 to -7.4) | 0/16 |
| C xmas | Diana Krall, *Christmas Songs* (2005, 5fad0797) | 12 (12) | 3:38 (3:23 to 4:12) | 128 (84 to 163) | -12.2 (-15.1 to -9.4) | 0/12 |
| C xmas | Harry Connick, Jr., *Harry for the Holidays* (2003, a8bbfcd5) | 17 (16) | 3:49 (3:27 to 4:42) | 115 (85 to 164) | -11.4 (-14.2 to -9.7) | 3/16 |
| C xmas | Jazz at Lincoln Center Orchestra, *Big Band Holidays* (2015, 640da0ec) | 12 (12) | 5:26 (4:52 to 6:16) | 120 (89 to 158) | -13.4 (-15.2 to -11.2) | 1/12 |
| C xmas | Kurt Elling, *The Beautiful Day* (2016, 3d477bca) | 14 (14) | 3:48 (2:10 to 5:53) | 100 (90 to 172) | -14.6 (-23.0 to -11.9) | 4/14 |
| C xmas | Jamie Cullum, *The Pianoman at Christmas* (2020, 0fb0a90c) | 12 (10) | 3:29 (3:17 to 4:36) | 117 (101 to 152) | -11.5 (-15.0 to -9.0) | 2/10 |

**By strand** (median, middle half):

| strand | tracks | length | tempo (folded) | est. LUFS | minor | dynamic complexity |
|---|---|---|---|---|---|---|
| B big band / crooner | 67 | 3:31 (2:59 to 4:05) | 123 (111 to 136) | -11.8 (-16.2 to -9.9) | 17% | 5.2 (4.1 to 6.0) |
| C jazz Christmas | 83 | 3:48 (3:15 to 4:40) | 121 (101 to 139) | -12.2 (-13.8 to -10.7) | 13% | 5.5 (4.7 to 6.6) |
| (A combo, for comparison) | 181 | 4:03 (3:20 to 5:15) | 123 (106 to 143) | -13.8 (-17.2 to -11.4) | 36% | 6.1 (5.2 to 7.9) |

Reading [R: the v1 jazz brief]: the Christmas and crooner records are 1.5-2 dB louder than the combo records; Bublé's records are the least dynamic of the set (4.1-4.7); minor keys are rare. The pooled `jazz_bigband` target (11 albums, 145 tracks, 2003-2020; est. -12.0, middle half -14.7 to -10.1: the v1 mastering guide "Era targets") and its curve are in [master.md](master.md). The Christmas set contains combo-sized records (Krall, Elling, Cullum) next to big bands (Bublé, Connick, the Jazz at Lincoln Center Orchestra): the pooled curve is a blend.

## Instrument roles and the pool

Roles, chairs and the librarian's ranked candidates are in [palette.md](palette.md). The open problem is the sections: no free library has true section recordings, so a section is built from single horns with spread, or the engine's section synth is kept. The JSON pool is written later.

## Lead modes (V2 section 9)

| Mode | In this genre |
|---|---|
| `instrument` (default) | a featured horn carries the tune in front of the band, or the sections carry it in turn (`feature: sections`) |
| `vocal_ready` | the crooner chart without the singer: intro, fills between the phrases of the guide melody, backgrounds, the shout; the guide melody exported as MIDI with a reference stem. The natural fit of this genre, since its reference records are vocal |

## Checks this genre adds or changes

New check ids here: `palette.section_spread`, `form.high_point`, `form.recap_partial`, `parts.concerted`, `parts.lead_on_top`, `parts.horn_rest`, `parts.background_density`, `groove.figures_caught`, `groove.time_continues`, `performance.section_together`, `performance.figure_lock`, `performance.section_dynamics`, `mix.section_balance`. Ids it shares with `jazz_swing_combo`'s proposals (same measure, this genre's values): `palette.ensemble_size`, `clarity.noise_bed`, `harmony.chorus_form`, `harmony.given_roots`, `harmony.colour_share`, `melody.section_rhythm_match`, `melody.sounding_share`, `melody.eighth_run`, `form.chorus_grid`, `form.chorus_change`, `bass.walking`, `parts.comp_density`, `groove.feathered_kick`, `groove.backbeat`, `groove.fill_rate`, `groove.pattern_variety`, `groove.tools_match_form`, `performance.offbeat_lock`, `performance.solo_peak`, `mix.bus_comp`, `mix.space_count`, `mix.level_budget`, `mix.peak_outlier`.

Shared checks changed: `coherence.two_songs`, `events.drought_bars`, `events.highlight_drought` to `warn` (form.md; by inference from the combo); `tension.respiro_rise` and `groove.syncopation_index` off; `groove.roll_rate` `warn`; `master.eq_at_limit` and `spectrum.strand_target_dev` from 40 Hz up (master.md; by inference); `form.simultaneous_roles` and `clarity.lowmid_crowd` raised in tutti sections.

## Engine wiring (2026-12-01)

`engine/genres/jazz_bigband/` holds `workflow.json`, `checks.json` (every rule's check at the threshold of its step config; `engine_genre: jazz`) and `pool.json` (sampled definitions rated positive with own-synth fallbacks; the rest own synths, the measured reasons under `wanted`). The new check ids live in `engine/checks/genre_jazz.py` (tests: `tools/test_checks_jazz.py`). The master is the `jazz` genre's strand `bigband` (or `xmas`) in `engine/genres.json`.

**Rules the integration pass (2026-12-01) wired to their own checks**, where the shared check named first did not measure them: `brief.ensemble` (the constraints lines, the four sections, 10-18 players; brief R2), `palette.section_chairs` (3 chairs per horn section, one voice per track; palette R1), `clarity.kick_under_bass` (palette R4), `mix.solo_backgrounds` (the soloist 6 dB over the backgrounds; mix R4), `master.locked_settings` (the strand's row, -16 to -10, dynamics not overridable; master R1) and `spectrum.strand_target_dev` in place of `spectrum.target_dev` (the `jazz_bigband` curve rather than the swing combo's).

**Declarations the checks read.** Where a step config names a field such as `function: comp`, `counter`, `harmonised` or a section `texture`, the producer writes it as a mark of the owning layer, not as a track key (a track key outside the layer's own keys is refused by the layer split):

- Palette: `palette.marks.sections` (`{"sax": ["alto1", ...], "trumpet": [...], "trombone": [...]}`, the lead chair first, or `{"chairs", "lead", "spread_ms"}`).
- Form: per section in `form.marks.sections`, `texture` (`tutti`, `shout`, `soli`, `section`, `solo`), `backgrounds`, `high_point`, `energy`, `recap`.
- Parts: `parts.marks.figures` (`[{"sec", "bar", "beat"}]`, the ensemble figures the drums catch).
The full list, with formats, is the docstring of `engine/checks/genre_jazz.py`.

## Open issues

1. **No track, no calibration.** Every hand-tuned value is a first guess; the PLR, LRA and limiter floors, the width range, the role and low-mid caps in tuttis and all section checks need the first track's measurements.
2. **The workflow row is new.** V2 2.2 has none for this genre; the proposed row (Song merge; Parts before Groove) rests on arranging handouts and blog articles, not scholarship, and the canonical books (Nestico, Wright, Lowell & Pullig) were not opened.
3. **Sections.** Whether five `sax` synth tracks or sampled single horns with spread sound like a section is untested; the engine's `brass` plays a whole section as one instrument, which gives Parts no chairs to voice.
4. **Section timing and swing** have no measurement in the repository; the placement and spread values are inference.
5. **Mixing a big band** has no opened source; the horn EQ rows, stage plot and bus ratio are unsourced.
6. **All targets come from vocal records**, and the curve pools big-band and combo-sized Christmas albums.
7. **The drum-chart sources** (Fidyk, Hudson Music) were read only as search summaries.
8. **The 31.5 Hz master band and the two form checks** are set by inference from the combo control.
9. **Parts is very large** (13 horn lines); the holistic change budget and the ledger block cap may not fit it.
10. **Instrumental repertoire.** The measured set is crooner records; a Basie- or Thad Jones-style instrumental band was not measured.

## Sources

The step configs and reviewer docs cite sources by evidence label and id (for example `[V S3]`); this table resolves the ids for this genre. Labels as in docs/steps/README.md.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

| Id | Label | What it stands for (as cited in the step configs) |
|---|---|---|
| S1 | R | the v1 jazz brief strand B / "4-5 saxes, 4 trumpets, 4 trombones, rhythm section, sometimes strings" |
| S2 | V | Mossman / Mossman, step 2 / Mossman ("doesn't flat line") / Mossman, step 6 ("Reuse your material!") / Mossman, "Solis" / Mossman ("massive reharmonization" of the song's own chorus) / Mossman ("simpler is better") / Mossman, step 6 / Mossman ("call and response between sections") / Mossman ("flow of energy (dynamics, density, range...)") |
| S3 | R | the v1 jazz brief, measured / the v1 jazz brief / catalogue tempo median 123, middle half 111-136 (folded estimates, unreliable on swing) / the v1 jazz brief "Tempo and the song" / the v1 jazz brief "Strands" / the v1 jazz brief "Engine mapping" / the v1 jazz brief "Nearest wrong sounds" / the v1 jazz brief "Harmony" (Levine) / the v1 jazz brief "Colour the chords" / the v1 jazz brief "Not keeping" / the v1 jazz brief "Catalogue measurements" / the v1 jazz brief "Mastering per strand" (measured curve and loudness / the v1 jazz brief "Dynamics" / the v1 jazz brief "What the engine's voice can do" / the v1 jazz brief "Mixing" / the v1 jazz brief "Tonal balance" / the v1 jazz brief "Mixing", from combo sources / the v1 jazz brief "Low end and top end" / the v1 jazz brief, Levine / the v1 jazz brief (two compers clash) |
| S4 | R | the set mixes big-band and combo records |
| S5 | V | Wikipedia "Big band" / "10 or more musicians with four sections" / Wikipedia "Big band" (strophic form) / Wikipedia "Big band" (lead parts) |
| S6 | R | the v1 jazz brief catalogue measurements |
| S7 | R | the v1 jazz brief album table |
| S8 | V | Wikipedia |
| S9 | R | producer-workflow.md 3 and 6: in jazz, fills are the drummer's performance and endings belong to the form |
| S10 | B | md's intro |
| S11 | V | Wikipedia "Shout chorus" / Wikipedia "Shout chorus" ("tutti or concerted writing") |
| S12 | V | Rogers, "The Shout Chorus" / Rogers / Rogers ("Climax of the solo. Hits in the band and/or bigger backings") / Rogers, "Form & Structure" / Rogers ("harmonise the target notes, then the approach notes") / Rogers ("keeping the lead line clear") / Rogers, "Voicings (Part 1)", "The Shout Chorus" / Rogers ("in a good range") / Rogers ("drop-2 and drop-2/4 are often clearer" in the trombones) / Rogers, "Voicings (Part 1)" |
| S13 | V | scoredchanges.com / scoredchanges.com ("a quieter section ... so you are varying the level of intensity") / scoredchanges.com ("keep the really high notes ... to the end") / scoredchanges.com ("you will drown out the soloist") / scoredchanges.com ("keep something in reserve") / scoredchanges.com ("write downwards") / scoredchanges.com ("keep the really high notes and fast lines to the end of this chorus") |
| S14 | V | same |
| S15 | B | Owsinski's limit is for pop textures |
| S16 | R | control-run1-analysis.md 6, 8 / control-run1-analysis.md 6, 7 / control-run1-analysis.md 4, 6 (measured on a combo) / control-run1-analysis.md 6 (measured on the combo control) / control-run1-analysis.md 4, 8 / control-run1-analysis.md 2, 8 (the combo master narrowed the span by up to 1.3 LU) / control-run1-analysis.md 4 (measured on a combo) / control-run1-analysis.md 2, 8 / control-run1-analysis.md / control-run1-analysis.md 4 |
| S17 | R | sessions 023, 024, 027 / sessions 022, 023 / sessions 022, 023 (combo) / sessions 023, 027 (combo; 3 dB there) / sessions 022-028) / sessions 022, 023, cured in 024-027 / sessions 022, 023 (measured on a combo) |
| S18 | R | combo control runs |
| S19 | R | carried from the v1 jazz brief "The swing feel in numbers" / carried from the v1 jazz brief "Harmony", Levine 1995 / carried from the v1 jazz brief |
| S20 | R | the v1 jazz brief timeline |
| S21 | R | Riley 1994; Thigpen 1981, via the v1 jazz brief / Riley |
| S22 | V | Hudson Music (search summary) |
| S23 | V | Yamaha SupportED 2019 |
| S24 | V | Yamaha |
| S25 | V | Fidyk (search summary) |
| S26 | R | the v1 jazz brief checklist |
| S27 | R | docs/steps/README.md "Rule room" |
| S28 | B | Friberg & Sundström 2002 / Friberg & Sundström 2002, via the v1 jazz brief |
| S29 | B | Honing & de Haas 2008 |
| S30 | R | Hofmann et al. 2017, via the v1 jazz brief |
| S31 | R | Riley via the v1 jazz brief |
| S32 | V | set-ups before figures and phrase ends (Yamaha; Riley, Rayburn Wright via the v1 jazz brief) |
| S33 | B | big-band drumming practice |
| S34 | B | Butterfield |
| S35 | R | Kilchenmann & Senn via the v1 jazz brief |
| S36 | R | combo sessions / combo sessions 024-027 / combo sessions 022, 023 |
| S37 | B | common practice |
| S38 | B | Levine 1995 / Levine |
| S39 | I | from Mossman's "lead sheet harmony" |
| S40 | R | the v1 production guide 2, point 7 ("Where not to carve"): [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" section 2 (S10) |
| S41 | R | method: MusicBrainz releases, AcousticBrainz low-level data, `tools/catalogue_stats.py`, `tools/refcurve.py`, 2026-11-28 |
| S42 | R | est. LUFS = -23.7 - ReplayGain, ±1-2 dB |
| S43 | R | the v1 mastering guide "Era targets" |
| S44 | R | hand-tuned reading in the v1 jazz brief |
| S45 | R | the catalogue's dynamic complexity (5.2, a loose proxy) |
| S46 | R | session 027 (combo: an untraced -8.7 dB cut) |
| S47 | R | AGENTS.md rules 9 and 10 |
| S48 | R | the v1 lessons log session 021 / the v1 lessons log session 021; session 024 |
| S49 | V | Senior, SOS 2008 / Senior 2008 via the v1 jazz brief / Senior |
| S50 | R | White, SOS 2019, via the v1 jazz brief / White 2019 via the v1 jazz brief / White, via the v1 jazz brief / White, via the v1 jazz brief (combo: at most 2:1) |
| S51 | R | iZotope via the v1 jazz brief |
| S52 | M | 2026-12-01 |
| S53 | R | the voice figure: Gerdes & Siedenburg 2023 via the v1 jazz brief [R] |
| S54 | R | converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders, +1.7 LU on the combo's sessions 022-028 [M S52] |
| S55 | R | Gerdes & Siedenburg via the v1 jazz brief |
| S56 | R | JAZZ |
| S57 | R | no measurement (AcousticBrainz has no stereo data) |
| S58 | R | the v1 mastering guide's pop figure (mean -8.5, half between -10.9 and -6) as the wide end |
| S59 | R | docs/v2/instrument-research.md section 3 |
| S60 | R | docs/MANUAL.md "Bank instruments" / MANUAL.md |
| S61 | R | instrument-research.md sections 4 and 5 / instrument-research.md section 4 ("unison layering with detune and timing spread") / instrument-research.md section 5 / instrument-research.md / instrument-research.md section 4 |
| S62 | B | instrument ranges |
| S63 | R | the combo's control brief |
| S64 | R | the v1 jazz brief per-player table |
| S65 | B | Basie practice |
| S66 | R | hand-tuned in the v1 jazz brief |
| S67 | B | section-playing practice |
| S68 | B | Nelias et al. 2022 |
| S69 | R | listeners reject discrepancies over about 20-30 ms (Butterfield; Kilchenmann & Senn via the v1 jazz brief) |
| S70 | B | section practice |
| S101 | I | clarity.crest floor: no big band track measured; the combo's floor (published 021, peak sections 5.0 dB, `studio.py listen --clarity`, 2026-12-01) stands in; 4.5 dB mid crest under stacked OTT was heard as a fault in a v1 remix pass; catalogue dynamic complexity big band 5.2 vs combo 6.1 |

### Opened for this genre

Opened in this session (URLs in [workflow.md](workflow.md)): Mossman, "Arranging for Big Band 1-2-3"; scoredchanges.com, "Planning an arrangement"; Rogers, "Form & Structure", "The Shout Chorus", "Voicings (Part 1)"; McGuinness, DownBeat 2016; Wikipedia "Big band", "Shout chorus", "Head arrangement"; Yamaha SupportED 2019. Repository: the v1 jazz brief (and its "Sources"), the v1 mastering guide, docs/v2/instrument-research.md, docs/v2/producer-workflow.md 8, docs/v2/control-run1-analysis.md.

### Per step config

**brief.md**: - [V] Mossman, "Arranging for Big Band 1-2-3"; Wikipedia "Big band" (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief "Configuration", "Strands", "Tempo and the song", "Catalogue measurements"; docs/V2.md 9.

**detail.md**: - [R] docs/v2/producer-workflow.md 3, 6.

**form.md**: - [V] Mossman; scoredchanges.com; Rogers, "Form & Structure", "The Shout Chorus"; Wikipedia "Big band", "Shout chorus"; McGuinness (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief "Form and arrangement", "Strands"; docs/v2/control-run1-analysis.md 6, 8.

**groove.md**: - [V] Sammy K., Yamaha SupportED 2019; Rogers, "The Shout Chorus"; Wikipedia "Shout chorus"; scoredchanges.com; Mossman (URLs in [workflow.md](workflow.md)). [V, search summary only] Fidyk; Hudson Music. - [R] the v1 jazz brief "The swing feel in numbers", "Engine mapping", "Layer roles and the EQ map"; docs/v2/control-run1-analysis.md 4, 6, 7. Studies as cited in the v1 jazz brief "Sources". - [B] J. Riley (1994), *The Art of Bop Drumming*; E. Thigpen (1981), *The Sound of Brushes*. Not re-opened.

**harmony.md**: - [V] Wikipedia "Big band"; Rogers, "Form & Structure", "The Shout Chorus"; Mossman (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief "Harmony: keeping the chords and re-voicing them". - [B] M. Levine (1995), *The Jazz Theory Book*. Not re-opened.

**holistic.md**: - [R] docs/v2/control-run1-analysis.md 6; the v1 production guide 2. [V] Mossman ([workflow.md](workflow.md)).

**master.md**: - [R] the v1 jazz brief "Configuration", "Catalogue measurements", "Mastering per strand"; the v1 mastering guide (genre table; "Era targets" row `jazz_bigband`); engine/genres.json `jazz.master_by_strand`; docs/v2/control-run1-analysis.md 2, 4, 8; sessions 022-027 (combo masters).

**melody.md**: - [V] Rogers, "Form & Structure"; scoredchanges.com; Mossman; Wikipedia "Shout chorus" (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief "The voice"; the v1 lessons log session 021; docs/v2/control-run1-analysis.md 4.

**mix.md**: - [R] the v1 jazz brief "Layer roles and the EQ map", "Mixing", "Catalogue measurements", "Mastering per strand"; the v1 production guide 2; the v1 mastering guide "Stereo width"; docs/v2/control-run1-analysis.md 2, 8; sessions 022, 023, 027. As cited in the v1 jazz brief and not re-opened: M. Senior (2008), Mix Rescue: jazz trio, *Sound On Sound*; P. White (2019), Mix Rescue, *Sound On Sound*; iZotope, "9 tips for mixing jazz"; Gerdes & Siedenburg (2023). - [V] Wikipedia "Big band"; Rogers; Mossman; scoredchanges.com (URLs in [workflow.md](workflow.md)). - Not found or not opened: any big-band mixing source. The horn EQ rows, the stage plot and the bus ratio are unsourced.

**palette.md**: - [V] Wikipedia "Big band"; scoredchanges.com "Planning an arrangement"; Mossman (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief "Strands", "Engine mapping", "Layer roles and the EQ map"; docs/v2/instrument-research.md sections 3-5; docs/MANUAL.md (`brass`, `sax`); sessions 022, 023.

**parts.md**: - [V] Mossman; scoredchanges.com; Rogers, "Voicings (Part 1)", "The Shout Chorus", and (search summary only) "Soli Writing"; Wikipedia "Shout chorus"; Yamaha SupportED 2019 (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief per-player table, "Strands", "Tonal balance"; prompts/control/fixed-point.md (the bass rules, tested on a combo). - [B] S. Nestico, *The Complete Arranger*; R. Wright (1982), *Inside the Score*; D. Lowell and K. Pullig, *Arranging for Large Jazz Ensemble*. Not opened; check before the voicing rules are tightened.

**performance.md**: - [V] Wikipedia "Big band", "Shout chorus"; Rogers; Mossman; scoredchanges.com (URLs in [workflow.md](workflow.md)). - [R] the v1 jazz brief "The swing feel in numbers", "The voice"; the v1 lessons log session 021; docs/v2/instrument-research.md section 4; docs/v2/control-run1-analysis.md 4. - [B] section-playing practice as taught in big-band methods (for example R. Wright, *Inside the Score*); not opened, and no measurement of section timing was found. This is the weakest-sourced part of the genre.

**song.md**: - [V] Mossman, step 1 (the arranger starts from a song and its lead sheet): [workflow.md](workflow.md).

### The v1 jazz research

This genre was converted from the v1 jazz brief (researched 2026-11-28; folded into the genre folders and deleted on 2026-12-01, in git history). Its bibliography, carried whole:

**Timing and swing**
- Friberg, A. & Sundström, A. (2002). Swing ratios and ensemble timing in jazz performance: evidence for a common rhythmic pattern. *Music Perception* 19(3), 333-349. doi:10.1525/mp.2002.19.3.333. Summary: KTH "ensemble swing" page; ASA press release: https://acoustics.org/pressroom/httpdocs/137th/friberg.html
- Honing, H. & de Haas, W. B. (2008). Swing once more: relating timing and tempo in expert jazz drumming. *Music Perception* 25(5), 471-476. doi:10.1525/mp.2008.25.5.471
- Nelias, C., Sturm, E. M., Albrecht, T., Hagmayer, Y. & Geisel, T. (2022). Downbeat delays are a key component of swing in jazz. *Communications Physics* 5, 237. doi:10.1038/s42005-022-00995-z
- Corcoran, C. & Frieler, K. (2021). Playing it straight: analyzing jazz soloists' swing eighth-note distributions with the Weimar Jazz Database. *Music Perception* 38(4), 372-385. doi:10.1525/mp.2021.38.4.372
- Hofmann, A., Wesolowski, B. C. & Goebl, W. (2017). The tight-interlocked rhythm section: production and perception of synchronisation in jazz trio performance. *Journal of New Music Research* 46(4), 329-341. doi:10.1080/09298215.2017.1355394 (PMC5706983)
- Butterfield, M. (2010). Participatory discrepancies and the perception of beats in jazz. *Music Perception* 27(3), 157-176.
- Kilchenmann, L. & Senn, O. (2015). Microtiming in swing and funk affects the body movement behavior of music expert listeners. *Frontiers in Psychology* 6, 1232.
- Collier, G. L. & Collier, J. L. (1996). The swing rhythm in jazz. *Proceedings of the 4th ICMPC*; and (2002), A study of timing in two Louis Armstrong solos, *Music Perception* 19(3), 463-483.
- Benadon, F. (2006). Slicing the beat: jazz eighth-notes as expressive microrhythm. *Ethnomusicology* 50(1), 73-98.
- Ashley, R. (2002). Do[n't] change a hair for me: the art of jazz rubato. *Music Perception* 19(3), 311-332.

**Practice**
- Riley, J. (1994). *The Art of Bop Drumming*. Manhattan Music: ride pattern, feathering, comping, set-ups.
- Thigpen, E. (1981). *The Sound of Brushes*. Ed Thigpen Music.
- Levine, M. (1995). *The Jazz Theory Book*. Sher Music: voicings, ii-V, tritone substitution, reharmonisation.
- Berliner, P. F. (1994). *Thinking in Jazz: The Infinite Art of Improvisation*. University of Chicago Press: forms, head arrangements, comping, paraphrase.
- Wright, R. (1982). *Inside the Score*. Kendor Music: big-band arrangements, the shout chorus.
- Wikipedia: "Swing (jazz performance style)", "Walking bass", "Comping (jazz)", "Trading (jazz)", "Head arrangement", "Freddie Green", "Swing music", "Bebop", "Hard bop".

**Mixing and mastering**
- Senior, M. (2008). Mix Rescue: jazz trio. *Sound On Sound*.
- White, P. (2019). Mix Rescue: The Yavuz Akyazici Project. *Sound On Sound*, May 2019: a vocal jazz mix at about -13 LUFS.
- iZotope, "9 tips for mixing jazz".
- Gerdes, M. & Siedenburg, K. (2023), lead-vocal levels in records, via the former voice docs (in git history).
- Streaming normalisation: Spotify, YouTube, Apple, Deezer (as in the v1 mastering guide).

**Catalogue:** MusicBrainz (CC0 metadata) and AcousticBrainz (CC0 low-level data), via `tools/catalogue_stats.py` and `tools/refcurve.py`; album list in `data/catalogue_references.json` `albums.jazz`.

**Not verified here:** the Romanian jazz-carol records named in "The tradition" (from secondary sources); the late-vibrato and scoop descriptions (pedagogy, not measured).
