# Pop rock (v2 genre config)

Genre id `pop_rock` (engine master configuration `rock`, EQ map `rock`). A band playing in a room: a played kit, bass guitar, double-tracked guitars, keys and a lead that sings; the song's shape comes from dynamics between sections. Written 2026-11-30 from the v1 genre brief (researched 2026-11, extended 2026-11-24/25 and 2026-12-01) for the v2 build ([docs/V2.md](../../V2.md)); the v1 research was folded in and deleted 2026-12-01 ("Where the v1 research went", "Sources"). A flat genre: nothing is inherited.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified order (song first), the form sketch, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md), [palette.md](palette.md), [groove.md](groove.md), [parts.md](parts.md), [form.md](form.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | genre knowledge per step: rules `<step>.pop_rock.R<n>`, shared rules configured or overridden, checks needed |
| [review/](review/) | reviewer goals per step, derived from the `[judge]` rules |

No `loop.md`: the genre does not use the Loop merge.

## Granularity: why this is its own genre, and what is a strand

- **Workflow:** the record-production model: Song first, then the band cast, the kit, the parts (with the bass), the form confirmed, the lead performed, sweetening ([workflow.md](workflow.md)). Verified this session on two producer accounts.
- **Measured targets:** `rock_2015` (408 tracks) with strand curves `rock_punk` and `rock_altpop`; -8.5 LUFS tested in the engine (PLR 7.5, LRA 4.0); tempo median 115-122 in every period 1995-2021; length medians 3:25-3:41; the lead at +0.2 dB over the band.

**Strands kept inside the genre:** `arena`, `punk`, `indie`, `altpop`, `folkpop`, `ballad`. The v1 research found the measurable differences are **between strands, not between periods**, and that they are small: every period and strand measured lies within about 4 dB of every other in every band [R M1]. Loudness differs by period (the 1990s at -11) and is a master setting.

**A strand whose workflow differs:** the `altpop` / bedroom crossover is often track-first (a programmed beat or loop before the song) and its masters are far denser on the charts (-5.1 to -6.8 LUFS). Both tests of V2 2.3 lean toward a split, but its tag set is diluted with non-guitar indie pop, its loud masters are untested in the engine and no session exists. Kept as a strand with a workflow variant ([workflow.md](workflow.md)); **flagged for the owner or orchestrator**.

## Where the v1 research went

The v1 genre brief and its research copy (`reference.md`) were folded into the step docs and deleted on 2026-12-01. The configuration, form, kit, guitars, bass and keys, lead, mixing, EQ carving, mastering, era assessment and the eras-and-strands survey are now rules, tables and numbers in the step docs; their citations are below. Dropped: the v1 procedure, the voice chain and the voice-mode notes (Spectre makes instrumentals only), the `vox` engine mapping (the pool holds the instruments), the superseded `rock_modern` master proposal, and engine notes that were out of date ("the engine has no buses yet"). The worked "getting through depression" arc is one brief's example in brief.pop_rock.R6; its source is S44.

### Engine gaps for the strands

Ranked by how often a strand needs them (hand-tuned): (1) one guitar amp voicing (a high-gain stack into a 4x12): no clean-to-breakup combo, no fuzz pedal, no open-back cabinet; (2) no bends or slides on the engine's own `eguitar` synth (bank guitars bend on the pitch wheel: performance.md R7); (3) no spring reverb and no tape echo with wow on the repeats; (4) no kit captured by two or three microphones; (5) no width that changes by section; (6) the alt-pop crossover's denser master (-5 to -7 LUFS) is untested; (7) no measured tonal target after 2021. The workarounds are in palette.pop_rock.R9.

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) "pop_rock" (rankings by licence and content; the ranking from before the measurement of V2 8.4).

**What the pool plays** (`engine/genres/pop_rock/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `bass` (`bass.electric.growlybass`), `guitar_clean` (`guitar.electric.emily`), `piano` (`piano.grand.headroom`), `strings_pad` (`strings.ensemble.vsco`), `shaker` (`perc.shaker.vcsl`). Own synths: `kit`, `pad`, `keys`, `organ`, `acoustic_guitar`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: Emilyguitar, not FreePats' clean guitar (rated negative); Naked Drums plays but is rated weak as a kit (kick and hat fail the rise time; 2.4 GB of memory per kit track), so the kit stays own; the FreePats distorted guitar was rated negative (a sampled distorted guitar needs an amp stage and a cabinet response, and no cabinet IR library with an allowed licence was found).

| Role (EQ-map role) | Ranked candidates | Notes |
|---|---|---|
| drum kit (`kick`, `snare`, `perc`, `hats`, `cymbals`) | `naked_drums` > `drskit` > `muldjordkit` > `big_rusty` > `salamander_drumkit` > `own_synth` | a multi-microphone kit would also close engine gap 4 above (a kit heard through room and overheads); own: `kitkick`, `kitsnare`, `kittom`, `kithat`, `kitride`, `kitcrash` |
| electric bass (`bass`) | `growlybass` > `freepats_ebass` > `black_blue_basses` > `own_synth` | own: `ebass` |
| electric guitar, clean (`guitar`) | `freepats_eguitar` > `black_green_guitars` > `emilyguitar` > `own_synth` | own: `cleanguitar` |
| electric guitar, distorted (`guitar`) | `emilyguitar` > `freepats_eguitar` > `own_synth` | DI samples through the engine's amp, or own `eguitar` |
| acoustic guitar, steel (`acoustic`) | `own_synth` | no clean-licence set; own `acguitar` |
| piano (`keys`) | `salamander_grand` > `headroom_piano` > `own_synth` | |
| Hammond organ (`organ`) | `own_synth` > `freepats_organs` | additive synthesis is the instrument |
| tambourine, shaker (`perc`) | `vcsl` > `freepats_world_perc` > `own_synth` | |
| strings pad (`pad`) | `vsco2ce` > `own_synth` | |
| guitar cabinet IR | `own_synth` | not researched to a verified licence; the engine's cabinet stays |
| lead (`lead`) | a lead guitar from the rows above, the piano, or an own synth lead | bends and slides are missing on the engine's own `eguitar` (engine gaps above) |

## Lead mode (V2 section 9)

- **`instrument` (default):** an instrument sings the melody: a lead guitar, a piano, a synth lead, with a second instrument doubling or answering late in the song. The wordless `vox` is a voice and is not used. The lead's level and wet-to-dry targets are the measured rock vocal figures, applied to an instrument (marked [I] in mix.md).
- **`vocal_ready`:** a song for a singer to add elsewhere: no lead instrument; the sung melody exported as `exports/guide_melody.mid` with a reference stem; the guitars keep their 1-2.6 kHz slot open and the 300 Hz-3 kHz window is watched in sections with the guide; fills and lead lines sit between the phrases.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only).

## Rule counts

| Step | [tool] | [judge] | [guide] | [judge] shared + genre |
|---|---|---|---|---|
| brief | 1 | 2 | 4 | 6 + 2 |
| song | 3 | 2 | 3 | 2 + 2 |
| harmony | 2 | 1 | 3 | 4 + 1 |
| melody | 4 | 1 | 3 | 4 + 1 |
| palette | 3 | 2 | 4 | 3 + 2 |
| groove | 5 | 1 | 4 | 3 + 1 |
| parts | 5 | 2 | 4 | 4 + 2 |
| form | 3 | 3 | 4 | 5 + 3 |
| performance | 4 | 2 | 3 | 6 + 2 |
| detail | 2 | 1 | 2 | 4 + 1 |
| mix | 5 | 2 | 7 | 4 + 2 |
| holistic | 1 | 0 | 2 | 4 + 0 |
| master | 5 | 1 | 4 | 3 + 1 |

110 rules. The Song reviewer applies song, harmony and melody goals together (4 + 5 + 5 across three docs); each doc stays at or under 8.

## Open issues

1. **The form sketch.** The Song step proposes the section order in its ledger and Form locks it later ([workflow.md](workflow.md)). It needs a place in the ledger shape and a reader in Groove and Parts. The alternative is to move Form before Groove for this genre; the evidence (arranging in pre-production, before tracking) would support that too.
2. **The `altpop` strand** as a workflow variant or its own genre (above).
3. **Harmony is thinly sourced in v1.** The harmony config is mostly the shared doc plus [I]; a pass over a chord-progression corpus for pop rock would give it measured content.
4. **Unsourced craft, kept and marked:** drum patterns, hat and ride usage, fills, half-time, the lift tricks, humanizing amounts, the ballad tempo range.
5. **Vocal figures applied to an instrument lead** (level, wet-to-dry, breath lengths) are transfers; the owner's ear on the first v2 pop rock track should confirm or move them.
6. **Not measured:** anything tonal after 2021; indie, folk-pop and ballad strands; the pop rock tag's loudness; a rock-only width figure.
7. **Engine gaps carried from v1** ("Engine gaps for the strands" above): one amp voicing, no bends or slides on the engine's own `eguitar` synth (bank guitars bend, scoop, fall, doit and vibrate on the pitch wheel and articulate per section since 2026-12-01: performance.md R7), no spring or tape echo, no two-microphone kit, no width by section, an untested denser master.
8. **New checks** to build and calibrate on sessions 008 and 009: `song.forms_and_sketch`, `song.first_chorus_time`, `harmony.forms_differ`, `melody.syllable_rate`, `palette.guitar_pair`, `groove.section_patterns`, `groove.playable_kit`, `groove.fill_density`, `parts.pair_differs`, `parts.bass_kick_lock`, `form.timing_marks`, `detail.sweetening_level`, `mix.stage`, `mix.lead_slot`, `mix.wet_dry`, `master.no_inversion`; shared with the other two genres: `groove.backbeat_share`, `palette.kick_sub_tuning`, `detail.dropout_depth`.

## Sources

The step docs cite these in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources": `[R <id>]` sourced in this repository (the id resolves below), `[B <id>]` a book or thesis cited from memory, `[I]` inference, `hand-tuned` a number with no source (`craft` marks common practice with no source). The labels on each entry below are research background: [R] published research or measurement, [S] a practitioner source (interviews, magazines, producer guides), [B] a book or thesis, [M] measured in this repository. The research was read 2026-11 to 2026-12-01.

**Published**
- **S1** [S] MusicRadar, "Anatomy of an arrangement" (song sections: intro, verse, chorus, middle 8, outro, tag): https://www.musicradar.com/how-to/song-sections-explained-intro-verse-chorus-middle8-outro-tag-bridge
- **S2** [R] Hit Songs Deconstructed, 2024 #1 Hit Focus Report highlights (length, intro 14 s, outro 21 s, three choruses 69%, bridge 44%, pre-chorus 38%, first chorus 0:45, tempo): https://hitsongsdeconstructed.com/wp-content/uploads/2025/02/The-Hit-Songs-Deconstructed-1-Hit-Focus-Report-Highlights.pdf
- **S3** [R] T. de Clercq (2017), "Interactions between harmony and form in a corpus of rock music", Journal of Music Theory 61(2) (pre-chorus in about 6% of classic rock): https://www.midside.com/publications/declercq_2017_jmt.pdf
- **S4** [R] Dahl, Huron, Brod & Altenmüller (2014), "Preferred dance tempo", JNMR 43(2), summarising Moelants (2002): https://vbn.aau.dk/ws/files/201902553/Dancetempo_JNMR_accepted_source_Jan2014.pdf
- **S5** [R] Carter & von Appen (2025), "Tempo variability in Billboard Hot 100 songs 1966-1995", Intégral 38 (click tracks since about 1979; tempo CV 0.2-0.5): https://theory.esm.rochester.edu/integral/?p=9705
- **S6** [R] M. A. Țînț & S. Drăgulin (2025), "From data to hits" (loudness, PLR and length of Billboard year-end hits: -12.5 LUFS and PLR 12.6 dB in 1990, -8.0 and 9.3 in 2010, -8.8 and 9.3 in 2020): https://webbut.unitbv.ro/index.php/Series_VIII/article/view/11335
- **S7** [S] iZotope, "A LUFS and tonal analysis of top-charting rock and alternative songs" (18 July 2025): nine Hot Rock & Alternative songs averaged -8.1 LUFS (-11.9 to -5.1), short-term max -5.3, true peaks -0.45 to +1.11 dBTP, LRA 4.1-17 LU (most 4-6); dynamic inversions; Calbi's +0.4 dB chorus rides; the crossover's saturation and width: https://www.izotope.com/en/learn/rock-alternative-analysis
- **S8** [S] iZotope, mastering trends 2024 (global top 10 at -8.3 ±1 LUFS, LRA 3.7-6.8 LU, width -8.5 LU side minus mid, alternative in the middle): https://www.izotope.com/en/learn/mastering-trends
- **S9** [S] Spotify, loudness normalization: https://support.spotify.com/artists/article/loudness-normalization/
- **S10** [R] K. Gerdes & K. Siedenburg (2023), "Lead-vocal level in recordings of popular music 1946-2020", JASA Express Letters 3(4), doi:10.1121/10.0017773 (rock leads 0.2 dB over the accompaniment, pop 2.7, solo artists about 2.5 dB higher than bands, metal guitars 2.4 dB over the rest; A-weighted)
- **S11** [R] Ward et al. (2017), "Estimating the loudness balance of musical mixtures using audio source separation", 3rd Workshop on Intelligent Music Production (62 pop and rock songs of DSD100; voice -3.6 LU under the mix, SD 1.3): https://hagenw.github.io/pubs/ward_et_al-2017-estimating_loudness_balance_of_music_mixtures_using_source_separation.pdf
- **S12** [R] B. De Man, B. Leonard, R. King, J. D. Reiss (2014), "An analysis and evaluation of audio features for multitrack music mixtures", ISMIR 2014 (64 mixes of 8 songs by student engineers; lead -2.65 ± 1.52 LU, drums about -9.1 LU): https://archives.ismir.net/ismir2014/paper/000293.pdf
- **S13** [R] B. De Man, K. McNally, J. D. Reiss (2017), "Perceptual evaluation and analysis of reverberation in multitrack music production", JAES 65(1/2):108-116, doi:10.17743/jaes.2016.0062 (80 mixes, 24 engineers: -9 LU or more too reverberant, -14 LU preferred)
- **S14** [S] iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet
- **S15** [S] M. Houghton, "How to achieve better separation in your mixes", Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes
- **S16** [S] M. Senior, "How To Use Reverb Like A Pro: 1", Sound On Sound (July 2008); M. Senior, "Q. What should I EQ to improve my muddy mixes?", Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes
- **S17** [S] S. Heimer, "How To Create 'Depth Of Field' In Your Mixes", Sound On Sound (April 2025)
- **S18** [R] J. Kahles, F. Esqueda, V. Välimäki (2019), "Oversampling for nonlinear waveshaping: choosing the right filters", JAES 67(6):440-449, doi:10.17743/jaes.2019.0012
- **S19** [B] E. Lilja, "Dealing with the 3rd: anatomy of distorted chords and subsequent compositional features of classic heavy metal" (existence and thesis only)
- **S20** [S] Sound On Sound, "Inside Track: Paramore" (Ken Andrews: "some 1k or 2k out of the guitars or keyboards"): https://www.soundonsound.com/techniques/inside-track-paramore
- **S21** [S] Sound On Sound, "Inside Track: Kings of Leon" (Jacquire King): https://www.soundonsound.com/techniques/inside-track-kings-leon-sex-fire
- **S22** [S] Paul White, "Vocal production", Sound On Sound: https://www.soundonsound.com/techniques/vocal-production ; Sound On Sound, Mix Rescue: https://www.soundonsound.com/techniques/mix-rescue-jay-menon ; Nail The Mix, lead guitar treated "exactly like a lead vocal": https://nailthemix.com/intervals-lead-guitar-vocals-melodies (lead level, reverb under master compression, phrasing as a writing problem)
- **S23** [S] Harmony Central, "The balancing act" (a lead guitar down under a singer, up for its solo): https://www.harmonycentral.com/articles/uncategorized/the-balancing-act-mix-levels-r54/
- **S24** [S] Sound On Sound, "Mixing Essentials" (reverb backed off 3-4 dB): https://www.soundonsound.com/techniques/mixing-essentials ; sevenstring.org (a solo's delay 10-16 dB under the dry guitar, a forum): https://sevenstring.org/threads/reverb-delay-for-tasty-solos.269936/ ; audiospectra (leads 20-30% wet): https://audiospectra.net/reverb-on-guitar/
- **S25** [S] E. Deruty, "'Dynamic Range' & the Loudness War", Sound On Sound (September 2011; 4,500 tracks 1969-2010): https://www.soundonsound.com/sound-advice/dynamic-range-loudness-war
- **S26** [R] H. Léveillé Gauvin (2017), intros and tempo of top-10 singles 1986-2015, Musicae Scientiae, reported by Ohio State News: https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/
- **S27** [S] P. Tingen, "Secrets of the Mix Engineers: Chris Lord-Alge", Sound On Sound (May 2007): https://www.soundonsound.com/techniques/secrets-mix-engineers-chris-lord-alge
- **S28** [S] P. Tingen, "Secrets of the Mix Engineers: Neal Avron", Sound On Sound (January 2008): https://www.soundonsound.com/node/4909260
- **S29** [S] P. Tingen, "Secrets of the Mix Engineers: Mike Crossey", Sound On Sound (December 2013): https://www.soundonsound.com/techniques/secrets-mix-engineers-mike-crossey
- **S30** [S] P. Tingen, "Inside Track: Olivia Rodrigo 'Vampire'" (Dan Nigro), Sound On Sound (2024): https://www.soundonsound.com/techniques/inside-track-olivia-rodrigo-vampire
- **S31** [S] P. Tingen, "Inside Track: Wolf Alice" (Greg Kurstin), Sound On Sound (November 2025): https://www.soundonsound.com/techniques/inside-track-wolf-alice
- **S32** [S] MusicRadar, Dan Nigro on "good 4 u" (16 December 2024): https://www.musicradar.com/artists/i-think-people-are-surprised-that-song-was-completely-made-in-the-box-producer-dan-nigro-on-the-olivia-rodrigo-song-that-has-just-one-instrument-that-was-recorded-live-and-why-bands-are-losing-out-to-solo-artists
- **S33** [S] Guitar World, Dan Nigro on guitar solos (17 December 2024): https://guitarworld.com/music-industry/producers-engineers/olivia-rodrigo-chappell-roan-producer-dan-nigro-why-pop-stars-want-guitar-solos-on-their-tracks
- **S34** [S] Period interviews: MusicRadar, Andy Hurley on *Mania* (2018): https://www.musicradar.com/news/fall-out-boys-andy-hurley-for-a-long-time-i-had-doubts-that-i-could-play-drums-anymore ; Billboard, Imagine Dragons cover story: https://www.billboard.com/music/music-news/imagine-dragons-the-billboard-cover-story-1572960 ; NME, James Ford on *AM*: https://www.nme.com/blogs/nme-blogs/arctic-monkeys-co-producer-james-ford-on-new-album-am-767042 ; MusicRadar, Carlos de la Garza: https://www.musicradar.com/music-tech/everyones-using-the-same-plugins-if-your-stuff-sounds-unique-its-going-to-give-you-an-edge-carlos-de-la-garza-on-software-the-new-death-cab-for-cutie-project-and-why-drummers-make-the-best-producers ; MusicRadar, sombr on "Undressed" (2025): https://www.musicradar.com/artists/in-the-actual-song-you-hear-today-the-guitars-the-riff-the-bass-the-drums-and-all-the-vocals-are-from-those-initial-takes-i-did-in-my-bedroom-sombr-on-the-making-of-viral-hit-undressed-and-his-formula-for-creating-a-legendary-indie-rock-song ; MusicRadar, James Ellis Ford (2026): https://www.musicradar.com/artists/i-was-always-scared-of-things-getting-awkward-in-the-studio-i-thought-that-the-whole-thing-could-fall-apart-we-speak-to-james-ellis-ford-about-producing-fontaines-d-c-s-new-album-dopamine-chamber ; MusicRadar, Travis Barker's *Give the Drummer Some*: https://www.musicradar.com/news/drums/classic-albums-featuring-travis-barker-617843
- **S35** [S] Folk-pop: Rolling Stone, Mumford & Sons and the Lumineers: https://www.rollingstone.com/music/music-features/mumford-and-sons-lumineers-folk-stomp-1235302155/ ; Rolling Stone, "How Americana went mainstream in the 2010s": https://www.rollingstone.com/feature/americana-music-decade-mumford-isbell-929712/ ; NBC News, "The 'stomp clap hey' hate is back" (2025): https://www.nbcnews.com/pop-culture/pop-culture-news/stomp-clap-hey-hate-back-rcna223595 ; CBC, "Stomp-clap-hey": https://www.cbc.ca/1.7424071
- **S36** [S] Pop-punk: Yahoo/Billboard, pop-punk's mainstream comeback: https://www.yahoo.com/entertainment/mgk-olivia-rodrigo-pop-punk-130017449.html ; Stereogum, 21st-century pop-punk: https://www.stereogum.com/?p=2149013 ; Melodics, "Misery Business" (173 bpm): https://melodics.com/learn-to-play/misery-business-by-paramore-on-drums ; Drumeo, a New Found Glory groove at 180 bpm: https://www.drumeo.com/beat/?p=17846 ; Wikipedia, "Skate punk" (citing Spin): https://en.wikipedia.org/wiki/Skate_punk
- **S37** [S] Bedroom pop: Yamaha Hub, "What is bedroom pop": https://hub.yamaha.com/brand/creativity/what-is-bedroom-pop ; Stereogum, Gracie Abrams and the professionalisation of bedroom pop: https://stereogum.com/2166247/gracie-abrams-and-the-professionalization-of-bedroom-pop/columns/the-week-in-pop
- **S38** [S] Vinyl and dynamic range: Billboard (Luminate), rock 51.8% of 2022 US vinyl album sales: https://www.billboard.com/pro/vinyl-album-sales-rise-growth-slow ; Sound On Sound, mastering for vinyl and digital: https://www.soundonsound.com/sound-advice/q-how-does-mastering-differ-vinyl-and-digital-releases ; Masterdisk: https://www.masterdisk.com/post/mastering-for-vinyl ; iZotope, mastering for vinyl: https://www.izotope.com/en/learn/mastering-for-vinyl-tips-for-digital-mastering-engineers ; darko.audio on *(What's the Story) Morning Glory?*: https://darko.audio/2014/10/oasis-whats-the-story-with-the-brickwalling-glory/
- **S39** [S] Ian Shepherd for iZotope, "How to master metal" (short-term loudness at or under about -9 LUFS): https://izotope.com/en/learn/how-to-master-metal.html
- **S40** [S] H. Robjohns, true peak for lossy codecs (-3 dBTP), Sound On Sound (2019)
- **S41** [R] Pestana et al. (2013), spectral characteristics of commercial recordings (the `rock` target curve): https://www.aes.org/e-lib/browse.cfm?elib=17010
- **S42** [S] Song length: the Washington Post via HuffPost (3:15 in the 2020s, 4:14 in the 1990s): https://huffingtonpost.co.uk/entry/pop-songs-are-shorter-now_uk_66b0d65de4b022eb04aa13cb ; Mixgraph, tempo by genre: https://www.mixgraph.io/bpm-for
- **S43** [S] Mastering The Mix, "How to mix big, punchy rock drums": https://www.masteringthemix.com/blogs/learn/how-to-mix-big-punchy-rock-drums ; Premier Guitar, "Double trouble: make rhythm guitar parts great again": https://www.premierguitar.com/double-trouble-make-rhythm-guitar-parts-great-again ; Mastering The Mix, mastering trends for 2026: https://www.masteringthemix.com/blogs/learn/mastering-trends-for-2026
- **S44** [S] Songtell, "Fix You" (Coldplay): https://songtell.com/coldplay/fix-you ; IBTimes, Hayley Williams on "Last Hope": https://www.ibtimes.co.uk/ive-wanted-not-here-hayley-williams-reveals-how-mental-health-struggles-shaped-last-hope-1759886
- **S45** [S] Wikipedia, "Loudness war": https://en.wikipedia.org/wiki/Loudness_war
- **S46** [S] iZotope, comparing tonal balance across decades: https://www.izotope.com/en/learn/comparing-tonal-balance-in-popular-music ; iZotope, mastering for streaming platforms: https://www.izotope.com/en/learn/mastering-for-streaming-platforms

The EQ map in mix.md also carries values from a professional trance producer's EQ map (2026) where the instrument is shared; those are practice, treated as hand-tuned here.

**Measured in this repository**
- **M1** Catalogue measurements, 2026-11-25: MusicBrainz search API and AcousticBrainz low-level data (CC0), via `tools/refcurve.py` and `tools/catalogue_stats.py` ([data/README.md](../../../data/README.md)): tempo medians by period, length medians by strand and period, and the strand curves `rock_2015` (408 tracks tagged pop rock, 2015-21; a 2018-21 refit within 1.5 dB), `rock_punk` (490 tracks, pop punk 2013-21) and `rock_altpop` (464 tracks); every period and strand 1990-2021 within about 4 dB of every other in every band; catalogue loudness of the punk strand about -9.5 LUFS (an estimate).
- **M2** The engine's rock master tested on `examples/poprock-test.json`: -8.5 LUFS, -1.04 dBTP, PLR 7.5, LRA 4.0, clipper 5 dB on drum peaks (1.1% of samples), limiter 0.8 dB; a 320 kbps MP3 at -0.79 dBTP; -8 possible at PLR 7.0.
- **M3** Session 008 (arena pop rock) and its lessons: the kick head at 56-63 Hz against bass notes at 55 and 62 Hz, retuned to about 72 Hz; bass off A1/B1 in verses; guitar low-shelf body; guitars at ±0.85; the snare darkened; the wordless voice buried; a section 20-30 ms behind as weight; the drums returning one at a time; company, not victory; a `metalhat` ring heard as noise; a doubled chorus flagged as no contrast.
- **M4** Session 009 and the remix pass: the mix order; 150-270 Hz body; the pre-chorus hush; the rhythmic cell; one constant mechanism; feelings put in time; gated loudness on a coda; mono clarity and hard-panned guitars; `chorus` fx 2.7 dB; `ebass` body +8 dB; `sat` after a shelf; a 3 ms compressor; default levels of `kithat`, `shaker`, `organ`; a 4.5 dB mid crest heard as a fault.
- **M5** Session 009 blend study and stem masking, 2026-11-24/25: 2.5 dB out of the guitars at 2.5 kHz; five sources within 10 dB at 150-400 Hz in the last chorus; the organ 98% masked; bass and kick 44-66% masked.
- **M6** Lead level and wet-to-dry on sessions 008, 009, 014 and 029, 2026-12-01: A- against K-weighting 2.4-3.1 dB; 009's choruses -0.4 to +0.1 LU and verses -3.7 to -1.4; 014's sung lead -0.3 to +1.9; 009's lead 13.8 dB under its dry signal, its band 21.2; send 0.16-0.20 gave 12.5-14.5 dB; a lead 14 dB wetter than its band heard as too much reverb.
- **M7** Track 029 v030 and a listener's feedback, 2026-12-01: the lead -1.1 to +1.5 LU over the drums; returns at -28.5 LU, the lead in a plate (T30 1.9 s) outside the room, heard as different spaces; power chords at drive 3.0 at -6.8 dB ANMR; the master's section contour stage by stage and the `contour` path; the solo render's `sat` adding 3.6 dB; a kick whose 40 Hz band sat 28 dB under its 50 Hz.
- **M8** Era assessment of the master target, 2026-11-25: Spectre's pop rock masters 1.5-3 dB heavy at 97-510 Hz and 1.6-5.4 dB dark from 6.4 kHz up against 2015-21; the `kicksub` layer.
- **M9** The 50 Hz floor: refitting `rock_2015` without the unreliable Bark band under 32 Hz moves its 31.5 and 40 Hz by 7.3 and 4.2 dB on the lossless files (8.6 and 5.0 on all 442), 50 Hz by 1.4 dB (`engine/targets.json`, the rock_2015 fit note).
- **M10** Sessions 006 (a kick on 1 and 3 drifting to a two-step) and 007 (true silence needs tails stopped).
