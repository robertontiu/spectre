# Chamber score (`chamber_score`): genre index

The v2 genre configuration for the cinematic chamber score, whimsical and nostalgic (the small acoustic scores of animation and indie film, blended with the close, repeating piano of neo-classical music). Written 2026-11-30 from the v1 genre brief (researched 2026-11-24 and 2026-11-25 for the track "Again, Again"); the v1 research was folded into the step docs and deleted 2026-12-01 ("Where the v1 research went", "Sources"). Spec: [docs/V2.md](../../V2.md). Shared craft: [docs/steps/](../../steps/README.md).

Names: the v2 genre id is `chamber_score`. The v1 engine keeps `chamberscore` in `engine/genres.json` (master, `master_by_strand`), `engine/eqmaps.json` and the targets `chamberscore_ref` and `chamberscore_piano`.

Evidence: the step docs cite by tag and id ("Sources" below). [workflow.md](workflow.md) keeps its own labels: **[V]** verified in the 2026-11-30 pass, **[B]** cited from memory, **[R]** sourced in this repository, **[I]** inference, **hand-tuned**.

## Files

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, the merge, the two skipped steps and where their content goes, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [parts.md](parts.md), [palette.md](palette.md), [performance.md](performance.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config per step |
| [groove.md](groove.md), [detail.md](detail.md) | short files: the step is skipped; they say where its knowledge lives |
| [review/](review/) | reviewer goals per step, from the `[judge]` rules |

## Granularity basis (V2 2.3)

Why this is its own genre: **workflow** (score first: themes, then form, then orchestration as the main step, with Groove and Detail skipped: [workflow.md](workflow.md)) and **measured targets** (`chamberscore_ref`, 30 albums, 544 tracks; release loudness -15 to -20 LUFS; dynamic complexity 5.2-7.5 against 3.6 for pop rock; a top that falls away steeply above 2 kHz; the dynamic master path: M1-M3 below and [master.md](master.md)).

Strands inside it that the rule could separate (not split here; reported):
- **`piano` (felt and neo-classical piano):** its measured target differs by more than any other strand in the repository (12-13.5 dB darker at 4-12.5 kHz, 4-5.5 dB heavier at 125-400 Hz, its own curve on 150 tracks), and its form differs (repeating patterns, no climax required). Its workflow probably differs too (the sound of one piano and its room comes first) but that is [I]. It qualifies on measured targets. Kept as a strand with its own master settings.
- **The trailer hybrid** that v1 measured as a contrast is now its own genre, `cinematic_hybrid`.
- Schools (Hollywood, European, Japanese) and the game and minimalist idioms differ inside the data's spread: orchestration choices and a loudness nudge, not genres.

## Where the v1 research went

The v1 genre brief and its research copy (`reference.md`) were folded into the step docs and deleted on 2026-12-01:
- **Configuration**: the values as targets in [brief.md](brief.md), [form.md](form.md), [mix.md](mix.md) and [master.md](master.md).
- **Which style and why, the strands, the shared core, the schools and the timeline, nearest wrong feelings**: [brief.md](brief.md).
- **The idiom (what makes a childhood montage), form in engine terms**: [form.md](form.md). **Harmony**: [harmony.md](harmony.md).
- **Instruments and roles, "orchestration is the mix", layer roles**: [parts.md](parts.md).
- **Engine mapping, the 2024-2026 current-practice checklist, the engine gaps still open**: [palette.md](palette.md).
- **Mixing and recording practice, the EQ map, glue, where Spectre stands, how to build it**: [mix.md](mix.md).
- **The mastering decision, the era assessment, mastering and master targets by subdivision**: [master.md](master.md).
- **Catalogue measurements and granularity**: M1-M3 below (the album list stays in `data/catalogue_references.json`, the curves in `engine/targets.json`).
- **What the track "Again, Again" and its remix pass taught**: M5 below; rules in [melody.md](melody.md), [palette.md](palette.md), [performance.md](performance.md), [mix.md](mix.md), [master.md](master.md), [holistic.md](holistic.md), [workflow.md](workflow.md).

Dropped: the v1 procedure; the voice content (the voices section, the voice rows of the tables, the children's-choir wrong sound: Spectre makes instrumentals only; a wordless `vox2` or `choir` colour stays an instrument); the v1 engine-gap history (built 2026-11-26: docs/MANUAL.md "Orchestra and trailer"; what is still missing is in [palette.md](palette.md)); the full album table (the list is in `data/catalogue_references.json`); cross-references to other genres' docs.

## Instrument roles and the librarian's ranked candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3, `chamber_score` (licences verified there; the ranking from before the measurement).

**What the pool plays** (`engine/genres/chamber_score/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `strings_section` (`strings.ensemble.vsco`), `flute` (`flute.vsco`), `oboe` (`oboe.vsco`), `horn` (`horn.vsco.sus`), `contrabass` (`contrabass.vsco`), `solo_cello` (`cello.solo.bigcat`), `glockenspiel` (`glockenspiel.vcsl`), `harp` (`harp.vcsl`). Own synths: `clarinet`, `bassoon`, `vibraphone`, `solo_violin`, `solo_viola`, `celesta`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: the VSCO contrabass plays, not Meatbass (its bowed bass rated weak: the bow speaks in 0.58 s); the VSCO solo violin was rated negative (the own `violin` keeps the solo), the VSCO clarinet weak and the bassoon weak (the blind phrase went to the own synth), the VCSL vibraphone weak (its soft-mallet attack); the hall keeps the engine reverb (the Aachen AIR database has no concert hall).

| Role | Ranked candidates | Engine instrument today |
|---|---|---|
| piano, felt | `headroom_piano` > `salamander_grand` > `vcsl` > `own_synth` | `piano` (`felt`): usable, weak in close-up: the genre's first engine gap |
| solo violin | `own_synth` > `vsco2ce` > `iowa_mis` | `violin` (the samples have no legato or ornaments: keep the synth for leads) |
| solo viola | `own_synth` > `iowa_mis` | `viola` |
| solo cello | `bigcat_cello` > `own_synth` > `iowa_mis` | `cello` |
| contrabass | `meatbass` > `vsco2ce` > `iowa_mis` | none solo (`strings_section` `basses` since 2026-11-26) |
| strings section | `vsco2ce` > `own_synth` | `strings_section` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` | `harp` (sampled, `harp.vcsl`) |
| celesta | `own_synth` > `musescore_general` | `celesta` |
| glockenspiel | `vcsl` > `vsco2ce` > `own_synth` | `glockenspiel` |
| vibraphone | `vcsl` > `iowa_mis` > `own_synth` | `vibraphone` |
| flute | `vsco2ce` > `iowa_mis` | `woodwind` (since 2026-11-26) |
| clarinet | `vsco2ce` > `iowa_mis` > `freepats_misc` > `philharmonia` | `woodwind` |
| oboe, bassoon | `vsco2ce` > `iowa_mis` | `woodwind` |
| horn | `vsco2ce` > `iowa_mis` | `brass` `horns` (since 2026-11-26) |
| hall reverb | `voxengo_ir` > `aachen_air` > `own_synth` | `hall` return (since 2026-11-26) |

Roles of the idiom the librarian did not rank for this genre: acoustic guitar (own `acguitar`; no clean steel-string set), music box (own `musicbox`), muted trumpet, marimba, harpsichord, timpani and recorder (present in the role lists of `vsco2ce` and `vcsl`), accordion (`freepats_accordion` in other genres' rows; own `accordion`), brushes. No candidate at all: ukulele, toy piano, whistle, melodica, harmonium.

The engine mapping in [palette.md](palette.md) is current: the orchestra build of 2026-11-26 added woodwinds, brass, a contrabass section, timpani, a cymbal swell and the hall.

## Lead modes (V2 section 9)

- **`instrument` (default).** A piano or a whimsical lead (glockenspiel, celesta, vibraphone, violin, clarinet or flute, a whistle stand-in) carries the theme, and the theme is passed around. No voice at all.
- **`vocal_ready`.** Unusual here (the idiom is instrumental). If asked: no theme instrument in the sections the voice will take; the guide melody in a child-singable range; the struck colours kept out of 300 Hz-3 kHz there.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). A past track tried a soft hum over slow piano in 3 and dropped it: it read as a lullaby (M5).

## Open issues

1. **Bar counting in triple meter.** A waltz bar is 12 engine steps, so 4 waltz bars are 3 engine bars ([form.md](form.md)). Every check that counts bars (`form.bar_counts`, `harmony.phrase_grid`, `loops.run_bars`, `events.drought_bars`, `melody.phrase_rests`) must count musical bars from the declared meter, or it misreads this genre. **Status (2026-12-01):** `form.bar_counts`, `harmony.phrase_grid` and `melody.phrase_rests` count bars of the declared metre (`brief.metre`, then the locked `marks.metre`: engine/checks/music.py `metre_of`), and `form.bar_counts` takes the total from the tempo map; `loops.run_bars` and `events.drought_bars` count engine bars on purpose (their limits are durations) and say so in their note.
2. **Who owns light percussion when Groove is skipped?** Brushes, a shaker or a few claps are written in Parts here ([workflow.md](workflow.md)); the ownership diff must allow that, or the `groove` layer needs an owner.
3. **Palette runs after Parts**, so `melody.range` and `parts.range` need instrument ranges before any palette layer exists. Proposed: the pool carries ranges per role; Parts assigns roles; Palette then chooses the source and articulation set for each role ([palette.md](palette.md)).
4. **The instrument family is chosen before the theme** in at least one school [V S23] ([workflow.md](workflow.md)). Placed in the Brief's `ensemble` field, not as a row change.
5. **The `piano` strand qualifies as its own genre on measured targets.**
6. **`master.dynamic_complexity` is proposed as a new check** on the one dynamics measure the genre has data for; it needs Essentia's algorithm or an equivalent.
7. **No PLR, LRA or true-peak data exist for commercial score and piano albums; no tempo census; nothing measured after 2022** (M2).
8. **Engine gaps that matter, in v1's order:** the piano's top end and close-up detail; a dynamic master path (built: `dynamics` keep); harp (built: sampled `harp`), toy piano, marimba, harmonium; piano mechanism noise; stereo only.
9. **New check ids proposed:** `melody.diatonic_share`, `form.tempo_map`, `parts.kit_absent`, `mix.bus_compression`, `mix.fx_allowed`, `master.dynamic_complexity`.
10. **Song already carries 10 shared `[judge]` goals** (Harmony 4, Melody 4, Song 2); this genre adds 2 in those files.

## Sources

The step docs cite these in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources": `[R <id>]` sourced in this repository (the id resolves below), `[V <id>]` verified in the 2026-11-30 pass, `[B <id>]` cited from memory or a search summary, `[I]` inference, `hand-tuned` a number with no source (`craft` marks common practice with no source). The labels on each entry below are research background: [R] published research, [S] a practitioner source (interviews, magazines, producer guides, encyclopaedia articles, press), [M] measured in this repository. The research was read 2026-11-24 to 2026-12-01. Artists and records are named as schools and evidence only, never as tracks to copy.

**Published**

- **S1** [R] The reference cue "Married Life" (*Up*): Aalborg University master's thesis (music), *Underlægningsmusikkens emotionelle udtryk: en audiovisuel analyse af Married Life fra Pixars Up*: three 16-bar variants of one theme, one harmony, the story told by tempo, density and dynamics; the waltz pulse in bass, chords and plucks, no kit. https://projekter.aau.dk/projekter/files/281254258/Kandidatspeciale_i_Musik__Mads_og_Andreas___Underlagningsmusikkens_Emotionelle_Udtryk__En_Audiovisuel_Analyse_af_Married_Life_fra_Pixars_Up.pdf ; Hooktheory, Married Life: https://www.hooktheory.com/theorytab/view/michael-giacchino/up---married-life
- **S2** [S] Hooktheory analyses: Merry-Go-Round of Life https://www.hooktheory.com/theorytab/view/joe-hisaishi/merry-go-round-of-life ; Spirited Away https://www.hooktheory.com/theorytab/view/joe-hisaishi/spirited-away-main-theme ; Path of the Wind https://hooktheory.com/theorytab/view/joe-hisaishi/path-of-the-wind---totoro ; Comptine d'un autre été https://hooktheory.com/theorytab/view/yann-tiersen/comptine-dun-autre-ete-lapres-midi ; River Flows in You https://hooktheory.com/theorytab/view/yiruma/river-flows-in-you ; and A Town with an Ocean View (Hisaishi).
- **S3** [S] A. Eales, The appeal of Einaudi's music, Pianodao (2023). https://pianodao.com/2023/03/11/the-appeal-of-einaudis-music/
- **S4** [R] Demirel (2025), Minimalist müzikte tekrar unsuru ve teknikleri, EJMD 26, DOI 10.31722/ejmd.1595740. https://dergipark.org.tr/tr/download/article-file/4414167
- **S5** [R] Barrett, Grimm, Robins, Wildschut, Sedikides & Janata (2010), Music-evoked nostalgia: affect, memory, and personality, *Emotion* 10(3), 390-403 (nostalgia as a mixed emotion). https://www.southampton.ac.uk/~crsi/Barrett,%20grimm,%20Robins,%20Wildschut,%20Sedikides,%20&%20Janata,%202010,%20Emotion.pdf
- **S6** [R] Trainor (1996), Infant preferences for infant-directed versus noninfant-directed playsongs and lullabies, *Infant Behavior and Development* 19, 83-92. https://trainorlab.mcmaster.ca/publications/pdfs/trainor_1996.pdf
- **S7** [R] Bainbridge et al. (2021), Infants relax in response to unfamiliar foreign lullabies, *Nature Human Behaviour* 5, 256-264. https://www.nature.com/articles/s41562-020-00963-z
- **S8** [S] Creative Review, The rise of the twee: https://www.creativereview.co.uk/crblog/the-rise-of-the-twee/ ; L. Lanahan, Ukuleles and glockenspiels, Rearranged (2025): https://rearranged.substack.com/p/ukeleles-and-glockenspiels
- **S9** [S] Stock-library listings as examples of the "inspirational" and "quirky" bed: MotionElements https://www.motionelements.com/stock-music-11002047-my-happy-ukulele ; Shockwave-Sound https://Shockwave-Sound.com/browse/genre/happy-playful-light-hearted
- **S10** [S] Music Business Worldwide (2017), on mood-playlist piano supplied by production-music libraries. https://www.musicbusinessworldwide.com/why-spotifys-fake-artists-problem-is-an-epidemic-literally/
- **S11** [R] Dinsfriend (2025), *Reinterpreting the Leittonwechsel's emotive role in film music*, University of Oregon MA thesis. https://scholarsbank.uoregon.edu/bitstreams/9f1fff42-205e-4ccd-95df-48dab2abfdc5/download
- **S12** [R] Lee (2025), *Frisson and Film: an analysis of the sublime in movie music*, University of Oregon MA thesis. https://scholarsbank.uoregon.edu/bitstreams/f551273b-5bf6-4964-b917-711f9b5fb009/download
- **S13** [S] Pearson Edexcel A-level teaching notes, John Williams, *E.T.* Flying Theme. https://qualifications.pearson.com/content/dam/pdf/A%20Level/Music/2013/Teaching%20and%20learning%20materials/Unit-6-45-John-Williams-ET-1982-Flying-Theme.pdf
- **S14** [S] M. Slater, Why Lydian sounds like wonder (blog, 2024). https://markslater.net/?p=2051
- **S15** [S] Sage Audio, Mastering music for film and video: https://www.sageaudio.com/articles/mastering-music-for-film-and-video ; How to master dynamic classical music: https://sageaudio.com/articles/how-to-master-dynamic-classical-music
- **S16** [S] Spotify, Loudness normalization (positive gain stops 1 dB under full scale). https://support.spotify.com/artists/article/loudness-normalization/
- **S17** [S] Netflix, Sound mix specifications and best practices v1.5: https://backlothelp.netflix.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-5 ; ITU-R BS.2434 (2018), game loudness, reporting Sony ASWG-R001 and the Wwise guidance for mobile: https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf
- **S18** [S] Sound On Sound: Recording a string section https://www.soundonsound.com/techniques/recording-string-section ; SOS guide to capturing a great acoustic piano sound https://www.soundonsound.com/techniques/sos-guide-capturing-great-acoustic-piano-sound ; *Encanto* (2022) https://www.soundonsound.com/node/4927258 ; Downton Abbey Road https://www.soundonsound.com/techniques/downton-abbey-road ; Ólafur Arnalds https://www.soundonsound.com/people/olafur-arnalds ; All about library music, part 7 https://www.soundonsound.com/music-business/all-about-library-music-part-7
- **S19** [S] Orchestral mixing: Thinkspace Education, Great mixing advice can ruin your orchestral mix https://thinkspace.ac.uk/blog/great-mixing-advice-can-ruin-your-orchestral-mix/ ; Beat Kitchen, Orchestral mixing https://beatkitchen.io/guides/orchestral/11-orchestral-mixing/ (one hall pre-fader, gentle bus glue, a broad cut on the string bus, "orchestration is the mix").
- **S20** [S] EQ: iZotope, EQ cheat sheet https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, How to achieve better separation in your mixes, Sound On Sound (2022) https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, Q. What should I EQ to improve my muddy mixes?, Sound On Sound (2008) https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes
- **S21** [R] Essentia, DynamicComplexity (the dynamics measure). https://essentia.upf.edu/reference/std_DynamicComplexity.html
- **S22** [S] Instruments of the idiom: Wikipedia, Amélie (soundtrack) https://en.wikipedia.org/wiki/Am%C3%A9lie_(soundtrack) ; Penguin Cafe Orchestra https://en.wikipedia.org/wiki/Penguin_Cafe_Orchestra ; Felt (Nils Frahm album) https://en.wikipedia.org/wiki/Felt_(Nils_Frahm_album) ; Textura on *Felt* https://www.textura.org/reviews/frahm_felt.htm ; Native Instruments, Una Corda https://www.native-instruments.com/en/products/komplete/keys/una-corda/
- **S23** [S] The European school: Reuters (2014-02-05, via Yahoo), Desplat on choosing an "instrumentarium" first (verified 2026-11-30); Film Independent https://www.filmindependent.org/?p=156031 ; Deadline via Yahoo https://www.yahoo.com/entertainment/little-women-composer-alexandre-desplat-170749846.html ; whynow (2023) https://whynow.co.uk/read/alexandre-desplat-pinocchio-interview ; Wikipedia, Yann Tiersen https://en.wikipedia.org/wiki/Yann_Tiersen ; NPR (2023), Bertelmann https://www.npr.org/2023/03/03/1161051165/how-volker-bertelmann-created-the-score-for-all-quiet-on-the-western-front
- **S24** [S] The Japanese school: AV Club (2023), Hisaishi interview https://www.avclub.com/joe-hisaishi-interview-studio-ghiblis-legendary-composer-on-the-boy-and-the-heron ; Wikipedia, Joe Hisaishi https://en.wikipedia.org/wiki/Joe_Hisaishi ; Steinberg, Kevin Penkin https://new.steinberg.net/stories/kevin-penkin/ ; Anime Corner, Evan Call https://animecorner.me/interview-evan-call-on-his-beginnings-composing-anime-music-and-influences/ ; ProQuest 1476396384 https://www.proquest.com/docview/1476396384
- **S25** [S] Current practice 2024-2026: Avid (2025), *The Wild Robot* https://www.avid.com/resource-center/wildrobot-sibelius ; Bandcamp Daily (2025), Larkin https://daily.bandcamp.com/features/christopher-larkin-hollow-knight-silksong-interview ; Wikipedia, *Flow* (2024 film) https://en.wikipedia.org/wiki/Flow_(2024_film) ; MusicRadar (2025), Zalupe on *Flow* https://www.musicradar.com/artists/it-was-just-fun-and-if-you-ask-me-how-i-did-it-i-dont-know-because-i-think-i-was-in-a-flow-process-rihards-zalupe-on-composing-the-music-for-the-oscar-winning-animated-movie-flow ; Berklee paper on *Journey* https://archives.berklee.edu/_flysystem/fedora/2022-10/49722-Original%20File.pdf ; TCM, Thomas Newman https://www.tcm.com/tcmdb/person/140567%7C146567/Thomas-Newman ; Wikipedia, Thomas Newman https://en.wikipedia.org/wiki/Thomas_Newman
- **S26** [S] The sample era: Mix, Russ Landau on VSL orchestral samples https://www.mixonline.com/technology/composer-landau-uses-vsl-orchestral-samples-score-post-380559 ; Furduj (2019), JCU thesis https://researchonline.jcu.edu.au/61619/1/JCU_61619_Furduj_2019_thesis.pdf
- **S27** [R] Pestana, Ma, Reiss, Barbosa & Black (2013), Spectral characteristics of popular commercial recordings 1950-2010, AES 135th Convention (the `rock` curve; its curve in `engine/targets.json`).
- **S28** [S] The score workflow (sketch, orchestration, mockup; sample and articulation chosen after the part is written): the workflow research in docs/v2/producer-workflow.md (sections 2.3, 3 and 6; its own sources there).
- **S29** [S] A professional trance producer's EQ map (2026), applied here to struck colours and the hall return; the values hand-tuned for this genre.
- **S30** [S] Variety (2009), on the composer and orchestrator of the reference cue: orchestration as "very much a refining process". Not verified: the page could not be opened (paywall redirect); the quote rests on a search summary.

Not used: the Columbia *Current Musicology* article and Lehman's *Hollywood Harmony* (2018) review pages were unreachable; their claims about wonder harmony are not cited.

**Measured in this repository**

- **M1** [M] Catalogue, 2026-11-24: 30 albums found with MusicBrainz (https://musicbrainz.org/) and AcousticBrainz low-level data (https://acousticbrainz.org/, CC0: `rhythm.bpm`, `tonal.key_key`/`key_scale`, `replay_gain`), est. LUFS ≈ -23.7 - replay gain. The album list is in `data/catalogue_references.json`; `python3 tools/catalogue_stats.py albums chamberscore` reproduces it. Strand summaries: **scores** 387 cues, length 1:58 (1:16-2:46; cues of 2:00+ 2:52), est. -17.1 LUFS (-20.0 to -14.1; since 2005 -14.9), minor 160/371; **neo-classical** 126 tracks, 4:17 (3:25-5:21), -18.1 (since 2005 -16.7), minor 50/120; **indie-folk / chamber** 67 tracks, 3:36 (2:04-4:27), -19.8, minor 25/67. Single cues: "Married Life" 4:11 (172 bpm, -21.3 est.); "The Path of the Wind" 3:16; "One Summer's Day" 3:09; "La Valse d'Amélie" 2:15 (piano 2:38); "Comptine d'un autre été" 2:20; "River Flows in You" 3:08. The key detector and tempo estimate are unreliable on this genre (rubato, triple meter, borrowed chords).
- **M2** [M] Granularity, 2026-11-25 (MusicBrainz and AcousticBrainz; 27 score albums, 13 felt-piano albums, 4 minimalist scores, 7 game and 6 trailer albums; the tags `soundtrack`/`score`/`film score`, `modern classical`, `video game music`, `trailer music`/`epic music`, `pop rock`): subdivision lengths, loudness and Bark-band shapes; dynamic complexity 5.2-7.5 in every chamber subdivision against 3.6 for pop rock (238 tracks) and 4.8-5.1 for trailers; the schools (Hollywood about -15.0, European -15.9, Japanese -17.3 LUFS; their tonal differences); the timeline (score albums 3-4 dB louder in 2005-2010 without losing dynamic complexity; the felt-piano shift after 2010); the element table (constant against drifting elements). No PLR, LRA or true-peak data exist for commercial score and piano albums, no tempo census, nothing after 2022.
- **M3** [M] Era assessment and curves: the 2015-21 tags against the 30 albums against the `rock` curve; `chamberscore_ref` (30 albums, 544 tracks) adopted 2026-11-25 with `tools/refcurve.py`; `chamberscore_film` (27 albums, 423 tracks) and `chamberscore_piano` (13 albums, 150 tracks) with `tools/refcurve.py catalogue`, fit residuals at most 0.6 dB; `chamberscore_piano` in `engine/targets.json` since 2026-11-26.
- **M4** [M] The v1 test project (`examples/chamberscore-test.json`, eight waltz bars): the master reached -15.0 LUFS, -4.3 dBTP, PLR 10.7, with the EQ at its boost limit at 31.5-63 Hz (no bass instrument: the curve's demand); the bell lane was nearly all of the 8 kHz+ band.
- **M5** [M] The track "Again, Again" (2026-11-25) and its remix pass: dynamic complexity 3.96 (4.77 on the `dynamics` keep path), PLR 13.9, LRA 8.2 (10.6 on keep), the limiter up to 6.2 dB on the loudest transients; the stems of the tutti held seven sources within 10 dB at 150-400 Hz and only the glockenspiel above 6 kHz; the master 2.7-4 dB heavy at 97-183 Hz and 3-6.5 dB bright at 1.7-7.7 kHz against its references. Lessons: two tempos at 2:1 read as one; the unanswered gesture; one late finger kept; `strings_section` ignores velocity and automation tails; piano notes capped at 6 s; the piano has little energy at 4 kHz; the glockenspiel read dull on the phone view; one master EQ follows the loudest section; a soft hum over slow piano in 3 was dropped (it read as a lullaby); gated loudness of the two-note close read +1.0 LU.
- **M6** [M] An earlier track (2026-11): a key change can be a door; the top of the struck colours is a casting decision; low strings alone read as a synth pad.
