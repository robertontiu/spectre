# Techno (`techno`): genre docs for v2

The reader's file for this genre: what is in the folder, why the genre stands on its own, what changed from the earlier brief, and the full sources behind the ids the step docs cite (`[R S5]`, `[V S14]`). Agents never read it; the step docs carry every rule with its numbers and a tag plus an id. One flat genre: nothing here is inherited from another genre (V2 2.3).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives, the V2 row checked |
| [brief.md](brief.md) | the shared core, strands, tempo and length ranges, lead mode, a worked example (speed, drive and fury) |
| [loop.md](loop.md) | the merged first musical step (palette, groove, one-line harmony, the hook) |
| [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md) | the configs of the layers the Loop step writes; palette.md holds the sound design numbers and how the fitted instruments measured |
| [parts.md](parts.md) | light: atmosphere and second colours |
| [form.md](form.md) | the DJ form |
| [detail.md](detail.md), [performance.md](performance.md) | the merged Detail + Performance step; performance.md **replaces** the shared doc |
| [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | master.md holds the settings per strand and what the targets rest on |
| [review/](review/) | one reviewer doc per step config, derived from its `[judge]` rules |

## Why techno is its own genre (V2 2.3)

Both tests hold.
- **Workflow:** loop-first with the kick and its low end as the lead, a one-line harmony, no theme, a merged Detail + Performance step. Trance is song-first; psytrance builds a kick-and-bass interlock and a lead conversation.
- **Measured targets:** `techno_2015` holds +15 dB at 63 Hz over 1 kHz, 7.4 dB more at 32-97 Hz than `trance_2015`; tempo by strand from 125 to 155; loud sections from -7.3 to -10.5 LUFS [M S1, S2].

**Strands stay strands, not genres.** They share the workflow. Their measured differences (tempo, loud-section loudness, the tonal curves of hard, dub and melodic) are settings in brief.md, palette.md, form.md and master.md. The nearest to a split is `melodic` (a progression, a clean kick and offbeat sub, 4-4.5 dB less at 50-160 Hz, shared Harmony rules back on): its target rests on 51 tracks, so it stays a strand until measured better.

## Changes from the earlier brief

The genre began as a single long brief (researched 2026-11-26), folded into these step docs on 2026-12-01. Its knowledge now lives in the step docs; its sources are below.
1. **No voice:** the earlier brief allowed shouted or spoken voice loops by default. Worded voice is gone (Spectre makes instrumentals only, 2026-12-01); a wordless synthesized `vox2` fragment stays an instrument (brief.md, palette.md, parts.md).
2. **The worked example is generalised:** the first techno track's brief (speed, drive and fury) is now "A worked example" in brief.md, without its film references; its arc and wrong feelings feed the `[guide]` rules of brief.md, form.md, parts.md and performance.md.
3. **Rolls stop at 16ths:** the worked example's snare roll to 16th triplets is overruled by the owner's later verdict on the same track (detail.md, groove.md).
4. **No fixed tempo:** the earlier brief set 150 bpm for its one brief; the defaults per strand are in brief.md.
5. **Dropped:** the earlier step-by-step procedure, the voice section, the film-score framing, engine notes that no longer hold, the full genre timeline beyond what the strands need, and artist names (kept below where they are provenance).

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 (techno) and section 4.

**What the pool plays** (`engine/genres/techno/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: . Own synths: `kick`, `drum_machine`, `sub`, `bass`, `acid`, `lead`, `hats`, `pad`, `fx`, `impact`, `congas`, `bongos`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The reverb stays the engine's own (the research ranking; the Aachen AIR rooms are bank `ir` definitions, not A/B'd); the VCSL congas and bongos were rated weak, so the hard-groove percussion stays own.

| Role | Ranked candidates | Note |
|---|---|---|
| kick 909 and drum machine | `own_synth` | no drum-machine sample set with a stated clean licence was found (the TR-909 kit in third_party.json has none stated) |
| bass synth (rumble, offbeat sub, rolling, acid) | `own_synth` | |
| stabs, pads, leads | `own_synth` | |
| fx, risers | `own_synth` | |
| reverb | `own_synth` > `voxengo_ir` > `aachen_air` | the rumble needs the engine's own `rumble` return |

Engine instruments by role are listed in palette.md. All electronic roles stay on Spectre's own synths.

## Lead mode (V2 section 9)

- **`instrument` (default):** the "lead" is the hook sound; the kick and its low end are the centre. No lead melody.
- **`vocal_ready`:** unusual; if asked, no hook sound in the fragment's band, and the brief says what the voice will be (fragments).
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). A wordless `vox2` fragment may take the second-colour slot in Parts.

## Open issues

1. **Two changes to the V2 row** need the owner's or the orchestrator's yes: the hook's notes in `melody` inside Loop, and Parts as a light step (workflow.md).
2. **Sixteen new check ids** are proposed (list in the report and in each "Checks needed" table); every threshold marked hand-tuned needs a calibration run. Only the events, loops, tension, seams and ring thresholds are calibrated on the owner's ear (S12).
3. **No techno track is approved by the owner yet** (the first one went through several revisions, S12); the loud-section bands in master.md are tested in the engine for `default` and `hard` only.
4. **No measurement of true peak, PLR, LRA or width** exists for techno; master.md and mix.md report instead of enforcing.
5. **Tonal data ends in 2021**; 2022-2026 is extrapolated (`techno_2018`).
6. **The merged Loop step's reviewer** applies four reviewer docs plus the merge's: 16 goals in all, above the 8-10 of V2 3.2 if the cap is read per agent and not per library step.
7. **`melodic` strand:** several overrides are conditional on it ("off, except in strand `melodic`"). The lint's override syntax has no condition; either the syntax gains one or `melodic` becomes a variant manifest.

## Sources

The step docs cite these by id after an evidence tag in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources" ([V] verified, [B] a book, [R] sourced or measured, [I] inference, hand-tuned), e.g. `[R S5]`. The research labels below ([M] measured, [S] a practitioner source) say what kind of evidence each group is.

- **S1** [M] Tempo and loudness data, Mixgraph: *What BPM is techno?* (45,456 tracks; yearly medians 1991-2026; read 2026-11-26): https://www.mixgraph.io/bpm-for/techno ; hard techno (10,126 tracks): https://www.mixgraph.io/bpm-for/hard-techno ; LUFS meter (900 store previews, 120 s, by Beatport genre, measured 2026-08-11; the loud-section values by strand): https://www.mixgraph.io/tools/lufs-meter ; techno mixing guide: https://www.mixgraph.io/mixing-guide/techno
- **S2** [M] Catalogue measurements: MusicBrainz search API: https://musicbrainz.org/doc/MusicBrainz_API/Search ; AcousticBrainz low-level data (CC0; collection ended 2022): https://acousticbrainz.org/ ; `tools/refcurve.py catalogue`, `tools/catalogue_stats.py tag` and `versions`; the curves in `engine/targets.json` (`techno_2015`: 424 tracks, 2015-2021); album dynamics from the Dynamic Range Database (read 2026-11-26): https://dr.loudness-war.info/ . Identifiers in [data/catalogue_references.json](../../../data/catalogue_references.json).
- **S3** [S] History, scenes and strands: Wikipedia, *Techno*, *Minimal techno*, *Acid techno*, *Hardcore techno*, *Roland TR-909* (https://en.wikipedia.org/wiki/Techno and the pages of those names); Futureproof Music School Genre Explorer, techno and dub techno; DJ Mag on Jeff Mills; Red Bull on the UK industrial scene (Rebekah); The Quietus: https://thequietus.com/?p=33968 ; Beatportal (2020-02-18), *Beatport is expanding its techno categories*: https://www.beatportal.com/articles/440314-beatport-is-expanding-its-techno-categories ; Magnetic (2020-07), *Beatport reinstates hard techno genre category*: https://magneticmag.com/2020/07/beatport-reinstates-hard-techno-genre-category/
- **S4** [S] The fast and hard era: A. Ross, *Why techno is harder, faster and angrier than ever*, Beatportal (2019-12-04): https://www.beatportal.com/articles/381960-why-techno-is-harder-faster-and-angrier-than-ever ; Mixmag (2023-03-02), *Has dance music got harder and faster?*: https://mixmag.net/feature/has-dance-music-got-harder-faster-hor-berlin-hard-techno-rave-music-interview-investigation ; R. Faccini, *Has techno lost its groove?*, Attack Magazine (2023): https://www.attackmagazine.com/features/long-read/has-techno-lost-its-groove/ ; H. Ivry, *The second coming of hardgroove*, Bandcamp Daily (2024): https://daily.bandcamp.com/lists/the-second-coming-of-hardgroove ; Y. Dov, We Rave You (2026), on schranz listening: https://weraveyou.com/2026/04/schranz-soundcloud-83-percent-ims-2026/ ; Techno Airlines (2026), hard techno listening in the US: https://www.technoairlines.com/blog/hard-techno-us-listening-2026 (its 180 bpm claim is not used).
- **S5** [S] Production guides: Futureproof Music School, *Making hard techno: a path to unique sound design*: https://futureproofmusicschool.com/blog/making-hard-techno-a-path-to-unique-sound-design ; MusicRadar (2023), *The definitive guide to producing techno in 2023* (opened 2026-11-30; the source of the kick-first, loop-first order): https://musicradar.com/news/techno-guide-2023
- **S6** [S] Kick, rumble and grit: MusicRadar, *Create a rumbling techno kick in 10 easy steps*: https://musicradar.com/how-to/rumbling-techno-kick ; Computer Music via MusicRadar, rumbling kicks with reverb: https://musicradar.com/how-to/how-to-create-rumbling-techno-kick-drums-with-reverb ; Bonedo, *Bass drum rumble and rattle for techno*: https://www.bonedo.de/artikel/bass-drum-rumble-rattle-for-techno/ ; Attack Magazine, *Dark techno rumble*: https://www.attackmagazine.com/technique/beat-dissected/dark-techno-rumble/ ; Attack Magazine, *Adding reverb to a techno kick*: https://www.attackmagazine.com/technique/tutorials/adding-reverb-techno-kick/ ; Attack Magazine, *In the red: distorted 90s techno drums*: https://www.attackmagazine.com/technique/tutorials/in-the-red-mixer-distorted-90s-techno-drums/
- **S7** [S] Groove and percussion: Attack Magazine, *Polyrhythms*: https://www.attackmagazine.com/technique/passing-notes/polyrhythms/ ; Ableton, Making Music, asynchronous or polyrhythmic loops: https://makingmusic.ableton.com/asynchronous-or-polyrhythmic-loops ; J. Musgrave, MusicRadar (2025-02-26), modern hardgroove: https://www.musicradar.com/tutorials/music-production-tutorials/its-tougher-and-faster-than-ever-jump-aboard-the-modern-hardgroove-train-and-learn-to-build-a-club-ready-beat ; A. Price, MusicRadar (2025-01-23), exploring the hardgroove genre: https://musicradar.com/tutorials/music-production-tutorials/calling-anything-with-a-loop-or-sample-in-it-hardgroove-is-kinda-annoying-and-often-misunderstands-what-the-sound-actually-is-exploring-the-hardgroove-genre
- **S8** [S, M] Mixing and mastering: N. Young, *Mastering with Nihil Young*, Native Instruments: https://blog.native-instruments.com/mastering-with-nihil-young/ ; Dance Music NW (2018), true peak of 100 top-label club tracks: https://www.dancemusicnw.com/electronic-music-mastering-lufs-and-true-peak-explained/ ; Spotify, loudness normalization: https://support.spotify.com/artists/article/loudness-normalization/ ; Mastering The Mix, mastering for streaming, club, CD and vinyl: https://masteringthemix.com/blogs/learn/mastering-for-different-mediums-streaming-club-cd-and-vinyl
- **S9** [B, V] Feeling and groove studies: M. A. G. Witek, E. F. Clarke, M. Wallentin, M. L. Kringelbach and P. Vuust (2014), *Syncopation, body-movement and pleasure in groove music*, PLOS ONE 9(4): e94446: https://doi.org/10.1371/journal.pone.0094446 ; T. Etani, A. Marui, S. Kawase and P. E. Keller (2018), *Optimal tempo for groove*, Frontiers in Psychology: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5902701/ ; G. Husain, W. F. Thompson and E. G. Schellenberg (2002), Music Perception 20(2) (tempo and mode on arousal and mood); L. H. Arnal et al. (2015), *Human screams occupy a privileged niche in the communication soundscape*, Current Biology: https://pmc.ncbi.nlm.nih.gov/articles/PMC4562283
- **S10** [M] The engine fitting (2026-11-26): `examples/production/techno/README.md` and its `mastertest.py`; [docs/MANUAL.md](../../MANUAL.md) "Techno, fitted". Instruments fitted against a recorded TR-909 and 56 CC0 or CC BY sounds from Freesound (measured only, not shipped); the rumble against 8 kick-and-rumble loops, `hardkick` against 15 hard-techno kicks, `hoover` against 6 recordings.
- **S11** The worked brief of the first techno track (speed, drive and fury, 2026-11-26): an editorial frame, hand-tuned, built on S3, S4 and S9.
- **S12** The owner's verdicts on the first techno track (session 019, 2026-11) and the project lessons drawn from them: the forced semitone turn against the kick's note, the ringing open bongo, the kick stop that carried its flaw through the track, no noise roll faster than 16ths, the event, loop, tension, seam and ring thresholds calibrated on them.
- **S13** The step workflow research: [docs/v2/producer-workflow.md](../../v2/producer-workflow.md) (Butler, Senior, Noisia) and [docs/V2.md](../../V2.md).
- **S14** Ableton blog (2013-12-11), *Ambivalent deconstructs "Hexen"*: https://www.ableton.com/en/blog/ambivalent-deconstructs-hexen-free-live-set-and-interview/

**Found and not used, or unverified:** a Computer Music interview on Session-view clip jamming (pressreader), Ableton's *Input/Output* with Galcher Lustwerk and a MusicTech interview with EREZ on recording improvisations (found by search, not opened); Isotonik Studios (403); RBMA's Blawan interview (2016) and Ableton's Surgeon piece (2014) (opened, no workflow content). Wikipedia's *Schranz* page is a surname disambiguation (the schranz facts come from a search summary of Last.fm's tag wiki: weak); Futureproof has no Genre Explorer pages for hard techno, industrial, schranz or hard groove (404); no published true-peak or width measurement of techno releases exists; the Dynamic Range Database has no entries for most 2020s hard techno artists.
