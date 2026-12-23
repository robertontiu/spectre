# Sources of the step library

A reader file: **never packed** for a step agent, reviewer, resolver or holistic pass. The step docs, review docs, genre step docs and prompts carry a rule, its numbers, the reasoning that helps decide, and an evidence tag with source ids (`[R S3]`, `[B S65, S68]`, `*Source:* hand-tuned`; labels in [README.md](README.md) "Evidence labels"). This file resolves the ids: full citations, links, the measurements and sessions behind a rule, calibration history and decision dates. A new source gets the next free id here; ids never change and are never reused.

Contents: Source ids; Lessons across genres (S3); Remix pass (S4); Depth, shared space and aliasing (029, S5); Production research (S9, S10, S17, S22, S23, S31); Beat craft (S8); Rule provenance (each rule's source note before the fold).

## Source ids

- **S1** The v2 specification, [docs/V2.md](../V2.md) (sections named in each rule's provenance below).
- **S2** The producer-workflow research, [docs/v2/producer-workflow.md](../v2/producer-workflow.md) (DeSantis, Gelineck & Serafin, Noisia, Zak, Bennett, Roads and others).
- **S3** The session lessons log, sessions 001-021 (the v1 lessons file, folded here on 2026-12-01; full text in git history): see "Lessons across genres" below.
- **S4** The remix pass of 2026-11-25 over all fifteen published tracks: see "Remix pass" below.
- **S5** A listener's feedback on track 029 and its measurements (2026-12-01): see "Depth, shared space and aliasing (029)" below.
- **S6** The v2 retros, [docs/v2/retros.md](../v2/retros.md) (pilot 028, 029-clockwork and later).
- **S7** The control runs and calibration: sessions 016-027 (024-027 the 75/25 control, ranked by the owner 024 < 025 < 026 < 027), [docs/v2/control-run1-analysis.md](../v2/control-run1-analysis.md), and "Calibration run 1" in [README.md](README.md).
- **S8** The beat-craft brief (hip-hop and trap practice, music-emotion research, transitions): see "Beat craft" below.
- **S9** Layering research: see "Production research" section 1 below (Native Instruments, Sound On Sound on van Buuren, Attack, MusicRadar, EDMProd, Cold Rush; the measured under-occupancy of Spectre's tracks).
- **S10** Masking and EQ-carving research: "Production research" section 2 below (Ronan et al., iZotope, Thinkspace, Beat Kitchen; the clarity proposal and the layer census).
- **S11** P. White / Houghton 2022, Sound On Sound, on reverb and delay returns (high-passed returns).
  - M. Houghton (2022), How to achieve better separation in your mixes, Sound On Sound: https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes
- **S12** M. Senior: Sound On Sound muddy-mix Q&A and reverb article (2008); *Mixing Secrets for the Small Studio*.
  - M. Senior, "How To Use Reverb Like A Pro: 1", Sound On Sound, July 2008
  - M. Senior, *Mixing Secrets for the Small Studio* (arrangement and editing as mix preparation)
  - M. Senior (2008), Q. What should I EQ to improve my muddy mixes?, Sound On Sound: https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes
- **S13** Aichinger et al. 2011 (masking in multitrack mixes).
  - P. Aichinger, A. Sontacchi, B. Schneider-Stickler (2011), Describing the transparency of mixdowns: the masked-to-unmasked ratio, AES 130th Convention: https://www.aes.org/e-lib/browse.cfm?elib=15811 (abstract read)
- **S14** Hafezi & Reiss 2015 (autonomous multitrack equalisation based on masking reduction).
  - S. Hafezi and J. D. Reiss (2015), Autonomous multitrack equalization based on masking reduction, JAES 63(5), 312-323: https://www.aes.org/e-lib/browse.cfm?elib=17637 (abstract read)
- **S15** Wakefield & Dewey 2015 (evaluation of masking-reduction approaches).
  - J. Wakefield and C. Dewey (2015), An investigation into the efficacy of methods commonly employed by mix engineers to reduce frequency masking in the mixing of multitrack musical recordings, AES 138th Convention: https://eprints.hud.ac.uk/id/eprint/25979 (abstract read)
- **S16** Era-appropriate target research: catalogue measurement, Gerdes & Siedenburg 2023, Deruty 2023, Hove 2019, Haghbayan 2019; now in [docs/agents/genre-research.md](../agents/genre-research.md).
- **S17** Correct versus compelling: expectation and reward research (Meyer; Huron's ITPRA; Cheung et al. 2019; the 2024 chills preprint; Bannister & Eerola 2018 and the documented triggers of Sloboda, Panksepp, Grewe, Guhn): "Production research" section 4 below.
- **S18** Senn et al. 2016 on groove and micro-timing (with Frühauf, Davies, Butterfield, Madison).
  - O. Senn, L. Kilchenmann, R. von Georgi, C. Bullerjahn (2016), The effect of expert performance microtiming on listeners' experience of groove in swing or funk music, Frontiers in Psychology 7:1487 (also the source here for Davies et al. 2013, Frühauf et al. 2013, Butterfield 2010, Madison et al. 2011): https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01487/pdf
- **S19** Hennig et al. 2011 (long-range correlated timing deviations preferred).
  - H. Hennig et al. (2011), The nature and perception of fluctuations in human musical rhythms, PLoS ONE, doi:10.1371/journal.pone.0026457 (abstract read: https://www.psych.uni-goettingen.de/de/cognition/publications/hennigetal2011)
- **S20** Lustig & Tan 2019.
  - E. Lustig and I. Tan (2019), All about that bass: audio filters on basslines determine groove and liking in electronic dance music, Psychology of Music, doi:10.1177/0305735619836275
- **S21** Corsten and MusicRadar production tips.
  - MusicRadar: Creating a trance-style rolling bassline: https://musicradar.com/tuition/tech/creating-a-trance-style-rolling-bassline-606885 ; How to stack synths for a hands-in-the-air EDM chord sequence: https://musicradar.com/tuition/tech/stacking-synths-for-a-hands-in-the-air-edm-chord-sequence-606886 ; 26 trance tips (2007): https://www.musicradar.com/tuition/tech/26-trance-tips-34006 ; Ferry Corsten's top 10 tips for producers (2017): https://www.musicradar.com/news/ferry-corstens-top-10-tips-for-producers ; What is OTT compression: https://www.musicradar.com/music-tech/plugins/its-loud-in-your-face-and-got-more-punch-than-a-kangaroo-at-boxing-practice-what-is-ott-compression-and-how-do-you-use-it
- **S22** Seams and the through-line: research and calibration ("Production research" section 4b below: GTTM grouping, Deliège, Clarke & Krumhansl, Bruderer, Smith/Chuan/Chew, Solberg, Butler, Snoman, Bregman, Schoenberg/Réti/Margulis, Karno & Konečni, Tillmann & Bigand, Cook, Foote, Paulus, Müller, Nieto; calibrated on six tracks 2026-11-26, recalibrated 2026-11-27).
- **S23** Tension, events, loops and ring: research and calibration ("Production research" section 4c below: Farbood, Lerdahl, Huron, Pearce's IDyOM, Solberg, Butler, Garcia, Snoman, Margulis, Berlyne, Chmiel & Schubert, Szpunar, ECMA-74, ISO 7779, ISO 226, Bregman, Izhaki).
- **S24** Farbood 2012 (a parametric, temporal model of musical tension).
  - M. M. Farbood (2012), A parametric, temporal model of musical tension, Music Perception 29(4): 387-428
- **S25** F. Lerdahl (2001), *Tonal Pitch Space*, Oxford UP; F. Lerdahl, C. L. Krumhansl (2007), Modeling tonal tension, *Music Perception* 24(4): 329-366.
- **S26** Solberg 2014; Solberg & Dibben 2019 (build-ups and drops in EDM).
  - R. T. Solberg (2014), "Waiting for the bass to drop": correlations between intense emotional experiences and production techniques in build-up and drop sections of EDM, Dancecult 6(1) (not opened here)
  - R. T. Solberg, N. Dibben (2019), Peak experiences with electronic dance music, Music Perception: https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf
  - R. T. Solberg (2014), Dancecult 6(1): 61-82
  - R. T. Solberg, N. Dibben (2019), Music Perception 36(4): 371-389 (links under 4b)
  - R. T. Solberg and N. Dibben (2019), Peak experiences with electronic dance music, Music Perception 36(4): https://eprints.whiterose.ac.uk/145911/
- **S27** Butler 2006 (*Unlocking the Groove*); Snoman (*The Dance Music Manual*); Garcia 2005.
  - R. Snoman, *Dance Music Manual*
  - R. Snoman, *Dance Music Manual* (sound design chapters). [B] S. Adler, *The Study of Orchestration* (instrumentation as the acoustic counterpart of sound choice)
  - R. Snoman, *The Dance Music Manual*, Focal Press (arrangement chapters)
  - R. Snoman, *The Dance Music Manual* (arrangement and "ear candy")
- **S28** Margulis 2013/2014 (*On Repeat*).
  - E. H. Margulis (2014), *On Repeat: How Music Plays the Mind*, Oxford UP
  - E. H. Margulis (2014), *On Repeat*, Oxford UP
  - E. H. Margulis (2013), Aesthetic responses to repetition in unfamiliar music, Empirical Studies of the Arts 31(1): 45-57
- **S29** Bregman 1990 (*Auditory Scene Analysis*).
  - A. Bregman (1990), *Auditory Scene Analysis*, MIT Press (streaming and continuity)
  - A. Bregman (1990), *Auditory Scene Analysis*
- **S30** Chmiel & Schubert; Berlyne (arousal and complexity).
  - D. E. Berlyne (1971), *Aesthetics and Psychobiology*, Appleton-Century-Crofts
  - A. Chmiel, E. Schubert (2017), Back to the inverted-U for music preference: a review of the literature, Psychology of Music 45(6): 886-909
- **S31** Engine build notes of the production research ("Production research" section 6 below): structured humanizing measured (1/f slope -1.0, autocorrelation +0.66 against +0.01), and the remix rules (section loudness contour within about 1 LU; each composition kept intact).
- **S32** The checklist a new genre's research must produce, now in [docs/agents/genre-research.md](../agents/genre-research.md).
- **S33** Mastering loudness and principles research (Spotify, iZotope signal chain, LWMR wiki, Violet Recording, LANDR): [docs/agents/mastering.md](../agents/mastering.md) "Principles" and "Loudness".
- **S34** The engine master: [docs/agents/mastering.md](../agents/mastering.md) "Implementation", "Genre configurations", "Strands and the dynamic path", "Trial master", the measurement on 015, QC.
- **S35** Dynamics, width and quiet masters on streaming (iZotope 2024 and 2025; Țînț & Drăgulin 2025): [docs/agents/mastering.md](../agents/mastering.md) "Loudness".
- **S36** Pestana, Ma, Reiss, Barbosa & Black 2013, spectral characteristics of popular commercial recordings 1950-2010.
  - Pestana, Ma, Reiss, Barbosa, Black (2013), Spectral characteristics of popular commercial recordings 1950-2010, AES 135th Convention (docs/agents/mastering.md)
  - Pestana, Ma, Reiss, Barbosa & Black (2013), Spectral characteristics of popular commercial recordings 1950-2010, AES 135th Convention: https://www.aes.org/e-lib/browse.cfm?elib=17010 (author PDF: https://joshreiss.github.io/documents/2013/Pestana%20Ma%20Reiss%20-%20AES135.pdf)
- **S37** Pestana & Reiss 2014, intelligent audio production strategies informed by best practices.
  - P. Pestana, J. Reiss (2014), Intelligent audio production strategies informed by best practices, AES 53rd International Conference (a grounded-theory study of mixing best practice; its findings could not be opened this session and no rule here rests on it)
- **S38** AES TD1008, recommendation for loudness of internet audio streaming and network file playback.
  - AES Technical Document TD1008 (2021), Recommendations for loudness of internet audio streaming and on-demand distribution: target loudness not above -16 LUFS for music, -1 dBTP. Commentary found this session argues for a lower ceiling (-3 dBTP, EBU R 128 s2) for lossy codecs. The document itself was not opened
- **S39** ITU-R BS.1770; EBU R 128; EBU Tech 3342.
  - AES Technical Document TD1008 (2021), Recommendations for loudness of internet audio streaming and on-demand distribution: target loudness not above -16 LUFS for music, -1 dBTP. Commentary found this session argues for a lower ceiling (-3 dBTP, EBU R 128 s2) for lossy codecs. The document itself was not opened
  - ITU-R BS.1770 (loudness and true-peak measurement); EBU R 128 and EBU Tech 3342 (loudness range)
- **S40** B. Katz, *Mastering Audio*.
  - B. Katz, *Mastering Audio: The Art and the Science*
- **S41** B. De Man, B. Leonard, R. King, J. D. Reiss (2014), An analysis and evaluation of audio features for multitrack music mixtures, ISMIR 2014 (64 mixes of 8 songs: loudness of each source against the mix).
- **S42** B. De Man, K. McNally, J. D. Reiss (2017), Perceptual evaluation and analysis of reverberation in multitrack music production, *JAES* 65(1/2): 108-116 (relative reverb loudness: -9 LU too reverberant, -14 LU desirable).
- **S43** Kolarik et al. 2016.
  - A. J. Kolarik, B. C. J. Moore, P. Zahorik, S. Cirstea, S. Pardhan (2016), "Auditory distance perception in humans: a review of cues, development, neuronal bases, and effects of sensory loss", Attention, Perception, & Psychophysics 78:373-395
- **S44** Heimer 2025, Sound On Sound.
  - S. Heimer, "How To Create 'Depth Of Field' In Your Mixes", Sound On Sound, April 2025
- **S45** Aliasing in nonlinear processing: Kahles, Esqueda & Välimäki 2019; Esqueda, Bilbao & Välimäki 2016; Lehtonen 2012; Johnston 1988; Schroeder 1979.
  - J. Kahles, F. Esqueda, V. Välimäki (2019), "Oversampling for nonlinear waveshaping: choosing the right filters", JAES 67(6):440-449, doi 10.17743/jaes.2019.0012
  - F. Esqueda, S. Bilbao, V. Välimäki (2016), "Aliasing reduction in clipped signals", IEEE Trans. Signal Processing 64(20)
  - J. Kahles, F. Esqueda, V. Välimäki (2019), "Oversampling for nonlinear waveshaping: choosing the right filters", JAES 67(6):440-449
  - F. Esqueda, S. Bilbao, V. Välimäki (2016), "Aliasing reduction in clipped signals", IEEE Trans. Signal Processing 64(20):5255-5267
- **S46** B. Owsinski, *The Mixing Engineer's Handbook*; R. Izhaki, *Mixing Audio*.
  - B. Owsinski, *The Music Producer's Handbook*: pre-production fixes song, key, tempo and form before recording
  - B. Owsinski, *The Mixing Engineer's Handbook* (the five arrangement elements and the limit on how many sound at once)
  - R. Izhaki, *Mixing Audio*
  - B. Owsinski, *The Mixing Engineer's Handbook*
  - B. Owsinski, *The Mixing Engineer's Handbook* (arrangement elements)
  - R. Izhaki (2008), *Mixing Audio*, Focal Press (resonances)
- **S47** R. J. Burgess, *The Art of Music Production*.
  - R. J. Burgess, *The Art of Music Production* (Oxford UP)
  - R. J. Burgess, *The Art of Music Production* ("sweetening" as a late overdub stage)
- **S48** P. N. Juslin, P. Laukka (2003), Communication of emotions in vocal expression and music performance: different channels, same code?, *Psychological Bulletin* 129(5): 770-814; P. N. Juslin (2001), on communicating emotion in music performance (in Juslin & Sloboda, *Music and Emotion*).
- **S49** T. Eerola, A. Friberg, R. Bresin (2013), Emotional expression in music: contribution, linearity, and additivity of primary musical cues, *Frontiers in Psychology* 4:487.
- **S50** The GERM model: Juslin, Friberg & Bresin 2002; Juslin 2003.
  - P. Juslin, A. Friberg, R. Bresin (2002), Toward a computational model of expression in music performance: the GERM model, *Musicae Scientiae*, special issue 2001-2002: 63-122
- **S51** The KTH rule system for music performance (Friberg, Bresin & Sundberg 2006).
  - KTH Royal Institute of Technology, Speech, Music and Hearing: "Rules for music performance", introduction and rule list (https://www.speech.kth.se/music/performance/performance_intro.html ; https://www.speech.kth.se/music/performance/performance_rules.html): the deadpan performance; differentiation, grouping and ensemble rules; quantities, with medium preferred to exaggerated and inverted. The individual rule descriptions cited as "KTH ... rule" are [B], from A. Friberg, R. Bresin, J. Sundberg (2006), Overview of the KTH rule system for musical performance, *Advances in Cognitive Psychology* 2(2-3): 145-161 (its page could not be opened this session)
- **S52** Todd 1992; Palmer 1997.
  - N. Todd (1992), The dynamics of dynamics: a model of musical expression, *JASA* 91(6): 3540-3550
  - C. Palmer (1997), Music performance, *Annual Review of Psychology* 48: 115-138
- **S53** A. Friberg, J. Sundberg (1999), Does music performance allude to locomotion?, *JASA* 105(3): 1469-1484.
- **S54** Rasch 1979; Goebl 2001.
  - R. Rasch (1979), Synchronization in performed ensemble music, *Acustica* 43: 121-131
  - W. Goebl (2001), Melody lead in piano performance, *JASA* 110(1): 563-572
- **S55** Prame 1994; J. Sundberg (1987), *The Science of the Singing Voice*; Benade 1976.
  - E. Prame (1994), Measurements of the vibrato rate of ten singers, *JASA* 96(4): 1979-1984
  - A. Benade (1976), *Fundamentals of Musical Acoustics*
- **S56** P. Berliner 1994, *Thinking in Jazz*.
  - P. Berliner (1994), *Thinking in Jazz*, University of Chicago Press
- **S57** Swing ratios: A. Friberg, A. Sundström (2002), Swing ratios and ensemble timing in jazz performance, *Music Perception* 19(3); H. Honing, W. B. de Haas (2008), on timing and tempo in expert jazz drumming, *Music Perception* 25(5); Nelias et al. 2022 (swing ratios by player and tempo).
- **S58** The swing-jazz genre research (docs/genres/jazz_*/README.md).
- **S59** Witek et al. 2014.
  - M. Witek, E. Clarke, M. Wallentin, M. Kringelbach, P. Vuust (2014), Syncopation, body-movement and pleasure in groove music, *PLoS ONE* 9(4): e94446 (abstract; a 2015 correction fixed stimulus indexing without changing the findings)
- **S60** Janata, Tomic & Haberman 2012.
  - P. Janata, S. Tomic, J. Haberman (2012), Sensorimotor coupling in music and the psychology of the groove, *Journal of Experimental Psychology: General* 141(1): 54-75
- **S61** Longuet-Higgins & Lee 1984.
  - H. C. Longuet-Higgins, C. S. Lee (1984), The rhythmic interpretation of monophonic music, *Music Perception* 1(4): 424-441 (the syncopation measure)
- **S62** Riley.
  - J. Riley, *The Art of Bop Drumming*
- **S63** von Hippel & Huron 2000.
  - P. von Hippel, D. Huron (2000), Why do skips precede reversals? The effect of tessitura on melodic structure, *Music Perception* 18(1): 59-85 (finding confirmed through summaries found this session, including von Hippel's "Expectations as learned heuristics" and course notes by D. Shanahan; the paper itself was not opened)
- **S64** Jakubowski et al. 2017.
  - K. Jakubowski, S. Finkel, L. Stewart, D. Müllensiefen (2017), Dissecting an earworm: melodic features and song popularity predict involuntary musical imagery, *Psychology of Aesthetics, Creativity, and the Arts* 11(2): 122-135 (abstract)
- **S65** D. Huron 2006, *Sweet Anticipation*.
  - D. Huron (2006), *Sweet Anticipation*, MIT Press (melodic expectations: pitch proximity, post-skip reversal, step declination, the arch)
  - D. Huron (2006), *Sweet Anticipation: Music and the Psychology of Expectation*, MIT Press (ITPRA, contrastive valence)
  - D. Huron (2006), *Sweet Anticipation* (the tension response, dynamic expectation)
  - D. Huron (2006), *Sweet Anticipation* (ITPRA): standard references, cited through the papers below, not re-read
  - S. Bannister and T. Eerola (2018), Suppressing the chills: effects of musical manipulation on the chills response, Frontiers in Psychology 9:2046 (also the source here for Sloboda 1991, Panksepp 1995, Grewe et al. 2007, Guhn et al. 2007 and Huron 2006): https://www.frontiersin.org/article/10.3389/fpsyg.2018.02046/full
- **S66** D. Huron (1996), The melodic arch in Western folksongs, *Computing in Musicology* 10: 3-23.
- **S67** D. Huron (2001), Tone and voice: a derivation of the rules of voice-leading from perceptual principles, *Music Perception* 19(1): 1-64.
- **S68** P. G. Vos, J. M. Troost (1989), Ascending and descending melodic intervals: statistical findings and their perceptual relevance, *Music Perception* 6(4): 383-396.
- **S69** J. Perricone 2000, *Melody in Songwriting*.
  - J. Perricone (2000), *Melody in Songwriting*, Berklee Press
- **S70** W. Caplin 1998, *Classical Form*.
  - W. Caplin (1998), *Classical Form*, Oxford UP (cadence and phrase function)
  - W. Caplin (1998), *Classical Form* (sentence and period)
- **S71** A. Schoenberg 1967, *Fundamentals of Musical Composition*.
  - A. Schoenberg (1967), *Fundamentals of Musical Composition*
- **S72** M. Levine 1995, *The Jazz Theory Book*.
  - M. Levine (1995), *The Jazz Theory Book*
- **S73** S. Adler, *The Study of Orchestration*; Rimsky-Korsakov, *Principles of Orchestration*.
  - S. Adler, *The Study of Orchestration* (ranges)
  - R. Snoman, *Dance Music Manual* (sound design chapters). [B] S. Adler, *The Study of Orchestration* (instrumentation as the acoustic counterpart of sound choice)
  - S. Adler, *The Study of Orchestration*
  - N. Rimsky-Korsakov, *Principles of Orchestration* (public domain: https://gutenberg.org/files/33900/33900-h/33900-h.htm ; its harmony chapter was located, not read)
- **S74** Lerdahl & Jackendoff 1983; Temperley 2001.
  - F. Lerdahl, R. Jackendoff (1983), *A Generative Theory of Tonal Music* (harmonic rhythm among the metrical preference rules)
  - F. Lerdahl, R. Jackendoff (1983), *A Generative Theory of Tonal Music*, MIT Press (grouping preference rules)
- **S75** D. Tymoczko 2011, *A Geometry of Music*.
  - D. Tymoczko (2011), *A Geometry of Music*, Oxford UP (efficient voice leading among five features shared by tonal styles)
  - D. Tymoczko (2011), *A Geometry of Music*
- **S76** de Clercq & Temperley 2011.
  - T. de Clercq, D. Temperley (2011), A corpus analysis of rock harmony, *Popular Music* 30(1): 47-70
- **S77** W. Piston, *Harmony*.
  - W. Piston, *Harmony*
- **S78** Plomp & Levelt 1965.
  - R. Plomp, W. Levelt (1965), Tonal consonance and critical bandwidth, *JASA* 38: 548-560
- **S79** Pease & Pullig 2001; Nestico; Dobbins.
  - T. Pease, K. Pullig (2001), *Modern Jazz Voicings*, Berklee Press (low interval limits)
  - S. Nestico, *The Complete Arranger*
  - B. Dobbins, *Jazz Arranging and Composing: A Linear Approach*
- **S80** The engine: [docs/MANUAL.md](../MANUAL.md), the code under `engine/`, and engine measurements.
- **S81** Project rules: [AGENTS.md](../../AGENTS.md) and the standing rules in [docs/ORCHESTRATION.md](../ORCHESTRATION.md).
- **S82** Genre docs under docs/genres/ (caroling, joc_tiganesc, romanian).
- **S83** The voice-mixing research (the former voice mixing doc, removed with voice work and kept in git history).
- **S84** The owner's port decision (2026-12-01): v1 retired; songs ported to v2 by essence (theme, feeling and recognisable elements as a reference) or by composition, each as a new track, the old version untouched; the v1 mix and master are not targets; a complete instrument change in both modes.

## Lessons across genres (S3)

The cross-genre lessons of sessions 001-021, as the v1 lessons file held them on 2026-12-01 (voice-only lessons dropped: Spectre makes instrumentals only). Since v2, lessons become rules through the retro ([retro.md](retro.md)) and are logged in [docs/v2/retros.md](../v2/retros.md). The per-session entries are in git history.

*Read these as principles (subtraction, a dramaturgy of opposing forces, time feel as meaning).*
Genres so far: boom-bap/trap hybrid (001), rage-trap/industrial (002), oriental trap (003), Romanian folk trap (004), Ukrainian folk trap (005), Latvian folk trap (006), pop rock (008), trance (007), joc țigănesc / Romanian lăutari wedding dance (010), aggressive boom-bap hip hop on a national anthem (011), American Christmas caroling (012), trance radio edit (013), Latin pop / bolero-bachata (014), cinematic chamber score (015), modern trance extended mix (016), modern dubstep (017), cinematic hybrid (018), hard techno (019), psytrance (020), instrumental jazz on a Romanian carol (021).
- **What transfers everywhere:** the feel-listen-decide loop; naming the nearest wrong feelings in the brief; subtraction (drop-outs, sections where the beat leaves) as the strongest emotional tool; mixing low end before mastering; one session folder plus journal so a session can be resumed by a fresh agent.
- **Folk-fusion genres need three things before the session starts:** (1) research saved as a `docs/<GENRE>.md` brief (instruments, rhythms, modes, the modern reference artists), (2) the genre's signature instruments built and checked in the engine (generic synths can't fake them), (3) a warning against "postcard" use: the folk elements must carry the feeling, not decorate it. Session 003 showed it works: the listener's favourite moments were the oud and darbuka sitting inside the beat.
- **Each genre has its own trap:** briefed rage drifted toward hype and anxiety; rebellion toward triumph; the hustle toward celebration or nostalgia; anti-war toward a battle anthem. Name the trap in the brief.
- **A statement needs a dramaturgy, not just a mood (005):** an instrumental can say something explicit when the arc tells a story with two opposing forces (here a war machine against people's voices), when the hook IS the title (two choir hits), and when the opposing force is defeated by subtraction (the siren is cut off by every shout, then drowned out, then absent). Give each side its own sound world and its own time feel.
- **Two time feels as meaning (005):** machine elements locked dead to the grid, human elements humanized late; the contrast reads instantly as "mechanical vs alive". Reusable for any human-vs-system theme.
- **Watch for groove that means the wrong thing (005):** an even stomp on every quarter reads as an army. In folk-fusion work, check what each rhythm means in the culture, not just whether it bangs.
- **A folk rhythm can carry the theme (004):** the hustle's "carrying weight" came from an asymmetric folk meter (7/16 geamparale) folded into the trap grid as a 3-3-2 limp in hats, cobza and drum. Look for the culture's own rhythm before writing melody.
- **The same instrument can tell opposite stories (004):** the fiddle first danced like a wedding band (celebration, the wrong feeling); digging the bow in (grit, sawing, long notes) turned it into work. Articulation decides the feeling as much as the instrument choice.
- **A folk song form can be the hook (006):** the Suiti call, repeat and drone (one voice calls, the next repeats the words, a drone holds underneath) carried the subject on its own: a chain that grows each hook reads as a crowd joining. Look for the culture's singing form, not just its scales and instruments.
- **Triplets sway, straight 8ths and quarters march (006):** 8th-note triplets in hats and jingles made a crowd swaying arm in arm; a kick on 1 and 3 drifted toward a soldier's two-step and was moved. Together with 005: decide whether the rhythm is a crowd or an army.
- **Revolution doesn't have to be an attack (006):** framing the subject as endurance (holding the line through a cold night) gave the track a patient arc with no triumph; the cold (wind, raw voices, dark register) kept the communal singing from turning cosy.
- **The top end is where synthesized noise gives itself away (remaster of 001-006, 2026-11-24):** on a phone, which plays nothing below about 300 Hz and lifts 2-5 kHz, hats, rain, vinyl, breath and driven snare noise read as loud "static" even when the long-term spectrum looks fine. The first masters sat 3-5 dB over the measured hip-hop curve at 16 kHz (the hand-tuned `beat` curve asked for it, and the EQ under-corrected); master version 2 now puts the whole track on the curve, but it can't turn down one noise in one section. Noise-based sources must be shaped in the mix (lower, low-passed or high-shelved; rain, wind and breath under about 4-6 kHz) and kept under the measured curve, and every session checks the phone view (`listen --phone`) and solos the source of any section flagged bright or hissy. Measured culprits: 006's wind (the rain texture at +28 dB) is all of the 4-12 kHz content in its intro and "hour" sections; 004's nai breath (0.65) is all of it in the wall; in 002 about 95% of the 4-12 kHz energy lands on the snare hits and the 16th hats carry under 1%.
- **Time feel as dramaturgy in band music (008):** the "inside the weight" world (guitar figure and voice) played 20-30 ms behind the beat and the rest of the song on top turned "catching up with life" into something audible, not just a loudness change. It extends 005's machine-vs-human idea to a live band.
- **Fix low end by tuning, not EQ (008):** a kick head that is a pure sine plus a bass register on A1/B1 made a 63 Hz spike no notch could fix; tuning the kick to ~72 Hz, keeping the bass register off A1/B1 in verses and giving distorted guitars low-shelf body brought the master's moves inside its limits. Measure per-stem spectra before guessing.
- **Company, not victory (008):** for "getting through" subjects, add a second voice in steps and bring the dark figure back inside the final chorus and coda; it keeps the lift honest. the owner's verdict: "the emotions it portrays are real".
- **Trance euphoria is made before the release (007):** withhold the hook (an arpeggio carries the groove), keep the first drop in a smaller room (filtered, no pad, lower), start the breakdown from almost nothing, make the bar before the release true silence (`exit silence`, not `cut`, so tails stop); the release then needs only one changed note (a sus or minor note becoming the major third).
- **In four-on-the-floor music, measure unclipped per-track peaks (007):** solo renders clip at 0 dBFS and hid a clap peaking at +6.9 dBFS on 2 and 4 with the kick, the real crest problem. Saturate last; set the kick's low-end balance before the saturator.
- **Many feelings need one constant mechanism (009):** a rhythmic cell (a 3-cycle against 4) living in the guitar figure, the hook's rhythm and the kick let every section change colour without the song falling apart; the peak can be the whole band adopting that cell instead of more loudness or a key change.
- **Put each feeling in time, not just in timbre (009):** the blur only read once the kit went half-time with a late snare; fear only once the heartbeat stopped for a bar; awe only once the pre stepped down in level instead of up. A tremolo or a minor chord alone was a label.
- **A subject can live in voice-leading (010):** "two souls become one" became audible inside one instrument: two motifs that reach the same note from opposite sides (his climb, her fall) are kept apart, then traded bar by bar, then fused as contrary-motion double stops into a unison. It read best when the band was held back for the first fused pass.
- **A climb-only arc still needs subtraction, placed inside the climb (010):** a dance that accelerates round by round has no room for a mid-track valley; removing the drummer and the push for the climax strain's first pass, then a level staircase into the peak, gave the peak somewhere to go. Ending at the peak (stop-time, one hit together) replaced the habitual wind-down outro.
- **Brief numbers are readings, not orders (010):** a tempo of 50 in a joc brief contradicted the genre's 100-140. The producer used 50 as a slow-dance door and let the dance climb to the researched range, and the climb became the dramaturgy. Standing rule 11 in docs/ORCHESTRATION.md.
- **A decay can be the form (011):** a hook that gets worse with each pass (clean, then a bad copy, then cut off) carries "something keeps being damaged" without despair, as long as the anger rises against it and the clean original gets the last word. It breaks the "last hook is the biggest" habit on purpose.
- **Give the damage one cause (011):** one foreign note (the ♭2 against the tonic) that moves from a hum to the bass to the harmony to the melody makes distortion mean something instead of shocking. A "bought" note that fits the corrupt harmony and clashes with the clean line reads as corruption, not mockery.
- **Aggression without shouting (011):** driving a snare added 4 dB and fizz (generic rage, phone static); shelving its top and pulling its post-drive level back to the clean snare's kept the harder tone without the volume.
- **Quote melodies by phrase, not by bar (011):** in sung melodies each line starts on an upbeat in the previous bar, so a quote of "bars 1-6" ended on the next line's first syllable ("bar-") followed by a gap, which the owner heard at once as a cut-off word. Reference docs now give phrase tables, and the producer prompt asks for phrase-boundary cuts.
- **A quote can be the hinge instead of the material (012):** find the one phrase whose shape already is the subject (an octave fall onto a note another voice can hold, for a reunion), write everything else yourself, and let the quote appear only where the story turns. The first plan arranged a whole carol and sounded like a rehearsal; standing rule 12 (every production unique) caught it.
- **A key change and a filter can be a place (012):** one lift placed inside a verse and tied to a change of space (dry to room, muffled to open, late to on the beat) reads as a door. The same lift before a last chorus is only a habit.
- **Conservation keeps a subtraction from reading as a fade (013):** a hook that halves (8, 4, 2, 1 notes) held its tension only once every lost note was picked up by another sound and the top end rose across the passes. A voice replacing a saw darkens the mix by itself (its weight is at 500-1200 Hz against the saw's 3-6 kHz), so the replacement needs its own edge or the change sounds like dimming.
- **Tension without release comes from denying, not adding (013):** a roll that stops early into a dry held voice on the unresolved note, cut off by the drop; one missing beat of kick at each 8-bar boundary; no major chord but the ♭2; a kick that ends by doubling its gaps instead of a fade.
- **A mistake can be the motif (014):** one "ugly" detail (a guitar phrase crossed out with two dead strokes), taught in the first ten seconds and then counted down across the form (3, 1, 0), carries "finding the words" without a lyric. It only read once the accompaniment stopped with it and a bass note rang under the hole; pure digital silence read as a dropout.
- **Two feelings at once can be two tempos at once (015):** write the slow version at exactly 2:1 and keep the tune pentatonic, and the fast version can run inside the slow one and the slow one over the fast one without rubbing.
- **An unanswered gesture only lands if it has been answered before (015):** the final pickup had no weight until the close had asked and answered it twice.
- **Peaks come from the music, not the drums (016):** when kick and bass are constant they set the loudness line, and adding or removing hats, clap and ride moves a section by about 0.1 LU: the arc stays a ruler. Balance the rhythm section under the music first; then a bloom in the music (here an octave-up copy of the ostinato fading in over 12 bars) shapes the contour, and subtraction before a peak becomes audible.
- **A frozen moment needs level and length, or it reads as a dropout (016):** a granular freeze at defaults died in 3 s into silence; louder (+8 dB on its return) and with a 12 s `dissolve` it hung through the whole gap. Same family as 014's "pure digital silence read as a dropout".
- **Unison and feedback blur rhythm in FM (017):** a bass voice with operator feedback, unison, fold and OTT all on was a flat wash from 100 Hz to 8 kHz, and its synced index wobble never read as rhythm; with feedback 0 and a single voice each note drew clear arches and the per-note wub rates read as rhythm. Keep the core bare and articulate; put width and grit in separate layers.
- **Put roughness only in the voice that panics (017):** fast amplitude modulation (30-70 Hz) across the whole mix read as hiss; inside the one voice that screams (with the other parts thinned around it) it read as a scream.
- **A harmonic surprise lands only if every part turns on that beat (018):** a key lift where the brass and choir moved to F major while the ostinato, the basses, the sub and the pad stayed on A major to the end of the bar measured as A major smeared over F, a surprise only on paper. It read as harmony (a new set of lines across every part at that beat, level held within 1 dB) once every part turned with it.
- **A strand's integrated target and its climax level can conflict; say so and choose (018):** with a quiet first half, a breath and a coda, the climax sat only about 3.5 LU over the integrated level, so the strand's -12.5 LUFS left it at -9.0 short-term against the research's -8 to -7. Set `--lufs` by the climax when the brief makes the climax the measure, and flag the conflict in the journal (standing rule 9).
- **One sound is several sources, and the target has an era and a genre (a trance producer's feedback, 2026-11-25; the production research):** Spectre's tracks use one source per role (measured: 1-2.5 stems within 6 dB of the loudest in any band of a drop or chorus), so they are thin, not muddy, and most regions above 6 kHz hold one source or none. And the master targets were pop and rock number-ones from 1950-2010: measured against catalogue data they are 3-6 dB short in the kick-and-bass band, 3-5 dB heavy at 97-183 Hz and, for choirs and scores, 7-12 dB too bright, so producers were carving sounds to fit a wrong ruler (007's kick). Before blaming a mix, check where the target came from; before adding EQ, check whether a role is simply empty. Proposals, per-genre EQ maps and the remix plan for all 15 tracks are in the production research and each genre doc; nothing is adopted until it has been judged by ear.
- **A genre is several masters; know which axis splits it (granularity research, 2026-11-25):** in some genres the strand moves the target more than the era (pop rock: pop punk measures the same in 1997 and 2021; Latin pop: urbano and banda differ by 12-20 dB below 50 Hz; caroling: choir and a cappella by 20-25 dB at 50-100 Hz and 10 dB in loudness; trance: loudness by strand, not sub-era), in others the era does (hip hop: 1990s boom-bap about 4 dB quieter and darker than trap). The brief names its strand, era or region; the settings are in genres.json `master_by_strand`. Two limits hold everywhere: the open catalogue (AcousticBrainz) stops in 2022, so every 2023-2026 "newest sound" target is extrapolated, and no subdivision of any genre has true-peak, PLR or LRA data anywhere.
- **When the bass carries the sub, the genre's map must say so (psytrance research, 2026-11-26):** a borrowed trance map would high-pass a psy rolling bass at 90-150 Hz and the clarity check would flag the right mix as wrong; and a short tuned kick plus a bass with its own sub easily runs 5 dB over the target at 40-50 Hz (the psytrance test master's EQ hit its -8 dB limit there). Give each genre whose low end works differently its own EQ-map roles, and set kick and bass sub against the target before mastering (docs/genres/psytrance/mix.md).
- **Seams and the through-line: a section can be right and the track still break (019, 020; the owner, 2026-11-26):** Redline's bar 81 ("forced and way off") was a swap, not a drop-out: two bars of the acid screaming open, then at the downbeat the hands, clap and kick gone, the acid snapped shut (3.2 kHz to 500 Hz in one step) and static entering, at the same loudness, with nothing in the bars before moving toward it. Every liked track drops into its breakdowns just as hard (scores 9-12 against 8.5), but as a drop-out (level, low end, pulse and density falling together) or over a kept bed. All Hands' second act ("like a different song") kept the key and the kick but none of the melody: 19% of its melodic cells had been heard in act 1, its lead and glockenspiel entered for the first time at 60% of the track; the liked tracks share 61-97% across their weakest split. The rules: name the through-line before arranging (what carries from the first section to the last; new material is foreshadowed or grown from old material, never only replaced); prepare every seam that changes content at the same energy (a ramp toward the new state, an element entering early, one carried across, a return to known ground, a signal), and never let a carried sound jump in one step; a hard cut or a second act is allowed when it is the decision, named in the journal and marked (`"seam": "cut"`, `"form": {"acts": "intended"}`). `listen --seams` and `listen --coherence` measure both (the production research 4b); run them before the master.
- **Shared modes:** Ukrainian Dorian, Romanian minor and the klezmer "Misheberak" scale are the same Dorian #4, but regionally, not nationally: the raised fourth is a Bihor, southern and lăutar trait in Romania, and the Hutsul mode in the Carpathians also raises the 7th (docs/genres/romanian/README.md, docs/genres/ukrainian/README.md, granular sections); Hijaz / Phrygian dominant links oriental, Romanian and Ukrainian material. The key detector in the ears misreads these modes; ignore it there.
- **How the two seams were fixed (019 v030, 020 v035, 2026-11-26):** a seam is a passage you compose, not a line between two sections written separately. Redline's bar 81 went from 8.5 (flagged swap) to 3.5 (layering) by letting elements leave in steps over 8 bars, riding the acid down to the Pressure's exact starting values instead of snapping it, and handing the low end over (the kick high-passed out while the breakdown's own rumble fades in); check the bars on both sides, since a fix can push the hard edge two bars earlier or quietly change the section it lands on. All Hands' second act went from 19% to 53% shared melody by re-voicing and recombining act 1's own call and answer instead of adding a new theme, planting the new colour (the carol tail) inside an existing line in act 1 first, and keeping a breakdown pulse as the same track filtered down, not a stand-in. A second act that sounds like another song shows in the notes, not the key or the sound: v030 matched act 1 at 0.98 on key and timbre while sharing 14-19% of its melodic shapes.
- **Tension, events and loops: a groove needs moments, a breakdown needs a rise (019 v030, 020 v035; the owner, 2026-11-26):** Redline "is mostly the same from start to finish, no quick freeze moments and no highlighting elements", with "a continuous ringing sound through most of it"; All Hands' freezes "could be more fast paced and with some transition", its loops run too long, and the earlier trance tracks' respiros are "dull, while in real songs they are used for tension build-up". Measured (`listen --tension --events --loops --ring`, the production research 4c): Redline goes 127 bars (98-224) without a beat the loop did not predict and has no freeze or kick stop; 43% of its bars sit in loop runs of 13-23 bars. The ring is the open bongo tuned to E5 (659 Hz), struck 14 times per two bars from bar 25 to 208: a short pitched hit repeated at one tuning fuses into a held whistle at the ear's most sensitive octave. All Hands has seven 16-21-bar loop runs (45% of its bars, every drop) and a bare kick stop; its respiros do rise, but the 47-bar act break climbs at 0.22 per 8 bars. The earlier trance tracks flag the same way (First Light's build1 and second breakdown, The Tide's lift and a breakdown that waits 28 of 40 bars at the bottom, loop runs of 29-80 bars); A Beat Early and Anyway pass everything. And motifs are not the whole through-line: All Hands v035 shares every melodic cell across its act break and the owner still hears two acts (the coherence line moved from 35% to 58%). The rules: plan the events with the surprise (a highlight every 8-16 bars inside a groove, a variation every 4-8, every freeze approached by a transition), draw each respiro as a rising curve from its first bar to the drop, alternate or retune pitched percussion, and run the ride checks with the form checks before the master.
- **Events, rings and respiros, second revisions (019 v037, 020 v045, 2026-11-26):** an instrument tuned to one pitch and struck many times a bar works like a held note (Redline's open bongo on E5 rang 12-16 dB over its surroundings for 180 bars): spread it across two pitches as it is really played, or shorten its tone; `--ring` finds it in seconds. A highlight inside a wall of sound needs room: put a stab or throw where the kick drops out, and check every planned event with `--events`. An approach takes time: a one-bar dip reads as the event itself, two bars as a lead-in. A one-bar turn every 8 bars (a bass break under a fill, a kick stop with a roll), written into the patterns, removed every loop flag in All Hands without touching the hooks. A respiro that passes end to end can still be dull: read the tension curve bar by bar, and let every carried sound continue from where it was (a lead restarting 7 dB down made the breakdown step back). Fixed-level devices at a section's end (reverse cymbals, 64th rolls) can fill a cliff to drop level; approach freezes with velocity-ramped track sounds. v035 shared 100% of its melodic cells across the act break and the owner still heard two songs: long loops and a slow breakdown were the measurable causes, so read coherence together with `--loops` and `--tension`.
- **Stop-and-go and the clap flutter (019 v041, 2026-11-27):** never roll a noise instrument (clap, snare) faster than 16ths: a 909 clap at 32nds fuses into an 80-100 Hz flutter the owner heard as a fart, and because it was a device added to satisfy the events meter it was copied into every kick stop, so its flaw ran "throughout the song". "Quick freeze + go" needs both halves: the brake (exit `tapestop` as a dict, docs/MANUAL.md) must take everything including the returns, the breath must be true silence, and the go must accelerate inside the breath (a rev, a roll, a riser; a rev that lands on the new key works as a gear change). A kick stop in a dense mix only reads if more than the kick leaves; rare, varied big stops carry a track better than one device every 8 bars.
- **A device keeps the meaning the track taught it (019 v041 bar 161, the owner, 2026-11-27: "forced and unnatural"):** a brake that returns home seven times cannot land on a new key the eighth; keep key changes away from pitch dives (a tape stop then a restart a semitone up reads as a tape at the wrong speed); prepare a key change in a voice that carries across first (passing tones, then that voice alone, then the rest), as v043 does. `listen --seams` now reads the harmony from the notes and flags this (the production research 4b).
- **A cover is the owner's notes, parsed, never retyped (021):** when the owner hands over a melody (a MusicXML sheet), read it with a parser and play it note for note; a hand-typed copy got notes wrong, and "when the notes are wrong the melody is lost". Transpose and re-time it in code, check every tune note in the render by pitch (pyin), and build everything else (harmony, fills, solos) around those notes.
- **A solo on a song stays on the song (021):** a crowd-raising solo (Gonsalves at Newport, Jacquet's "Flying Home") was heard as drifting from the carol until every beat of it sounded the tune's pitch: paraphrase, then the tune riffed, then runs that start on its notes, then the tune itself shouted at the peak. The freedom lives in the off-beats, rhythm, register and density; the peak is the song played louder, not another piece.

## Remix pass (S4)

*Every track remastered against an era or genre target and remixed with no compositional change (events identical per track; the v1 method, retired with v1 on 2026-12-01: `bpm`, `swing`, `seed`, `patterns` and `arrangement` frozen, only `tracks` and `mix` edited, new tracks only doubling existing parts, each original track's events checked identical against the published render, judged by a loudness-matched A/B). Numbers are from each session's journal; "gap" is the master's mean |gap| against its catalogue or reference medians (Bark bands, 32 Hz-15.5 kHz), published -> candidate.*
- **The target did most of the work.** The remaster alone (same mix, new target) closed most of the gap everywhere: 001 1.63 -> 0.71 dB, 010 2.67 -> 1.50, 012 3.94 -> 1.97, 015 2.41 -> 1.27. The mix moves mostly took the master's EQ off its limits; on the gap they added little or nothing (006 1.51 remaster, 1.53 remix; 012 1.97 -> 1.92). Make the remaster-only candidate first and keep it as the fallback.
- **Undo the old-curve carving first, in steps.** Notches at the kick's or 808's own fundamental and boosts made for the Pestana or rock curve caused most remaining misses: 007 and 013's kick cut 5-11 dB at 55-66 Hz (50-80 Hz -6.9 / -7.3 dB against the target), 011's kick -10 dB at 63 Hz and 808 -7 at 52, 008's kick -6 / -7 at 60 / 76 Hz, 002's 808 -8 at 45 Hz, 006's kick +4 at 100 Hz; in 010, 012, 014, 015 boosts at 140-200 Hz and above 4 kHz. Halve before removing: fully uncarved, 009's kick became the loudest stem under 150 Hz (master -4.4 dB at 63 Hz); 003's kick notch removed entirely sent the master to +4 at 50 Hz; 004's 41 Hz 808 notch at -3 sent it to -8 at 40 Hz (both restored).
- **Key the 808's (or bass's) ducking from every kick track, with a `dyneq` at the kick's tune** (-6 to -8 dB, cutting only when they collide) instead of a static notch: 001-006, 011, and the bass in 007, 008, 013. 011's sidechain listened to `kick` only, so where `kickX` played nothing ducked the 808 (hook3 59% masked, 88% by kickX -> 31%). A shorter kick tail under the 808 helped (001 0.45 -> 0.28 s, 011 0.35 -> 0.22 s).
- **Choose the target by measuring across all candidates.** `hiphop_2015` beat both `beat` and the Pestana curve on all six trap-family tracks (`beat` left 6.4-12 kHz 2-4.6 dB dark); for 014 `latinpop_dark` was 5-7 dB closer on top than `latinpop_ref` or `latinpop_bright`.
- **A tonal layer on a sustained cymbal can turn into static (008).** A `metalhat` layer on a ride with a 3 s ring (decay 0.9 s, partials 0.8) closed the top octave on paper (chorus 4, 8-12.5 kHz -4.9 -> 0.0 dB), and the owner heard a continuous metallic noise. The measure that showed it: 6-12 kHz energy between hits (150 ms after each hit to the next) rose 2.4-3.3 dB, the hit only 2.9 dB over its ring (4.0 before). Decay 0.2 s, partials 0.3, -16 dB made it a shimmer on the hit; the top paid 0.7 dB. Judge such layers by ear and between hits, not by the band average.
- **A tonal hat layer rarely takes the air from the snare** (001: hats +5 dB, the snare still owns the top; 005: the metalhat's energy sits mostly under 6 kHz). It worked as a second air source in 011 (stack +3 dB) and 007.
- **`--clarity` sums to mono and reads stems before buses.** Hard-panned guitars count as masked (009: 48-65% under the voice, unmoved by EQ slots), and bus processing (008's snare-keyed guitar dip) has to be measured on the mix.
- **Gated loudness misreads one-hit-plus-tail sections.** 009's coda read -3.0 LU against the published master; second by second the hit was 0.5-0.9 LU lower and the tail 0.3 higher. Same for 015's `again` (+1.0 LU, two notes) and 010's ring-out. Check those second by second before acting on the 1 LU guide.
- **The new targets move the contour, not only the mix:** sections without kick or 808 drop as the low end rises around them (003 march -1.0, 004 push -1.1, 005 cost -1.4, 006 night -0.9 LU); lone or sparse sections with little 100-250 Hz rise (008 intro +0.8, 011 end +0.8, 012 street / door +1.2 / +1.4). Hold them with gains on instruments that play in few other sections (005: count their events per section first), or accept and say so.
- **Leave a folk band's 150-400 Hz crowd to the arrangement (003-006).** 004's nai cut -3 dB at 350 Hz bought 1 dB on the spectrum and cost its own section 0.9 LU.
- **Stacks can flatten transients (007):** OTT on lead and pad plus a sustained kick sub took mid crest to 4.5 dB; OTT off, a shorter sub tail and a driven punch layer got it back except low-mid (2 dB softer: the stacks fill between kicks).
- **A move that measures as nothing comes out again (012):** undoing the organ's top boosts left the master's 4-6 kHz cut unchanged (the top was the voices and bells), so they were restored.
- **One master EQ follows the loudest section (015):** bringing the swell onto the curve left the opening darker than published (2-5 kHz -0.7 -> -4.2 dB).
- **Per session, only what was specific:** 006: the remix separated the 808 but closed no gap beyond the remaster; the remaster alone is the simpler release if the A/B hears no difference. 007: in three steps the top went -4.5 (published) -> -4.2 (remaster) -> -1.4 (role EQ: the lead's own harmonics) -> -0.3 dB (stacks); the outro (kick and hats alone) went 8-9 dB over the curve on the phone check with brighter hats or click. 008: retuning the kick sub to the key's root E1 was a miss (40 Hz to its limit, 80 Hz stuck: kick head plus the bass's E2 on every downbeat); on A1 at -6 dB it fitted. 011: a project older than `"seeds": "per-track"` shifts every later track's random draw when layers are added (intro -0.1 LU, envelope correlation 0.95; accepted). 012: misses accepted: arc 1.2 LU flatter (LRA 6.4 -> 5.2), 97-183 Hz still 4-5 dB over the albums, the master still taking up to 7.9 dB off 4-6 kHz, -14 LUFS 5 LU over the albums' median (owner's call). 014: taking down the bass's 280 Hz and the guitars' 330 Hz shelves deepened the guitar's plate-mode hole at 250-315 Hz (master to its limit at 315; restored): an instrument matter; and a darker target makes the same breath measure worse (inhale +7.1 dB over the curve, unchanged audio).

## Depth, shared space and aliasing (029, S5)

Behind mix rules R27-R30 and the checks `mix.front_back`, `mix.shared_space` and `mix.aliasing` (sources S41, S42, S43, S12, S44, S45).

- **One room, the lead in front by level, and nothing folding (a listener's feedback on 029, 2026-12-01):** three notes ("EQ makes some frequencies sound broken", "the instruments sound as if from different spaces", "keep the guitar in front, push the percussion back") were measured before any move. Two were confirmed: the returns sat -28.5 LU under the dry mix (the desirable level is about -14, De Man et al. 2017) with the lead outside the shared room, and the lead guitar sat only -1.1 to +1.5 LU over the kit where 64 reference mixes put the lead about 6 LU over the drums (De Man et al. 2014). The third was not an EQ fault: no resonance stood out in 1-8 kHz, but gtrL's power chords through a `cleanguitar` amp at drive 3.0, run at 44.1 kHz without oversampling, folded audibly (-6.8 dB ANMR; the audible line is -10, Kahles et al. 2019). Lessons: treat "broken EQ" as a symptom and check aliasing before EQ; put the band in one room and the lead in front by level and pre-delay; measure the lead against the drums, not only against everything (the lead can sit inside the band and still be level with the kit). Now checked: `mix.front_back`, `mix.shared_space`, `mix.aliasing` (mix.general.R27-R30, palette.general.R19, mix.pop_rock.R15-R18).
- **Aliasing measured on 029:** of its nonlinear stages only gtrL's `cleanguitar` amp at drive 3.0 folded audibly (-6.8 dB ANMR against the same stage oversampled; gtrR at drive 2.2 read -11.8, the lead's 34 dB `drive` after a +6 dB high shelf -31.7). Kahles, Esqueda & Välimäki 2019 put the audibility threshold at -10 dB ANMR, with naive hard clipping audible above about 554 Hz. The engine runs these stages oversampled since 2026-12-01 (MANUAL "Oversampled distortion"); the reference is the same stage at 32x.

## Production research (S9, S10, S17, S22, S23, S31)

The cross-genre production research of 2026-11-25 to 2026-11-27, kept as written apart from era targets and the new-genre checklist (now in [docs/agents/genre-research.md](../agents/genre-research.md)). Labels as defined in [README.md](README.md) "Evidence labels": [B] a named source, [R] measured or sourced in this project (a practitioner's input included), [I] a judgement or hypothesis of the research; numbers with no source are hand-tuned.

### The five points, answered
| The producer's point | Finding | Label |
|---|---|---|
| 1. "The individual instruments sound somewhat dated and lack the richness and depth of modern electronic music" | True, and for nameable reasons. Every lead, chord, pluck, arp and pad in both trance tracks is one `supersaw` oscillator through one low-pass filter with nothing moving after the note starts; no layers, no modulation, no per-sound dynamics (OTT), no bus. And the mix was shaped toward a target that has 6 dB too little kick-and-sub energy, 3-4.5 dB too much low-mid and 2.5-6 dB too little top for trance of any period | [R] the engine and projects; [R] the catalogue comparison; "that is what he heard" is [I] |
| 2. Trance is extremely layered; one perceived sound can be 5-10 instruments | Confirmed by producers ("it's all about layers, especially with trance"; "you pretty much have to layer everything"), with a counter-voice (one big lead, well treated). Spectre uses one layer per role: in a drop, on average 1.0-2.5 stems are within 6 dB of the loudest at any moment in any band | [B]; [R] |
| 3. The curves come partly from 1950-2010; is Spectre representative of the genre but not of today? | Neither. The `trance` curve is not trance at all (number-one singles tagged electronic). Measured against 4,109 catalogue trance tracks, Spectre's masters are 6-7 dB short in the kick-and-sub band and 2.5-6 dB dark above 6.4 kHz against *every* period from 1995 to 2021; the differences between periods are at most 3.5 dB. The same error, smaller, sits in `hiphop` and `rock` | [R] |
| 4. Can our analysis tell richer from muddier? | Not today: the ears see the mix, not the stems, and nothing measures competition between sounds. It can be measured: the stems are free (the engine renders them), and masking metrics from the mixing literature run in seconds. A prototype is described below. It says Spectre's drops are thin, not muddy | [R] prototype; [B] |
| 5. How does the AI tell technically correct from emotionally compelling? | It can't hear "compelling". What research supports: the strongest responses come from a surprising event in a predictable context, from new or unprepared harmony, sudden changes of texture and dynamics, and the entry of a new voice; exaggerated timing looseness hurts, structured looseness and syncopation help; and the best available model predicts chills only a little better than chance. So: design the surprise deliberately, measure what can be measured, and give the judgement to human ears at fixed points | [B]; the protocol is [I] |

### 1. Layering
**The principle.** What a listener hears as one sound is usually several sources playing the same notes, each supplying something the others lack: weight, body, bite, air, the attack, the width. Classical orchestration does it by doubling (the same line on several instruments, in unison or at the octave), rock by double-tracking and by miking one instrument several ways, hip hop by stacking drum hits and splitting a bass into sub and harmonics, trance by stacking synths. The research on recorded music sees the result from outside: popular music since the 1970s is measurably more inharmonic than orchestral or piano music, and Deruty, Meredith and Lattner (2023) name multitracking and studio layering, many simultaneous tones at close frequencies, as the main reason [B].

**Roles** (the vocabulary used in every genre doc; frequency ranges are typical, the genre EQ maps give the actual ones):
| Role | What it supplies | Typical range | Typical source |
|---|---|---|---|
| sub | weight you feel | 30-90 Hz | a sine, an 808, a bass drum's shell, organ pedal, double bass |
| body | the note's size and warmth | 90-400 Hz | the main oscillator or instrument, low strings, guitar bodies |
| mid bite | what small speakers play; the pitch you follow | 700 Hz-4 kHz | saws, driven layers, bow noise, pick attack, consonants |
| top / air | openness, breath | 8-14 kHz | a thin bright layer, noise, cymbals, bell partials, room |
| transient | where the note starts; how close it feels | the first 5-30 ms, mostly above 1 kHz | a pluck, a click, a second shorter hit, a hammer |
| width | size | above about 200-300 Hz only | a wide double, detuned sides, a different take left and right |
| centre | focus and mono safety | | a narrow or mono layer at pitch |

**Rules that hold across the sources** [B]:
- *Contrast, not copies.* "Successful layering is all about contrast" (Native Instruments). Two layers that do the same job make a clogged midrange, not a bigger sound (MusicRadar). Choose each layer for the thing the first one lacks (NI; van Buuren).
- *One layer owns each role.* Only one layer carries the transient; supporting layers get slower attacks and longer releases (NI). Only the sub lives below about 150 Hz (Cold Rush). "Only use the sounds in the frequency ranges you want them to be active in" (van Buuren, Sound On Sound 2009).
- *Main layer centred, support wide* (NI); wet against dry keeps two layers apart even in one range (Sound On Sound 2004).
- *EQ the stack together,* not each layer in solo (NI); filters shift phase, so layers of one sound are checked summed (Sound On Sound 2022).
- *Glue:* group the layers on a bus and treat them as one instrument: gentle compression (2:1, 2-4 dB), a little saturation, shared reverb and sidechain (Attack Magazine; MusicRadar).
- *Less is more* has its advocates too: one large lead with reverb and delay instead of a stack (Ferry Corsten, MusicRadar 2017). The aim is that every role is filled once, not a layer count.

**Across the genres Spectre makes** (details and EQ maps in each genre doc):
| Genre | How "one sound from several" is done | Label |
|---|---|---|
| Trance | synth stacks per part: sub + rolling bass + upper bass; main supersaw + supporting saws + air layer; kick body + click | [B], [R]: docs/genres/trance/ |
| Hip hop / trap | kick for the hit and 808 for the sustain, kept apart by decay, by a dynamic notch at the kick's fundamental and by ducking (iZotope); an 808 made of a sine plus an octave and added 2nd/3rd harmonics so it reads on small speakers (iZotope); clap layered on the snare a few ms early (the beat-craft notes); doubles and ad-libs around a lead voice (docs/genres/hiphop/README.md) | [B] |
| Pop rock | double-tracked rhythm guitars left and right with different tones or voicings (docs/genres/pop_rock/README.md); a kit heard through close and room microphones at once; bass and kick sharing the low end by register; lead voice with a quieter wide double and harmonies | [B] |
| Lăutar band (joc) | few players, no stacks: the layering is in the band's roles (violin lead, guitar afterbeat, bass, tobă with its cymbal) and in doublings at climaxes (a second violin or cimbalom in thirds or octaves) | [I] from the joc țigănesc research |
| Caroling | the choir itself is the stack: several voices per part, parts spaced by register; bells and organ double the choir at the octave | [I] from the v1 caroling brief |
| Latin pop (bachata, bolero) | requinto lead over second guitar (segunda) and bass; bongó and güira or maracas as one percussion layer in separate bands; a voice with a soft double | [I] from docs/genres/latin_pop/README.md |
| Chamber / orchestral score | orchestral doubling: a line on two timbres in unison or at the octave (glockenspiel or celesta over piano or violins; violas inside, celli below), strings as three layers, highs, mids and lows, spaced by fifths and octaves so they don't crowd (Thinkspace). Here orchestration *is* the mix: carving EQ is the wrong tool (below) | [B] |

**Where Spectre stands** [R] (stems of one 8-12-bar peak section per track, rendered in memory from the session's `project.json`, 1/3-octave bands in 93 ms frames; 2026-11-25):
| Track and section | Sounding stems | Stems within 6 dB of the loudest, mean per time-frequency cell (sub, bass, low-mid, mid, presence, air) | What stands out |
|---|---|---|---|
| 007 First Light, second wave (trance) | 12 | 1.0, 1.0, 1.2, 2.0, 2.5, 2.2 | one sound per role below 400 Hz; eight sources within 10 dB at 400 Hz-2 kHz; pad 70% masked, bass 61%, clap 62% |
| 013 Half of Me, main drop (trance) | 12 | 1.1, 1.0, 1.3, 1.5, 1.3, 1.3 | the lead is alone at 2-6 kHz and owns 92% of its cells: clear, and one-dimensional |
| 009 Here You Are, last chorus (pop rock) | 15 | 1.0, 1.1, 1.5, 1.4, 1.5, 1.6 | the voice is the loudest stem from 150 Hz to 18 kHz; both guitars, bass and kick are 44-66% masked; the organ 98% (inaudible) |
| 011 Din somnul cel de moarte, last hook (hip hop) | 12 | 1.7, 1.1, 1.2, 1.2, 1.0, 1.1 | the snare alone supplies everything above 2 kHz; the 808 is 59% masked by the kick |
| 015 Again, Again, tutti (chamber) | 10 | 1.1, 1.3, 1.7, 1.7, 2.5, 1.2 | the densest low-mid of the five (seven sources within 10 dB at 150-400 Hz); nothing but the glockenspiel above 6 kHz |

Read across: Spectre's arrangements are sparse per band everywhere (1-2.5 sources at a time; the layering sources above describe three to seven per part, though no stems of commercial tracks were measured), and most "air" regions hold a single source or none.

### 2. EQ carving and masking: richer or muddier?
**What mud is.** A sound is *masked* when other sounds in the same band at the same moment are loud enough that the ear no longer resolves it. A mix reads as rich when many sources are each still audible somewhere; it reads as muddy when many sources share a band and none wins, most often in the low mids, where nearly every instrument has energy (boxiness and mud at 200-500 Hz appear for kick, bass, piano, strings, acoustic guitar and room microphones alike in iZotope's EQ cheat sheet) [B]. Low frequencies also use most of a mix's headroom, so low-end clutter is the first EQ target (Mike Senior, Sound On Sound 2008) [B].

**What the research measures** [B]:
- *Masker-to-signal ratio per band.* For each track, compare its energy in each auditory band with the masking threshold produced by the sum of all other tracks (the MPEG psychoacoustic model; bands on the Bark scale); a track's masking value sums the bands where it lies under that threshold. Ronan, Ma, Mc Namara, Gunes and Reiss used it to drive EQ and compression automatically; in their listening test (24 listeners) the raw summed mixes were never rated clearer than the automatically de-masked ones, while human mixes still beat the automatic ones in nearly all cases.
- *Masked-to-unmasked ratio* (Aichinger, Sontacchi and Schneider-Stickler, AES 2011): an instrument's loudness in the mix as a share of its loudness alone. Instruments at 10% or less were "critical": most listeners could not identify them adequately.
- *Partial loudness* (Ma, Reiss and Black, "Partial loudness in multitrack mixing", as cited by Ronan et al.; not read for this brief): the loudness of a track in the presence of the others, from a loudness model. The principled measure, and the heaviest to compute.
- *A caution from the same group.* Hafezi and Reiss (JAES 2015) built an automatic equalizer on a simplified masking measure; it reduced perceived and measured masking and came close to a professional's mix, but they conclude that existing objective measures are poorly suited to quantifying *perceived* masking in music. Numbers find the candidates; ears confirm.
- *EQ is not the only tool, and maybe not the best.* In Wakefield and Dewey's test (AES 138, 2015) of mirrored EQ, spectrum sharing by low-pass and high-pass, and panning, participants preferred the tools that panned the two tracks. Panning does nothing in mono (Houghton, Sound On Sound 2022), so both are needed.

**How producers carve** [B], [R]:
1. *Arrangement first.* Change the notes, the octave or the sound, or make another part less busy; mute what fights (Houghton, Sound On Sound 2022). If something sounds muddy the cause is often the arrangement or the balance, not the frequency content (Thinkspace).
2. *High-pass what doesn't need lows:* a 70 Hz, 12 dB/octave filter on most sources except kick and bass, gentler and higher filters to move others out of their way (Houghton); "the innocent hi-hat samples in packs can contain unwanted low frequencies" (Bjorn Akesson, via EDMProd).
3. *Decide who owns a band, cut the other there.* Build the mix in order of importance and cut each new track where it masks the earlier ones; cuts get more severe as tracks get less important (Senior). Reciprocal EQ: "a smaller boost to the primary sound, and a smaller cut to the secondary one" (Houghton). The trance producer's EQ map [R] is this, written out for a whole genre: for every instrument a high-pass point, a region to cut, a region it owns (docs/genres/trance/).
4. *Carve in time as well as in frequency:* sidechain ducking from the kick; better, a dynamic EQ cut keyed from the competing source, which does "less collateral damage" (Houghton); in hip hop a dynamic notch on the 808 at the kick's fundamental (iZotope); shaping envelopes so onsets don't coincide (Houghton; NI).
5. *Treat the effects as sources:* high-pass and low-pass reverb and delay returns and duck them under their own source (Houghton; Attack Magazine; [R]).
6. *Mid/side:* clear the centre of supporting stereo sources and leave their sides (Houghton; NI).
7. *Where not to carve.* In orchestral and acoustic ensemble music, giving each instrument its own frequency slot "breaks up the natural blend of sections"; EQ should be "gentle and broad"; spacing and balance in the orchestration do the job (Thinkspace). A guide for sampled orchestras allows broad 1-2 dB cuts at 200-500 Hz on section buses and a roll-off under violins around 200 Hz, no more (Beat Kitchen). The genre docs for joc, caroling and chamber score follow this, not the trance map.
8. *"There are no specific frequencies that will always work"* (Senior). Every EQ map in these docs is a starting range, to be confirmed on the actual sounds by the analysis below and by ear.

**What Spectre can and cannot see today** [M: MANUAL, ear.py]. `listen` shows the mix: lanes, a mel spectrogram, five band energies, loudness, onsets, width, warnings; `--phone` checks the top end against the curve. Per-track information is only an RMS envelope (`stems_rms`). Nothing compares stems with each other, so "is the pad audible under the lead", "how many things live at 300 Hz" and "which layer supplies the air" are invisible, and sessions wrote their own helper scripts (`stems.py`, `bands.py`, `peaks.py`) again and again to guess at it.

### A clarity analysis for `listen` (proposal, prototyped)
The engine renders every track separately before summing, so the stems cost nothing extra. Prototype (a throwaway script, 2026-11-25; 14 s for an 8-bar section with 12 tracks on this machine): render one section's stems in memory, add the reverb and delay returns as two more stems, take each stem's power in 28 third-octave bands (31.5 Hz-16 kHz) per 93 ms frame, and print:
1. **Layer census.** Per region (sub 20-60, bass 60-150, low-mid 150-400, mid 400 Hz-2 kHz, presence 2-6 kHz, air 6-18 kHz): the region's share of the mix, and the stems within 10 dB of the loudest stem there. An empty or single-source region is a missing role; five sources within 10 dB in the low-mid is a crowd.
2. **Masked share per stem.** The share of a stem's A-weighted energy lying in time-frequency cells where all other stems together are at least 6 dB above it; and its **own share**, in cells where it leads the others. A simplified, time-resolved masker-to-signal ratio; the 6 dB margin and the A-weighting are hand-tuned [I], and it has no spreading function or tonality term, so it under-reads upward masking. Read with Aichinger's finding: a stem that is over about 90% masked is, in practice, not in the mix.
3. **Occupancy.** Per region, the mean number of stems within 6 dB of the loudest in a cell, weighted by energy: about 1 means one sound at a time, 2-3 a blend, more a wash.
4. **Per-region crest** of the mix (peak over RMS of the 10 ms band envelope): transient definition per band; a low-mid crest that collapses when layers are added is the measurable side of "mud".
Results on five tracks are in the table in section 1. The first lesson was the opposite of the fear: nothing in Spectre's drops is muddy, they are **under-occupied**. The analysis can therefore serve both directions: flag a crowd, and flag an empty role.

What a real version should add [I]: (a) the genre's EQ map as data (per role: high-pass point, cut region, owned region) and a check of each stem against it (energy below its high-pass point, energy in its cut region relative to its owned region), which needs each track to declare a `role`; (b) a proper masking threshold (the MPEG model's spreading function, as in Ronan et al.) once the simple version has been compared with listening verdicts; (c) the stack view: for the layers of one stack, the share each contributes per region, so a layer that adds nothing is visible; (d) a mono fold-down of the same numbers; (e) the low-mid build-up of the *mix* against the genre target (the 97-291 Hz bands of the era table).

What it cannot do: say that a mix is *good*. It can say that the pad cannot be heard, that the bass and the kick are in each other's way, that nobody is supplying air. Whether the result has depth is still a listening judgement (Hafezi and Reiss's caution).


### 4. Correct versus compelling
**What the research says** [B].
- *Expectation is the mechanism.* Meyer (1956) argued that musical emotion arises when an expectation the music has set up is delayed or violated; Huron's ITPRA theory (2006) splits the response in time (imagination and tension before an event; prediction, reaction and appraisal after it) and explains the pleasure of a surprise by contrast: a fast, negative first reaction to the violated expectation, followed by a slower appraisal that it was harmless or beautiful (as summarised in Bannister and Eerola 2018; the books themselves were not re-read for this brief).
- *Surprise needs certainty around it.* Cheung and colleagues (Current Biology 2019) modelled about 80,000 chords in US Billboard pop songs: chords were rated most pleasant when they deviated strongly from expectation in a context of low uncertainty, or when they met expectation in a context of high uncertainty. Not surprise everywhere: one unexpected thing where the listener felt sure, or a sure thing where the listener was lost.
- *Chills follow the same shape.* In a 2024 study of 1,806 chill onsets in 1,019 pieces (IDyOM melodic model), melodic uncertainty fell and surprise rose around the onset of chills: "surprising events" in a context of relatively low surprisal. The same study is the honest measure of how far this goes: a classifier built on those features predicted chills with an AUC of 0.60 (0.5 is chance).
- *What the moments are made of.* Shivers were linked to new or unprepared harmony and to sudden changes of texture and dynamics (Sloboda 1991); to crescendos (Panksepp 1995); to rises in loudness and sharpness and the entry of a new voice or instrument (Grewe et al. 2007); to an expansion of the frequency range and to a solo instrument emerging from its accompaniment (Guhn et al. 2007): all as summarised by Bannister and Eerola (2018), whose own experiment found that cutting the "chills section" out of a piece reduced chills only marginally (N = 24). Some listeners never get chills at all.
- *In dance music the release is the drop, and it is mostly a kept promise.* Solberg and Dibben (2019; 24 listeners, skin conductance): the break routine "sets up, delays, and gratifies expectations"; the strongest response went to the track with a contrasting breakdown, long uplifters with a volume increase and a drum roll ending in a syncopated figure; skin conductance followed amplitude and spectral flux, not RMS loudness. In trance specifically, fans' enjoyment of chord progressions rose with complexity up to a point and then fell (docs/genres/trance/harmony.md).
- *Groove and imperfection.* The belief that small timing imperfections make the groove is not what experiments find. Senn and colleagues (2016; 159 listeners, funk and swing by professional players): fully quantized and original timing were rated equally high; exaggerated deviations were rated worse, experts noticing sooner; the fitted optimum lay between quantized and original. Frühauf and Davies and their colleagues (2013) found quantized versions rated highest; Butterfield (2010) found listeners often could not detect deviations up to 30 ms; Madison found no relation between the size of microtiming and groove, but relations with event density, beat salience and syncopation (all as reviewed by Senn et al.). When timing is loosened by a machine, its *structure* matters: listeners preferred humanizing with long-range-correlated deviations, the kind human players produce, over independent random jitter (Hennig et al. 2011).
- *Low end is part of groove.* In an experiment with dance-music loops, filtering the low frequencies out of the bass line lowered both groove and liking ratings clearly; the measure that tracked the ratings was activity in the 50-100 Hz band (Lustig and Tan 2019). That is the band where Spectre's trance masters are 6-7 dB short (docs/genres/trance/README.md (S9)).
- *Character from the sound itself.* "When a track is too tight, it can sound a little sterile and lifeless": offset the delay times, adjust pre-delays, don't over-tighten (Ferry Corsten, MusicRadar 2017). "Do the unexpected"; a big surprise in the middle of repeated material hits hardest (MusicRadar 2007). Free-running oscillators give every note a different start (Szabo; Perfect Circuit).

**What follows for a producer agent** [I]: the difference between correct and compelling is, as far as research can say, a difference of *planned expectation*, and it can be worked on deliberately.
1. **Build certainty first, then spend one surprise.** Per track, name in the journal the expectation each section sets (the hook's contour, the chord loop, the fill every 8 bars, the place the drop lands) and the one or two places where it will be broken: a note, a chord, a silence, an entry, a missing beat. Sessions 007 (one changed note), 013 (the roll that stops early) and 014 (the crossed-out phrase) did this, and the session notes name those moments as the ones the tracks turn on.
2. **Prefer the documented triggers** when choosing the surprise: unprepared harmony; a sudden change of texture or dynamics in either direction; the entry of a new voice; a widening of the frequency range (the air layer or the sub arriving); a solo line stepping out of its accompaniment.
3. **Don't confuse surprise with randomness.** Random variation everywhere raises uncertainty and lowers the effect of the one event that matters (Cheung). Variation belongs in the supporting layers and the humanizing; the surprise is one decision.
4. **Imperfection by structure, not by jitter.** In machine genres (trance) keep the grid and put the life in the sound: free-running phases, slow drift of detune, filter and pan, round-robin variants, delays offset from the grid, a layer that enters slightly late on purpose. In played genres use consistent placement (a snare that always sits 20 ms late, as in 008), correlated drift across a phrase (Hennig), syncopation and ghost notes, and stay inside what Senn found tolerable: at or below the looseness of a good player, never exaggerated. The engine's `humanize_ms` is independent jitter, the kind listeners liked least.
5. **One ugly thing, taught early.** A deliberate flaw (a dead stroke, a bent note, a clipped word, a filter that opens too far once) reads as character when it returns and means something (014); alone it reads as an error.
6. **Check the plan against the render**: after rendering, verify that the surprise is actually audible (its stem's own share in that bar; the section's loudness or spectral-flux step), because a surprise buried in the mix is only a plan.

**What an AI can and cannot judge, plainly.**
- *Can:* whether a render matches measurable intentions (levels, bands, timing, masking, loudness steps, the genre target, word intelligibility); whether the planned surprise exists in the audio; whether an expectation was set up often enough to be broken (count the repetitions); how predictable a melody is against its own earlier statements (a small n-gram model in the style of IDyOM is feasible).
- *Cannot:* hear. Spectre reads spectrograms and numbers. It has no access to whether a timbre is beautiful, dated or cheap, whether a groove feels good, or whether a moment moves anyone; the best published predictor of chills is barely above chance even with the audio. Its sense of "compelling" is second-hand, from descriptions of music, and it is biased toward what is describable and countable. The project's own record says the same: the ears missed the clap that ruined 007, the static on phones, and the sound-design gap a trance producer heard in seconds.
- *Therefore the owner's ear, and now a professional's, are part of the instrument, not a review at the end.* Proposed protocol: (a) **sound audition before arrangement**: for the two or three sounds a track stands on (kick, bass, lead; snare, guitar; the voice), render 2-3 candidate stacks as 8-bar loops and let the owner choose by ear before the session builds on them: cheap, and it is where 007 went wrong twice; (b) **one mid-session checkpoint** at the first full drop or chorus; (c) verdicts recorded as symptoms with a timestamp ("0:55 thin", "the pad disappears"), never as prescriptions (standing rule 10 already does this for voices); (d) every verdict logged next to the measurements of that version in the lessons log, so that over time the numbers that agree with human ears can be told from those that don't. That log is the only way the "ears" can be calibrated; no amount of analysis replaces it.
- *An audio-capable critic model* (docs/agents/known-limits.md, item 1) could add a weak second opinion on timbre; it is unvalidated here and must not replace (a)-(d).

### 4b. Seams and the through-line (2026-11-26)

Written after the owner's verdict by ear on two tracks. Redline (019, techno): "fine in general with one exception: the transition at 2:08 seems forced and way off" (bar 81: two bars of the acid screaming open, then at the downbeat the kick, clap, ride and hands gone, the acid snapped shut from 3.2 kHz to 500 Hz, static entering, at the same loudness). All Hands (020, psytrance): "The first part is a masterpiece. However the second part seems like a different song. There's nothing holding the two acts together." (the breakdown at bar 153 brings a glockenspiel stating a carol and a new lead that turns the carol's notes into a new riff; none of it was heard before). Two failures of form, both invisible to the section-by-section ears. What the research says, and what is now measured (`listen --seams`, `listen --coherence`, docs/MANUAL.md "Seams and coherence").

**What makes a boundary feel natural or forced.**
- *Listeners hear a boundary where several features change at once; the more coincide, the stronger the boundary* [B]. Lerdahl & Jackendoff's grouping preference rules place boundaries at changes of register, dynamics, articulation and note length and make them stronger when changes coincide (GTTM, 1983; tested by Deliège 1987 and Clarke & Krumhansl 1990). In popular music, listeners segmenting real recordings named harmonic progression, rhythm changes, timbre changes and tempo changes as their main cues, and a timbre-change rule plus the onset rule fitted their boundaries best (Bruderer, McKinney & Kohlrausch 2006, 2009, 2010); perceived boundaries fall on peaks of audio novelty curves (Smith, Chuan & Chew 2014). So the *size* of a seam is how many independent dimensions step at once, which is how `--seams` counts it (in families, because a hat entering moves balance, brightness and timbre together and is still one event) [I for the grouping].
- *A large boundary is not a forced one: what makes it feel forced is that nothing prepared it* [B + I]. Expectation theory (Huron, *Sweet Anticipation*, 2006, the ITPRA model) separates the surprise of an event from its preparation: a change the listener was led to anticipate is rewarded when it comes (the "prediction" response), an unanticipated one is felt first as a startle, then judged; a well-prepared contrast is the classic way to have both. The EDM "break routine" (breakdown, build-up, drop) is exactly this: the build announces the drop over 8-32 bars with risers, rolls, filter and level moves, and the drop's sudden change is the most intensely felt moment in the genre because it was prepared (Solberg 2014, Dancecult; Solberg & Dibben 2019, Music Perception: skin conductance peaks at the drop of a break routine). DJ-oriented forms add or take away one element at a time on 8-, 16- and 32-bar phrase boundaries, so that the music is always "the same track, one layer different" (Butler, *Unlocking the Groove*, 2006; Snoman, *The Dance Music Manual*); a hard cut is used but signalled (a fill, a crash, a stop on the last beat) and nearly always lands on a familiar state (the drop after the break), not on new ground.
- *The ways a seam is prepared*, each now measured or read from the project: a ramp toward the new state in the bars before (filter, level, density, the hats thinning, a riser) [B, practice]; an element of the next section entering early (foreshadowing) or one of the old section carried across (an overlapping tail, a pad that stays) [B, practice; Bregman 1990: a sound that continues across a change keeps the listener's stream, so the change is heard as happening *to* the music rather than as a different recording]; landing on a state heard before (a return); a signal on the line (fill, crash, impact, downlifter, a beat of silence).
- *Two seam shapes read at once, whatever their size* [I, from the calibration below]: the **drop-out and drop-in** (level, low end, pulse and density moving the same way: the subtraction and addition grammar of every arrangement) and **layering** (most of the bed kept, things entering or leaving over it). The shape that needs preparation is the **swap**: the content changes while the energy stays, so the ear gets a new piece at the same level. A swap that comes right after the old section moved *away* from where the new one lands (Redline's squeal opening up, then the pressure shut) breaks a promise rather than keeping or deferring one; a carried sound whose filter jumps two octaves in one step breaks its stream (Bregman).
- *A deliberate hard cut is legitimate* [B]: Huron's "contrastive valence" (a negative startle followed by a positive appraisal) is how a well-placed cut thrills. It has to be a decision the track is built around (named in the journal, marked `"seam": "cut"`), not the by-product of two sections written separately.

**What makes a track feel like one piece or two songs.**
- *Unity comes from recurring material, transformed rather than replaced* [B]. The composition-teaching tradition locates coherence in motives that return varied (Schoenberg's "developing variation", *Fundamentals of Musical Composition*, 1967; Réti, *The Thematic Process in Music*, 1951); repetition with variation is what makes music sound intentional to listeners (Margulis, *On Repeat*, 2014). EDM keeps one riff, one sound world and one key through a whole extended mix and builds its second wave by re-voicing and intensifying the first (Butler 2006; Garcia 2005).
- *Listeners do not track large-scale plans, they track recognisable material* [B]. Re-ordering the sections of Mozart's K. 550 did not change listeners' preference or interest (Karno & Konečni 1992, Music Perception 10: 63-72; similar results in Tillmann & Bigand 1996), and listeners barely noticed whether a piece ended in its home key (Cook 1987). So the through-line has to be audible as *something that comes back*: a motif (in any instrument, transposed, at half speed), a sound that stays, a texture that returns. A shared key and a shared kick are not enough: All Hands keeps both (pitch profile 0.98 across its act break) and still splits.
- *New material in a second act is fine when it is foreshadowed or grows out of the first* [B + I]: a fragment of the coming theme heard earlier (the "pre-echo" of film scoring and of trance breakdowns that quote the drop's hook on a pad), or the old motif carried into the new section and transformed there. All Hands' act 2 does neither: its lead and glockenspiel appear for the first time at 60% of the track, with material none of act 1 played, and the act-1 riffs are reduced to the bass.
- *Measurable correlates* [B]: section-level self-similarity matrices and the checkerboard novelty kernel (Foote 2000; Paulus, Müller & Klapuri 2010; Müller, *Fundamentals of Music Processing*, 2015, ch. 4; Nieto et al. 2020, TISMIR) find where a recording breaks into blocks. Spectre has something the audio-only literature lacks: the exact notes of every track, so motif recurrence is counted from the project's events (transposition- and rhythm-free 4-note cells, so the half-speed or re-voiced statement of a riff still counts) instead of being estimated from audio chroma.

**What is built (engine/seams.py, analysis only; renders unchanged).**
- `listen --seams`: per boundary, ten dimensions (level, low end, band balance, brightness, kick pulse, onset density, groove, timbre, harmony, width) between the last two bars before and the first two after, in audible steps [H: 3 dB level, 5 dB low end, 2.5 dB balance, 0.4 octave brightness, 4 dB pulse, x1.74 density, 0.25 groove, 3x the track's own 2-bar timbre spread, 0.15 chroma, 4 dB width; loudness JNDs are about 1 dB, these are deliberately "clearly audible" steps]; the jumps of carried sounds' automated filters and gains; preparation (audio pre-movement 0.4, stems kept 0.2, return 0.25, declared devices 0.15, minus moves away from the landing) [I]; the gesture; a flag for broad, unprepared swaps.
- `listen --coherence`: motif, pitch, palette and timbre matrices per section pair, the motivic split, the share of the second block's cells heard in the first, the stems heard only in the second block; a flag for two songs.
- **Calibration** [R, 2026-11-26, the owner's ear as ground truth]: seams on Redline v025 (29 seams), All Hands v030 (24), The Tide Doesn't Stop (published, 15), Captive (published, 19), A Beat Early (published, 22) and First Light (published v044, re-rendered for its stems, 13). Flagged: Redline bar 81 only (score 8.5, 3 families including the acid's two jumps, prepared 0.19). The only swap of similar breadth in the liked tracks, First Light's breakdown into its third build (bar 193), is prepared 0.33 (0.43 in the remix's mix); the line sits at 0.3 between them, so it is a thin margin on one case. Redline's slam at bar 97 (after the 16-bar pressure with the roll; the owner did not object) reads as a prepared return (prep 0.38, return 0.60). The drop-outs into breakdowns in every liked trance and psytrance track are as large as bar 81 (scores 9-12) and are not flagged because they are coherent drop-outs. Coherence: All Hands splits before bdHuddle, 19% of the second block's cells heard before (acid 14%, fm 20%, lead, glockenspiel and chat 0%; only the bass, 100%, carries), flagged; the liked tracks' weakest splits share 61-97% (Captive 61%, A Beat Early 63%, First Light 69%, The Tide 97%), Redline 49% (its B♭ turn), none flagged. Six tracks are a small calibration set: thresholds are hand-tuned and should be revisited with each verdict the owner gives (a flag he disagrees with, or a seam he dislikes that passes).
- **Recalibration 2026-11-27** [R + H; the owner's ear on Redline v041: "the transition at 4:16 feels forced and unnatural"]. Bar 161: a two-bar strip, a one-beat brake (tape stop) and a one-beat breath, then every pitched part a semitone up (A to B♭) against a kick on A. The check scored it 4.5, 1 family, layering, prep 0.93, not flagged, for three reasons, each now changed. (1) *Harmony from audio chroma*: a distorted, noisy, kick-on-A mix flattens chroma (0.04 of a step for a whole-band semitone move); the harmony step now comes from the render's notes (pitch-class profiles, four bars a side so a looping progression does not read as a change, each note weighted by its stem's audible level), chroma only without notes. (2) *A signal counted as preparation, sounding alike as a return*: Huron's prediction response needs the *content* anticipated, and a device keeps the meaning the track taught it (Redline's brakes had come home six times before 161); on new harmonic ground (40% or more of the pitch weight on pitch classes not used before: a distant key) a brake, cut, silence or fill no longer counts and audio similarity is no return; what counts is the new notes' own preparation: foreshadowed (heard in the four bars before) and led by a carried voice (Bregman: the change heard happening *to* a stream; the composition-teaching pivot and the common-tone modulation do the same). (3) *Gestures stacked across 2-3 bars*: boundary strength grows with coinciding cues (GTTM; Bruderer et al.), so a strip, a brake or stop, an unprepared key change and a drop-in within two bars of a line are counted together as abruptness [I], and a brake (a pitch dive) onto a new key costs preparation outright (a restart a semitone up after a varispeed dive is the sound of a tape at the wrong speed) [I, from the verdict]. Result [R]: v041 bar 161 prep 0.07, flagged (stack strip@159, brake@161, key@161, drop-in@161; new notes prepared 0.16). v043's gradual turn (B♭ accents from 157, the acid alone on B♭ at 159, the riff's pickup at 160, a kick stop and riser, no brake): 159 reads as a key change prepared 0.61 (led 0.88) into a 2-bar section, 161 no harmony step, no flag. The same turn in v025, v030 and v037 (no tape stop; the owner heard v030 and v037 without objecting to it) reads unprepared (0.12) but passes at prep 0.38-0.41: an unprepared distant key change alone is not flagged. No flag changed elsewhere: v025 bar 81 still flagged; All Hands v045, 016, 017, 018, 007 and 008 (re-rendered from their projects for notes and stems) no flags. Moved but unflagged: with the notes the harmony family steps at most seams (chord changes, a bass entering), which narrows the margin for future swaps; key-change thresholds (40%, 16 bars, prepared 0.5) rest on one verdict and two liked counter-examples (A Beat Early's bar 29 at 27%, Captive's bar 17 at 25%).
- **Onset density recalibrated 2026-12-02** [R + H; retro 030 pass 2, gap G5]: the density dimension came from librosa's onset picker, which normalises by the loudest onset of the whole track, so a dense full-band chorus (030 v084: distorted chords over kick, snare and ride in eighths, 11-12 performed onsets per bar) read 0-1 per bar and chorus 2 > bridge A read as a swap instead of a drop-out. Density now comes from the render's notes (performed onsets merged within 40 ms, weighted by their stem's audible level as the harmony reading is) and, without notes, from an audio picker normalised over 3 s (95th percentile, floor 0.2 of the track's 99th, delta 0.2; against the performed onsets of six renders the mean per-section error fell from x1.55 to x1.17). On this set's masters and metas (Redline v025, v041, v043, All Hands v030, v045, The Tide v030, Captive v027, A Beat Early v024) the flags are unchanged: Redline bar 81 (v025) and bar 161 (v041), nothing else. On 030 v084 chorus 2 > bridge A reads a drop-out (prep 0.22, not flagged without its cut mark) and verse 1b > pre 1 is newly flagged (a swap at +2.6 dB: six stems in, two out, density level; the old counter read it a drop-in because it under-counted the verse). First Light was not re-measured (its render is not in the workspace). [H]: the 40 ms merge, the audibility ramp and the audio picker's numbers.
- **Limits.** The ears do not hear phrasing (a seam off the 8-bar grid), the meaning of a quote, or whether a transformation is recognisable by ear (a 4-note cell can recur in an unrelated line; a recognisable transformation by rhythm alone is missed). Without the render's stems and events (a published MP3 with only a project.json) the carry and motif measures are missing and the checks rest on the audio, harmony and new-ground detection included (chroma; 007 and 008's published MP3s each show one flag that their renders with stems do not, bars 129 and 73).

**For the arranging steps** (Form, Parts, Detail) [I]: name the through-line before arranging (what carries from the first section to the last, and how each new idea is foreshadowed or grown from it); plan each seam's preparation (ramp, early entry, carried sound, return, signal) or name it a deliberate cut; run both checks after the arrangement and before the master; fix or justify every flag in the journal.

### 4c. Tension, events and repetition (2026-11-26)

Written after the owner's verdict by ear on the two revisions. Redline (019, v030): "There is a continuous ringing sound through most of it that is a bit too loud. The song is mostly the same from start to finish. There are no quick freeze moments and no highlighting elements." All Hands (020, v035): "There are some quick freeze moments but they could be more fast paced and with some transition. In previous trance songs the respiro moments (breakdowns) are dull, while in real songs they are used for tension build-up. The second act still doesn't quite hold together with the first, and it has a lot of repetition of the same loop (also in previous songs: some loops go way too long before breaking or releasing the tension)." Four things the seams and the through-line (4b) do not see: the shape of tension inside a section, the moments inside a groove, how long a loop runs unchanged, and a sound that rings over the whole track. What the research says, and what is now measured (`listen --tension --events --loops --ring`, docs/MANUAL.md "Tension, events, loops and ringing").

**(a) Musical tension, and what a breakdown is for.**
- *Tension can be modelled from a few features, and two of them dominate* [B]. Farbood (2012, Music Perception 29: 387-428) had listeners trace felt tension continuously and fitted a parametric model on harmony, melodic expectation, pitch height, onset frequency (tempo and note density), loudness, and their trends; loudness and onset frequency carried most of the response, pitch height and harmony less, and listeners responded to the *direction* of change (a rising feature raises tension) with a lag and a decaying memory. Tonal tension proper (the distance of a chord from the tonic, dissonance, unresolved melodic attraction) is Lerdahl's model (*Tonal Pitch Space*, 2001; Lerdahl & Krumhansl 2007, Music Perception 24: 329-366), which predicted listeners' tension ratings in classical excerpts well. Huron (*Sweet Anticipation*, 2006) places tension *before* an expected event: the ITPRA "tension response" rises as the outcome nears, and a prepared outcome is felt more strongly (the contrastive valence of 4).
- *In EDM the breakdown and build-up are the tension machine* [B]. Solberg (2014, Dancecult 6(1): 61-82) analysed build-ups and drops and listeners' reports of intense moments: the build-up raises tension by an "uplifter" (rising pitch of a riser or sweep, a noise swell), a high-pass or low-pass filter opening, the kick and bass removed (then returned at the drop), a drum roll that accelerates (quarters to eighths to sixteenths and faster), rising loudness and density, more reverb, sometimes a short gap of silence before the drop; the drop releases it. Solberg & Dibben (2019, Music Perception 36: 371-389) found the strongest physiological response (skin conductance) where the break routine set up, delayed and gratified the drop, and it followed amplitude and spectral flux. Butler (*Unlocking the Groove*, 2006) describes the breakdown as the place where the groove is withdrawn so that its return is felt; the build is directional, a ramp, not a plateau.
- *So a respiro is quiet in level but rising in tension* [B + I]. What rises in a working breakdown: pitch (a riser, a rising line, a filter opening), noise (swells, white-noise sweeps), density (a roll accelerating, the arpeggio doubling), harmony held unresolved (a suspension, a dominant pedal, a chord that waits for the drop), pads or chords swelling, a voice arriving, the room growing. A *dull* respiro is a level drop with nothing rising inside it: the same pad and the same arpeggio for 16-48 bars, then a short riser in the last bars. That is what the owner heard in the earlier trance tracks.

**(b) Events: the moments inside a groove.**
- *Dance music changes on phrase lines and decorates inside them* [B, practice]. Butler (2006) finds layers entering and leaving on 8-, 16- and 32-bar boundaries, and the ends of phrases marked by fills, stops, cymbals and drop-outs of a beat or a bar. Production manuals give the working rate: a small change every 4-8 bars and a larger one every 8-16 (Snoman, *The Dance Music Manual*), "ear candy" (one-shots, FX throws, reverse cymbals, stutters, vocal tags) to keep a long loop alive. Exact rates by genre are not measured in the literature found; the norms below are hand-tuned on the owner's verdicts [I].
- *The quick freeze* [B + practice]. A stop of one beat to a bar (everything, or the kick alone) is the smallest drop-out: it withdraws the groove for a moment so the downbeat after it lands as a small drop (Butler's account of withdrawal and return; Solberg's gap before the drop). It works when it is *approached*: a reverse cymbal or riser rising into it, a filter dip in the bar before, a roll or fill, a vocal tag or a hit that fills the hole; a bare stop reads as a glitch. Huron's account again: the preparation makes the outcome felt as intended.
- *Which events count* [I]: the ones the loop did not predict. An event is a beat that departs from what the four bars before taught the listener to expect there (expectation as learned from the immediately preceding context: Huron 2006, the "dynamic" expectations; Pearce's IDyOM short-term model formalises the same idea for melody).

**(c) Repetition: how long before it is monotony.**
- *Repetition is the medium, not the problem* [B]. Margulis (*On Repeat*, 2014) shows repetition is central to how music is heard as music: listeners rated pieces as more enjoyable, more interesting and more likely to be by a human when repetition was added (Margulis 2013, Empirical Studies of the Arts). EDM is built on it; Garcia (2005, Music Theory Online 11(4)) describes repetition there as a process of pleasure, kept alive by small changes in the loop.
- *But pleasure follows an inverted U* [B]: liking rises with familiarity and complexity up to a point and then falls (Berlyne 1971; reviewed by Chmiel & Schubert 2017, Psychology of Music, who found most studies support the inverted U); with focused listening, liking for a repeated piece first rose and then fell (Szpunar, Schellenberg & Pliner 2004). Hypnotic repetition works when something small keeps moving (a filter, a note, an accent, a fill on the phrase line); it becomes monotony when nothing the ear can follow changes for longer than a phrase or two.
- *Practice* [B, practice]: a variation every 4-8 bars and a change every 8-16 in dance music; DJ intros and outros run longer by design (mixing tools). The owner's own norm (2026-11-26): loops in the earlier trance tracks "go way too long before breaking or releasing the tension".

**(d) Ringing.**
- *A steady tone in the mix is heard as a separate, irritating object* [B]. Prominent discrete tones are judged by how far they stand above the noise around them: the ECMA-74 / ISO 7779 criteria call a tone prominent when its tone-to-noise ratio exceeds about 8 dB above 1 kHz (more at low frequencies) or its prominence ratio over the neighbouring critical bands about 9 dB; the ear is most sensitive between about 1 and 5 kHz (ISO 226 equal-loudness contours), so a tone there is the loudest-sounding part of its band. Rapidly repeated strikes at one pitch fuse into one continuous percept (auditory streaming; Bregman 1990), so a short pitched percussion hit played many times per bar at one tuning becomes a held whistle. Mixing practice treats such resonances by tuning, voicing and narrow cuts (Izhaki, *Mixing Audio*, 2008, on resonances).
- *Found in Redline v030* [R]: the open bongo, tuned to E5 (659.26 Hz), struck 14 times per two bars from bar 25 to bar 208 and silent in the pressure and the B♭ turn (retuned); 11.6 dB over its third-octave neighbourhood (median), carrying most of its band, in 21 of the track's 28 eight-bar blocks; the window render of the stems names the bongo (+1.9 dB against the mix at that frequency: the bongo owns it). The revising producer found the same with a scratch script.

**What is built (engine/tension.py, analysis only; renders unchanged).**
- `listen --tension`: tension per bar = 0.30 loudness + 0.20 pitch (the top of the notes and the audio's brightness) + 0.25 onset frequency (the render's notes and the audio's onsets) + 0.10 harmony (the bar's chroma against the track's home profile) + 0.15 noise sweep (the noisy 3-11 kHz level), each standardized over the track and clipped at ±3 [B for the features and the dominance of loudness and onsets (Farbood); H for the weights]. Every respiro (four bars or more with the kick out, inside the track) and every section named like a build: `rise` (the last four bars over the lowest point), `climb` (the bars from the last one in the bottom quarter of its range to the end), slope, the step into the drop. Flag (DJ genres) [I]: rise under 0.6, or the last eight bars falling, or a respiro of 12 bars or more that climbs over less than 40% of its bars.
- `listen --events`: each beat against the median of the same beat in the four bars before (24 mel bands; the mean of the six largest band departures); 6 dB or more is an event; six beats or less a highlight (freeze, kick stop, fill, hit, rise or dip), longer a change; freezes and kick stops read for their approach (riser, filter dip, fill or roll, swell) or `bare` [I]. Flags: more than 32 bars without a highlight, more than 16 without any event, a DJ track without a freeze or kick stop, any bare freeze [I, calibrated below].
- `listen --loops`: runs of bars where no beat departs 4 dB from the learned beat and the bar stays within 4 dB of the bar eight earlier; flag runs over 12 bars in DJ genres and over 8 in song genres (DJ intros and outros reported, not flagged) [H: the practice rate of a change every 8-16 bars, and the calibration].
- `listen --ring`: a 0.74 s spectrum on a 48-per-octave grid, each bin against the median of ±1/6 octave; flag a tone at or above 150 Hz that stands out by 8 dB or more [S: ECMA-74's ~8-9 dB] in half the sounding frames, carries at least as much as the rest of its third-octave band less 3 dB, in a third of the 8-bar blocks or more [I]; named by a 4-bar window render of the stems and by the notes and tunings on it.
- **Coherence recalibrated** (4b): the owner rejected All Hands v035 as still two acts at 53% of act 2's cells heard in act 1 (best-match motif 0.37). The flag is now under 58% shared *and* best-match motif under 0.45 (was 35% and 0.35): v035 flagged; Redline 49% with best-match 0.53 (heard as one piece, not flagged); the liked tracks 61-97% (not flagged). Honest note: v035's weakest split is now before cliff1 (bar 80), not at the act break the owner hears (bar 153), where 100% of act 2's cells were heard in act 1 and no pitched stem is new. What still separates the acts is not in the motifs or the palette; the measurable candidates are the 47-bar respiro between them (the longest stretch of the track without the groove) and act 2's 16-21-bar loops. A 58% line on 61% for Captive is a thin margin.
- **Calibration** [R, 2026-11-26]: Redline v030 flags the ring (659.5 Hz, the bongo), no event for 127 bars (98-224), 128 without a highlight (0.36 highlights per 16 bars), no freeze or kick stop, six loop runs of 13-23 bars (43% of the bars), and the pressure (81-96) as a dull respiro (it climbs over its last 5 of 16 bars). All Hands v035 flags seven loop runs of 16-21 bars (drive1, and every drop: drop1, drop2, drop3; 45% of the bars), 59 bars without a highlight (20-78) and 45 without any event (20-64), a bare kick stop (bar 136), the coherence split; its three respiros rise (1.6, 1.3 and 1.75; the 47-bar act break climbs over 40 bars, at only 0.22 per 8 bars), so its breakdowns are not flagged. The liked tracks: A Beat Early (018) and Anyway (008) pass every check; The Tide Doesn't Stop (016) flags both its lift and its breakdown (12-bar wait at the bottom of a 40-bar respiro), runs of 80 and 63 bars and no freeze; First Light (007) flags build1 and its second breakdown, loops of 40 and 29 bars (the intro and the dark), 71 bars without an event, a bare freeze; Half of Me (013, audio only) a flat first build, a bare freeze, 66 bars without a highlight; Captive (017) two dull builds, 54 bars without a highlight and no freeze (its drops vary every bar, so its moments merge into long changes: see Limits). These agree with the owner's later verdict on the earlier trance tracks ("dull respiros", "loops way too long") and are candidates for remixes (docs/ORCHESTRATION.md queue). No ring flagged anywhere but Redline.
- **Limits.** The tension weights are a hand-set reading of Farbood's model on electronic music, not a fitted one; the events detector hears spectral departures, not meaning (a changed note at the same loudness and timbre is not an event; a busy dubstep drop merges its moments into long "changes"); loop runs hear the sound, so a slow filter ramp under a repeating pattern counts as variation after eight bars; a published MP3 without the render's events falls back on the audio for the kick and the notes. All thresholds should move with each new verdict of the owner.

**For the arranging steps** (Form, Parts, Detail) [I]: plan the events (a highlight every 8-16 bars inside a groove, a freeze approached by a transition, ear candy that belongs to the track's sounds), build every respiro as a rising tension curve into the drop, vary the loop every 4-8 bars and change it every 8-16, and run `--tension --events --loops --ring` with the seams and coherence checks before the master, fixing or justifying each flag.


### 4d. Intonation (2026-12-02, 030 retro G14)

Track 030's hook guitar was hand-offset 3 cents flat because it sounded sharp, and its violas sat audibly off on two notes; no ear read pitch. What the research gives:
- *Reading the pitch* [B]. YIN (de Cheveigné & Kawahara 2002, JASA 111(4): 1917-1930): the cumulative-mean-normalised difference function, its first dip under a threshold, refined by interpolation. `engine/intonation.py` refines the period on the m-th dip of the raw difference function, which reads a sine within 0.1 cent (librosa.yin, which interpolates the first dip of the normalised function, reads 2-15 cents sharp on sines; tools/test_intonation.py).
- *Which pitch a changing note has* [B]. The pitch listeners match to a vibrato tone is its mean frequency (Brown & Vaughn 1996, JASA 100(3): 1728-1735). For tones whose frequency glides, the overall pitch is a weighted average of the short-term pitch, with less weight where the frequency changes fast (Gockel, Moore & Carlyon 2001, JASA 109(2): 701-712). Hence `heard`, the energy-weighted mean over the note, beside the attack and settled readings. No listening study was found on which part of a plucked string's note (its sharp start, its settled decay) sets its perceived pitch; string tension modulation makes a plucked note start sharp and fall as it decays (J. O. Smith, *Physical Audio Signal Processing*, "Tension Modulation").
- *How much is audible* [B]. The frequency difference limen for pure tones of 0.5-2 kHz is about 0.2%, about 3.5 cents (Wier, Jesteadt & Green 1977, JASA 61(1): 178-184); trained musicians reach the best thresholds, non-musicians' were several times larger (Micheyl et al. 2006, Hearing Research 219: 36-47). Printed as `JND_CENTS` = 3.5, a reference line, not a limit.
- *How much scatter a section tolerates* [B, secondhand]. In unison choir sound listeners preferred no pitch scatter and tolerated up to about 14 cents standard deviation (Ternström 1993, J. Voice 7(2): 129-135, as cited in Frontiers in Psychology 2023, doi 10.3389/fpsyg.2023.1220904; the original not read). Printed as `SCATTER_CENTS` = 14.
- *Hand-tuned* [H]: the attack window (0.1 s) and the settled start (0.2 s), from the gap's brief; the tail, a note's last 0.25 s; two notes compared when they sound together for 0.2 s or more; a note overlapped by its own track for over 30 ms is a chord note; frames more than 35 dB under the note's loudest, or with a YIN dip over 0.3 (no clear period), are not read; `heard` leaves out frames more than 50 cents off the written note.
- *The bank's corrections* (G12, G13). `tools/librarian.py tuning` reads each sample as a note of it is heard: the energy-weighted mean of its YIN track from the onset to 0.5 s (plucked, struck) or 1.0 s (held sections) [H: the note lengths 030 played, 0.24-1.23 s, 10-90% over its pitched tracks], after Brown & Vaughn and Gockel et al. above. Measured on the samples (this YIN): Emily's mf plucks read +2 to +22 cents over their first quarter second and +6 to +19 over their first half, against -6 to +7 over 0.4-1.4 s; the VSCO viola D3 sustain +2.7 at 0.05-0.1 s, -5.9 at 0.2-0.3, -4.8 at 0.3-0.6, -0.5 after 0.6. A fixed correction per sample cannot hold both a pluck's start and its tail in tune: from the half-second mean, Emily's 0.25 s notes read +0.9 to +2.6 and its 1 s notes -0.6 to -2.6 heard (their tails 2-7 cents flat). Where YIN and the FFT peak of the lowest partial disagree, the sample is left alone (YIN reads the period of the whole waveform, and the Headroom piano's lowest strings, with stretched partials, read 30-50 cents sharp of their fundamental by it): since 2026-12-02 on a plucked or struck sample by more than 20 cents [H] where its pitch has settled (the curve's settled window), on a held definition or a sample with no settled stretch by more than 30 [H] over the reading window. Measured settled gaps: at most 13.3 cents on every Growlybass, Meatbass, Shinyguitar and Emily sample (5.6 on Emily), 29.5-50.5 on the piano's A0-C1, 17.9-30.1 on its D#1, under 5.4 from F#1; 20 is the plucked samples' largest plus two limens. Until then the window rule held for every sample, and a pluck's fast glide set it off: over the window YIN follows the glide while an FFT smears it (Growlybass's fortissimo C3, +40 by full-band YIN against its lowest partial's +6, was left alone and played +16 cents heard as a 0.24 s note).
- *The dominance band* [B] (2026-12-02). A stiff string's partials are stretched, f_n = n f sqrt(1 + B n²) (Fletcher 1964, JASA 36(1): 203-209), and YIN, which finds the period of the whole waveform, reads a bright pluck whose strongest partials lie high by those partials: Growlybass's fortissimo C3 (its h20-h24 within 10 dB of the strongest, at +45 to +60 cents) read 15-45 cents sharp of every one of its lowest six partials. The pitch of a complex tone is set by its lowest partials: the dominant region lies within the lowest six harmonics for F0 of 100-400 Hz (Moore, Glasberg & Peters 1985, JASA 77(5): 1853-1860); inharmonic piano tones are heard higher than their fundamental, but by far less than their upper partials' stretch (Jaatinen & Pätynen 2022). So the ear and the librarian read YIN on the signal low-passed between the 6th and 7th harmonic of the written note [R], at no less than 650 Hz [H: the band Moore et al. found dominant at their lowest F0, kept for lower notes], an 8th-order Butterworth run forward and back (no time shift) [H]: a synthetic stiff string with B = 1.1e-4 reads +1.3 to +1.6 cents where the full band read +45.5. Over a note's first 0.1 s a frame reads only where YIN's dip is under 0.1, YIN's own absolute threshold (de Cheveigné & Kawahara above) [R]: there the pick's broadband transient overlaps the string (Growlybass's fortissimo C3: frames over its first 35 ms have an aperiodic share of 0.2-0.3 and read +50 to +177 cents; after them, under 0.1, +45 falling to +8, a glide every partial shows).
- *The drift curves* (2026-12-02, after 030: the owner heard its clean guitar untuned all song). A fixed correction per sample leaves the start sharp or the tail flat, so `tuning` stores each sample's pitch curve and the player follows it (docs/MANUAL.md "Measured corrections"). Threshold: a curve is stored only where it leaves the sample's mean by more than half the difference limen (1.75 cents, Wier et al. above), so two corrected notes sit within one limen of each other. Smoothing (since 2026-12-02): a local linear fit (locally weighted regression, Cleveland 1979, JASA 74(368): 829-836) under a Gaussian of sigma = 1.1 t², 4-80 ms [H in its constants]: away from the curve's ends a symmetric kernel's local linear fit equals its weighted mean, so from 0.27 s on its -3 dB point is 1.66 Hz and vibrato at its measured rates, 4.5-7 Hz (Prame 1994, [S55]), passes at 8% (4.5 Hz) to under 1%, while a pluck's glide (tension modulation, Smith above: a time constant of 0.1-0.5 s on most of these samples, 13-20 ms over a forte bass pluck's first 60 ms) is followed. Near the onset a weighted mean is biased toward the slower part of a convex glide, by about (sigma/tau)²/2 of the excess: the earlier sigma = 0.3 t from 10 ms read Growlybass's fortissimo C3 about 5 cents high at 60 ms. The first 0.1 s is read with the shortest frame YIN can use (2.2 periods of the lowest pitch searched) every 2 ms, and the curve holds its first reading back to the onset (a period cannot be read from less than two of them). As 0.24 s notes Growlybass's fast-gliding forte C3 and C2 plucks then read within 2.1 cents heard and 5.6 over their first 40 ms (before: -8.1 to +2.0 heard, -10.3 to +12.5 over the first 40 ms); the bound on the first 40 ms is 7 cents, two limens [H] (limens rise as a tone shortens under 100-200 ms: Moore 1973, JASA 54(3): 610-619, so it errs tight). Verified by partials, not by YIN alone: Growlybass's E1 ff plucks (+60 to +75 by the old reading) are +80 on every harmonic at 0-0.12 s, +50 at 0.2-0.4 s, +37 at 0.4-0.8 s, +25 at 1-2 s, a real glide of the string, so the 60-cent cap now applies to the settled pitch; its A2 and C3 soft plucks start -30 to -60 on every harmonic and settle near -4. The curve's end, its outlier rule and the settled window are hand-tuned [H]. Since 2026-12-02 the player resamples each sample along its curve into a cached copy (a sample's pitch is its playback rate: running it 2^(c/1200) faster at its time t raises it by c cents there), instead of a pitch envelope: sfizz's flex envelope runs in the note's time, not the sample's, and jumps past its sustain point on a note-off (FlexEnvelope.cpp, sfizz 1.2.3), so a note played an octave from its sample's key read 6-7.5 cents flat on a test glide and a release rang 3.6 cents off; the copy reads within 1.75 cents in both (tools/test_bank.py). Resampler: a Kaiser-windowed sinc (32 taps, beta 8, stopband under -80 dB) [H in its constants].
- *Where the ear reads* (2026-12-02). A linear filter does not change a periodic signal's period, but YIN reads the period of the waveform, and where two voices overlap (a release ringing under the next note, same pitch or not) the waveform's shape changes as one decays and the other starts; a filter that weights the partials differently (030's bass: shelves and peaks lifting the fundamental, narrow notches on the 4th harmonics of B2 and E2) changes how far the dip of the difference function moves. Measured: an exactly in-tune synthetic line on 030's bass eighths (12 harmonics, each release decaying with a 30 ms time constant) read 1 of 494 notes more than 3 cents off dry, 72 through the track's static EQ and 183 through those and the instrument's; the same notes 1.5 s apart read none either way. So `engine/intonation.py` reads each track's instrument output before its inserts: 030's bass then read 26 of 494 notes over 3 cents, against 118 of 478 after the inserts. The 26: B2 12 of 54 (one of its four forte round robins, read alone as a 0.24 s note from its corrected copy, reads +3.3: its first 40 ms read +18 cents, an attack faster than the curve's 10 ms smoothing at the onset follows); B1 and C#2 9 of 138 (two of their samples read +3.1 and +3.3 alone); D#2 and E2 5 of 142 and A2 none of 160 (their samples read within 1.5 cents alone; the five follow a note whose release and release-triggered sample still ring: on a slice of the line, shortening the release and leaving out the release samples took the notes over 3 cents from 9 of 182 to 1). Tried and left: cancelling the previous note by a comb at its period before reading (an in-tune synthetic line with a 0.12 s release: 30 notes over 3 cents to 4; 030's real bass: 26 to 33, the comb being a filter too) and whitening the note first (LPC: the synthetic lines read in tune, the real bass worse). What the 26 were (2026-12-02, later): the B2 notes were the onset bias of the old smoothing and the first 40 ms of that round robin (now the local linear fit and the dominance band: heard -0.3 to -2.1, first 40 ms within 5.6); the rest were the release-triggered samples, which the librarian did not read (attack-triggered only). Growlybass's, where periodic, read +5 to +60 cents; with the new sustain maps 030's bass read 19 of 494 over 3 cents, 2 with the release samples muted (the proof of cause) and 8 with them corrected by their fixed part (largest +4.0: three E2 notes -3.3 to -3.6 following noise-only release samples, which have no pitch to correct, two B1 +3.3 and +4.0, two C#2 +3.2 and +3.9, one B2 -3.3).
- **Report-only.** None of these is a tolerance for an instrument in a mix (the JND is for isolated pure tones, the scatter for a choir's unison), so the ear passes or fails nothing.

### 6. Gaps and proposals
Ranked by expected effect on what a listener hears, per unit of work [I]. Built so far (2026-11-25, queue item 9b): measurement side, engine items 1, 2 and 6; sound side, items 3, 4, 5 and 7 (marked below; A/B in examples/production/); item 8 is open.

### Engine
1. **True targets for the master** (largest effect, least work). **[BUILT 2026-11-25:** `tools/refcurve.py` (catalogue and local reference masters), nine era targets with provenance in `engine/targets.json` (`trance_2015`, `hiphop_2015`, `rock_2015`, `joc_taraf`, `caroling_ref`, `chamberscore_ref`, `latinpop_ref`, `latinpop_dark`, `latinpop_bright`; added since: `trance_2018`, seven dubstep targets, and on 2026-11-26 the granularity research's fifteen: `caroling_choir`, `caroling_acappella`, `chamberscore_piano`, `latinpop_urbano`, `latinpop_mexicano`, `ro_fanfare`, `ro_fusion`, `ro_transylvania_revival`, `ua_dakhabrakha`, `lv_folk_nometal`, `boombap_golden`, `boombap_2010`, `trap_2015`, `rock_punk`, `rock_altpop`), each genre's default switched with `master_published` and `--published` for the released tracks, provenance in genres.json and in every master report, `max_low_boost_db` for caroling; docs/agents/mastering.md "Era targets". Not built: the `borrowed` warning (no genre borrows a curve any more) and the per-region pre-EQ deviation in the report.**]**
   - `tools/refcurve.py`: measure a folder of reference masters with `master.py`'s analyser and write a curve plus its provenance; a `tools/catalogue_ltas.py` that reproduces this brief's open-data tables and fits (the scripts for this brief were scratch and are not in the repo: method in docs/genres/trance/README.md (S9)). [Since 2026-11-25: the Bark tables and fits through `tools/refcurve.py catalogue`, the length, tempo and loudness rows through `tools/catalogue_stats.py`.]
   - New curves in `engine/master.py`, never replacing old ones (forward only): interim `trance_catalogue`, `hiphop_catalogue`, `rock_catalogue` (the fitted values in the genre docs), later `<genre>_<year>` curves from reference masters; own curves for `chamberscore` and `caroling`, which today borrow a curve 8-11 dB too bright for them.
   - `engine/genres.json`: per genre `target_source`, `target_period`, `target_tracks`, `target_date`; a `borrowed: true` flag that makes the master print a warning.
   - Report additions: deviation per region from the target *before* EQ (so the producer mixes toward it), and the low-mid band (about 100-300 Hz) as a named check.
   - Keep: the +2 dB cap on top-end boosts. A brighter target must be met by the sounds.
2. **Ears for stems: `listen --clarity`** (section 2) **[BUILT 2026-11-25: engine/clarity.py, engine/eqmaps.json, the track key `role`; docs/MANUAL.md]**: layer census, masked and own share per stem, occupancy, per-region crest; tracks declare a `role`; the genre's EQ map stored as data (`engine/eqmaps.json` or inside genres.json) and each stem checked against it; warnings "role empty in a peak section", "stem over 90% masked", "more than four sources within 10 dB at 150-400 Hz" (thresholds [I], to be tuned against listening verdicts). docs/agents/project.md ("Core principles") calls the ears the bottleneck; this is the cheapest widening of it (prototype: 14 s per section).
3. **Layer stacks and buses.** **[BUILT 2026-11-25: engine/mixbus.py and studio.py: a track's `"layers"` (instrument, octave, role, level, pan, width, offset, fx and a role EQ preset from engine/eqmaps.json per layer, the stack's bus with the track's fx, sends, sidechain and automation), `"buses"` with section automation by bus name, named returns (`mix.returns`: reverbs and ping-pong or plain delays with pre-delay, filters, an fx chain and ducking by a track or bus), the stack view in `listen --clarity`; docs/MANUAL.md "Production". Not built: per-layer envelope overrides beyond the instrument's own params.]**
   - `stack`: one pattern played by several layers, each with its instrument, octave or semitone offset, level, pan and width, a start offset in ms, its own envelope overrides and a `role` that pulls a default EQ from the genre's map (high-pass, cut, emphasis as a preset, adjustable).
   - `bus`: named groups (a stack is one automatically) with their own fx chain, sends and sidechain; bus compression, saturation and the new `ott` there. Section automation addressing a bus.
   - Return processing: EQ on the reverb and delay returns, ducking of a return by its source or by the kick, more than one reverb (a short room and a long hall), pre-delay per reverb.
4. **A current synthesizer voice** (for trance first, useful in pop and hip hop): **[BUILT 2026-11-25: engine/synth.py: `supersaw` `"model": 2` (Szabo's tracking high-pass, mix curve and detune curve; second oscillator, sub, noise, drift, LFOs, a second envelope, delayed vibrato, key tracking), `polysynth`; fx `ott`, `dyneq`, `clip`, `mseq`, ping-pong delay with offset (as a return). Not built: a wavetable set, per-voice filter differences (only a left/right `filter_spread`), velocity to attack.]**
   - `supersaw` v2 (opt-in, so 007 and 013 still reproduce): the pitch-tracking high-pass, the mix curve that lowers the centre, a nonlinear `detune` control, optional second supersaw an octave apart, a sub oscillator, a noise/air oscillator, per-voice filter spread.
   - Movement: two LFOs and a slow random drift, assignable to detune, cutoff, pan, level and pulse width; delayed vibrato; a second envelope; key tracking of the filter; velocity to filter and attack.
   - A general `polysynth` with oscillator choices (saw, square/pulse, sine, triangle, noise, a small wavetable set) and unison on any of them.
   - New fx: `ott` (three bands split near 90 Hz and 2.5 kHz, upward and downward compression, amount and time: MusicRadar's description), `dyneq` (a band cut keyed by another track: the 808-under-kick notch), `clip` (soft clipper for kick and drum bus: docs/proposals/mastering-trance-poprock.md already asks for it), `mseq` (mid/side EQ), a ping-pong delay with offsets from the grid.
5. **Low end and top end sources.** **[BUILT 2026-11-25: `kicksub`, `kickpunch`, `kickclick` (stacked as a kick), `sub`, `metalhat` (TR-808 metal oscillators plus modal partials: spectral flatness 0.31 against 0.57 for the noise hat), `air`; measured against TR-808/909 samples in docs/MANUAL.md.]** `clubkick` as separable layers (tuned sub sine, punch, click) or a `kickstack` preset; a `sub` instrument (sine with a short attack and release, mono, low-passed) for trance and hip hop; hats and cymbals with tonal metal partials for the electronic kits, so a brighter target can be met without the noise that reads as static; an air layer source (filtered saw-noise hybrid).
6. **Determinism per track.** **[BUILT 2026-11-25 as the opt-in project key `"seeds": "per-track"`; published projects render bit-identically without it; new projects set it (a v2 project in its brief layer).]** Instruments draw from one shared random stream, so adding or reordering a track changes the random phases of the others (seen in this research: solo renders don't null against the mix). Seed each track's stream from the project seed and the track name. Without it a remix cannot leave untouched tracks sample-identical.
7. **Structured humanizing.** **[BUILT 2026-11-25: a track's `"humanize": {ms, beta, phrase_bars, phrase_ms, vel}`: 1/f drift over song time plus per-phrase push and pull (measured spectral slope -1.0, lag-1 autocorrelation +0.66 against +0.01 for `humanize_ms`); round-robin for synth notes comes from free-running phases and `drift`.]** `humanize` with long-range-correlated drift (Hennig et al.) and per-phrase push and pull, next to today's independent jitter; round-robin variants for synth notes (phase, detune, filter) as the electronic counterpart.
8. **Expectation tools** (small): a report of how predictable each melody note is given the track's own earlier statements (an n-gram model in the style of IDyOM), and of section-to-section steps in loudness, spectral flux and frequency range, so the planned surprise can be checked in the render.


## Beat craft (S8)

_Rooted in hip-hop and trap production, where Spectre started; the genre briefs in `docs/` extend it to other traditions._

Distilled from production guides, producer interviews and music-emotion research. This is a starting vocabulary, not a rulebook; the feeling decides when to break it.

### 1. Groove is the first emotion

- **Swing.** In hip-hop the even 16ths (the "e" and "a") get pushed late. 50% = straight. Lo-fi / boom-bap sits around 55–60%; heavy, lazy pocket 62–66%; trap is mostly straight (50–52%), with swing reserved for hat rolls.
- **Pocket and micro-timing.** Snare 5–15 ms late = laid-back, head-nodding. Kick a little early = urgency, forward lean. Dilla time: different elements on different feels at once (straight hats over swung kicks, a snare that drags, a kick that rushes 20–30 ms). It reads as human, unsteady and intimate.
- **Velocity.** No two hits are equal. Main hits around 0.85–1.0, offbeat hats lower, ghost snares around 0.3–0.45 (usually the 16th before or after the backbeat). Shape velocity as a phrase (a curve across the bar), don't just randomize it.
- **Space.** What you leave out is a decision. A missing kick on the 1 after a fill hits harder than a kick.

### 2. Drum vocabulary

- **Boom-bap** (85–95 bpm): kick on 1 and the "and" of 2 or similar syncopation, snare on 2 and 4, swung 8th or 16th hats, ghost notes, dusty and compressed. Nostalgic, grounded, cerebral.
- **Lo-fi** (70–90 bpm): soft and swung, rimshots instead of snares, muffled kick, vinyl and tape. Warm, private, wistful.
- **Trap** (130–160 bpm, felt in half-time at 65–80): snare or clap on beat 3 of each bar, hats on 8ths or 16ths with rolls (1/32, 1/16 triplets, 1/64 bursts) and pitched rolls. The 808 carries the bass and often the melody. Cold, menacing, flexing, numb or euphoric depending on the melody.
- **Drill** (140–145): sliding 808s, syncopated kicks and snares (snare on 3 plus an off-placed one), triplet hats. Tension, threat.
- **By era, scene and strand** (the boom-bap eras, Atlanta and streaming trap, drill's Chicago, UK, Brooklyn and Bronx branches, rage, pluggnb, jerk, phonk), with measured tempos, lengths and masters: docs/genres/hiphop/README.md.
- **Rolls point at something.** A hat roll accents the beat it lands on. Use rolls to throw weight forward, not as decoration.
- **Layering.** Clap a few ms ahead of the snare = a bigger attack. Never stack two kicks that fight in the low end.

### 3. The 808 and the low end

- Tune the 808 to the key; it's a bass instrument, not a drum. Long decay = weight and dread; short = bounce.
- Glide (portamento) between notes = the signature slide. Sliding up = lift and swagger; down = sinking.
- Saturation gives the 808 harmonics so it's audible on small speakers; too much = aggression.
- Kick vs 808: either the kick is short and clicky and the 808 follows it, or sidechain the 808 under the kick. Don't let both own 50–60 Hz at the same instant.
- Sometimes the most powerful 808 moment is the silence right before it returns.

### 4. Harmony and melody (how the feeling gets its color)

- Mode and tempo are the two strongest emotion cues in research (Eerola et al. 2013; Micallef-Grimaud 2022), followed by register, dynamics, articulation and timbre.
- **Minor, slow, low register, soft, legato, dark timbre** → sadness. **Major, faster, higher, brighter, staccato** → joy. **Fast, loud, rough timbre, dissonance** → anger. **Unstable harmony, sudden dynamics, high register tension, sparse low drones** → fear.
- Hip-hop borrows jazz and soul harmony: m7, m9, maj7, add9, 7b9. Sevenths and ninths give "subtle sadness" or warmth without melodrama.
- Useful progressions:
  - i – VI (dark, cyclical): Am – F
  - i – iv – VI – V or i – VI – III – VII (sad, cinematic)
  - i – bII (Phrygian, menacing, drill/trap)
  - ii9 – V13 – Imaj9 (soulful, warm, resolved)
  - i9 – iv9 looping (lo-fi melancholy, unresolved)
  - Imaj7 – iii7 – vi7 – IVmaj7 (tender, bright-sad)
- Loops are 2, 4 or 8 bars. A hip-hop loop rarely resolves fully; the unresolved loop is the engine.
- Melody: a 2-bar motif that repeats with small changes. Simple beats complex. Leave room for a vocal in the 300 Hz–3 kHz zone during verses.

### 5. Sound and texture

- Timbre carries emotion: felt or electric pianos = intimacy and nostalgia; bells and music boxes = childhood and eerie fragility; choirs and strings = scale and grief; detuned synth leads = unease or euphoria; distorted 808 = aggression.
- "Sampled" sound: low-pass, sample-rate and bit reduction, wow and flutter, vinyl crackle, tape hiss. Pitched down = heavier and sadder; pitched up = chipmunk soul and nostalgia-joy.
- Reverb = distance and memory; dry = intimacy and confrontation. Delay throws fill space at phrase ends.
- Slight detune and imperfection make it human.

### 6. Arrangement (a "normal length" beat is about 2:30–3:30)

- Common form: Intro (4–8) – Hook (8) – Verse (16) – Hook (8) – Verse (16) – Hook (8) – [Bridge (8)] – Hook (8) – Outro (4–8). Everything in multiples of 4 bars.
- Intro: fewer elements, often the melody alone or filtered. Verse: a simpler beat that leaves room for a rapper. Hook: the fullest version of the beat.
- Change something every 4–8 bars: add or remove a layer, a hat variation, an 808 pattern flip, a counter-melody. A 16-bar verse with zero change is dead air.

### 7. Transitions: where the feeling moves

- **Drop-out:** cut drums or the 808 for the last beat or bar before a section. Silence = anticipation; the return = release.
- **Filter sweep:** low-pass the music for the last bars of a section and open it up on the downbeat (or close it for an exit).
- **Riser / reverse cymbal / reversed note** into the downbeat = lift. **Downlifter / impact** on the downbeat = weight.
- **Snare or hat roll** in the last half-bar = build.
- **808 stop**, then a slide back in on the hook.
- **Tape stop** = collapse, ending, exhaustion.
- **Half-time switch** (snare moves from 2 and 4 to 3) = weight drops and time slows: sadness, heaviness, swagger.
- **Bridge or switch-up**: a new chord, beat flip or key lift for the last section = a turn in the story.
- **Emotional mapping of transitions:** build and release = hope, triumph. Drop-out with no return = loss. Endlessly delayed resolution = longing. Abrupt cuts = shock and anger. Gradual erosion (elements leave one by one) = fading, memory, grief.

### 8. Mix and master

- Kick and snare are the loudest elements after any vocal; the 808 is felt more than heard; melodic elements sit under the drums in hip-hop.
- High-pass everything that isn't kick or bass (around 100–150 Hz).
- Glue compression on the drum bus; light saturation on the master; limiter to around -9 to -11 LUFS for modern hip-hop, -12 to -14 for lo-fi.
- Check in mono and low-passed: the groove should still hit.


## v1 session lessons (S3)

The per-session lessons of the v1 tracks (001-021), cited in check sources as "S3, session NNN". What carried across genres is in "Lessons across genres" above and in the step docs' common failures; results, engine quirks since fixed and voice work are left out (git history keeps the full log).

### Session 021: "Sculați, sculați, boieri mari"

- **Parse the owner's sheet, never retype it:** see "Across genres". `sax_duet.py` reads `melody.musicxml` and moves it -4 semitones; whichever sax carries the tune plays exactly those notes (395/395 within 0.4 semitone in the pitch check).
- **A duet needs a support line, not only harmony:** where the alto carries the tune alone, the tenor plays guide tones under it (thirds and sevenths by step, root or fifth under held notes), subtoned, without vibrato, about 9 LU down, and its answers slur out of that line. The owner's note called the blend "top notch".
- **A crowd-raising solo, anchored on the tune:** four 16-bar choruses built like Gonsalves's and Jacquet's (the band stops and the tenor takes the stage, sparse backing first, then the band joining; double time, honks, growls; brushes to sticks to a rimshot backbeat; shout hits). The first version drifted from the carol (in s2-s4 only 22-33% of the 2/4 beat onsets sounded the tune's pitch); rewritten so every beat does (100%) and moved onto the couplet's own harmony, it came back, and the coherence check agreed (pitch similarity to the couplets .97 in every chorus, from .91-.97). See "Across genres".
- **What didn't:** the beat-adherence measure is saturated by construction and can't say whether the carol is heard (the owner's ear decided); the tag reads almost identical to c6b in the overview; c5's alto echo still quotes a retired riff; the café piano is not bit-identical to its approved version (humanize drift over a longer song); one phone note (the tag's brush fill at 4:46); 5:06 against the brief's 3:30-4:15.

### Session 018: "A Beat Early"

- **Measure per-stem levels after the first full render, especially `strings_section`:** the spiccato ostinato designed as the relay's motor never reached -45 dB in Act II (the motor wasn't in the audio), the folk soloists were the loudest things in the triumph, and sustained notes on the same section ran 10-15 dB louder than its spiccato (in the coda the held celli and basses were the loudest stems); velocity barely moves the level (015's quirk). Per-section stem levels from the meta (`stems.py`) showed it at once; balance with gains and section automation, not velocity.
- **A harmonic surprise lands only if every part turns on that beat:** see "Across genres". The lift was smeared until the ostinato, the basses, the sub and the pad moved to F with the brass and choir.
- **Set `--lufs` by the climax when the strand's target can't hold both:** see "Across genres". The strand's -12.5 gave -12.7 integrated with a -9.0 short-term climax; `--lufs -11.5` gave -11.7 and -8.1, still inside the measured middle half of trailer albums (-13.7 to -10.8).
- **What didn't:** the struggle's peak (I5, -12.2 LUFS) is as loud as Act III, so the gathering doesn't climb far above the struggle; Act III rises only about 1 LU over its three sections; 150-400 Hz stays crowded in the tutti (9 sources within 10 dB: brass, timpani, trembita drone, strings); the folk descant sits 5-8 dB under the orchestra in the climax, felt more than heard; the top end reaches 2.3 dB under the curve at 10 kHz (the delivery check asks about 1.5).

### Session 016: "The Tide Doesn't Stop"

- **What worked (producer's view):** a five-note arp cycle in continuous 16ths that never restarts, against accents fixed to the bar in 3+3+2+3+3+2, so the accented notes make a melody that is always the same material and never the same line; the climb E - F♯ - G - A that always falls back, refused once by a Cmaj7 (Lydian light over the same five notes) in bd2; the one stop of the arp, its last bar frozen in the granular cloud, and its return alone at the point in the cycle it would have reached had it never stopped; peaks made by widening (no roll, no riser, no silence), a staggered return, and an ending where the arp walks on after the drums.
- **Peaks come from the music, not the drums:** with kick and bass constant from bar 17 to 200, taking out or adding hats, clap and ride moved section loudness by about 0.1 LU, and the first full render was a flat ruler (intro2 to peak1 -9.6 to -10.0 LUFS). The arc appeared only once the music bloomed (an octave-up copy of the ostinato fading in over 12 bars, raised to about 2-4 dB under the main arp) and the low end was rebalanced (rolling bass, kick and the breakdown's sub down). Balance the rhythm section before arranging by subtraction: a subtraction can only be heard against a level the music, not the kick, sets.
- **A freeze needs level and length to read as a moment:** a granular freeze at defaults died in about 3 s and left 4 s of black, which read as a dropout; +8 dB on the cloud return in that section and `dissolve` 12 s made the frozen bar hang through the whole gap and still be fading when the arp returned.
- **Tune the kick's knock into the hole (008, 017 again):** after the kick body came down, the master's EQ sat at its +4 limit at 80 Hz, with the knock (tuned 90 Hz) sitting on 100; retuning the knock to 78 Hz filled the hole (peak1 80 Hz -3.8 -> -1.0 dB) and the master left its limit, which no EQ move had done.
- **What didn't:** the C surprise is light, not level (bd1 -12.4 -> bd2 -11.2 LUFS): it lives in the harmony and the brightness; peak2 ends 0.2 LU louder than peak1 (-7.9 vs -8.1) against the plan "wider, not louder" (it is wider, 0.30 vs 0.29, and has the theme); the ears still call lift = theme2 and peak2 = peak2a (the differences are a clap, a filter and the octave's bloom); intro1 is still about 3 dB bright on the phone check (the kick's click, left as the DJ's reference); the first two minutes rely on change inside sounds more than on arrivals.

### Session 017: "Captive"

- **Tune before you EQ, again (008):** the kick's sub layer and the sub both on F♯1 made one spike at 46-50 Hz and put the master's EQ at its limit at 50-100 Hz; retuning only the kick's sub layer to the fifth (C♯2, 69 Hz) gave the kick 63-80 Hz and the sub 46 Hz, and the master stayed inside its limits from 50 Hz up.
- **Gain on a track feeding a clipped bus barely moves it:** +3 dB on kick, bite, crack and hats moved the drop's bands by 0.3-0.5 dB; a final `gain` fx at the end of a stack's chain did what was asked.
- **What didn't:** drop 2 only 1.1 LU under drop 1 (planned 1.5-2); on small speakers the first step of the absence (mostly the motif leaving) reads smaller than on a system; the captor's clarity stack view came back empty in the last runs, so its top layer was judged only by the mix's band numbers.

### Session 015: "Again, Again"

- **What worked (producer's view):** see "Across genres": two clocks at 2:1, the answered-then-unanswered pickup, the late finger kept by the grown hand.
- **Check which instrument owns a band before equalising it:** a glockenspiel-plus-piano texture has nothing at 4 kHz, so the master's EQ sat at its limit there; the fix is casting (guitar nail, pizzicato, bow air), and a third of a track on felt piano keeps the top short whatever is done.

### Session 014: "Lo que no supe decir"

- **What worked (producer's view):** see "Across genres": the crossed-out phrase as the motif, the loudest moment as the confession in the middle, the smallest last chorus.

### Session 013: "Half of Me"

- **What worked (producer's view):** see "Across genres": the halving hook with every lost note conserved, tension by denial, the ♭2 as the unstable nucleus that never resolves.
- **Trance low end:** check 31 Hz and 40 Hz in the stems before the first trial master: `clubkick` has nothing under about 50 Hz (a quiet sine thump on B0 under each kick fixed the master's 31 Hz EQ limit), and a bass on F♯1/G1 spills into the 40 Hz band (a narrow notch at 42 Hz).

### Session 011: "Din somnul cel de moarte"

- **What worked (producer's view):** see "Across genres": the decaying hook, one cause for all the damage, drive without volume. Ending on the clean melody unresolved, with the rot still ticking, kept it from both despair and triumph.
- **Mix:** the kick's 62 Hz head was the loudest thing in the mix (-10 dB EQ plus a 120 Hz lift); the hip-hop curve wants real 31 Hz, met only once the 808 dropped to C1/D1 in the hooks.

### Session 010: "Unison"

- **Mix against a borrowed curve:** joc masters on the rock curve (hand-tuned, no folk curve measured yet). Put body into the sources (guitar body EQ, bass drive for harmonics, the toba tuned and notched away from the bass notes) and accept a dry band's natural top-end decay: the top end stayed 6.6 dB under the curve at 10-12.5 kHz and was left there rather than faking air. A measured folk/acoustic curve is still open.

### Session 009: "Here You Are"

- **What worked:** see "Across genres": one constant mechanism (the 3-against-4 figure) carrying many feelings, each feeling placed in time. The pre-chorus as a hush, not an announcement.

### Session 007: "First Light"

- **What worked (producer's view):** see "Across genres": the long dark and the held-back hook, one changed note as the landing, true silence before each release, a second wave that reaches a new top note.
- **Mix:** the clubkick at ~56 Hz with a narrow deep cut at 66 Hz and a boost at 105 Hz kept 50 and 63 Hz inside the master's limits; the 12-16 kHz sizzle was the open hat, not the shaker or clap.

### Session 008: "Anyway"

- **What worked:** see "Across genres": time feel as dramaturgy, company growing in steps, the dark figure kept to the end (ends on IV). A truly empty "bad day" bridge with the drums returning one at a time did more than a key change would have.

### Session 001: "Bleachers"

- **Why:** the core idea was "minor melodies that climb back up every time the chords pull them down". The producer meant it as refusal, but upward-reaching minor melodies are the textbook shape of yearning. The bridge's strings sinking by half-steps pushed further toward ache. The synthesized brass and organ lacked bite.
- **Lesson 1:** attitude lives in the sound (distortion, roughness, hard transients, density), not only in the notes. The ears can verify structure but not attitude.
- **Lesson 2:** at every stage, ask what the nearest wrong feeling is and what separates the two.
- **Lesson 3 (mix and master):** the 808 fundamental sat about 17 dB above the midrange; on MacBook speakers this sounded "clunky". This led to the mastering stage (docs/agents/mastering.md) and the rule "get weight from saturation and mids, not sub; if the master has to cut near 8 dB, fix the mix."

### Session 002: "Lid Off"

- **What worked:** the "nearest wrong feeling" check from 001 drove most decisions. The producer removed elements that told the wrong story: a hissing snare tail read as anxiety, a riser read as festival hype, a half-time verse went cold like menace until a muted chug went under it. Hard cuts (an eighth of silence before the slam) replaced risers.
- **Low end:** the first trial master showed a +16 dB spike at 50 Hz because a kick tuned to 52 Hz was fighting the 808. Moving the kick to 62 Hz, notching the 808 and sidechaining it fixed this in the mix, so the final master's EQ moves stayed under 4.5 dB. Mastering as a feedback loop works.

### Session 003: "Throw It Back"

- **What worked:** the brief listed the nearest wrong feelings (rage, defiance, triumph, menace, exotic tourism), and the producer explicitly kept the hype out: no risers, no major lift. The strongest sections are subtractions: the march with no kick or 808, and the standoff where the crowd shouts over nothing.
- **Mixing loop again:** the first trial master (v018) cut 40 Hz by 4.8 dB and boosted 50-100 Hz; notching the 808's sub after its drive, lifting its 52/85 Hz body and cutting the stomp at 170 Hz got the final EQ moves under 4.1 dB.

### Session 005: "Fuck Every War"

- **What worked:** see "Across genres": a story of two forces (war machine vs people), the hook as the title, silence as the cost, and two time feels (machine on the grid, people late). The producer removed a section because its stomp sounded like an army, exactly the wrong feeling named in the brief.
- **Mix:** a one-note 808 (E1) leaves gaps in the low spectrum; the master filled them with +4 dB lifts at 30-100 Hz without warnings. Varying the 808's notes would make the low end more even.

### Session 004: "Tura"

- **What worked:** the 3-3-2 limp as the hustle's body; "the wall" section (trap out, a tired nai doina, the fiddle and the clock still working) as the emotional centre; ending where it started ("five in the morning again") instead of a victory lap. Two drifts caught and fixed: a fiddle that read as a wedding band, and a drill verse that turned into menace.

## Rule provenance

Each rule's or check's source note as it stood before the fold (2026-12-01), against the id form it carries now.

| Rule or check | Source note before the fold | Now |
|---|---|---|
| brief.general.R1 | V2 2.1 [R]; the field names are a proposal. | [R S1]; the field names are a proposal |
| brief.general.R2 | V2 section 9 [R]. | [R S1] |
| brief.general.R3 | V2 section 9 [R]. | [R S1] |
| brief.general.R4 | AGENTS.md rule 9; the lessons log session 010 [R]. | [R S81, S3] |
| brief.general.R5 | V2 2.1 [R]. | [R S1] |
| brief.general.R6 | V2 2.4 (intent is lost at handoffs) [R]. | [R S1] |
| brief.general.R7 | the lessons log "Each genre has its own trap" [R]. | [R S3] |
| brief.general.R8 | the production research section 3, "Lines not to cross"; ORCHESTRATION.md standing rule 13 [R]. | [R S16, S81] |
| brief.general.R9 | AGENTS.md rule 9 [R]. | [R S81] |
| brief.general.R10 | AGENTS.md rule 4 [R]. | [R S81] |
| brief.general.R11 | the beat-craft notes 4 [R]; Juslin & Laukka 2003 [B]. | [R S8]; [B S48] |
| brief.general.R12 | the lessons log sessions 005, 010, 011 [R]. | [R S3] |
| brief.general.R14 | [I]; the size is hand-tuned. | [I]; the size is hand-tuned |
| brief.general.R15 | producer-workflow.md 7, point 10 [I there]. | [I S2] |
| brief.general.R16 | the genres that need them (caroling: 3/4, 6/8 or 4/4 with a tempo range per metre; joc: a slow opening and a climbing dance; the Romanian and Balkan asymmetric dances) [R: docs/genres/caroling/brief.md, joc_tiganesc/brief.md, romanian/groove.md]; the field shapes are a proposal. | [R S82]; the field shapes are a proposal |
| brief.general.R17 | the owner's port decision, 2026-12-01 (v1 retired; songs ported to v2 by essence or by composition, each as a new track, the old version untouched) [R]. | [R S84] |
| brief.general.R18 | as R17 [R]. | [R S84] |
| check `brief.fields` | V2 2.1 and section 9; "at least 2" is hand-tuned | [R S1]; "at least 2" is hand-tuned |
| check `brief.in_genre_range` | each genre's measured ranges (genres.json, genre configs) | [R S7] |
| check `ledger.tempo_key_lock` | V2 2.1 | [R S1] |
| detail.general.R1 | the production research 4b, calibrated [R]. | [R S22] |
| detail.general.R2 | the production research 4b (a carried sound whose filter jumps two octaves breaks its stream; Bregman) [R]; the defaults (1 octave of cutoff, 6 dB of gain) are hand-tuned inside the existing seams measure. | [R S22, S29]; the defaults (1 octave of cutoff, 6 dB of gain) are hand-tuned inside the existing seams measure |
| detail.general.R3 | the production research 4c (b), calibrated [R]. | [R S23] |
| detail.general.R4 | the production research 4c, calibrated (32 and 16 bars) [R]. | [R S23] |
| detail.general.R5 | the production research 4c (a) [R]. | [R S23] |
| detail.general.R6 | the lessons log, session 019 v041 [R]. | [R S3] |
| detail.general.R7 | the lessons log "The top end is where synthesized noise gives itself away" [R]. | [R S3] |
| detail.general.R8 | masked share [R: the production research 2]; the default of 10 percentage points is hand-tuned. | [R S10]; the default of 10 percentage points is hand-tuned |
| detail.general.R9 | [I]; a tuned hit off the key reads as a wrong note. Warn. | [I]; a tuned hit off the key reads as a wrong note; Warn |
| detail.general.R10 | the production research 4b, 4c [R]; "rolls point at something" [R: the beat-craft notes 2]. | [R S22, S23, S8] |
| detail.general.R11 | the lessons log, session 019 v041; the production research 4b recalibration [R]. | [R S3, S22] |
| detail.general.R12 | the lessons log, session 019 v041 ("copied into every kick stop, so its flaw ran throughout the song"; "rare, varied big stops carry a track better than one device every 8 bars") [R]. | [R S3] |
| detail.general.R13 | V2 section 5 (ownership); the production research 4b (new material must be foreshadowed) [R]. | [R S1, S22] |
| detail.general.R14 | the lessons log, "How the two seams were fixed" [R]. | [R S3] |
| detail.general.R15 | the lessons log sessions 007, 014, 016 [R]. | [R S3] |
| detail.general.R16 | the lessons log, session 019 v041 [R]. | [R S3] |
| detail.general.R17 | the lessons log, session 019 v037 [R]. | [R S3] |
| detail.general.R18 | the beat-craft notes 7 [R]. | [R S8] |
| detail.general.R19 | producer-workflow.md 3 [R]. | [R S2] |
| check `seams.unprepared_swap` | the production research 4b, calibrated | [R S22] |
| check `events.bare_freeze` | the production research 4c, calibrated | [R S23] |
| check `events.highlight_drought` | the production research 4c, calibrated | [R S23] |
| check `events.drought_bars` | the production research 4c, calibrated | [R S23] |
| check `tension.respiro_rise` | the production research 4c | [R S23] |
| check `groove.roll_rate` | the lessons log session 019 | [R S3] |
| check `phone.top_end` | MANUAL.md | [R S80] |
| form.general.R1 | phrase units [R: the beat-craft notes 6; the production research 4c]; the brief [R]. Calibrated on sessions 016-027: a multiple of 4 per section failed 8 of the 12 (their off-unit sections come in groups of 6+2, 7+1, 30+2, 3+1 bars and in endings of 5 and 11+3); with groups and a free ending all 12 pass. The group size of three is the largest those sessions needed; hand-tuned beyond that. (The v1 "bar counts" writing check.) | [R S8, S23, S7]; with groups and a free ending all 12 pass; The group size of three is the largest those sessions needed; hand-tuned beyond that. (The v1 "bar counts" writing check.) |
| form.general.R2 | V2 section 5 (layers merge at render time) [R]. | [R S1] |
| form.general.R3 | loudness dominates felt tension [R: Farbood 2012]; "peaks come from the music, not the drums" (an arc that stays a ruler) [R: the lessons log session 016]; defaults (rank correlation at least 0.7; span at least 4 LU) are hand-tuned. (The v1 "loudness span" writing check.) | [R S24, S3]; defaults (rank correlation at least 0.7; span at least 4 LU) are hand-tuned. (The v1 "loudness span" writing check.) |
| form.general.R4 | the production research 4b, calibrated on the owner's verdicts [R]. | [R S22] |
| form.general.R5 | the production research 4b and 4c recalibration [R]. | [R S22, S23] |
| form.general.R6 | the production research 4c, calibrated [R]. | [R S23] |
| form.general.R7 | the production research 4c (a), calibrated on DJ genres [R]. | [R S23] |
| form.general.R8 | the limit on simultaneous arrangement elements [B: Owsinski]; the default cap of 5 is hand-tuned; warn. | [B S46]; the default cap of 5 is hand-tuned; warn |
| form.general.R9 | the production research 4b [R]. | [R S22] |
| form.general.R10 | the production research 4b [R]. | [R S22] |
| form.general.R11 | the production research 4 (documented triggers); the lessons log sessions 007, 010 [R]. | [R S17, S3] |
| form.general.R12 | "arrangement first" [R: the production research 2]; producer-workflow.md 4 (Form to Parts thinning) [R]. | [R S10, S2] |
| form.general.R13 | the lessons log sessions 010, 011 [R]. | [R S3] |
| form.general.R14 | the lessons log "What transfers everywhere" [R]. | [R S3] |
| form.general.R15 | the production research 4 [R]. | [R S17] |
| form.general.R16 | the lessons log sessions 009, 021 [R]. | [R S3] |
| form.general.R17 | the lessons log session 014 [R]. | [R S3] |
| form.general.R19 | the lessons log sessions 006, 011, 014 [R]. | [R S3] |
| form.general.R20 | retro of session 029-clockwork, P2 [R: docs/v2/retros.md]. | [R S6] |
| check `form.bar_counts` | calibrated on sessions 016-027; genre configs (`unit`, `group`, `free_ending`, per-section ranges); the brief | [R S7]; genre configs (`unit`, `group`, `free_ending`, per-section ranges); the brief |
| check `form.references_resolve` | V2 section 5 | [R S1] |
| check `seams.unprepared_swap` | the production research 4b, calibrated on 6 tracks | [R S22] |
| check `coherence.two_songs` | the production research 4c, calibrated | [R S23] |
| check `events.drought_bars` | the production research 4c, calibrated | [R S23] |
| check `loops.run_bars` | the production research 4c | [R S23] |
| check `tension.respiro_rise` | the production research 4c; off by default outside DJ genres | [R S23]; off by default outside DJ genres |
| check `form.near_twins` | the ear's "sounds almost identical" limits (engine/ear.py) | hand-tuned |
| check `form.simultaneous_roles` | Owsinski; value hand-tuned | [R S46]; value hand-tuned |
| groove.general.R1 | swing and placement per player [R: JAZZ.md; the beat-craft notes 1]; ranges per genre. | [R S8, S58]; ranges per genre |
| groove.general.R2 | exaggerated microtiming rated worse [R: Senn et al. 2016]; deviations to about 30 ms often undetected [R: Butterfield 2010]; defaults (SD at most 15 ms, single onset at most 40 ms) are hand-tuned. | [R S18]; defaults (SD at most 15 ms, single onset at most 40 ms) are hand-tuned |
| groove.general.R3 | Hennig et al. 2011 [R]; engine measurement: structured `humanize` +0.66, `humanize_ms` jitter +0.01 [R: the production research section 6, item 7]; the 0.2 threshold is hand-tuned. | [R S19, S31, S80]; the 0.2 threshold is hand-tuned |
| groove.general.R4 | the beat-craft notes 1; JAZZ.md "Ghost notes" [R]; the level count is hand-tuned. | [R S8, S58]; the level count is hand-tuned |
| groove.general.R5 | Witek et al. 2014 [V]; the band is the genre's and starts hand-tuned; warn. | [V S59]; the band is the genre's and starts hand-tuned; warn |
| groove.general.R6 | the lessons log, session 019 v041: a clap at 32nds fused into an 80-100 Hz flutter [R]. Calibrated on sessions 016-027: every clap sits at a sixteenth or slower, and three published tracks roll a snare faster (sixteenth triplets in 019, 64ths in the builds of 020, a ruff in 022), so the snare half of the earlier rule was not what the owner's ear had passed. Hat rolls are exempt (the beat-craft notes 2). | [R S3, S7, S8] |
| groove.general.R7 | the production research 4c (d): a pitched hit repeated at one tuning fuses into a held tone [R]. | [R S23] |
| groove.general.R8 | the production research 2; the lessons log remix pass (59% masked was heard as a fault; 31% after the fix) [R]; the 45% default is hand-tuned between those two values. | [R S10, S4]; the 45% default is hand-tuned between those two values |
| groove.general.R9 | the bass as harmonic foundation [R: producer-workflow.md 5]; the 80% default is hand-tuned. | [R S2]; the 80% default is hand-tuned |
| groove.general.R10 | the production research 4c (c), calibrated on sessions 019 and 020 [R]. | [R S7, S23] |
| groove.general.R11 | V2 2.1 [R]. | [R S1] |
| groove.general.R12 | beat salience and groove [R: Madison via Senn]; the beat-craft notes 1-2 [R]. | [R S18, S8] |
| groove.general.R13 | "rolls point at something" [R: the beat-craft notes 2]; set-ups before kicks and phrase ends [R: JAZZ.md]. | [R S8, S58] |
| groove.general.R14 | the lessons log sessions 005, 006 [R]. | [R S3] |
| groove.general.R15 | the production research 4, point 4 [R]. | [R S17] |
| groove.general.R16 | the lessons log "What transfers everywhere" [R]. | [R S3] |
| groove.general.R17 | the lessons log session 016 [R]. | [R S3] |
| groove.general.R18 | the beat-craft notes 2 [R]. | [R S8] |
| groove.general.R19 | the lessons log sessions 004, 009 [R]. | [R S3] |
| groove.general.R20 | producer-workflow.md 7, point 10 [I there]. | [I S2] |
| check `groove.feel_declared` | genre configs (for jazz: measured, JAZZ.md) | [R S58] |
| check `groove.humanize_structure` | Hennig et al.; engine measurement; calibrated on sessions 024-027 (the weakest run 0.01-0.09 per voice, the other three 0.27-0.87) | [R S19, S80, S7] |
| check `groove.velocity_levels` | the beat-craft notes; hand-tuned | [R S8]; hand-tuned |
| check `groove.syncopation_index` | Witek et al. 2014 (4/4 breaks); band per genre, hand-tuned. On sessions 016-027 five of twelve measure exactly 0 (four-on-the-floor, ride patterns): a genre whose pulse is plain sets its own band or switches it off | [R S59, S7]; band per genre, hand-tuned |
| check `groove.roll_rate` | the lessons log session 019; calibrated on sessions 016-027 | [R S3, S7] |
| check `ring.tone` | the production research 4c | [R S23] |
| check `loops.run_bars` | the production research 4c, calibrated | [R S23] |
| check `ledger.tempo_key_lock` | V2 2.1 | [R S1] |
| harmony.general.R1 | V2 2.1 (the layer is a chord chart) [R]. | [R S1] |
| harmony.general.R2 | engine chord notation, MANUAL.md [R]. | [R S80] |
| harmony.general.R3 | V2 2.1, "Voicings moved from Harmony to Parts" and "Where the bass belongs" [R]; the bass is written with the chords in chorale harmonisation [R: docs/genres/caroling/workflow.md]. | [R S1, S82] |
| harmony.general.R4 | harmonic change as a cue to metre [B: Lerdahl & Jackendoff 1983; Temperley 2001]; the default positions and range are hand-tuned. | [B S74]; the default positions and range are hand-tuned |
| harmony.general.R5 | phrase structure in 4- and 8-bar units across the genre docs [R: the beat-craft notes 6; the production research 4c]; a default, hand-tuned. | [R S8, S23]; a default, hand-tuned |
| harmony.general.R6 | chord-tone placement on strong beats [B: Perricone 2000; Levine 1995]; the 70% default is hand-tuned. | [B S69, S72]; the 70% default is hand-tuned |
| harmony.general.R7 | V2 2.1 [R]. | [R S1] |
| harmony.general.R8 | V2 section 5; the lessons log session 021 [R]. | [R S1, S3] |
| harmony.general.R9 | tension as distance from the tonic [R: the production research 4c, Lerdahl]; "the unresolved loop is the engine" [R: the beat-craft notes]. | [R S23, S25, S8] |
| harmony.general.R10 | [B: Caplin 1998; Schoenberg 1967]. | [B S70, S71] |
| harmony.general.R11 | the production research 4b recalibration 2026-11-27; the lessons log "A device keeps the meaning the track taught it" [R]. | [R S22, S3] |
| harmony.general.R12 | Cheung et al. 2019 via the production research 4 [R]. | [R S17] |
| harmony.general.R13 | [B: Piston, *Harmony*; Tymoczko 2011]. | [B S75, S77] |
| harmony.general.R14 | the beat-craft notes 4 [R]. | [R S8] |
| harmony.general.R15 | [B: Piston]; [I]. | [B S77]; [I] |
| harmony.general.R16 | the lessons log session 018 [R]. | [R S3] |
| harmony.general.R17 | the lessons log session 011 [R]. | [R S3] |
| harmony.general.R18 | [B: Levine 1995, modal harmony]; [I]. | [B S72]; [I] |
| harmony.general.R19 | JAZZ.md "Harmony: keeping the chords and re-voicing them" [R]. | [R S58] |
| check `harmony.chart_complete` | V2 2.1 | [R S1] |
| check `harmony.symbols_valid` | MANUAL.md | [R S80] |
| check `harmony.no_voicings` | V2 2.1 | [R S1] |
| check `ledger.tempo_key_lock` | V2 2.1 | [R S1] |
| holistic.general.R1 | V2 section 5 ("keep it rare, or the layering means nothing") [R]; defaults (3 layers; 5% of a layer's events; 10% of its parameters) are hand-tuned. | [R S1]; defaults (3 layers; 5% of a layer's events; 10% of its parameters) are hand-tuned |
| holistic.general.R2 | V2 sections 4, 5, 7.3 [R]. | [R S1] |
| holistic.general.R3 | V2 7.1 (smart invalidation: the checks of earlier steps run against changed layers) [R]. | [R S1] |
| holistic.general.R4 | V2 section 4 [R]. | [R S1] |
| holistic.general.R5 | "section loudness contour within about 1 LU of the original" [R: the production research section 6, remix rule 4]; the 1 LU default is from that rule. | [R S31]; the 1 LU default is from that rule |
| holistic.general.R6 | V2 section 5 [R]. | [R S1] |
| holistic.general.R7 | V2 section 5; the production research section 6, "Keeping each composition intact" [R]. | [R S1, S31] |
| holistic.general.R8 | V2 section 5 [R]. | [R S1] |
| holistic.general.R9 | V2 section 4 (decisions one line each; the scorecard) [R]. | [R S1] |
| holistic.general.R10 | V2 7.3 (disagreements stay visible as open items); AGENTS.md rule 10 [R]. | [R S1, S81] |
| holistic.general.R11 | V2 section 5 [R]; the count is hand-tuned. | [R S1]; the count is hand-tuned |
| holistic.general.R12 | the lessons log session 008 [R]. | [R S3] |
| holistic.general.R13 | the lessons log, remix pass [R]. | [R S4] |
| holistic.general.R14 | the lessons log, remix pass, session 012 [R]. | [R S4] |
| holistic.general.R15 | the production research 4 [R]. | [R S17] |
| holistic.general.R16 | the lessons log, session 019 v041 [R]. | [R S3] |
| check `holistic.change_has_cause` | V2 4, 7.3 | [R S1] |
| check `holistic.no_regression` | V2 7.1 | [R S1] |
| check `holistic.locks_intact` | V2 4 | [R S1] |
| check `holistic.contour_delta` | the production research remix rule 4 | [R S31] |
| check `scope.layer_ownership` | V2 5 | [R S1] |
| loop.general.R1 | V2 2.1 [R]. | [R S1] |
| loop.general.R2 | V2 2.1 [R]. | [R S1] |
| loop.general.R3 | producer-workflow.md 7, "Loop = Palette + Groove + the hook (plus a rough balance recorded in the ledger)" [R]. | [R S2] |
| loop.general.R4 | the lessons log "When the bass carries the sub" (a kick plus a bass with its own sub ran 5 dB over the target at 40-50 Hz) and remix pass [R]; the default of ±4 dB in those regions is hand-tuned. | [R S3, S4]; the default of ±4 dB in those regions is hand-tuned |
| loop.general.R5 | "hypnotic repetition works when something small keeps moving" [R: the production research 4c (c)]; "nothing moving after the note starts" as the dated-sound fault [R: the production research, point 1]; both conditions are hand-tuned as stated. | [R S23, S9]; both conditions are hand-tuned as stated |
| loop.general.R6 | V2 2.1 [R]. | [R S1] |
| loop.general.R7 | V2 2.1 ("Loop = Palette + Groove + the hook") [R]. | [R S1] |
| loop.general.R8 | "one layer owns each role"; "contrast, not copies" [R: the production research 1]. | "one layer owns each role"; [R S9] |
| loop.general.R9 | subtractive arranging [R: producer-workflow.md 2.2, DeSantis]; withholding before the peak [R: the lessons log session 007]. | [R S2, S3] |
| loop.general.R10 | producer-workflow.md 2.2 [R]. | [R S2] |
| loop.general.R11 | producer-workflow.md 4 [R]. | [R S2] |
| loop.general.R12 | the lessons log session 017 [R]. | [R S3] |
| loop.general.R13 | the production research 4 (Lustig & Tan 2019) [R]. | [R S17, S20] |
| check `scope.layer_ownership` | V2 2.1 | [R S1] |
| check `loop.render_and_balance` | producer-workflow.md 7 | [R S2] |
| check `clarity.masked_share` | the lessons log; hand-tuned | [R S3]; hand-tuned |
| check `ledger.tempo_key_lock` | V2 2.1 | [R S1] |
| master.general.R1 | docs/agents/mastering.md "Genre configurations": no default genre [R]. | [R S34] |
| master.general.R2 | loudness measured to ITU-R BS.1770 / EBU R 128 [B]; the engine solves to ±0.15 LU [R: docs/agents/mastering.md "Implementation"]; the check's default tolerance of ±0.5 LU is hand-tuned. | [B S39]; [R S34]; the check's default tolerance of ±0.5 LU is hand-tuned |
| master.general.R3 | Spotify asks for under -1 dBTP, or under -2 dBTP for masters louder than -14 LUFS; inter-sample peaks can exceed 0 dBFS [R: docs/agents/mastering.md "Principles", "Loudness"]; the default ceiling is -1 dBTP, the genre's setting wins. | [R S33]; the default ceiling is -1 dBTP, the genre's setting wins |
| master.general.R4 | docs/agents/mastering.md "Implementation" (limits -8/+4 dB per band; +2 dB cap on top-end boosts; `eq_at_limit`, `top_end_max_abs_dev_db` in the report) [R]; the default top-end limit of 2 dB is hand-tuned from the closed loop's 1 dB aim. | [R S34]; the default top-end limit of 2 dB is hand-tuned from the closed loop's 1 dB aim |
| master.general.R5 | measured PLR of commercial masters 9.3-12.6 dB by era [R: docs/agents/mastering.md "Dynamics (PLR)"]; loudness range per EBU Tech 3342 [B]; per-genre values in the genre configs, and a proposed floor for chamber and caroling masters (dynamic complexity or LRA about 5, hand-tuned there) [R: docs/agents/mastering.md "Dynamics by genre"]. | [R S35]; [B S39]; values hand-tuned |
| master.general.R6 | "section loudness contour within about 1 LU" [R: the production research section 6, remix rule 4]; the 1.5 LU default allows for the limiter's work on the loudest sections and is hand-tuned. One-hit-plus-tail sections are checked second by second, because gated loudness misreads them [R: the lessons log, remix pass]. | [R S31, S4]; the 1.5 LU default allows for the limiter's work on the loudest sections and is hand-tuned |
| master.general.R7 | docs/agents/mastering.md "Principles" (120-200 Hz) and the report's low-end L/R correlation [R]; the 0.9 default is hand-tuned. | [R S33]; the 0.9 default is hand-tuned |
| master.general.R8 | docs/agents/mastering.md "Why it was added" and QC stage [R]; the default limit of 3 LU is hand-tuned. | [R S34]; the default limit of 3 LU is hand-tuned |
| master.general.R9 | docs/agents/mastering.md "Stereo width" [R]; ranges per genre. | [R S35]; ranges per genre |
| master.general.R10 | [I] from delivery practice; defaults (at most 0.5 s lead-in; the last 100 ms under -60 dBFS) are hand-tuned. | [I]; defaults (at most 0.5 s lead-in; the last 100 ms under -60 dBFS) are hand-tuned |
| master.general.R11 | measured on session 015: up to 0.6 dB in the `normal` path after the clipper, up to 6.2 dB on the loudest transients in the `keep` path [R: docs/agents/mastering.md "Measured on 015"]; defaults (3 dB `normal`, 7 dB `keep`) are hand-tuned around those; warn. | [R S34]; defaults (3 dB `normal`, 7 dB `keep`) are hand-tuned around those; warn |
| master.general.R12 | "fix in the mix when you can" [R: docs/agents/mastering.md]; AGENTS.md rule 10. | [R S33, S81] |
| master.general.R13 | the production research section 5, item 10; ORCHESTRATION.md standing rule 20 [R]. | [R S32, S81] |
| master.general.R14 | AGENTS.md rule 9; the lessons log session 018 [R]. | [R S81, S3] |
| master.general.R15 | [B: Katz, *Mastering Audio*]. | [B S40] |
| master.general.R16 | docs/agents/mastering.md "Loudness" [R]. | [R S33] |
| master.general.R17 | the production research 3 and section 6, process item 4 [R]. | [R S16, S31] |
| master.general.R18 | the lessons log, remix pass, session 015 [R]. | [R S4] |
| master.general.R19 | the lessons log, remix pass [R]. | [R S4] |
| check `master.settings_from_genre` | docs/agents/mastering.md | [R S33] |
| check `master.lufs` | BS.1770; tolerance hand-tuned | [R S39]; tolerance hand-tuned |
| check `master.true_peak` | Spotify, via docs/agents/mastering.md | [R S33] |
| check `master.eq_at_limit` | docs/agents/mastering.md | [R S33] |
| check `master.plr` | genre configs; docs/agents/mastering.md | genre configs; [R S33] |
| check `master.lra` | genre configs; EBU Tech 3342 | genre configs; [R S39] |
| check `master.contour_delta` | the production research remix rule 4; hand-tuned | [R S31]; hand-tuned |
| check `master.low_end_mono` | docs/agents/mastering.md; value hand-tuned | [R S33]; value hand-tuned |
| check `phone.top_end` | MANUAL.md | [R S80] |
| check `master.width` | docs/agents/mastering.md; per genre | [R S33]; per genre |
| check `master.limiter_gr` | docs/agents/mastering.md "Measured on 015"; hand-tuned | [R S34]; hand-tuned |
| melody.general.R1 | instrument ranges [B: Adler]; the default limit of 19 semitones (an octave and a fifth) is hand-tuned; `vocal_ready` uses the brief's voice range. | [B S73]; the default limit of 19 semitones (an octave and a fifth) is hand-tuned; `vocal_ready` uses the brief's voice range |
| melody.general.R2 | the dominance of small intervals [B: Vos & Troost 1989; Huron 2006]; the 50% and 3% defaults are hand-tuned. Arpeggio-built genres override it. | [B S65, S68]; the 50% and 3% defaults are hand-tuned; Arpeggio-built genres override it |
| melody.general.R3 | regression to the mean after skips [V: von Hippel & Huron 2000]; the 70% default is hand-tuned. | [V S63]; the 70% default is hand-tuned |
| melody.general.R4 | [B: Perricone 2000; Levine 1995]; the 70% default is hand-tuned. | [B S69, S72]; the 70% default is hand-tuned |
| melody.general.R5 | phrase and breath [B: Perricone 2000]; defaults of 8 bars and a quarter-note rest are hand-tuned. (This is the "runs of notes" writing check v1 sessions carried in `check.py`.) | [B S69]; defaults of 8 bars and a quarter-note rest are hand-tuned. (This is the "runs of notes" writing check v1 sessions carried in `check.py`.) |
| melody.general.R6 | repetition with variation [R: the production research 4b]; the 40% default is hand-tuned. | [R S22]; the 40% default is hand-tuned |
| melody.general.R7 | the lessons log session 021, "parsed, never retyped" [R]. | [R S3] |
| melody.general.R8 | V2 2.1, Melody and Performance are separate crafts [R]. | [R S1] |
| melody.general.R9 | the single climax is arranging and songwriting convention [B: Perricone 2000]; the defaults (at most 2 times; after the first 25%) are hand-tuned; warn only. | [B S69]; the defaults (at most 2 times; after the first 25%) are hand-tuned; warn only |
| melody.general.R10 | the production research 4b (Schoenberg; Réti; Margulis) [R]. | [R S22, S28, S71] |
| melody.general.R11 | [B: Caplin 1998; Perricone 2000]. | [B S69, S70] |
| melody.general.R12 | the lessons log session 011, "Quote melodies by phrase, not by bar" [R]. | [R S3] |
| melody.general.R13 | V2 sections 9 and 12 [R]; voice/GENERAL.md [R]. | [R S1, S83] |
| melody.general.R14 | the beat-craft notes 4 [R]. | [R S8] |
| melody.general.R15 | Huron 1996 [B]; Jakubowski et al. 2017 [V]. | [B S66]; [V S64] |
| melody.general.R16 | [B: Perricone 2000]. | [B S69] |
| melody.general.R17 | the lessons log sessions 007, 015 [R]; Cheung et al. 2019 via the production research 4 [R]. | [R S3, S17] |
| melody.general.R18 | the lessons log sessions 010, 012, 013 [R]. | [R S3] |
| melody.general.R19 | [I]; the production research 2, "arrangement first" [R]. | [I]; [R S10] |
| melody.general.R20 | V2 2.1 [R]; the oral-tradition workflows start from the tune [R: producer-workflow.md 6, 7]. | [R S1, S2] |
| check `melody.leap_recovery` | von Hippel & Huron; value hand-tuned | [R S63]; value hand-tuned |
| check `melody.chord_fit` | hand-tuned; sessions 016-027 measure 0.73-0.97 | hand-tuned; [R S7] |
| check `melody.phrase_rests` | hand-tuned (the v1 "runs of notes" check); on sessions 024-027 the runs measure 8.0, 8.0, 7.9 and 2.4 bars, so the value does not separate the weakest run | hand-tuned (the v1 "runs of notes" check); [R S7] |
| check `melody.given_intact` | the lessons log session 021 | [R S3] |
| check `melody.notes_only` | V2 2.1 | [R S1] |
| check `ledger.tempo_key_lock` | V2 2.1 | [R S1] |
| mix.general.R1 | "fix in the mix when you can" [R: docs/agents/mastering.md]; the master's EQ limits are -8/+4 dB per band and +2 dB for top-end boosts [R: docs/agents/mastering.md "Implementation"]; the default mix limit of ±4 dB per region, and no deficit over 2 dB above 5 kHz, follows from those and is otherwise hand-tuned. | [R S33, S34]; the default mix limit of ±4 dB per region, and no deficit over 2 dB above 5 kHz, follows from those and is otherwise hand-tuned |
| mix.general.R2 | the production research 2 (Aichinger et al. 2011: at 10% or less of solo loudness an instrument is not identified) [R]; the lead default of 35% is hand-tuned. | [R S10, S13]; the lead default of 35% is hand-tuned |
| mix.general.R3 | the production research 2 and section 6 item 2 [R]. | [R S10] |
| mix.general.R4 | "keep everything below about 120-200 Hz mono" [R: docs/agents/mastering.md "Principles"]; the 0.9 correlation default is hand-tuned. | [R S33]; the 0.9 correlation default is hand-tuned |
| mix.general.R5 | panning does nothing in mono, so separation must not depend on it alone [R: the production research 2, Houghton]; defaults (3 LU; 2 dB) are hand-tuned. | [R S10, S11]; defaults (3 LU; 2 dB) are hand-tuned |
| mix.general.R6 | the lessons log session 007 [R]; the -1 dBTP premaster default is hand-tuned (the master solves its own input drive). | [R S3]; the -1 dBTP premaster default is hand-tuned (the master solves its own input drive) |
| mix.general.R7 | measured lead-vocal levels by genre (Gerdes & Siedenburg 2023) [R: the production research 3; voice/MIXING.md 1]; ranges for instrumental leads are the genre's and start hand-tuned. A range set for the earlier reading (unweighted stem RMS, the lead against every other stem) is converted by the difference between the two readings measured on the same renders of the genre, or of its nearest measured band, and marked "converted from hand-tuned" (2026-12-01; the measurements are in each genre's checks.json note). | [R S16, S83]; ranges for instrumental leads are the genre's and start hand-tuned; A range set for the earlier reading (unweighted stem RMS, the lead against every other stem) is converted by the difference between the two readings measured on the same renders of the genre, or of its nearest measured band, and marked "converted from hand-tuned" (2026-12-01; the measurements are in each genre's checks.json note) |
| mix.general.R8 | the lessons log; the production research 4c (d) [R]. | [R S3, S23] |
| mix.general.R9 | "keep the dramaturgy measurable: section loudness contour within about 1 LU" [R: the production research section 6, remix rule 4]; the 1.5 LU default is hand-tuned from that. | [R S31]; the 1.5 LU default is hand-tuned from that |
| mix.general.R10 | the production research 2, point 5; the former voice/MIXING.md section 1 (roll reverbs off below about 150-200 Hz) [R]; the 150 Hz default is from those sources. | [R S10, S83]; the 150 Hz default is from those sources |
| mix.general.R11 | docs/agents/mastering.md "Stereo width" (2024 top-10 set: mean -8.5 LU, half between -10.9 and -6) [R]; ranges per genre, hand-tuned where unmeasured. | [R S35]; ranges per genre, hand-tuned where unmeasured |
| mix.general.R12 | the production research 2 (crest per region) and the lessons log remix pass (mid crest fell to 4.5 dB under stacked OTT) [R]; minimums per genre, hand-tuned. | [R S4, S10]; minimums per genre, hand-tuned |
| mix.general.R13 | the lessons log, remix pass ("undo the old-curve carving first": notches of 5-11 dB at a kick's own fundamental caused most misses) [R]; the 6 dB default is hand-tuned; warn. | [R S4]; the 6 dB default is hand-tuned; warn |
| mix.general.R14 | the production research 2, point 1; producer-workflow.md 4 [R]. | [R S10, S2] |
| mix.general.R15 | the production research 2 (Senior) [R]. | [R S10, S12] |
| mix.general.R16 | voice/MIXING.md 1 ("a voice far wetter than its band" was a recurring fault) [R]. | [R S83] |
| mix.general.R17 | V2 section 4 (locks) [R]; the lessons log session 007 (true silence before the release) [R]. | [R S1, S3] |
| mix.general.R18 | the production research 2 (Houghton; Senior) [R]. | [R S10, S11, S12] |
| mix.general.R19 | the production research 2, point 4 [R]. | [R S10] |
| mix.general.R20 | the lessons log session 008 and remix pass [R]. | [R S4] |
| mix.general.R21 | the production research 1 [R]. | [R S9] |
| mix.general.R22 | the lessons log, remix pass, session 012 [R]. | [R S4] |
| mix.general.R23 | the production research 2, point 7; the lessons log remix pass [R]. | [R S10, S4] |
| mix.general.R24 | the lessons log [R]. | [R S3] |
| mix.general.R25 | the lessons log session 011 [R]. | [R S3] |
| mix.general.R26 | the production research 4b [R]; the first v2 retro (session 028: a solo-into-valley seam at bar 69 surfaced only at the holistic pass) [R: docs/v2/retros.md]. | [R S22, S6] |
| mix.general.R27 | De Man, Leonard, King & Reiss 2014 (lead vocal -2.65 LU, kick -13.2, snare -16.8, other drums -12.7 against the mix) [R]; Kolarik, Moore, Zahorik, Cirstea & Pardhan 2016 [R]; a listener's feedback on 029 ("push the percussion back; it competes with the lead guitar"), where the lead sat -1.1 to +1.5 LU over the kit [R: measured]. | [R S41, S43, S5] |
| mix.general.R28 | De Man, McNally & Reiss 2017 (every mix at -9 LU RRL or over was judged too reverberant, -14 LU was the desirable level, and the direct-to-reverberant JND is about 5-6 dB, so -20 is the desirable level less one JND) [R]; Senior, SOS 2008; Heimer, SOS 2025 (one room algorithm for the whole kit; depth from pre-delay and high-frequency roll-off) [R]; the 60% share is hand-tuned; a listener's feedback on 029 ("the instruments sound as if they come from different acoustic spaces"): its returns sat at -28.5 LU, the lead outside the shared room [R: measured]. | [R S42, S12, S44, S5]; the 60% share is hand-tuned |
| mix.general.R29 | Kahles, Esqueda & Välimäki 2019 (ANMR; -10 dB separates audible from inaudible aliasing in their listening tests; 8x oversampling) [R]; Esqueda, Bilbao & Välimäki 2016 (aliasing as beating, inharmonicity and heterodyning) [R]; the 75 dB SPL listening level is hand-tuned; a listener's feedback on 029 ("EQ makes some frequencies sound broken"): gtrL's amp read -6.8 dB [R: measured]. | [R S45, S5]; the 75 dB SPL listening level is hand-tuned |
| mix.general.R30 | Kolarik et al. 2016 (level, then direct-to-reverberant ratio; both together best) [R]; Heimer, SOS 2025 (depth of field: pre-delay and high-frequency roll-off move a source back) [R]; mix.general.R14 [R]. | [R S43, S44] |
| mix.general.R31 | the owner's port decision, 2026-12-01 [R]. | [R S84] |
| check `mix.trial_master` | docs/agents/mastering.md "Trial master" (measured on 028) | [R S34] |
| check `clarity.masked_share` | Aichinger et al. via the production research; lead value hand-tuned | [R S10, S13]; lead value hand-tuned |
| check `clarity.lowmid_crowd` | the production research | [R S10] |
| check `clarity.role_empty` | the production research | [R S10] |
| check `mix.low_end_mono` | docs/agents/mastering.md; value hand-tuned | [R S33]; value hand-tuned |
| check `mix.headroom` | the lessons log session 007; value hand-tuned | [R S3]; value hand-tuned |
| check `mix.lead_level` | Gerdes & Siedenburg for voices; per genre otherwise | [R S16]; per genre otherwise |
| check `phone.top_end` | MANUAL.md | [R S80] |
| check `ring.tone` | the production research 4c | [R S23] |
| check `seams.unprepared_swap` | the production research 4b, calibrated on 6 tracks | [R S22] |
| check `mix.section_contour` | the production research remix rule 4; hand-tuned | [R S31]; hand-tuned |
| check `mix.returns_filtered` | Houghton; White (via the repo docs) | [R S11]; White (via the repo docs) |
| check `mix.width` | docs/agents/mastering.md; per genre | [R S33]; per genre |
| check `clarity.crest` | the production research 2; per genre | [R S10]; per genre |
| check `mix.front_back` | De Man et al. 2014; Kolarik et al. 2016 | [R S41, S43] |
| check `mix.shared_space` | De Man et al. 2017; Senior 2008; Heimer 2025; share hand-tuned | [R S42, S12, S44]; share hand-tuned |
| check `mix.aliasing` | Kahles et al. 2019; listening level hand-tuned | [R S45]; listening level hand-tuned |
| palette.general.R1 | V2 8.2, 8.3, section 12 [R]. | [R S1] |
| palette.general.R2 | the production research section 6, engine item 2 [R]; the vocabulary is `engine/eqmaps.json` `_roles`. Calibrated on sessions 016-027: accepting only the rows of the genre's own map failed 5 of the 12 for `perc`, `bells` and `texture` tracks, which are now a warning. | [R S31, S80, S7] |
| palette.general.R3 | the production research 2, layer census [R]; the list of core roles is the genre's. | [R S10]; the list of core roles is the genre's |
| palette.general.R4 | "one layer owns each role", Native Instruments, via the production research 1 [R]; the 35% share is hand-tuned. | [R S9]; the 35% share is hand-tuned |
| palette.general.R5 | "only the sub lives below about 150 Hz" (Cold Rush), "only use the sounds in the frequency ranges you want them to be active in" (van Buuren), via the production research 1 [R]; 12 dB is hand-tuned. Acoustic genres override it (a piano's low octave is not a fault). | [R S9]; 12 dB is hand-tuned; Acoustic genres override it (a piano's low octave is not a fault) |
| palette.general.R6 | the mid-bite role, the production research 1 [R]; 12 dB is hand-tuned. Not applied in `vocal_ready` mode (there is no lead). | [R S9]; 12 dB is hand-tuned; Not applied in `vocal_ready` mode (there is no lead) |
| palette.general.R7 | the production research 4c (d), ECMA-74 prominence, calibrated on session 019 [R]. | [R S23] |
| palette.general.R8 | the lessons log "The top end is where synthesized noise gives itself away" [R]. | [R S3] |
| palette.general.R9 | "successful layering is all about contrast" (Native Instruments), via the production research 1 [R]. | [R S9] |
| palette.general.R10 | the production research section 5, item 7 [R]. | [R S32] |
| palette.general.R11 | V2 section 9 [R]. | [R S1] |
| palette.general.R12 | the production research 1 [R]. | [R S9] |
| palette.general.R13 | the production research 4, point 4 [R]. | [R S17] |
| palette.general.R14 | the lessons log session 017 [R]. | [R S3] |
| palette.general.R15 | the lessons log session 008 [R]. | [R S3] |
| palette.general.R16 | the lessons log session 004 [R]. | [R S3] |
| palette.general.R17 | the lessons log, remix pass, session 008 [R]. | [R S4] |
| palette.general.R18 | the production research 1 and section 6, process item 3 [R]. | [R S9, S31] |
| palette.general.R19 | Kahles, Esqueda & Välimäki 2019 (-10 dB ANMR audibility threshold; naive hard clipping audible above about 554 Hz) [R]; Esqueda, Bilbao & Välimäki 2016 [R]; a listener's feedback on 029 ("frequencies sound broken"): of its stages only gtrL's `cleanguitar` amp at drive 3.0 folded audibly (-6.8 dB ANMR; gtrR at drive 2.2 read -11.8, the lead's 34 dB `drive` after a +6 dB high shelf -31.7) [R: measured]. | [R S45, S5] |
| palette.general.R20 | the owner's port decision, 2026-12-01 (a complete instrument change in both modes) [R]. | [R S84] |
| palette.general.R21 | a delay line swept by d(t) = D sin(2πrt) shifts its copy's pitch by the ratio 1 - d'(t), at most 1 + 2πrD (the Doppler shift of a moving read head) [R: computed]; the engine's `chorus` fx (pedalboard Chorus) measured on a 440 Hz sine, depth 0.05/0.1/0.25/0.45 at 0.8 Hz: ±4.4/8.7/22/39 cents, so its sweep is depth × 10 ms [R: measured, 2026-12-02]; track 030 (retro G9): the clean guitars' solo stems within 3 cents, their ±33-40 cent chorus heard by the owner as out of tune [R: measured]; the 15 cent line is hand-tuned. | [R S80]; 15 cents hand-tuned |
| check `palette.in_pool` | V2 8.2, section 12 | [R S1] |
| check `palette.roles_declared` | the production research; engine/eqmaps.json; sessions 016-027 | [R S10, S80, S7] |
| check `clarity.role_empty` | the production research 2; core roles per genre | [R S10]; core roles per genre |
| check `ring.tone` | the production research 4c, calibrated | [R S23] |
| check `phone.top_end` | MANUAL.md; the lessons log | [R S80, S3] |
| check `mix.aliasing` | Kahles et al. 2019; listening level hand-tuned | [R S45]; listening level hand-tuned |
| parts.general.R1 | instrument ranges [B: Adler]; pool data. | [B S73]; pool data |
| parts.general.R2 | critical bandwidth and consonance [B: Plomp & Levelt 1965]; arranging practice [B: Pease & Pullig 2001]; the defaults (thirds and fourths from C3, 131 Hz; seconds from F3, 175 Hz) are a hand-tuned simplification of the published tables. Drums and unpitched percussion are exempt; genres with drones or clusters override it. | [B S78, S79]; the defaults (thirds and fourths from C3, 131 Hz; seconds from F3, 175 Hz) are a hand-tuned simplification of the published tables; Drums and unpitched percussion are exempt; genres with drones or clusters override it |
| parts.general.R3 | V2 2.1 (Harmony owns the chart, Parts voices it) [R]; defining tones [B: Levine 1995]. Share threshold: 95% of chord spans, hand-tuned. This check, R2's and R9's read only the notes of the patterns the parts layer defines: a part written on the lead's own track (an octave double) brings none of the melody's notes with it. A declared doubling of the lead (a pattern or track named `doubling` in `parts.marks.functions`, or a parts pattern on a lead track) is exempt where its note starts with a melody note at the unison or an octave: it follows the melody, passing notes included. | [R S1]; [B S72]; Share threshold: 95% of chord spans, hand-tuned; This check, R2's and R9's read only the notes of the patterns the parts layer defines: a part written on the lead's own track (an octave double) brings none of the melody's notes with it; A declared doubling of the lead (a pattern or track named `doubling` in `parts.marks.functions`, or a parts pattern on a lead track) is exempt where its note starts with a melody note at the unison or an octave: it follows the melody, passing notes included |
| parts.general.R4 | producer-workflow.md 5 [R]; the 80% default is hand-tuned; walking and melodic bass styles set their own value. | [R S2]; the 80% default is hand-tuned; walking and melodic bass styles set their own value |
| parts.general.R5 | pitch proximity and masking [V: Huron 2001, abstract]; the 20% default is hand-tuned above what the control measured (the two best-ranked runs of sessions 024-027 sit at 13% and 15%, so the first value of 10% failed them). | [V S67]; [R S7]; values hand-tuned |
| parts.general.R6 | the production research 2 and section 6 item 2: Aichinger et al. 2011 (instruments at 10% or less of their solo loudness were not identified); the limit of four in the low-mid is hand-tuned there [R]. | [R S10, S13]; the limit of four in the low-mid is hand-tuned there [R] |
| parts.general.R7 | efficient voice leading [B: Tymoczko 2011; Huron 2001]; the default of 3.5 semitones is hand-tuned above what the control measured (the best-ranked run of sessions 024-027 moves 3.1 semitones per voice, so the first value of 2.5 failed it); warn. Parts the genre voices in parallel blocks (power chords, planing) are exempt by config. | [B S67, S75]; [R S7]; values hand-tuned; warn; Parts the genre voices in parallel blocks (power chords, planing) are exempt by config |
| parts.general.R8 | "leave room for a vocal in the 300 Hz-3 kHz zone" [R: the beat-craft notes 4]; V2 section 9 [R]; the occupancy threshold of 1.5 is hand-tuned. | [R S8, S1]; the occupancy threshold of 1.5 is hand-tuned |
| parts.general.R9 | the traditional rule, explained by tonal fusion [V: Huron 2001, abstract]. | [V S67] |
| parts.general.R10 | [B: Owsinski]; "contrast, not copies" [R: the production research 1]. | [B S46]; [R S9] |
| parts.general.R11 | producer-workflow.md 5 [R]; JAZZ.md (comping answers phrase by phrase) [R]. | [R S2, S58] |
| parts.general.R12 | form.general.R12; producer-workflow.md 4 [R]. | form.general.R12; [R S2] |
| parts.general.R13 | the lessons log session 018 [R]. | [R S3] |
| parts.general.R14 | the production research 2, point 1 [R]. | [R S10] |
| parts.general.R15 | JAZZ.md [R]. | [R S58] |
| parts.general.R16 | [B: Adler; Rimsky-Korsakov, *Principles of Orchestration*]. | [B S73] |
| parts.general.R17 | the production research 2, point 7 [R]. | [R S10] |
| parts.general.R18 | the lessons log session 013 [R]. | [R S3] |
| parts.general.R19 | the production research section 6, process item 3 [R]. | [R S31] |
| check `parts.low_interval_limit` | Plomp & Levelt; Pease & Pullig; values hand-tuned | [R S78, S79]; values hand-tuned |
| check `parts.chart_fidelity` | Levine; share hand-tuned | [R S72]; share hand-tuned |
| check `parts.lead_clearance` | sessions 024-027 (the best runs 13-15%); hand-tuned above that | [R S7]; hand-tuned above that |
| check `clarity.masked_share` | the production research 2 (Aichinger et al.) | [R S10, S13] |
| check `clarity.role_empty` | the production research 2; core roles per genre | [R S10]; core roles per genre |
| check `clarity.lowmid_crowd` | the production research section 6 (hand-tuned there) | [R S31]; values hand-tuned |
| check `parts.voice_motion` | sessions 016-027 (the best control run 3.1); hand-tuned above that | [R S7]; hand-tuned above that |
| check `parts.parallels` | traditional rule; Huron 2001 | traditional rule; [R S67] |
| performance.general.R1 | phrase-level dynamics [B: Todd 1992; KTH phrase arch]; "shape velocity as a phrase, don't just randomize it" [R: the beat-craft notes 1]. Calibrated on sessions 022-027: the first value of the range (0.15 on a 0-1 scale) was reached in only 18-25% of the phrases of the three best-ranked control runs, whose phrases are 5-7 notes long; at 0.05 the shaped leads reach 83-100%. The correlation is taken over the whole line (control runs 0.70-0.86; one flat published lead -0.12), since inside a phrase of a few notes it is noise. The 70% share and the 0.1 stay hand-tuned. | [B S51, S52]; [R S8, S7]; at 0.05 the shaped leads reach 83-100%; The 70% share and the 0.1 stay hand-tuned |
| performance.general.R2 | consistent placement and moderate size [R: JAZZ.md, Nelias et al. 2022; Senn et al. 2016]; structured variation [R: Hennig et al. 2011]; defaults (SD 4-25 ms or a declared placement; no onset beyond 60 ms unless marked rubato) are hand-tuned; the autocorrelation of 0.2 separates the weakest control run (0.08) from the other three (0.60-0.81) on sessions 024-027, two of which have an SD under 4 ms and pass by their declared placement. Grid-tight genres switch it off. | [R S18, S57, S58, S19, S7]; defaults (SD 4-25 ms or a declared placement; no onset beyond 60 ms unless marked rubato) are hand-tuned; Grid-tight genres switch it off |
| performance.general.R3 | articulation as a structural and emotional cue [B: KTH; Juslin & Laukka 2003]; the 10% minimum share is hand-tuned. | [B S48, S51]; the 10% minimum share is hand-tuned |
| performance.general.R4 | [I] from wind and vocal practice. The 10 s maximum is calibrated on the owner-ranked control runs (sessions 024-027): the longest unbroken stretch is 121.9 s and 16.8 s in the two weakest and 6.6 s and 4.6 s in the two best. The 250 ms gap is hand-tuned. | [I]; [R S7]; The 250 ms gap is hand-tuned |
| performance.general.R5 | vibrato rate [B: Prame 1994]; brightness and level [B: Benade 1976]; defaults (notes over 600 ms; 60% of them; rate 4.5-7 Hz) are hand-tuned; on sessions 024-027 the weakest run measures 15% and the other three 100%. Plucked, struck, organ and drone leads are not measured (the family table above). | [B S55]; defaults (notes over 600 ms; 60% of them; rate 4.5-7 Hz) are hand-tuned; [R S7] |
| performance.general.R6 | genre configs; the shared default (0-25% of lead notes; at most 2 consecutive) is hand-tuned. | genre configs; the shared default (0-25% of lead notes; at most 2 consecutive) is hand-tuned |
| performance.general.R7 | dynamics as a primary expressive cue [B: Juslin & Laukka 2003]; the 4 LU default is hand-tuned. (The v1 "loudness span" writing check, applied to the lead.) | [B S48]; the 4 LU default is hand-tuned. (The v1 "loudness span" writing check, applied to the lead.) |
| performance.general.R8 | V2 section 5 (locks); the lessons log session 021 [R]. | [R S1, S3] |
| performance.general.R9 | JAZZ.md; the lessons log session 021 [R]; threshold per genre. | [R S58, S3]; threshold per genre |
| performance.general.R10 | V2 sections 9, 12 [R]. | [R S1] |
| performance.general.R11 | [B: KTH phrase arch; Todd 1992; Palmer 1997]. | [B S51, S52] |
| performance.general.R12 | [B: Juslin & Laukka 2003]; the lessons log session 004 (articulation decided the feeling) [R]. | [B S48]; [R S3] |
| performance.general.R13 | [I] from ornamentation practice; genre configs. | [I]; genre configs |
| performance.general.R14 | repetition with variation [R: the production research 4b, 4c]; imperfection by structure [R: the production research 4]. | [R S22, S23, S17] |
| performance.general.R15 | V2 2.1 ("the lead comes first, then exposed ensemble lines") [R]. | [R S1] |
| performance.general.R16 | the lessons log session 021 [R]; [B: Berliner 1994]. | [R S3]; [B S56] |
| performance.general.R17 | [I]. | [I] |
| performance.general.R18 | KTH [V]; Senn et al. 2016 [R]. | [V S51]; [R S18] |
| performance.general.R19 | [I]. | [I] |
| performance.general.R20 | the production research 4, point 5; the lessons log session 014 [R]. | [R S17, S3] |
| performance.general.R21 | the lessons log sessions 008, 009 [R]. | [R S3] |
| performance.general.R22 | [I]; the production research 4 (the entry of a voice as a trigger) [R]. | [I]; [R S17] |
| performance.general.R23 | the production research 4, point 4 [R]. | [R S17] |
| performance.general.R24 | the lessons log session 021 [R]. | [R S3] |
| check `performance.velocity_shape` | calibrated on sessions 022-027 (range); share and autocorrelation hand-tuned | [R S7]; share and autocorrelation hand-tuned |
| check `performance.timing_feel` | sourced direction; autocorrelation checked on sessions 024-027; the rest hand-tuned | sourced direction; [R S7]; the rest hand-tuned |
| check `performance.breath` | 10 s calibrated on sessions 024-027; the gap hand-tuned | [R S7]; the gap hand-tuned |
| check `performance.long_note_motion` | Prame 1994 for the rate; rest hand-tuned (sessions 024-027: 15% against 100%) | [R S55, S7]; values hand-tuned |
| check `performance.melody_intact` | V2 section 5; the lessons log session 021 | [R S1, S3] |
| check `performance.vocal_ready` | V2 9, 12 | [R S1] |
| song.general.R1 | V2 2.1, "A merged step owns the layers of every step it merges" [R]. | [R S1] |
| song.general.R2 | V2 2.1 [R]. | [R S1] |
| song.general.R3 | contrast between verse and chorus in register and rhythm [B: Perricone 2000]; defaults (2 semitones, or a 25% difference in median note length) are hand-tuned; warn. Genres with one section form switch it off. | [B S69]; defaults (2 semitones, or a 25% difference in median note length) are hand-tuned; warn; Genres with one section form switch it off |
| song.general.R4 | [B: Perricone 2000]; documented triggers of strong responses (new harmony, a line stepping out) [R: the production research 4]. | [B S69]; [R S17] |
| song.general.R5 | V2 2.1, section 5 [R]. | [R S1] |
| song.general.R6 | producer-workflow.md 4, 7 [R]. | [R S2] |
| song.general.R7 | the production research 4 [R]; [I]. | [R S17]; [I] |
| song.general.R8 | the lessons log session 007 [R]. | [R S3] |
| song.general.R9 | the owner's port decision, 2026-12-01 (essence: theme, feeling and recognisable elements as a reference) [R]. | [R S84] |
| check `scope.layer_ownership` | V2 2.1 | [R S1] |
| check `song.section_contrast` | Perricone; values hand-tuned | [R S69]; values hand-tuned |
