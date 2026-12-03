# Psytrance (`psytrance`): genre docs for v2

The reader's file for this genre: what is in the folder, why the genre stands on its own, what changed from the earlier brief, and the full sources behind the ids the step docs cite (`[R S1]`, `[R S7]`). Agents never read it; the step docs carry every rule with its numbers and a tag plus an id. One flat genre: nothing here is inherited from another genre (V2 2.3).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives, the V2 row checked |
| [brief.md](brief.md) | the short version, the shared core, strands, tempo and length, lead mode, a second subject as a seasoning |
| [loop.md](loop.md) | the merged first musical step (kick, bass, percussion, a one-line harmony) |
| [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md) | the configs of the layers the Loop step writes (palette.md also covers the second pass) |
| [melody.md](melody.md) | the conversation and the theme, merged with the second Palette pass |
| [parts.md](parts.md) | light: pads, atmospheres |
| [form.md](form.md) | the build and the cliff |
| [detail.md](detail.md), [performance.md](performance.md) | the merged Detail + Performance step; performance.md **replaces** the shared doc |
| [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | |
| [review/](review/) | one reviewer doc per step config, derived from its `[judge]` rules |

## Why psytrance is its own genre (V2 2.3)

Both tests hold.
- **Workflow:** loop-first and foundation-first: a kick-and-bass interlock, then a conversation of designed sounds, a near-empty harmony, expression inside Detail. Trance is song-first. Techno is loop-first too, but its low end is a kick and a rumble or offbeat sub, its hook one sound, and it has no theme and no cliff.
- **Measured targets:** against `trance_2015`, psytrance has +3.5 to +5 dB at 40-125 Hz and the same top; tempo median 142 (trance 138); length 7-9 minutes; loud sections -7.9 LUFS [M S3, S7].

**Strands stay strands** (`default`, `fullon`, `progressive`, `night`, `hitech`): one workflow; only `progressive` has a measured target of its own (`psytrance_prog`, 165 tracks by 7 artists). Dark psy, forest, psy-techno, psychill and Goa are neighbours outside this genre; none has been researched.

## Changes from the earlier brief

The genre began as a single long brief (researched 2026-11-26), folded into these step docs on 2026-12-01. Its knowledge now lives in the step docs; its sources are below.
1. **No parent genre:** the earlier brief read trance as its parent. The layering, glue, EQ-map and club-mastering practice it shared are now part of this genre's own docs (mix.md, master.md, palette.md; sources S10) and may diverge from trance.
2. **No voice:** a worded voice is gone (Spectre makes instrumentals only, 2026-12-01). A wordless synthesized voice (`vox2`) stays an instrument in Parts.
3. **The foreshadowing of the breakdown's theme** is now a rule at the Melody step (melody.psytrance.R2, R4), not only a check after arranging: the owner's two verdicts on the first psytrance track were about material, and material is written there.
4. **A seasoning, not a theme:** the earlier brief's worked example (a club track seasoned with Christmas cues) is generalised in brief.md "A second subject as a seasoning", with the method in `[guide]` rules of brief.md, palette.md, melody.md and form.md.
5. **Dropped:** the earlier step-by-step procedure, the voice section, engine notes that no longer hold, the genre's history beyond what the strands need, and artist names (they are kept below as measurement provenance).

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 (psytrance).

**What the pool plays** (`engine/genres/psytrance/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `darbuka` (`perc.darbuka.vcsl`). Own synths: `kick`, `bass`, `lead`, `acid`, `fm`, `stab`, `pad`, `hats`, `drum_machine`, `fx`, `riser`, `seasoning`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The jaw harp (FreePats, CC0) plays but could not be measured (no legal reference, no own instrument), so it stays under `wanted`; the VCSL congas and bongos were rated weak.

| Role | Ranked candidates | Note |
|---|---|---|
| kick and bass | `own_synth` | `kicksub` stack; `trancebass` played as notes |
| leads, FM, acid | `own_synth` | `acid`, `fmgrowl`, `polysynth`, `supersaw` model 2 |
| fx, atmospheres | `own_synth` | `zap`, risers, `whoosh`, filtered noise |
| ethnic percussion accents | `vcsl` > `freepats_world_perc` > `gogodze1` > `own_synth` | accents only; tribal elements belong to tribal psy, not to the default strands |
| jaw harp | `freepats_misc` | an accent colour; not in the genre research |

All electronic roles stay on Spectre's own synths. Seasoning instruments (`sleighbells`, fitted to VSCO-2 CE and measured only; `celesta`, `glockenspiel`, `bell`) are own synthesis.

## Lead mode (V2 section 9)

- **`instrument` (default):** the leads, acid lines and FX converse above the kick and bass; the theme lives in the breakdown. There is no single lead instrument.
- **`vocal_ready`:** unusual; the big breakdown's 300 Hz-3 kHz window is kept open and a guide melody (the theme) is exported.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). A wordless `vox2` (gated vowels in the breakdown, pitched down or through a comb or gate) is an instrument in Parts.

## Open issues

1. **Three changes to the V2 row** need a yes: the one-line harmony inside Loop, Parts as a light step, and `palette` written by two steps (the ownership diff needs an "additions only" mode for the second pass).
2. **New check ids** proposed here: `palette.kick_length`, `palette.bass_decay`, `groove.bass_roll_accent`, and `detail.build_gap` (shared with trance); shared with the other electronic genres: `palette.kick_tuning`, `palette.sub_sources`, `groove.four_on_floor`, `groove.kick_slot_clear`, `groove.tempo_constant`, `melody.hook_length`, `form.dj_ends`, `form.break_routine`, `performance.ride_coverage`, `performance.grid_locked`, `mix.foundation_leads`, `mix.sidechain_present`, `master.loud_section`. `coherence.two_songs` gains a second place of use (the `melody` layer, before any arrangement exists). Hand-tuned thresholds need a calibration run.
3. **No psytrance track is approved by the owner yet** (the first psytrance track was rejected twice, first for its two acts); every loudness value is untested on a finished track.
4. **The [P+M] merge is an inference** of the workflow research; no producer source describes sound and line as one act in so many words.
5. **Hi-tech is not measured** and is on request only. Dark, forest, psy-techno, psychill and Goa are unresearched neighbours.
6. **`engine/eqmaps.json` "psytrance" inherits the trance map**: under the flat rule the JSON pass should make it a full copy.
7. **Tonal data ends in 2021**; no psy-specific true-peak, width or PLR data exist.
8. **The merged Loop step's reviewer** applies the Palette, Groove, Harmony and Loop reviewer docs: 12 goals in all, above 8-10 if the cap of V2 3.2 is read per agent.

## Sources

The step docs cite these by id after an evidence tag in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources" ([V] verified, [B] a book, [R] sourced or measured, [I] inference, hand-tuned), e.g. `[R S4]`.

- **S1** bonedo.de, *Psytrance produzieren*: Workshop 1, kick, bass, percussion: https://www.bonedo.de/artikel/psytrance-produzieren-workshop-1-kick-bass-percussion/ ; beats, arrangement, sound design: https://www.bonedo.de/artikel/psytrance-produzieren-beats-arrangement-sounddesign/ ; Crashkurs 4, vocals, arrangement, mixing: https://www.bonedo.de/?p=1930567 . The short version and the shared core of the genre rest mainly on these.
- **S2** Strands, history and tempi: psytranceguide.com (strands, tempi, eras, artists; raw trance and hypnotic psy as newer labels): https://psytranceguide.com ; Wikipedia, *Psychedelic trance*: https://en.wikipedia.org/wiki/Psychedelic_trance ; Insomniac, *10 trance subgenres you need to know*: https://insomniac.com/magazine/10-trance-subgenres-you-need-to-know ; DoubleBlind, *What is progressive psytrance*: https://doubleblindmag.com/what-is-progressive-psytrance/
- **S3** Mixgraph, psytrance BPM (13,035 tracks; yearly medians, peak 144 in 2024): https://www.mixgraph.io/bpm-for/psytrance ; Mixgraph LUFS meter by Beatport genre (Psy-Trance previews, loud sections -7.9 LUFS, read 2026-08-11): https://www.mixgraph.io/tools/lufs-meter
- **S4** Kick, bass and sidechain practice: Native Instruments community, *Psytrance-style kick and bass* (first bass 16th at velocity 80): https://community.native-instruments.com/discussion/28700/psytrance-style-kick-and-bass/p2 ; Gearspace, *Psytrance bass compression* (envelopes against sidechain; 24 dB against 6 and 12 dB filters): https://gearspace.com/threads/psytrance-bass-compression.973695/ ; Computer Music via MusicRadar, sidechaining the sub only: https://musicradar.com/how-to/sidechain-bass-and-drums
- **S5** r/psytranceproduction, an arrangement map of 28 tracks: https://www.reddit.com/r/psytranceproduction/comments/1bkp0o0/track_structurearrangement/
- **S6** Waldorf Music, interview with Piet Kämpfer (Protonica), on sound design as the writing act.
- **S7** Catalogue measurement: tonal curves by `tools/refcurve.py` from MusicBrainz (https://musicbrainz.org/doc/MusicBrainz_API) and AcousticBrainz (CC0, https://acousticbrainz.org/). `psytrance_2015`: 458 tracks, 2015-2021, 57% lossless, residual 0.17 dB. `psytrance_prog`: 165 tracks by seven artists (Neelix, Ticon, Liquid Soul, Interactive Noise, Ace Ventura, Zen Mechanics, Captain Hook). A full-on set of 219 tracks chosen by artist. Identifiers in [data/catalogue_references.json](../../../data/catalogue_references.json).
- **S8** The first engine check: `examples/psytrance-test.json` (33 s at 145 bpm) mastered to -8.6 LUFS, true peak -1.03 dBTP, PLR 7.6, LRA 5.1; and the project lesson "When the bass carries the sub" (a trance-style sub under a rolling bass doubles the low end).
- **S9** The owner's verdicts on the first psytrance track (2026-11): rejected twice, first for sounding like two acts (two songs joined at the breakdown), then for freezes and literal repetition.
- **S10** Club practice carried over from the trance research (layering, glue, the EQ map, club mastering), measured and sourced there and adopted here: Attack Magazine (layering in three layers; a 2:1 ratio at about 2-4 dB of glue); Native Instruments, layering leads, and *Mastering with Nihil Young*: https://blog.native-instruments.com/mastering-with-nihil-young/ ; Mike Senior, Sound On Sound 2008; Sound On Sound 2004, 2009 and 2022 (Houghton); iZotope EQ cheat sheet; a professional trance producer's unpublished EQ map (roles checked against the sources here); Mixgraph LUFS meter: https://www.mixgraph.io/tools/lufs-meter ; iZotope, *Clipping in mixing* (2024): https://www.izotope.com/en/learn/clipping-in-mixing ; iZotope, *Mastering trends* (2024): https://www.izotope.com/en/learn/mastering-trends ; iZotope, *Dance and electronic analysis* (2025): https://www.izotope.com/en/learn/dance-electronic-analysis ; Dance Music NW (2018), *Electronic music mastering: LUFS and true peak explained*: https://www.dancemusicnw.com/electronic-music-mastering-lufs-and-true-peak-explained/ ; Spotify, loudness normalization: https://support.spotify.com/artists/article/loudness-normalization/ ; Ian Shepherd, Production Advice, true peak on upload: https://productionadvice.co.uk/spotify-upload-true-peak/ ; Sound On Sound (2019), *How loud should master tracks intended for streaming be*: https://www.soundonsound.com/sound-advice/q-how-loud-should-master-tracks-intended-streaming ; Sound On Sound (2001), *Increasing loudness in dance music production*: https://www.soundonsound.com/techniques/increasing-loudness-dance-music-production ; Țînț & Drăgulin (2025), PLR of hits since 2010 (average 9.3 dB), Bulletin of the Transilvania University of Brașov, Series VIII: https://webbut.unitbv.ro/index.php/Series_VIII/article/view/11335
- **S11** The seasoning research: sleigh bells fitted to the VSCO-2 CE samples (Versilian Studios, CC0, measured only): https://github.com/sgossner/VSCO-2-CE (commit 4403009); within 2.7 dB on average from 2 to 12.5 kHz over 11 single hits (`examples/production/psytrance/measure_sleighbells.py`). Public-domain carols: docs/genres/caroling/melody.md "The public-domain list" (Hutchins, *Carols Old and Carols New*, 1916; the Mutopia Project; hymnary.org; Wikipedia, *List of Christmas carols*).
- **S12** The step workflow research: [docs/v2/producer-workflow.md](../../v2/producer-workflow.md) and [docs/V2.md](../../V2.md).
- **S13** Engine mapping and instruments: [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; `engine/psy.py` (`zap` and `sleighbells`, built 2026-11-26); [docs/MANUAL.md](../../MANUAL.md).
