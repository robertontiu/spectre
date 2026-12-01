# jazz_bigband

A written chart for a big band or a crooner's orchestra: sax, trumpet and trombone sections over a rhythm section, backgrounds, solis and a shout chorus. A flat genre: it inherits from no other. Where it shares knowledge with `jazz_swing_combo` (the swing measurements, the rhythm section, the static guard), that knowledge is copied into this genre's files.

Written 2026-11-30 from docs/JAZZ.md strand B (v1, researched 2026-11-28), docs/MASTERING.md, and web sources on big-band arranging and drumming opened in this session. Evidence labels as in [docs/steps/README.md](../../steps/README.md); JAZZ.md's [M] and [S] items are cited as "[R: JAZZ.md]" and were not re-opened; its [H] is "hand-tuned".

**Status: researched, never produced.** v1 ruled this strand out ("the engine has only section brass, no sax section and no shout-chorus writing", JAZZ.md "Strands"). No Spectre track exists in the genre, so every hand-tuned threshold here is untested, and several are copied from combo sessions.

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
- **Measured targets:** its own curve (`jazz_bigband`), loudness (est. -11.8 LUFS against -13.8), length (3:31 against 4:03) and dynamics (dynamic complexity 5.2 against 6.1) [R: JAZZ.md].

## Where it comes from

Carried from JAZZ.md "The tradition and the timeline" [R; sources as labelled there].

Swing became jazz's dance music in the 1930s: the Basie, Ellington and Goodman big bands, with Ella Fitzgerald, Billie Holiday and Frank Sinatra singing in front of them. The rhythm section's "four" (Freddie Green's quarter-note guitar, Walter Page's walking bass, Jo Jones moving the time from the snare to the hi-hat) is still the grammar of swing. Count Basie's early band "is known for its many head arrangements ... worked out by the players themselves"; "most arrangements for big bands, however, were written down and credited to a specific arranger", such as Sammy Nestico and Neal Hefti for Basie's later bands [V: Wikipedia "Head arrangement"].

| Period | Why the boundary is here | What defines it | Source |
|---|---|---|---|
| **1930-1945, the swing era** | big bands are dance music; the recording is one or two microphones | section riffs, shout choruses, a rhythm section in four; singers in front of the band | Wikipedia "Swing music" |
| **1945-1965, the classic vocal records** | the LP, magnetic tape; Ella, Sarah Vaughan, Sinatra with Nelson Riddle | studio orchestras behind singers; Capitol's studio sound; *Ella Wishes You a Swinging Christmas* (1960, with Frank De Vol's orchestra) | Wikipedia "Bebop", "Hard bop" (as labelled in JAZZ.md) |
| **1965-2000** | the repertory movement (Wynton Marsalis, the Lincoln Center orchestra); Harry Connick Jr. | acoustic swing as a heritage idiom; the CD-era sound: close, clean, wide | Wikipedia "Neotraditionalist jazz" |
| **2000-2012, the crooner revival** | Michael Bublé (2003-), Jamie Cullum: jazz singing sold as pop | big-band arrangements mastered near pop levels (-9 to -10 LUFS on *Christmas* 2011) | catalogue (measured); CAROLING.md |
| **2011-2017: this genre's default set** | Bublé, Bennett & Gaga, MacFarlane, Porter's *Nat King Cole & Me* | a singer in front of a big band or a studio orchestra | catalogue (measured) |

**v1 strand B** (JAZZ.md "Strands"): "a singer in front of a big band or a studio orchestra (Bublé, Bennett & Gaga, MacFarlane, Porter's *Nat King Cole & Me*)"; voice, 4-5 saxes, 4 trumpets, 4 trombones, rhythm section, sometimes strings; 5 albums, 67 tracks: 3:31, -11.8. **v1 strand C** (jazz Christmas) applied strands A and B to Christmas songs and was measured together with B; it is the `xmas` variant here and in `jazz_swing_combo`.

## Catalogue measurements

Carried from JAZZ.md [R, measured there on 2026-11-28]. Method: `data/catalogue_references.json` (`albums.jazz`), MusicBrainz releases, AcousticBrainz low-level data, `tools/catalogue_stats.py albums jazz`, `tools/refcurve.py catalogue` (`targets.jazz_bigband`). AcousticBrainz holds nothing after 2021; its tempo estimates are unreliable on swing and are folded to 80-240; est. LUFS = -23.7 - ReplayGain (±1-2 dB).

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

Reading [R: JAZZ.md]: the Christmas and crooner records are 1.5-2 dB louder than the combo records; Bublé's records are the least dynamic of the set (4.1-4.7); minor keys are rare. The pooled `jazz_bigband` target (11 albums, 145 tracks, 2003-2020; est. -12.0, middle half -14.7 to -10.1: MASTERING.md "Era targets") and its curve are in [master.md](master.md). The Christmas set contains combo-sized records (Krall, Elling, Cullum) next to big bands (Bublé, Connick, the Jazz at Lincoln Center Orchestra): the pooled curve is a blend.

## Instrument roles and the pool

Roles, chairs and the librarian's ranked candidates are in [palette.md](palette.md). The open problem is the sections: no free library has true section recordings, so a section is built from single horns with spread, or the engine's section synth is kept. The JSON pool is written later.

## Lead modes (V2 section 9)

| Mode | In this genre |
|---|---|
| `instrument` (default) | a featured horn carries the tune in front of the band, or the sections carry it in turn (`feature: sections`) |
| `vocal_ready` | the crooner chart without the singer: intro, fills between the phrases of the guide melody, backgrounds, the shout; the guide melody exported as MIDI with a reference stem. The natural fit of this genre, since its reference records are vocal |
| `voice` (experimental, only on request) | the voice replaces the featured horn in the theme and recap; notes on the engine's voice in [performance.md](performance.md) |

## What came from where

| Source | Placed in |
|---|---|
| JAZZ.md "Strands", row B; "Why A" (the reason B was ruled out) | this file; palette.md (engine status) |
| JAZZ.md "Configuration": the big-band length and loudness values | brief.md; master.md |
| JAZZ.md timeline: swing era, crooner revival | this file |
| JAZZ.md "The swing feel in numbers" | groove.md (ratios, placements, drum vocabulary; copied, since the studies are not combo-specific); performance.md (soloist delay and recipe) |
| JAZZ.md "Fills, kicks and trading": set-ups, ensemble kicks, the shout as the climax (Rayburn Wright) | groove.md; form.md; parts.md |
| JAZZ.md "Harmony" | harmony.md (copied) |
| JAZZ.md "Layer roles and the EQ map", "Mixing" | mix.md (rhythm-section rows and practice, marked as combo-sourced); palette.md (nearest wrong sounds) |
| JAZZ.md "Catalogue measurements": B and C albums, by-strand rows, the `jazz_bigband` curve | this file; master.md |
| JAZZ.md "Mastering per strand", rows B and C | master.md |
| JAZZ.md "Engine mapping": `brass` sections, no sax section | palette.md |
| MASTERING.md genre table and "Era targets" row `jazz_bigband` | master.md |
| docs/v2/control-run1-analysis.md (combo): two-songs and event checks, the 31.5 Hz band, the level budget, bounds not bars | form.md, master.md, mix.md, groove.md (each marked as measured on a combo) |
| New in this session (web): the arranging workflow, sections of a chart, voicing practice, shout chorus, drum set-ups | workflow.md, form.md, parts.md, groove.md |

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

Opened in this session (URLs in [workflow.md](workflow.md)): Mossman, "Arranging for Big Band 1-2-3"; scoredchanges.com, "Planning an arrangement"; Rogers, "Form & Structure", "The Shout Chorus", "Voicings (Part 1)"; McGuinness, DownBeat 2016; Wikipedia "Big band", "Shout chorus", "Head arrangement"; Yamaha SupportED 2019. Repository: docs/JAZZ.md (and its "Sources"), docs/MASTERING.md, docs/v2/instrument-research.md, docs/v2/producer-workflow.md 8, docs/v2/control-run1-analysis.md.
