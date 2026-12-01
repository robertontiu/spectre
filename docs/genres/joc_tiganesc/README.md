# Joc țigănesc (`joc_tiganesc`): the v2 genre

Romanian lăutar wedding dance music: the *joc țigănesc* (Romani dance tune) with a solo violin over guitar, bass and percussion. Converted to v2 on 2026-11-30 from the v1 joc brief (researched 2026-11-24/25 for session 010); that brief and its research copies were folded into this folder and retired on 2026-12-01. A flat genre: it inherits from no other ([V2.md](../../V2.md) 2.3). What this genre needs from the wider Romanian research (the regional map, the master settings per scene) is in its own step docs.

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

## Granularity: why this is its own genre

Both tests of V2 2.3 hold against its nearest neighbour, `romanian` (folk material in trap).
- **Workflow:** an acoustic dance band with no beat grid to fold into: Melody → Harmony → the țiitură (Groove and Parts as one) → Form → Performance, with Performance the main step and Detail skipped. The folk-for-trap genres run Melody → Palette → Groove (trap drums and 808) → Form → Parts → Performance → Detail.
- **Measured targets:** its own curve (`joc_taraf`), -13 LUFS against the -11 of the fusion and hip hop targets, 7-12 dB darker above 5 kHz than `ro_fusion` ([master.md](master.md)).

**Two strands became genres (2026-12-01).** The brass fanfare and the Transylvanian string band are the genres `fanfare` and `transylvania_strings`; this genre's strand list no longer names them, and `--genre joc --strand fanfare|transylvania_strings` stay as v1 aliases that master as those genres. What was flagged before the split: `taraf` and `wedding_band` share this workflow. `fanfare` (a brass lead; none of the violin rules apply) and `transylvania_strings` (a *slow* csárdás by a string trio with no percussion: "this brief's tempo doesn't apply") differ in ensemble, tempo and accompaniment, and each has its own measured or proxy target. By the granularity rule they are candidates for their own genres. They are kept as strands here because v1 has only master settings for them and no workflow knowledge; a brief that asks for either should be treated as outside this genre's rules until that research exists (open issue 1).

## What came from the v1 doc, and where it went

The v1 joc brief and its four research copies (tradition; violin idiom; band and patterns; mix and master) are retired; every musical fact is in a step doc:

| v1 section | Where it is now |
|---|---|
| Intro; "What 'joc țigănesc' is"; "The wedding" | brief.md "What a joc țigănesc is"; workflow.md |
| Configuration table | brief.md (length, tempo), groove.md (metre and feel), form.md (form, rate of change), mix.md and master.md (loudness, dynamics, tonal balance, low end, width) |
| "The mastering decision"; "Era assessment"; "Master settings per scene" | master.md (settings per strand, why -13, the measured bands and the fitted curve) |
| "The violin: what an expert will listen for" | performance.md "The lăutar violin"; melody.md (what stays out of the melody) |
| "The reference score: what it teaches" | melody.md (grammar, mode), performance.md (graces, bowing), harmony.md (implied harmony) |
| "Instruments and roles in a modern wedding band"; "Chitară rece" | palette.md, groove.md, parts.md; brief.joc_tiganesc.R3, palette.joc_tiganesc.R5, mix.joc_tiganesc.R4 |
| "Harmony and scales" | melody.md (mode), harmony.md (chords, cadences) |
| "Rhythm patterns per instrument" | groove.md (drums, claps), parts.md (bass, guitar), melody.md (the violin's cells) |
| "Nearest wrong feelings" | brief.md (the table), palette.md (nearest wrong sounds), groove.joc_tiganesc.R2, performance.joc_tiganesc.R13 |
| "Where the joc sits" (regions and scenes) | brief.md "Off the default cell"; the strands |
| "Engine mapping" | palette.md, performance.md (articulation marks), form.md (tempo ramps) |
| "What session 010 learned"; the v1 lessons (010, "Across genres") | brief.md, melody.md, form.md, groove.md, parts.md, performance.md, palette.md, mix.md (as "tested") |
| "Layering and EQ carving" | palette.md (roles), parts.md (doublings), mix.md (EQ map, glue, body) |
| the v1 mastering notes (joc rows) | master.md |
| "Sources" | below ("Research source list", "Sources") |

Dropped in the fold: the voice and singing material ("Vocals", "Mixing the voice", the voice-mode research, the vocalists among the listening references; wordless calls stay instruments), v1 engine procedure (`--genre joc` invocations, the A/B render folder, the violin synth's acoustics papers, which document engine code rather than the music), and session anecdotes that were not a rule's reason.

**Calibration history** (kept so old scorecards resolve): the first release of session 010 used the borrowed `rock` curve (Pestana et al. 2013, pop and rock number-one singles; its steep top was the closest of the measured curves to folk's "natural top-end decay") at -11 LUFS with `eq` 0.7; -11 was "a choice inside a sourced range" (folk masters -14 to -10). `joc_taraf` (103 Taraf de Haïdouks recordings, releases 1993-2015, fitted by `tools/refcurve.py`, which reproduces the hand-fitted medians within 0.4 dB) replaced the curve on 2026-11-25, and the loudness moved to -13 on 2026-11-26 (the owner's decision following the research; 010 was remastered at -13). The folk curve of Pestana et al. (Fig. 5) was never extracted (`tools/pestana_ltas.py` lists the folk group for when the figure is reachable). The measured lăutar curve was the interim fit to 100 recordings (releases 1992-2007), median loudness -13.2 LUFS (middle half -15.5 to -12.1); session 010 sat 3-5 dB over the taraf at 97-291 Hz and between the taraf and the `folk` tags on top.

**What was changed, and why**

| Change | Reason |
|---|---|
| The bass is cast on a sampled double bass first (v1: `ebass`, a bass guitar) | the bank now has one (`meatbass`), and a string bass is the taraf's own instrument; `ebass` stays as the fallback |
| Melody holds plain strains only; every ornament and bowing mark moved to Performance | V2 2.1: two crafts, two steps. v1 wrote them together |
| Harmony's chord-fit threshold lowered to 50% and "one harmonisation per strain" made a rule | new source: Rădulescu 1993 (the harmony aims at the stable points only; one formula per piece) |
| "One țiitură" made a mechanical rule | the same source, and session 010's own finding |
| The premaster may no longer peak above 0 dBFS (010's did, and "the master coped") | the shared mix rule (mix.general.R6) |
| A voice never replaces the violin | the research says the violin leads a dance; since 2026-12-01 there is no voice mode at all (instrumentals only) |
| Master default -13 (v1's Configuration table showed -11) | decided by the owner on 2026-11-26 from the measured -13.1; master.md shows -13 |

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
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). Wordless calls and shouts stay instruments in the dancers' layer.
- **Wordless calls and shouts** are instruments (owner decision 2026-12-01): `vox: "instrument"`, allowed in every mode, never the lead.

## Open issues

1. **Closed 2026-12-01: strands `fanfare` and `transylvania_strings`** are genres of their own (`fanfare`, `transylvania_strings`) and left this genre's strand list; their v1 master names stay as aliases.
2. **Closed 2026-12-01: voice mode** was removed with voice work (instrumentals only).
3. **The cimbalom is an own synth** and has never been compared against a reference recording in a blind A/B (V2 8.4 asks the owner's ear for own synths). The same holds for `violin` as a lăutar lead, though session 010 was approved with it.
4. **No pan flute (nai)** exists as sample or synth; cobza and taragot are stand-ins.
5. **The master target stands on one band** (Taraf de Haïdouks, 103 recordings, 1993-2015); today's wedding bands are unmeasured (`ro_fusion` is a proxy); the folk curve of Pestana et al. was never extracted. True peak, LRA, PLR and width of lăutar releases are unmeasured: the LRA, PLR and width thresholds are hand-tuned.
6. **The term has no fixed definition** in the sources: "treat it as a performers' label". The reference score is one simplified teaching part; the thresholds derived from it (grace placement, ornament density floor, strain lengths, scale membership) are hand-tuned starting values.
7. **Microtonal intonation** (leading tones pulled up, the wide augmented second) is described in the sources; whether the engine's `violin` accepts per-note pitch offsets is not documented.
8. **No Groove + Parts merge doc** exists in the shared library; the merge is described in workflow.md.
9. **New thresholds have not been run on a track.** Session 010 predates the layers; running the new checks on it would calibrate them (its guitar chop never changed, its violin has graces on beats).
10. **Rădulescu 1993 was read through a summarising fetch** with quotations, not page by page; the quotations are as returned. The claims taken from it are general (melody first, one formula per piece, cadence on the tonic) and agree with v1's sources.

## Research source list

The sources behind the v1 research, which the ids below cite through it:

- Wikipedia, "Romanian folk violin": https://en.wikipedia.org/wiki/Romanian_folk_violin (read via the mirror https://wiki.krisyotam.com/content/wikipedia_en_all_nopic_2026-03/Romanian_folk_violin)
- Wikipedia, "Lăutărească music": https://en.wikipedia.org/wiki/L%C4%83ut%C4%83reasc%C4%83_music (mirror: https://wiki.krisyotam.com/content/wikipedia_en_all_nopic_2026-03/L%C4%83ut%C4%83reasc%C4%83_music)
- Wikipedia, "Gypsy style": https://en.wikipedia.org/wiki/Gypsy_style ; Wikipedia, "Cobza": https://en.wikipedia.org/wiki/Cobza
- **BEI** M. H. Beissinger, "Romani (Gypsy) Music-Making at Weddings in Post-Communist Romania", Folklorica 2007: https://journals.ku.edu/folklorica/article/view/3757
- Hiebert & Beissinger, lăutari in the 20th century, Musicology Today 50: https://musicologytoday.ro/50/MT50studiesHiebertBeissinger.pdf
- **STO** V. A. Stoichiță, Journal of Sonic Studies (2024), on recording Rom lăutari (the plate reverb "with a long audible tail"; a wedding band heard from 200 m away): https://researchcatalogue.net/view/2623369/2623376
- "Lăutărie Then and Now", The Attic: https://theatticmag.com/features/2409/l%C4%83ut%C4%83rie-then-and-now%3A-inside-romania's-romani-musical-heritage.html
- **ROMM** RomArchive, "Manele": https://www.romarchive.eu/en/music/balkan/manele/
- "Dans Țigănesc Rar, Dans Țigănesc Repede" (dance notes, Muntenia, taught by Theodor Vasilescu): https://socalfolkdance.org/dances/D/Dans_Tiganesc_Rar-Dans_Tignanesc_Repede.pdf
- Hungaricana / ZTI folk music archive, "joc ţigănesc", Ördöngösfüzes 1972: https://zti.hungaricana.hu/en/82189
- BabaYaga Music, Romanian music (primaș, contra, bowing): https://www.babayagamusic.com/Music/romanian-music.htm
- eliznik, Romanian percussion: https://eliznik.org.uk/traditions-in-romania/traditional-music/percussion/
- Types of ornaments in traditional instrumental music (abstract): https://doaj.org/article/dc854ca39618413bb55220b1448e4ba0
- R. Timmers & P. Desain, "Vibrato: questions and answers from musicians and science" (2003): https://www.mcg.uva.nl/mmm-2003/papers/mmm-35/mmm-35.html
- AcousticBrainz (Taraf de Haïdouks, length and estimated tempo, 94-172 bpm, algorithmic): https://acousticbrainz.org/14c059d4-b4ff-4072-b80e-cf2ea445dfcc (A la Turk, 6:08), https://acousticbrainz.org/784f3c92-fb0f-45ce-a71b-47453ccbb375 (Turceasca a lu Kalo, 5:21), https://acousticbrainz.org/c2258465-e8f4-450f-89c2-6f0854a07fe2 (Leliță cîrciumăreasă, 2:51), https://acousticbrainz.org/5054d66c-9bb2-413d-aaf5-9e3877b3f7c8 (Turceasca, 6:09), https://acousticbrainz.org/4ae7b894-a617-44ec-a017-0b1a47325f59 (Sîrba, 3:19), https://acousticbrainz.org/5871fb81-9c68-4f38-908c-c22dfc6d9e86 (Tot taraful, 7:14), https://acousticbrainz.org/05708f12-d794-45f4-9249-564f22a4ff00 (Azi eram frumoasă jună, 4:34)
- Mastering: Sage Audio, https://www.sageaudio.com/articles/mastering-for-folk-music ; RoEx, https://www.roexaudio.com/blog/what-lufs-should-i-master-at ; iZotope 2024, https://www.izotope.com/en/learn/mastering-trends ; Pestana, Ma, Reiss, Barbosa & Black 2013 (Table 2, Fig. 5), https://joshreiss.github.io/documents/2013/Pestana%20Ma%20Reiss%20-%20AES135.pdf
- Mixing: iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, "How to achieve better separation in your mixes", Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, "Q. What should I EQ to improve my muddy mixes?", Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes ; Thinkspace Education, "Great mixing advice can ruin your orchestral mix": https://thinkspace.ac.uk/blog/great-mixing-advice-can-ruin-your-orchestral-mix/ ; Beat Kitchen, "Orchestral mixing" (the 2:1, 1-2 dB bus compressor): https://beatkitchen.io/guides/orchestral/11-orchestral-mixing/ ; a professional trance producer's EQ map (2026, the [P] ranges of the map)
- Measurement: MusicBrainz search API and AcousticBrainz low-level data (CC0; https://acousticbrainz.org/), measured 2026-11-25 (100 and 103 Taraf de Haïdouks recordings, 2,084 tracks tagged `folk`, `balkan`, `romanian folk` 1995-2017, 125 by Fanfare Ciocărlia, 44 by Mahala Raï Banda)
- **Rădulescu 1993** S. Rădulescu, "L'accompagnement harmonique dans la musique paysanne roumaine", *Cahiers d'ethnomusicologie* 6: http://journals.openedition.org/ethnomusicologie/1388 (read through a summarising fetch with quotations)
- **Adler** S. Adler, *The Study of Orchestration* (violin double stops)
- The reference score: "Joc țigănesc - Tutorial", arranged by ViolinSAcademy (MusicXML, supplied for style only; not in the repo, not to be copied).
- The regional map ("Off the default cell" in brief.md) rests on: **RTM** Wikipedia, "Romanian traditional music" (the dialect table after Bartók and Brăiloiu): https://en.wikipedia.org/wiki/Romanian_traditional_music ; **eliznik** under https://eliznik.org.uk/traditions-in-romania/ : EZ-inst `traditional-music/taraf-ensembles/typical-instrumentation-by-region/`, EZ-vio `traditional-music/violins/`, EZ-tam `traditional-music/tambal/`, EZ-brass `traditional-music/brass-and-fanfare/`, EZ-tar `traditional-music/reed-instruments/taragot/`, EZ-aksak `traditional-dance/chain-dances/danubian-asymmetric-rhythm-dances/`, EZ-banatbrau `traditional-dance/chain-dances/braul/banat-braul/`, EZ-invart `traditional-dance/couple-dances/invartita-turning-dances/`, EZ-strig `traditional-dance/strigaturi-and-comanda/` ; **MAR** S. Rădulescu with J. Bouët, notes to *Romania: Festive Music from the Maramureş Region* (Smithsonian Folkways UNES 08310, 2013): https://folkways-media.si.edu/docs/folkways/artwork/UNES08310.pdf ; **MEZ** Y. Kotansky, "Mezőségi táncok": https://socalfolkdance.org/articles/mezosegi_tancok_kotansky.htm ; **BUZA** notes to *Buza: Original Village Music from the Transylvanian Plain* (Fonó, 2011): https://fono.hu/en/webshop/termek/buza-eszak-mezosegi-nepzene/ ; BEI, STO, ROMM as above. Table cells: the term (BUZA, MEZ); accompaniment (EZ-vio, EZ-tam, MAR); percussion (EZ-inst, RTM); lead (EZ-inst, EZ-brass, EZ-tar); metre (EZ-aksak, EZ-banatbrau, EZ-invart); shouts (EZ-strig, MAR); sound (BEI, STO, MAR, ROMM).

## Sources

The ids that the step and review docs cite (`[R S3]`: the evidence tag, then the id). Tags as in [docs/steps/README.md](../../steps/README.md) "Evidence labels". The v1 documents named here were retired on 2026-12-01 when their knowledge was folded into this folder; they are in git history.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

- **S1** [R] function first (producer-workflow.md 7)
- **S2** [R] the v1 joc research (tradition), "What joc țigănesc is" (Hungaricana/ZTI archive; SoCal Folk Dance notes; Wikipedia "Lăutărească music" and "Romanian folk violin"; RomArchive "Manele"; The Attic)
- **S3** [R] tradition.md "The wedding"
- **S4** [R] tradition.md "Nearest wrong feelings"
- **S5** [R] tradition.md "Where the joc sits"
- **S6** [R] the v1 joc research (mix-and-master), Configuration. Notes: "the violin taking more risks" . (Read with performance.general.R14.)
- **S7** [R] AcousticBrainz estimates 94-172 for seven Taraf de Haïdouks recordings (algorithmic)
- **S8** [R] same
- **S9** [R] genres.json
- **S10** [R] the v1 joc research (violin-idiom)
- **S11** [R] tradition.md "the tourist cliché"
- **S12** [R] Configuration, Tempo. Notes: "tempo rises round by round and accelerates at the end"; "tempo rises round by round and accelerates at the end"
- **S13** [R] the v1 lessons, 010. Notes: "brief numbers are readings, not orders"; "the climb-only arc with subtraction inside it"; "it read best when the band was held back for the first fused pass"; "at slow tempos 16ths pick up vibrato (mark `nv`)"; "`d=` double stops accept pairs no violin can play (hand-check playability; a same-pitch unison renders well)"
- **S14** [R] session 010 ran 100 → 140 after a door at 50
- **S15** [R] the v1 joc research (band-and-patterns). Notes: "Chitară rece" . (This sharpens brief.general.R9 for the genre's two known cases.)
- **S16** [R] the v1 lessons, "Across genres", 010
- **S17** [R] the v1 joc research (mix-and-master)
- **S18** [R] violin-idiom.md. Notes: "vibrato only on notes long enough to bloom ... none on 16ths"
- **S19** [R] the v1 joc research (mix-and-master), Configuration, Form
- **S20** [R] band-and-patterns.md. Notes: "let them join as the wedding heats up"; "a fully cold violin loses the wide, slow vibrato that defines the lăutar sound, so somewhere around 0.3-0.6 keeps both"
- **S21** [VR] Rădulescu 1993. Notes: "la dernière moitié de la phrase cadentielle est obligatoirement harmonisée par l'accord de la tonique"; "l'accompagnement d'une certaine pièce recourt à une seule țiitură"
- **S22** [R] [workflow.md](workflow.md) "Lead modes"
- **S23** [R] [workflow.md](workflow.md)
- **S24** [R] Configuration, Form. Notes: "rounds of a dance tune"; "the primaș plays preludes and interludes"; "strains of 8 or 16 bars of 2/4"; "the opening two-bar cell returns near the end"
- **S25** [R] the v1 joc research (tradition) "The tourist cliché"
- **S26** [R] band-and-patterns.md, violin-idiom.md
- **S27** [R] docs/v2/instrument-research.md 5
- **S28** [R] instrument-research.md 4
- **S29** [R] the v1 joc research (tradition)
- **S30** [R] mix-and-master.md "Layer roles". Notes: "one player, two layers by construction"; "one bass ... the only low instrument besides the drum"
- **S31** [R] Configuration, Role
- **S32** [R] Configuration, "Low end and width"
- **S33** [R] the v1 joc research (tradition) "Nearest wrong feelings"
- **S34** [R] band-and-patterns.md "Chitară rece". Notes: "no `ott`, no `clip`, no air layer"
- **S35** [R] mix-and-master.md "How to build it"
- **S36** [R] mix-and-master.md "Layer roles", "How to build it". Notes: "use it only where the tune climbs"
- **S37** [R] session 010 used 0.45
- **S38** [R] mix-and-master.md "An acoustic band is not carved like a synth mix"
- **S39** [R] band-and-patterns.md "What session 010 learned"
- **S40** [R] the v1 joc research (voice mode; in git history) "The space musicians ask for"
- **S41** [R] Stoichiță 2024
- **S42** [R] mix-and-master.md. Notes: "use it only where the tune climbs"
- **S43** [R] instrument-research.md
- **S44** [R] conventional accompaniment harmony (producer-workflow.md 7)
- **S45** [R] the v1 joc research (mix-and-master), Configuration, "Meter and feel"
- **S46** [R] the v1 joc research (tradition) "Chaos"
- **S47** [R] tradition.md. Notes: "a door, not the room"; "wailing vibrato on everything ... a sobbing violin" is the tourist cliché . (This is performance.general.R13 made specific; the two are judged as one goal.)
- **S48** [V] R
- **S49** [R] the v1 lessons 019. The engine's `R`/`T` roll marks must be checked against this
- **S50** [R] Configuration, "Rate of change". Notes: "something changes every strain"; "something changes every strain: ... an ornament level, an instrument in or out"
- **S51** [R] hand-tuned there
- **S52** [R] Configuration. Notes: "a clear duple pulse in the accompaniment"
- **S53** [R] tradition.md "The mournful doina"
- **S54** [R] Configuration, Dynamics. Notes: "a quieter slow opening, the climax loudest"
- **S55** [R] docs/steps/form.md (DJ genres only)
- **S56** [R] mix-and-master.md "Era assessment"
- **S57** [R] docs/steps/parts.md
- **S58** [V] Rădulescu 1993: the band must "synchroniser leurs changements harmoniques"
- **S59** [R] the v1 joc research (tradition) "Where the joc sits"
- **S60** [R] the v1 lessons 010
- **S61** [R] measured string vibrato 5.5-8 Hz, 0.2-0.35 semitones (Timmers & Desain 2003)
- **S62** [B] Adler, *The Study of Orchestration*
- **S63** [R] the v1 joc research (tradition) "The wedding"
- **S64** [R] violin-idiom.md "Intonation"
- **S65** [R] the v1 joc research (voice mode), removed with voice work, in git history
- **S66** [R] the v1 joc research (voice mode; in git history), Stoichiță 2024
- **S67** [R] the v1 joc research (band-and-patterns) "What session 010 learned"
- **S68** [R] 010's top
- **S69** [M] measured on the published session 010, the only joc track: its rounds -7.3 to -4.0 LU, the rara -2.9, the prelude +1.1. The earlier hand-tuned 1-4 LU (unweighted) read -9.4 to -3.9 on 010, outside its own range
- **S70** [R] converted (+2.2 LU on 010) it would be 3.2-6.2, which no section of 010 reaches, so the approved track decides
- **S71** [R] EQ map
- **S72** [R] mix-and-master.md "Glue", "How to build it"
- **S73** [R] the v1 joc research (voice mode; in git history) "Mastering"
- **S74** [R] "Era assessment"
- **S75** [R] the v1 joc research (voice mode; in git history)
- **S76** [R] the v1 joc research (voice mode; in git history) "How to check"
- **S77** [R] measured (session 010)
- **S78** [R] the v1 lessons, 010
- **S79** [R] not a strand of this genre since 2026-12-01: the genre `fanfare`
- **S80** [R] the v1 name stays in engine/genres.json as an alias that masters as that genre (until then `ro_fanfare`, 105 recordings of one band)
- **S81** [R] not a strand of this genre since 2026-12-01: the genre `transylvania_strings`
- **S82** [R] the v1 name stays as an alias that masters as that genre (until then the interim proxy `ro_transylvania_revival`)
- **S83** [R] Sage Audio
- **S84** [R] "The mastering decision"
- **S85** [R] as [mix.md](mix.md)
- **S86** [R] "Master settings per scene". Notes: "-13 for an acoustic taraf brief, -12 at most for a dance-floor version"
- **S87** [R] Sage Audio via reference

Full citations, as the step docs listed them:

*brief.md*

[R] the v1 joc research (tradition), the v1 joc research (mix-and-master), the v1 joc research (band-and-patterns), the v1 joc research (violin-idiom); the v1 lessons (010); engine/genres.json; docs/v2/producer-workflow.md 7.

*form.md*

[R] the v1 joc research (mix-and-master), the v1 joc research (tradition), the v1 joc research (band-and-patterns); the v1 lessons (010).

*groove.md*

[R] the v1 joc research (band-and-patterns), the v1 joc research (mix-and-master), the v1 joc research (tradition); the v1 lessons (010, 019). [V] S. Rădulescu 1993 (see [workflow.md](workflow.md)).

*harmony.md*

[V] S. Rădulescu (1993), "L'accompagnement harmonique dans la musique paysanne roumaine", *Cahiers d'ethnomusicologie* 6: http://journals.openedition.org/ethnomusicologie/1388 . [R] the v1 joc research (band-and-patterns), the v1 joc research (violin-idiom), the v1 joc research (mix-and-master); docs/v2/producer-workflow.md 7.

*master.md*

[R] the v1 joc research (mix-and-master); the v1 mastering notes "Era targets"; engine/genres.json (`joc`); the v1 Romanian brief "Mastering by subdivision" (cited by the v1 doc, not carried here: it belongs to the `romanian` genre's conversion); the v1 lessons (010).

*melody.md*

[R] the v1 joc research (violin-idiom), the v1 joc research (band-and-patterns), the v1 joc research (mix-and-master), the v1 joc research (tradition); the v1 lessons (010). [V] S. Rădulescu 1993 (see [workflow.md](workflow.md)).

*mix.md*

[R] the v1 joc research (mix-and-master); the v1 joc research (band-and-patterns); the v1 joc research (voice mode; removed with voice work, in git history); the v1 lessons (010).

*palette.md*

[R] the v1 joc research (band-and-patterns), the v1 joc research (mix-and-master), the v1 joc research (tradition), the v1 joc research (voice mode; removed with voice work, in git history); docs/v2/instrument-research.md 3-5; the v1 lessons (010).

*parts.md*

[V] S. Rădulescu 1993 (see [workflow.md](workflow.md)). [R] the v1 joc research (band-and-patterns), the v1 joc research (mix-and-master), the v1 joc research (tradition), the v1 joc research (voice mode; removed with voice work, in git history); the v1 lessons (010).

*performance.md*

[R] the v1 joc research (violin-idiom) (Wikipedia "Romanian folk violin", BabaYaga Music, the ornament study, "Gypsy style", Timmers & Desain 2003, the analysed reference score); the v1 joc research (band-and-patterns); the v1 joc research (tradition); the v1 lessons (010). [V] S. Rădulescu 1993. [B] S. Adler, *The Study of Orchestration* (violin double stops).
