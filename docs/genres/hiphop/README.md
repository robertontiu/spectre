# Hip hop (v2 genre config)

Genre id `hiphop`. Beats in the hip hop family: streaming trap (the default), drill, rage and the 2020s underground waves, boom-bap (golden-age and revival), G-funk, lo-fi. Written 2026-11-30 from the v1 genre brief (researched 2026-11-24 and 2026-11-25) and the v1 beat-craft brief for the v2 build ([docs/V2.md](../../V2.md)); the v1 research was folded into the step docs and deleted 2026-12-01 ("Where the v1 research went", "Sources"). A flat genre: nothing is inherited.

Evidence: the step docs cite by tag and id ("Sources" below). [workflow.md](workflow.md) keeps its own labels: **[V]** verified in the 2026-11-30 pass, **[R]** sourced in this repository, **[I]** inference, **hand-tuned**.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified order, the two schools (loop first, drums first) and their visit plans, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [loop.md](loop.md), [palette.md](palette.md), [harmony.md](harmony.md), [melody.md](melody.md), [groove.md](groove.md), [parts.md](parts.md), [form.md](form.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | genre knowledge per step: rules `<step>.hiphop.R<n>`, shared rules configured or overridden, checks needed |
| [review/](review/) | reviewer goals per step, derived from the `[judge]` rules |

No `song.md`: the genre does not use the Song merge.

## Granularity: why this is its own genre, and what is a strand

- **Workflow:** loop-first with a three-layer Loop (sounds, chords, motif: the stand-in for a sample) and a Groove step that may start; no other genre has the ⇄ between a melodic loop and the drums in this form ([workflow.md](workflow.md)).
- **Measured targets:** its own curves (`hiphop_2015`, 347 tracks; `trap_2015`, 463), -10.5 LUFS, the narrowest stereo image measured, two tempo pockets (about 90, and 130-150 felt at 70).

**Strands kept inside the genre:** trap, the drill branches, rage, pluggnb, jerk, phonk, cloud rap: one workflow, and their measured targets are within 1-2 dB of `hiphop_2015` or do not exist ([master.md](master.md) "Measured"; [R M2, M3]).

**A split the evidence would support, not made here:** golden-age boom-bap meets V2 2.3's measured-targets test: about 4 dB quieter (-14.5 against -10.4 LUFS), 3-4.5 dB heavier at 97-183 Hz, 3-6 dB darker above 6.4 kHz, a minute longer, swung where trap is straight; the engine already has separate master configurations (`hiphop_golden`, `boombap`). Its workflow is this genre's (loop first, sample school). It is kept as strands (`golden`, `boombap`), as jazz keeps its 1960s and Christmas strands as mastering variants, because the assignment is one `hiphop` genre and no boom-bap session exists since 001 to pilot a split. **For the owner or orchestrator to decide**: `hiphop_boombap` as its own genre would mostly be a copy of this folder with the `golden`/`boombap` values as defaults.

**Moved out:** the folk-fusion strands (v1 `folkfusion`, `ua_ethno`, `lv_folkpop`, `ro_fusion`) are the Romanian, Latvian and Ukrainian genres in v2. Their trap side is this genre's streaming trap.

## Where the v1 research went

The v1 genre brief, the v1 beat-craft brief and their research copy (`reference.md`) were folded into the step docs and deleted on 2026-12-01:
- **Configuration table** (length, form, tempo pockets, meter, rate of change, role, loudness, dynamics, tonal balance, low end and width): the values as targets in [brief.md](brief.md), [groove.md](groove.md), [form.md](form.md), [mix.md](mix.md) and [master.md](master.md). "Role" (room for a rapper) is now the `vocal_ready` mode; in `instrument` mode a lead plays there.
- **The `hiphop` decision** (why `hiphop` and not `trap`, the -1 dBTP ceiling, the open -9 LUFS test): [master.md](master.md) R7 and "Settings by strand" (M6).
- **Aggressive hip hop**: brief.hiphop.R3, palette.hiphop.R4, parts.hiphop.R3, detail.hiphop.R4, mix.hiphop.R6 and R9, master.hiphop.R6 (M5).
- **Layering and EQ carving**: the layer roles in [palette.md](palette.md); the EQ map, glue, "Where Spectre stood" and "How to build it in Spectre" in [mix.md](mix.md). The old note "the engine has no buses yet" was out of date and is dropped.
- **Era assessment of the master target and the waves' measurements (granularity C, D)**: [master.md](master.md) "Measured" (M1-M3); the strand tables in [brief.md](brief.md) and [groove.md](groove.md).
- **Granularity A (dimensions) and B (the shared core)**: "Granularity" above; groove.hiphop.R1, mix.hiphop.R4, form.hiphop.R1, holistic.hiphop.R1.
- **E (mastering per subdivision), H (which brief uses what)**: [master.md](master.md) "Settings by strand" and "Measured".
- **F (the 2024-2026 checklist)**: [brief.md](brief.md) "The newest sound (2024-2026)"; palette.hiphop.R8 and R9.
- **G (engine mapping)**: [palette.md](palette.md) "What the engine has"; the gaps under "Open issues" below.
- **I and "Unsourced"**: each value is marked craft or hand-tuned in its rule; the drill correction is groove.hiphop.R7.
- **The beat-craft brief** (groove, drums, the 808, harmony and melody, sound, arrangement, transitions, mix): [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md), [palette.md](palette.md), [form.md](form.md), [detail.md](detail.md), [mix.md](mix.md), marked craft where no source backs it; its emotion research is S38.
- **Session lessons** (tuning before EQ, the culture's rhythm over a trap grid, section mutes, the phone's static band, mid crest): M5 and M7.
- **Catalogue measurements**: M1-M3 below; the sets stay in `data/catalogue_references.json` where listed.

Dropped: the v1 procedure; the voice chapter ("Mixing the voice": the hook, ad-lib and chop chains, the voice rows of the layer and EQ tables, the choir-voice notes and the voice checks) and every voice-mode clause (Spectre makes instrumentals only; its lead-level and limiter lessons survive for the instrument lead in mix.hiphop.R3 and R11 and master.hiphop.R9); the engine gaps that only concerned a voice (no Auto-Tune effect, no rapped voice); the shared-craft pointers to the v1 production, mastering and lessons docs.

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) "hiphop" (rankings by licence and content; the ranking from before the measurement of V2 8.4).

**What the pool plays** (`engine/genres/hiphop/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.upright.kw`), `electric_piano` (`ep.rhodes.jrhodes3d`), `bass` (`bass.electric.growlybass`), `upright_bass` (`bass.upright.meatbass.pizz`), `strings` (`strings.ensemble.vsco`). Own synths: `kit`, `pad`, `brass_stabs`, `vibraphone`, `pluck`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: Growlybass, not FreePats' electric bass (rated negative: nothing above A2); the VSCO staccato trumpet was rated weak for the brass stabs; Naked Drums is rated weak as a kit and `gogodze2` was not tried, so the kit stays own.

| Role (EQ-map role) | Ranked candidates | Notes |
|---|---|---|
| 808 bass and drum machine (`808`, `kick`, `snare`, `clap`, `hats`) | `own_synth` | no clean-licence drum-machine set was found; engine `808`, `kicksub`, `kickclick`, `snare`, `handclap`, `metalhat` |
| acoustic drum breaks, boom-bap (`kick`, `snare`, `hats`) | `gogodze2` > `naked_drums` > `big_rusty` > `own_synth` | through record colour (`srr`, `bitcrush`, `lofi`) for `golden` |
| piano (`keys`) | `upright_kw` > `salamander_grand` > `headroom_piano` > `own_synth` | |
| electric piano (`keys`) | `jrhodes3d` > `greg_sullivan_ep` > `own_synth` | |
| electric bass (`bass`) | `freepats_ebass` > `growlybass` > `own_synth` | boom-bap, G-funk |
| upright bass (`bass`) | `meatbass` > `own_synth` | jazz-sample strands |
| strings (`strings`, `pad`) | `vsco2ce` > `own_synth` | |
| brass stabs (`lead`, `pad`) | `vsco2ce` > `musescore_general` > `own_synth` | the engine has no brass model ([palette.md](palette.md) "What the engine has") |
| vibraphone, bells (`pluck`, `lead`) | `vcsl` > `own_synth` | |
| vinyl, tape noise (`texture`) | `own_synth` | |
| synth leads, pads (`lead`, `pad`) | `own_synth` | `supersaw` model 2, `polysynth`, `bell`, `lead` |

## Lead mode (V2 section 9)

- **`instrument` (default):** a lead instrument carries the hook, and usually the verses in a thinner form. This is the largest change from v1, whose beats left the verses empty for a rapper. Performance is a full step.
- **`vocal_ready`:** the genre's classic product, a beat for a rapper or singer. No lead instrument; the 300 Hz-3 kHz window open in verses (parts.hiphop.R1); a guide melody exported as MIDI for a sung hook (for rap there may be none: the brief says so, and `performance.vocal_ready` then checks only that no lead sounds); fills between where phrases would be.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). The hook is an instrument; a wordless `vox2` chop is an instrument too.

## Rule counts

| Step | [tool] | [judge] | [guide] | [judge] shared + genre |
|---|---|---|---|---|
| brief | 1 | 2 | 3 | 6 + 2 |
| loop | 2 | 2 | 1 | 3 + 2 |
| palette | 5 | 1 | 4 | 3 + 1 |
| harmony | 2 | 1 | 2 | 4 + 1 |
| melody | 3 | 1 | 2 | 4 + 1 |
| groove | 7 | 2 | 5 | 3 + 2 |
| parts | 2 | 1 | 2 | 4 + 1 |
| form | 3 | 2 | 2 | 5 + 2 |
| performance | 3 | 1 | 3 | 6 + 1 |
| detail | 2 | 1 | 2 | 4 + 1 |
| mix | 5 | 1 | 5 | 4 + 1 |
| holistic | 1 | 0 | 1 | 4 + 0 |
| master | 5 | 1 | 3 | 3 + 1 |

92 rules. The Loop reviewer applies loop, palette, harmony and melody goals together (5 + 4 + 5 + 5 across four docs); each doc stays at or under 8.

## Open issues

1. **The ⇄ needs planned visits in the manifest.** The drums-first school runs Loop and Groove twice each ([workflow.md](workflow.md)); the queue should not count those as reopenings. `either_order` alone does not express it.
2. **Workflow row change proposed:** Parts kept as a light step.
3. **Boom-bap as its own genre** (above).
4. **Craft values without a source**, kept and marked: the swing percentages, placement in ms, velocity bands, the 85-100 boom-bap window, the rate of change, "drums on top". A measurement of swing and placement on reference beats would replace them.
5. **Not sourced or measured:** tempos for rage, plugg, Chicago drill, phonk; drill's tonal balance and loudness; everything tonal after 2021; loudest-section loudness and true peaks per subdivision.
6. **Open from v1:** the louder `hiphop` master (about -9 LUFS) untested; a fixed master clipper, no tunable cowbell, no brass model, no tonal target after 2021 ([palette.md](palette.md) "What the engine has").
7. **New checks** to build and calibrate on sessions 001-006 and 011: `groove.backbeat_share`, `groove.roll_target`, `bass.in_key`, `bass.glides`, `palette.bass_harmonics`, `palette.kick_tail`, `palette.texture_lpf`, `harmony.loop_form`, `melody.motif_length`, `melody.small_changes`, `performance.repeat_variation`, `performance.glide_range`, `detail.section_setup`, `detail.dropout_depth`, `mix.drums_on_top`; shared with dubstep: `bass.sub_fundamental`, `palette.kick_sub_tuning`, `master.loud_section_lufs`.
8. **Felt bars (built 2026-12-01):** `form.bar_counts` counts felt bars with `felt_bar` {"halftime": 2} from the pocket (`brief.pocket`, a genre brief key, or `groove.marks.pocket`; a section may set its own), so a verse of 16 felt bars is 32 written bars at 140. `loops.run_bars` and `events.drought_bars` still count engine bars (their limits are calibrated as durations).

## Sources

The step docs cite these in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources": `[R <id>]` sourced in this repository (the id resolves below), `[B <id>]` a book or paper cited from memory, `[I]` inference, `hand-tuned` a number with no source (`craft` marks common beat-making practice with no source: the v1 beat-craft brief, distilled from production guides and producer interviews). The labels on each entry below are research background: [R] published research or measurement, [S] a practitioner source (interviews, magazines, producer guides, encyclopaedia articles, press), [B] a book or paper, [M] measured in this repository. The research was read 2026-11-24 to 2026-11-25; artists and producers are named as schools of craft, never as tracks to copy.

**Published**
- **S1** [S] Billboard: hip-hop hits in the Hot 100 top 10 averaged 2:48 in 2019 (not re-verified, the page was unreachable): https://www.billboard.com/?p=8514407
- **S2** [R] Chartmetric, shorter songs (Spotify charting songs about 3:00 in 2024; hip hop 29 s shorter from 2018 to 2024, the largest drop of any genre, with Latin): https://hmc.chartmetric.com/shorter-songs-trend-streaming-history/
- **S3** [R] Țînț & Drăgulin 2025 (PLR about 9.3 dB for chart hits since 2010, 12.6 dB in 1990; the 1990 Billboard top 30 at -12.5 LUFS; the shortest 2020 year-end top-30 single, a rap song, 2:35): https://webbut.unitbv.ro/index.php/Series_VIII/article/view/11335
- **S4** [S] eMastered, "Rap song structure" (intro 4, verse 16, hook 8; verses twice the hook; about 60-72 bars; the hook the fullest, the verse simpler): https://emastered.com/blog/rap-song-structure
- **S5** [R] Mixgraph, hip-hop BPM (1,185 tracks: median 105, middle half 92-130, 10th-90th percentile 82-147; the median rose from 93 in 2003 to 110 in 2026; 69% minor keys): https://www.mixgraph.io/bpm-for/hip-hop ; trap (176-178 tracks: median 143-144, middle half 140-150; 57% minor): https://www.mixgraph.io/bpm-for/trap-hip-hop
- **S6** [S] Berklee Today (2022), Prince Charles Alexander (4/4, kick and snare on the backbeat; old-school East Coast 100-120, early West Coast 90-100 then 90-120; Southern double time read as 80 or 160): https://college.berklee.edu/node/2512271
- **S7** [S] Splice, Raman (2018) (dry rap leads; streaming normalisation -14 Spotify and Tidal, -16 Apple, -13 YouTube; limiter gain reduction around 3.5 dB on average; a gentle 30 Hz high-pass; an air shelf from about 9 kHz; glue on the drum and melody buses): https://splice.com/blog/?p=4806
- **S8** [S] Soundfly, I. Iloegbu, an introduction to mastering hip hop and pop (-11 to -7 LUFS; kick and bass centred, the low end mono): https://flypaper.soundfly.com/produce/an-introduction-to-mastering-hip-hop-and-pop-music/
- **S9** [R] iZotope, mastering trends 2024 (54 Billboard Global 200 top-10 songs, H1 2024: -8.3 LUFS average, short-term maximum about -6, 2-4 LU over integrated; 80% above 0 dBTP, half between 0.00 and +0.75; LRA mostly 3.7-6.8 LU; hip-hop/rap the narrowest genre, all-genre side minus mid -8.5 LU): https://www.izotope.com/en/learn/mastering-trends
- **S10** [R] Pestana et al. (2013), the measured hip-hop spectrum of UK and US number-one singles (Fig. 5), behind the old `hiphop` curve: an extended low end, about -4.8 dB per octave from 100 Hz to 4 kHz
- **S11** [R] Gerdes & Siedenburg (2023): rap leads sit 3.2 dB over the accompaniment on average (background for the old voice level): https://www.geidai.ac.jp/~marui/course_enshu_2024/gerdes_siedenburg_202304.pdf
- **S12** [S] Sound On Sound, Inside Track: Cardi B "Bodak Yellow" (E. LaRay: a lead neither drowned by the kick nor over the 808s): https://www.soundonsound.com/techniques/inside-track-cardi-b-bodak-yellow
- **S13** [S] iZotope, "How to mix 808s for a powerful low end" (kick and 808 apart in time, frequency and level; a dynamic notch at the kick's fundamental, 62 Hz in the example; harmonics so the 808 "rings out in many more types of speakers"; fundamentals at 30-60 Hz): https://www.izotope.com/en/learn/how-to-mix-808s
- **S14** [S] iZotope, EQ cheat sheet (the per-instrument ranges of the EQ map): https://izotope.com/en/learn/eq-cheat-sheet
- **S15** [S] M. Senior, "Q. What should I EQ to improve my muddy mixes?", Sound On Sound (2008) ("there are no specific frequencies that will always work"): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes
- **S16** [S] M. Houghton, "How to achieve better separation in your mixes", Sound On Sound (2022) (filtered returns): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes
- **S17** [S] A professional trance producer's EQ map (2026), carried over for the instruments both genres share; its ranges are hand-tuned
- **S18** [S] The sampling era: Wikipedia, E-mu SP-1200 (1987; 12-bit, 26.04 kHz, about 10 s; records sampled at 45 rpm and tuned down): https://en.wikipedia.org/wiki/E-mu_SP-1200 ; LANDR, "SP-1200": https://blog.landr.com/sp-1200 ; Rossum Electro-Music on the SP-1200
- **S19** [S] Roland, "The Future Is Still 808" (hip hop returning to 808 sounds, first in Texas and Georgia): https://articles.roland.com/?p=110003
- **S20** [S] Wikipedia, Trap music (Atlanta's first producers; tempo "typically around 70 (140)"; "cinematic and symphonic" synth strings, brass and woodwinds; mainstream trap described as stagnating): https://en.wikipedia.org/wiki/Trap_music ; PBS, "How trap music took over" (Lex Luger: hats at "32nd-note triplets or 16th-note triplets"): https://www.pbs.org/video/how-trap-music-took-over-7cdryn
- **S21** [R] B. Duinker, "Good things come in threes: triplet flow in recent hip-hop music", Popular Music 38/3 (2019): https://www.cambridge.org/core/journals/popular-music/article/good-things-come-in-threes-triplet-flow-in-recent-hiphop-music/99BC46987A0BF369A0A3CCFC54F1CDBB
- **S22** [B] B. Duinker, *Diversification and Post-Regionalism in North American Hip-Hop Flow* (PhD, McGill, 2020; abstract only: after about 2010 region is "less central"): https://escholarship.mcgill.ca/downloads/7s75dh89t
- **S23** [S] Splice, "The Sound: ATL Trap" (808s "more distorted, edited and compressed" as producers trade kits): https://splice.com/blog/the-sound-atl-trap
- **S24** [S] The 2020s waves: Wikipedia, Rage (music genre) (stereo-widened, EDM- and trance-derived leads, bells; "bouncy, often overdriven" 808s; "basic, energetic trap rhythms"): https://en.wikipedia.org/wiki/Rage_(music_genre) ; Plugg (sparse, swinging drums, claps on 2 and 4, beat skips, the 808 as the kick; terror plugg's distorted 808s, via The Face 2024): https://en.wikipedia.org/wiki/Plugg ; Jerk (music genre) ("fidgety rhythms, staggered snares", via The Face): https://en.wikipedia.org/wiki/Jerk_(music_genre) ; Nettspend; Impact (song); Complex, rage as underground rap's sound (2025): https://complex.com/music/a/antonio-johri/best-rage-rap-songs-of-all-time
- **S25** [S] Splice data: MIDiA Research and Splice, "Sounds of 2025" (pluggnb the fastest-growing genre, +342.8% downloads in 2024): https://www.midiaresearch.com/blog/sounds-of-2025-midia-and-splice-name-pluggnb-musics-fastest-growing-genre ; Splice with Chartmetric, "Fastest-growing sounds on Splice" (2026-07-27: jerk 16.1x, cloud rap 5.1x, phonk 3.1x): https://splice.com/blog/fastest-growing-sounds-on-splice/
- **S26** [S] The Fader, ivvys and #stepTeam (2025-05-01: drums that make "4/4 sound so convoluted"): https://www.thefader.com/2025/05/01/ivvys-stepteam-producer-interview ; The Fader, the UK rap underground (2025-06-06): https://www.thefader.com/2025/06/06/uk-rap-underground-timeline-key-artists-fakemink-yt ; Dazed, the UK underground plugg-jerk sound (2025: compressed, staggered snares, layered distortions): https://www.dazeddigital.com/music/article/66317/1/5-highlights-from-plaqueboymaxs-uk-underground-livestream-yt-jim-legxacy-kwes-e
- **S27** [S] Samples: Complex (2024: soul samples on mainstream trap albums; "sexy drill"); Tidal, "Buffalo boom bap: a Griselda primer": https://tidal.com/magazine/article/griselda-primer/1-75548 ; Okayplayer, Daringer and "DR. BIRDS": https://www.okayplayer.com/griselda-dr-birds-daringer
- **S28** [S] Wikipedia, G-funk (90-100 bpm; a "high-pitched portamento saw wave synthesizer lead", deep bass, P-Funk samples or replays): https://en.wikipedia.org/wiki/G-funk
- **S29** [S] Wikipedia, Crunk (TR-808 and 909, "sparse, truncated 808 handclaps", shouted call and response): https://en.wikipedia.org/wiki/Crunk
- **S30** [S] Sound On Sound, Inside Track: 21 Savage "A Lot" (2019: kick and 808 set first; the drum bus "almost hitting red"; a duplicate 808 distorted and blended for harmonics around 100 Hz "to be audible on small speakers"): https://www.soundonsound.com/techniques/inside-track-21-savage ; Lil Baby "Sum 2 Prove" (2020: parallel 808 distortion): https://www.soundonsound.com/techniques/inside-track-lil-baby-sum-2-prove ; Lil Tecca "Ransom" (the kick's low end cut where it fights the 808): https://www.soundonsound.com/node/4920677
- **S31** [S] Drill: Wikipedia, Drill music (Chicago: "busy snare drum patterns", crash cymbals, "skippy, syncopated" hats, no slides): https://en.wikipedia.org/wiki/Drill_music ; UK drill (138-151 bpm; "130-140 with a woozy halftime feel"; the 3+3+2 hat figure from grime; sliding 808s): https://en.wikipedia.org/wiki/UK_drill ; Brooklyn drill (UK producers; Bronx sample drill): https://en.wikipedia.org/wiki/Brooklyn_drill ; MusicRadar / Computer Music, "The beginner's guide to: drill" (2022): https://www.musicradar.com/news/the-beginners-guide-to-drill ; DJ Mag, "The evolving sound of UK drill": https://direct.djmag.com/longreads/evolving-sound-uk-drill ; Attack Magazine, "UK drill" beat dissected: https://www.attackmagazine.com/technique/beat-dissected/uk-drill/
- **S32** [S, weak] Jersey club and Jersey drill: Native Instruments, Jersey club (the five-kick figure on 16th steps 1, 5, 9, 12, 15; 130-145 bpm): https://blog.native-instruments.com/jersey-club/ ; Soundtrap, Jersey drill: https://blog.soundtrap.com/?p=1233
- **S33** [S] Phonk: Wikipedia, Phonk (Memphis roots; drift phonk's distorted 808s and cowbell lead; tempo sources disagree): https://en.wikipedia.org/wiki/Phonk ; Soundtrap; Native Instruments; Melodics
- **S34** [S] Sage Audio, mastering hip hop (the 808 the largest peak; kick and 808 clipped before the limiter): https://www.sageaudio.com/articles/mastering-for-hip-hop-music ; Mastering.com, "Intentional clipping": https://mastering.com/intentional-clipping-the-anti-compressor/
- **S35** [S] Vinyl: iZotope, "Mastering for vinyl" (lows summed to mono with an elliptical equaliser, up to about 200 Hz in one walkthrough): https://www.izotope.com/en/learn/mastering-for-vinyl-tips-for-digital-mastering-engineers ; Emil Berliner Studios, vinyl mastering: https://emil-berliner-studios.com/en/vinyl/vinyl-mastering
- **S36** [S, weak] Melodigging, jerk ("120-150"): https://www.melodigging.com/genre/jerk ; musicproductionwiki, rage beats ("the master pushed into the red"): https://musicproductionwiki.com/articles/how-to-make-rage-beats
- **S37** [R] A Cambridge University Press chapter, "Rhythm in contemporary rap music" (kick and snare "thought to alternate"; abstract line only)
- **S38** [B] T. Eerola et al. (2013) and Micallef-Grimaud (2022): mode and tempo are the two strongest emotion cues, then register, dynamics, articulation and timbre; minor, slow, low and dark for sadness, fast, loud, rough and dissonant for anger
- **S39** [S] Native Instruments, "How to make a trap beat" (drum pattern, melodic elements, the 808 bass, a counter melody; cited [V] in workflow.md)

**Measured in this repository**
- **M1** [M] Era assessment of the master target (2026-11-25): MusicBrainz recordings tagged `hip hop` with AcousticBrainz Bark-band data, 2,158 tracks 1995-2021, by period; `hiphop_2015` (347 tracks, 2015-21) fitted with `tools/refcurve.py` and adopted as the default target (`engine/targets.json`; curve, spread and validation in `engine/genres.json` provenance). Spectre's masters 001-006 and 011 were 2-6 dB short at 32-97 Hz. MusicBrainz and AcousticBrainz data are CC0: https://acousticbrainz.org/
- **M2** [M] The waves (2026-11-25, `tools/refcurve.py catalogue`, `tools/catalogue_stats.py tag`): boom-bap 1988-99 (257 tracks, -14.5 LUFS), trap 2009-14 (296) and 2015-21 (463, `trap_2015`, within 1-1.5 dB of `hiphop_2015`), boom-bap revival 2010-21 (193, -10.3 LUFS, 5 dB less under 32 Hz); tempos and lengths by period (boom-bap median 97 in 1988-93, 91 in 1994-99, 85 in 2018-21; lengths 4:19, 4:05, 3:42, 2:49; streaming trap 3:38 to 2:53); boom-bap loudness by period (-16.7, -13.3, -10.7, then -9.8 to -10.8).
- **M3** [M] Regions to 2009 (East Coast 1,276 tracks, West Coast 1,248, South 1,069) and cloud rap (142 tracks, -10.7 LUFS), same method.
- **M4** [M] Stems of session 011's last hook (2026-11-25): the snare supplies everything above 2 kHz; the 808 is 59% masked by the kick, with no notch or ducking; one or two sources per band.
- **M5** [M] Sessions 001-006 and the aggressive-pocket reading: in 002 the kick tuned to 62 Hz with the 808 notched, and about 95% of the 4-12 kHz energy the snare hits; in 005 the 808's notes varied for an even low end; the remasters of 001-005 sat 7-10 dB over the hip-hop curve at 40 Hz with the master's EQ at its limit; the half-time tracks (136-160 bpm) ran 92-112 written bars; masters at -11.1 to -10.1 LUFS. The "two pockets of aggression" framing (controlled and close against fast and cold) and "nothing busy in 300 Hz-3 kHz" in a verse are Spectre's reading, unsourced.
- **M6** [M] The v1 master decision: the hand-tuned `beat` curve asked for 3-5 dB too much at 12.5-16 kHz and sounded hissy on phones, so `hiphop` replaced `trap` for new tracks; -10.5 LUFS kept for comparability with 001-006; -1 dBTP because MP3 encoding adds about 0.5 dB of true peak; open: test about -9 LUFS on one track. More top end must come from tonal content, not from noise.
- **M7** [M] Session lessons: 004-006 (the culture's rhythm over a trap grid: a stomp reads as army, triplets sway); 007 (a section mute against `cut`; tails); 008 (tune before EQ); the remix pass (a mid crest of 4.5 dB in the hook was a fault).
- **M8** [M] The instrument lead's level (2026-12-01): the v1 figure (0 to +3 LU against the music without kick and 808, unweighted stem RMS) reads 3.7-4.3 LU lower as `mix.lead_level` reads it (K-weighted, gated, against everything else) on session 001's hooks and 5.6-6.5 lower on session 011's; mean of the two medians -4.9; session 011's piano lead reads -6.0 to -3.8 in its hooks.
- **M9** [M] The engine mapping for the subdivisions (2026-11-25; engine/synth.py, engine/mixbus.py, engine/master.py, engine/bass.py's `sampler`): what exists ([palette.md](palette.md) "What the engine has") and what is missing (no real samples by design; a fixed master clipper; no tunable cowbell; no brass model; no tonal target after 2021).
