# Dubstep (`dubstep`): genre docs for v2

The reader's file for this genre: what is in the folder, why the genre stands on its own, what changed from the earlier brief, and the full sources behind the ids the step docs cite (`[R S5]`, `[V S13]`). Agents never read it; the step docs carry every rule with its numbers and a tag plus an id. Modern dubstep (2015-2026) and its strands; the bass is the lead instrument. One flat genre: nothing here is inherited from another genre (the old EQ map's `"inherit": "hiphop"` was an earlier mechanism; the v2 pool and checks list every role).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, skips, loop-backs, priority, where the bass lives |
| [brief.md](brief.md) | the shared core, tempo and length ranges, the strands, the newest sound, a worked example (a feeling of captivity) |
| [palette.md](palette.md) | the bass techniques as a menu, layer roles, the mono point, instruments by role, how the fitted sounds measured |
| [loop.md](loop.md), [groove.md](groove.md), [melody.md](melody.md), [harmony.md](harmony.md) | the Loop merge and the configs of the layers it writes; the riff lives in `groove` |
| [parts.md](parts.md) | light: atmosphere, the melodic strand's chords, the census of a drop |
| [form.md](form.md) | the sourced form: drops in 8-bar halves, a second drop that differs |
| [detail.md](detail.md) | builds, gaps, drop landings, bass automation |
| [mix.md](mix.md) | the EQ map, the glue, low and top end, staged clipping |
| [holistic.md](holistic.md), [master.md](master.md) | master.md holds the settings per strand and what the catalogue measured |
| [performance.md](performance.md) | not run; says where its content lives |
| [review/](review/) | reviewer goals per step, derived from the `[judge]` rules |

No `song.md`: the genre does not use the Song merge.

## Granularity: why this is its own genre

Both tests of V2 2.3 are met.
- **Workflow:** sound-design-first, with Palette as a separate step before a Groove+Melody loop, Performance folded into Palette, and a resampling loop-back. No other genre has this order ([workflow.md](workflow.md)).
- **Measured targets:** its own tonal curves from the open catalogue (`dubstep_2015`, 927 tracks, and five era and strand curves), the loudest loud sections of any club genre measured (-6 LUFS previews against trance -7.5, trap -9.2), tempo 140-150 in half time, length 3:30-4:30 (S1, S2).

**Strands are not split into genres.** Their workflow is the same except for one reordering (Harmony before Loop in `melodic` and `colour`), and their differences are measured as master settings and tonal curves (`master_by_strand`), which is what a strand is. If the melodic strand is produced often, its Song-like front end may justify a split later; today there is one dubstep track and no evidence for it.

## Changes from the earlier brief

The genre began as a single long brief (researched 2026-11-25), written into v2 configs on 2026-11-30 and folded into these step docs on 2026-12-01. Its knowledge now lives in the step docs; its sources are below.
1. **No voice:** the earlier brief used chopped vocal phrases, pre-drop vocals and choirs by default. Spectre makes instrumentals only (2026-12-01): the pre-drop call is a bass stab or an FX one-shot, and a wordless `vox2` chop stays an instrument colour (brief.md, palette.md, detail.md).
2. **The worked example is generalised:** the first dubstep track's brief (a soul taken and held captive) is now "A worked example" in brief.md; its arc and wrong feelings feed the `[guide]` rules, and its owner verdicts (S11) the rules on arrivals, gaps and loudness. It is no longer a default.
3. **The loud master is tested:** the earlier brief's -8 LUFS target was untested; the engine test of 2026-11-26 (S9) put the drop at -6.5 LUFS short-term, and master.dubstep.R1 bands the drop.
4. **Thresholds added:** swing and lateness ranges, rate-change counts and the new checks' values are hand-tuned where the sources gave words.
5. **Dropped:** the earlier step-by-step procedure, the voice section, the ranked list of engine gaps (since built: FM growl, synced per-note modulation, vowel filter, wavetable, resampling, multiband, distortions, the clip-first master), the full timeline beyond what the strands need, and artist names (kept below where they are provenance).

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) "dubstep" (rankings by licence and content only, from before the measurement of V2 8.4).

**What the pool plays** (`engine/genres/dubstep/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `strings` (`strings.ensemble.vsco`), `acoustic_snare` (`kit.rock.naked`). Own synths: `sub`, `upper-bass`, `midbass`, `kick`, `drum_machine`, `snare`, `hats`, `lead`, `pad`, `fx`, `riser`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The intro piano is the Headroom piano, not the Salamander; the acoustic snare layer is Naked Drums' snare (rated positive; the kit as a whole weak).

| Role (EQ-map role) | Ranked candidates | Notes |
|---|---|---|
| sub (`sub`) | `own_synth` | engine `sub` |
| growl and other mid-bass (`upper-bass`, `bass`) | `own_synth` | presets `growl`, `riddim`, `wobble`, `reese`, `screech`; voices `fmgrowl`, `wavetable`, `polysynth`, `sampler` (resampling), `vowel`, `vocoder`, `resonator`; fitted to 118 CC0 and CC BY references |
| drum machine (`kick`, `snare`, `clap`, `hats`) | `own_synth` | presets `kick`, `snare`, `clap`, `hats`; `snare909`, `clap909`, `metalhat`, `ride909` |
| acoustic snare layer (`snare`) | `naked_drums` > `vcsl` > `own_synth` | a layer under the 200 Hz body, never the body itself |
| pads, leads (`pad`, `choir`, `lead`) | `own_synth` | `supersaw` model 2 for the melodic strand; `granular`, `shimmer` for beds |
| intro piano (`keys`) | `salamander_grand` > `upright_kw` > `own_synth` | melodic strand intros |
| intro strings (`strings`) | `vsco2ce` > `own_synth` | |
| fx (`texture`, transitions) | `own_synth` | `"fx_model": 2` |

"All electronic roles: synthesis is the genre" (instrument-research.md section 5). No electronic drum-machine sample set with a clean licence was found.

## Lead mode (V2 section 9)

- **`instrument` (default):** the lead is the mid-bass. Role `lead` in checks means the `upper-bass` voice or voices. No voice is used: the earlier brief's chopped vocal phrases, pre-drop calls and choirs are replaced by instrumental stand-ins (a bass stab, an FX one-shot, the wordless `vox` tract counts as a voice and is not used either).
- **`vocal_ready`:** meaningful in the `melodic` strand (and for a hook over intro and breakdown elsewhere). No topline instrument is cast; the guide melody is exported as MIDI; the 300 Hz-3 kHz window is kept open in the sections that carry it (parts.general.R8). **The drop's bass stays**: it is the drop's subject and a voice does not replace it. This is this config's reading of "no lead instruments at all" and is listed under open issues.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). A wordless `vox2` chop (formant shift on `vox2`) may answer the bass as an instrument; the `melodic` strand's hook goes to a lead synth.

## Rule counts

| Step | [tool] | [judge] | [guide] | [judge] shared + genre |
|---|---|---|---|---|
| brief | 2 | 2 | 3 | 6 + 2 |
| palette | 7 | 3 | 5 | 3 + 3 |
| loop | 3 | 2 | 1 | 3 + 2 |
| groove | 6 | 2 | 3 | 3 + 2 |
| melody | 2 | 1 | 2 | 4 + 1 |
| harmony | 2 | 1 | 2 | 4 + 1 |
| parts | 3 | 1 | 2 | 4 + 1 |
| form | 4 | 3 | 3 | 5 + 3 |
| detail | 4 | 2 | 3 | 4 + 2 |
| mix | 5 | 2 | 4 | 4 + 2 |
| holistic | 1 | 0 | 2 | 4 + 0 |
| master | 5 | 1 | 2 | 3 + 1 |
| performance | 0 | 0 | 0 | not run |

96 rules. The Loop reviewer applies the loop, groove and (when a theme exists) melody goals together: 3+2, 3+2 and 4+1 across three docs.

## Open issues

1. **Which layer holds the bass riff.** This config puts it in `groove` (V2: "bass in Groove") and keeps `melody` for themes, with a `hook_ref`. V2's "Loop[G+M]" could also be read as "the riff is the melody". One copy of each note is the reason for the choice; the orchestrator should confirm.
2. **Workflow row changes proposed** in [workflow.md](workflow.md): Parts kept as a light step; Harmony before Loop for `melodic` and `colour`; an added loop-back Form → Loop.
3. **`vocal_ready` in a bass-led genre** (above).
4. **The riddim strand's -7 LUFS** in `engine/genres.json` gave a -5.3 LUFS drop in the engine test, above the band of master.dubstep.R1. The research and the test are followed (AGENTS.md rule 9): the master backs off until the drop is at or under -6.0. The JSON value should be revisited.
5. **Unmeasured for the genre:** PLR, LRA, width and true peak of releases by strand; the deep / 140 scene after 2010; everything after 2021 (AcousticBrainz ends in 2022). The checks that need them are `warn` with hand-tuned values.
6. **New checks** proposed here need building and calibration on the first dubstep track (S11) before they are set to `error`: `groove.halftime_backbeat`, `bass.sub_fundamental`, `clarity.sub_purity`, `palette.mod_synced`, `palette.timbre_motion`, `palette.snare_body`, `palette.kick_sub_tuning`, `bass.sub_follows_riff`, `bass.rate_in_palette`, `bass.riff_gaps`, `melody.hook_ref`, `parts.drop_clearance`, `form.drops`, `form.second_drop_differs`, `detail.predrop_gap`, `detail.drop_impact`, `detail.long_loop_motion`, `mix.sub_duck`, `mix.premaster_density`, `mix.width_by_band`, `master.loud_section_lufs`, `brief.sub_root_range`.
7. **Swing and lateness numbers** for the UK strands (54-62%, 5-20 ms) are hand-tuned: the source gives "slightly late" and "swung". A measurement of deep dubstep drum timing would replace them.
8. **Still open in the engine:** formant shift on voices; wavetable warp modes; time-stretch in the sampler; a modulated downsampler (palette.md).

## Sources

The step docs cite these by id after an evidence tag in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources" ([V] verified, [B] a book, [R] sourced or measured, [I] inference, hand-tuned), e.g. `[R S5]`. The research labels below ([M] measured, [S] a practitioner source) say what kind of evidence each group is.

- **S1** [M] Tempo and loudness data, Mixgraph: *What BPM is dubstep?* (10,108 tracks; year medians; median 145, middle half 140-150; read 2026-11-25): https://www.mixgraph.io/bpm-for/dubstep ; brostep (editorial range only): https://www.mixgraph.io/bpm-for/brostep ; LUFS meter (900 store previews, 120 s, by genre, measured 2026-08-11; 29 dubstep previews, median -6): https://www.mixgraph.io/tools/lufs-meter
- **S2** [M] Catalogue measurements (2026-11-25): MusicBrainz search API (recordings by tag and first-release year): https://musicbrainz.org/doc/MusicBrainz_API/Search ; AcousticBrainz low-level data (CC0; Essentia Bark bands, ReplayGain, BPM, length; collection ended 2022): https://acousticbrainz.org/ ; `tools/refcurve.py catalogue`, `tools/catalogue_stats.py tag`; the curves in `engine/targets.json` (`dubstep_2005`, `dubstep_2011`, `dubstep_2015`, `dubstep_2018`, `dubstep_riddim`, `dubstep_melodic`). Version counts from 12,472 MusicBrainz recordings tagged `dubstep`. Loudness is estimated from ReplayGain (±1-2 dB) and is whole-track loudness; tags are user-applied and broad.
- **S3** [S] History and strands: Wikipedia, *Dubstep*: https://en.wikipedia.org/wiki/Dubstep ; *Riddim (genre)*: https://en.wikipedia.org/wiki/Riddim_(genre) ; *Hybrid trap*: https://en.wikipedia.org/wiki/Hybrid_trap ; *Reese bass*: https://en.wikipedia.org/wiki/Reese_bass ; Splice, *What is dubstep music?*: https://splice.com/blog/what-is-dubstep-music ; Futureproof Music School Genre Explorer (dubstep, deep dubstep, brostep / tearout, tearout, riddim, colour bass, melodic dubstep; read 2026-11-25): https://genreexplorer.futureproofmusicschool.com/genre/dubstep and the pages of those names; Mixmag (2017), *Beatport adds three new genre categories*: https://mixmag.net/read/beatport-updates-platform-by-adding-three-new-genre-categories-news/
- **S4** [S] The modern era and the resurgence: Ticketfairy (2026-03-18), *Dubstep drops then vs now*: https://www.ticketfairy.com/word/2026/03/18/dubstep-drops-then-vs-now ; Ticketfairy (2025-12-31), *The bass music yearbook*: https://www.ticketfairy.com/word/2025/12/31/the-bass-music-yearbook-stories-that-defined-2025 ; Trench (2024), *10 acts pushing dubstep FWD>> in 2024*: https://trenchtrenchtrench.com/features/10-acts-pushing-dubstep-fwd-in-2024 ; UKF (2023), *Dubstep goes D&B*: https://ukf.com/read/dubstep-goes-db/ ; EDM.com (2026-07-24), on a tearout and deathcore release: https://edm.com/music-releases/svdden-death-yvm3-dissent/
- **S5** [S] Sound design: MusicRadar, *How to build an LFO wobble bass*: https://musicradar.com/how-to/lfo-wobble-bass ; G. Smith, *Dubstep secrets*, Sound On Sound (2010): https://www.soundonsound.com/techniques/dubstep-secrets ; Attack Magazine, *Dirty FM bass*: https://www.attackmagazine.com/technique/tutorials/dirty-fm-bass/ ; MusicRadar, FM growl: https://www.musicradar.com/tuition/tech/how-to-make-a-growling-bass-sound-using-fm-synthesis-606919 ; Computer Music via MusicRadar (2016), neurofunk bass in Serum: https://www.musicradar.com/tuition/tech/how-to-create-a-neurofunk-bass-sound-in-xfer-records-serum-640465 ; Splice, *Creating "talking" wobble bass sounds*: https://splice.com/blog/creating-talking-wobble-bass-sounds-ableton-live ; Ask.audio, talking bass: https://ask.audio/articles/how-to-talking-bass-ni-massive ; Unison, *Formant filters*: https://unison.audio/formant-filters/ ; Minimal Audio, colour bass with Poly Flanger: https://blog.minimal.audio/tutorial-creating-color-ass-with-poly-flanger/ ; Arturia, Virtual Riot story: https://www.arturia.com/stories/virtual-riot ; Antares, Virtual Riot interview: https://www.antarestech.com/blog/virtual-riot-interview
- **S6** [S] Production guides (drums, arrangement, mixing): EDMProd, *How to make riddim*: https://www.edmprod.com/how-to-make-riddim/ ; EDMProd, *How to make dubstep*: https://www.edmprod.com/how-to-make-dubstep/ ; Cymatics, *How to make dubstep*: https://cymatics.fm/blogs/production/how-to-make-dubstep ; Computer Music via MusicRadar (2008), *14 dubstep production tips*: https://www.musicradar.com/tuition/tech/14-dubstep-production-tips-178489 ; iZotope (2011), *Stories from a pro: Skrillex*: https://izotope.com/en/learn/skrillex ; MusicRadar, Skrillex on his early production (2011 interview): https://www.musicradar.com/artists/in-the-past-what-i-do-would-not-have-been-considered-production-it-would-have-been-considered-noise-when-a-young-skrillex-explained-how-he-made-his-early-dubstep-bangers ; Output, *Dubstep vocal samples* (chopped, pitched phrases): https://output.com/samples/dubstep-vocal-samples
- **S7** [S, M] Mixing and mastering: Futureproof Music School, *Mixing and mastering dubstep*: https://futureproofmusicschool.com/blog/mixing-mastering-dubstep-easy ; Infekt, *Masterclass: loudness*: https://infektdubstep.com/masterclass/mastering/loudness/ ; MusicRadar, *The ultimate guide to sub bass*: https://musicradar.com/news/ultimate-guide-to-sub-bass ; N. Young, *Mastering with Nihil Young*, Native Instruments: https://blog.native-instruments.com/mastering-with-nihil-young/ ; Spotify, *Loudness normalization*: https://support.spotify.com/artists/article/loudness-normalization/ ; iZotope (2025), dance/electronic analysis: https://www.izotope.com/en/learn/dance-electronic-analysis ; Dance Music NW (2018), true peak of 100 top-label club tracks (+0.01 to +5.5 dBTP): https://www.dancemusicnw.com/electronic-music-mastering-lufs-and-true-peak-explained/
- **S8** [B] L. H. Arnal, A. Flinker, A. Kleinschmidt, A.-L. Giraud and D. Poeppel (2015), *Human screams occupy a privileged niche in the communication soundscape*, Current Biology 25(15), 2051-2056: https://pmc.ncbi.nlm.nih.gov/articles/PMC4562283 (30-150 Hz amplitude modulation, roughness, rated most alarming).
- **S9** [M] The engine fitting (2026-11-26): [docs/MANUAL.md](../../MANUAL.md) "Bass music", "Bass music, fitted" and "Mastering a loud drop"; `examples/production/dubstep/` and `examples/production/dubstep-v2/`. 118 openly licensed recordings from Freesound (6-11 per role; measured only, not shipped) against the engine's growl, riddim, wobble, reese, snare, kick and transitions; the loud-master test (a -6.5 LUFS drop from clipped `drums` and `bass` buses, PLR 7.1, at most 2.6 dB of limiting; -7 gave -5.3, PLR 6.2).
- **S10** The worked brief of the first dubstep track ("a soul taken and held captive", session 017, 2026-11-25): an editorial frame, hand-tuned, built on S3, S4, S6 and S8.
- **S11** The owner's verdicts on the first dubstep track (session 017 and its revision, 2026-11) and the project lessons drawn from them: an arrival is subtraction at the transition, not better sounds; repetition holds when something small keeps moving; put roughness only in the voice that panics; unison and feedback blur rhythm in FM; the panic cut under -90 dB; the outro's absence; the master EQ's limit under the root; gains into clipped buses.
- **S12** The step workflow research: [docs/v2/producer-workflow.md](../../v2/producer-workflow.md) and [docs/V2.md](../../V2.md) (2.1, 2.2: the workflow row, Performance inside Palette).
- **S13** [V] Verified workflow sources (2026-11-30): Sound On Sound, *Dubstep basics*: https://www.soundonsound.com/techniques/dubstep-basics ; Sound On Sound, *Dubstep drums*: https://www.soundonsound.com/techniques/dubstep-drums ; MusicRadar, *Interview: Noisia on beats, basslines, software and more*: https://musicradar.com/news/tech/interview-noisia-on-beats-basslines-software-and-more-513071
- **S14** [B] M. A. G. Witek, E. F. Clarke, M. Wallentin, M. L. Kringelbach and P. Vuust (2014), *Syncopation, body-movement and pleasure in groove music*, PLOS ONE 9(4): e94446: https://doi.org/10.1371/journal.pone.0094446 (the shared syncopation band; no genre measurement).

**Found and not used, or thin:** "wook" or experimental bass (no defining source); Beatport's dubstep sub-genres: dubstep listed since 2010 and deep dubstep under Leftfield Bass from August 2017 (Resident Advisor, 2017: https://ra.co/news/39747); a "140 / Deep Dubstep / Grime" genre exists today (https://www.beatport.com/bnt-140), its 2021 launch date only from a search summary of a press release that could not be opened; no Beatport riddim or melodic-dubstep sub-genre was found. The `tearout` and `deathstep` catalogue tags are too thin or mixed to use; `deep dubstep` and `color bass` stats runs failed (MusicBrainz 503). No published multitrack breakdown of a modern dubstep record was found.
