# Genre research: what a new genre must produce, and its master targets

For the genre research agent (route in [AGENTS.md](../../AGENTS.md)). Labels are those of [docs/steps/README.md](../steps/README.md) "Evidence labels" ([V], [B], [R], [I], hand-tuned), with source ids that resolve in [docs/steps/SOURCES.md](../steps/SOURCES.md). Holds the checklist a new genre's research must produce and how era-appropriate master targets are measured. The production research behind layering, carving and correct-versus-compelling is in [docs/steps/SOURCES.md](../steps/SOURCES.md) "Production research"; the engine master and its genre settings are in [mastering.md](mastering.md). In the step docs these are cited as S32 (the checklist) and S16 (era targets).

## Checklist: what the research for a new genre must produce

Standing rules 7 and 8 (docs/ORCHESTRATION.md) already ask for sourced genre settings and industry mastering practice; standing rule 16 (2026-11-25) adds layering, carving and a current target. The genre brief `docs/<GENRE>.md` is complete only when it also has:
1. **Layer roles.** For every part of the genre's ensemble (low end, rhythm, harmony, lead, voice, percussion, space): which sources make it up, what each supplies (sub, body, mid bite, air, transient, width, centre), how many, at which octaves, and which role each source must *not* play. From producer or engineer sources for that genre; where none exist, say so and derive it from the genre's instrumentation, marked [I].
2. **An EQ map.** A table per instrument: high-pass point, region to cut or control, region it owns, with a source per row and a "cross-check" against at least one independent source; disagreements noted, not averaged away. For acoustic and orchestral genres the map states how light the moves are and that orchestration and balance come first.
3. **Glue.** How the genre makes layers one instrument and the band one record: buses, bus compression and saturation, shared spaces, sidechain habits, with typical amounts.
4. **An era-appropriate master target with provenance.** Which period the genre brief aims at (normally the last five years, or the classic period the brief asks for); a per-band target from measurements of that period (reference masters measured locally, or the open catalogue data as an interim), with the number of tracks, the years, the method and the tag or list used; loudness, PLR, width and low-end mono point from the same set. A borrowed or pooled curve may be used only as a stop-gap and must be labelled as one in `engine/genres.json`.
5. **The genre's low-end and top-end facts:** the kick or bass fundamental range, how far the sub extends, what supplies the top octave (cymbals, air layers, bows, breath), so the mix is built toward the target instead of being equalised onto it.
6. **What is characteristic imperfection in this genre** and what is simply wrong: timing feel (grid-tight, laid back, rubato), tuning practice, noise that belongs (bow, breath, fret) and noise that doesn't.
7. **The nearest wrong *sounds*** next to the nearest wrong feelings: which sound-design choices would make it read as another decade or another genre.
8. **A census of a reference arrangement** where a published multitrack breakdown exists: how many sources sound at once per region at the peak section.
9. **A remix table** in the genre's research if earlier tracks in this or a neighbouring genre are affected (which tracks, the measured gap, the depth of work); a v1 track is redone by porting it into v2 (docs/V2.md "Porting a v1 track").
10. **Granularity: the genre's dimensions and its bleeding edge** (owner, 2026-11-25). A genre is rarely one sound. Name the dimensions along which it really varies: always the timeline, and where they apply region, scene or strand (Romanian folk music by region, hip hop by city and wave, Latin pop by strand). For each dimension:
    - **Split where the evidence shows real change, not on fixed dates or borders.** Say why each boundary is there.
    - **State the shared core** that holds across every subdivision, so a producer never loses the genre's identity.
    - **List each subdivision's nuances as concrete, checkable elements**, with a source each and measured where data exists: tempo and groove, rhythm patterns, low end, lead and harmony sources, instruments and ornaments, form and length, voice use, mixing moves, and loudness and tonal target. Mark each element "shared" or "varies", and how much.
    - **Close with a current-practice checklist** ("bleeding edge": the newest elements of the last two or three years) for briefs that ask for the newest sound, and say which elements the engine can already do.
    - **Mastering per subdivision, not only the tonal curve.** For each subdivision, check and source: integrated loudness and the loudness of the loudest section; true-peak ceiling; dynamics (PLR / crest, short-term LRA); how the loudness is reached (limiting, clipping, saturation, multiband); low-end mono point and stereo width; the top-end character (air, de-essing, brightness); and the playback the masters are made for (club system, streaming normalisation, radio, vinyl, film/theatre, headphones). Note practices tied to a subdivision, such as club masters versus streaming masters, a dynamic soundtrack master versus a loud single, or a vinyl-era low-end habit.
    - **Give a separate master target or setting per subdivision** only where measurements or sources show a difference, and say which target and settings each kind of brief uses (`--target`, loudness, true peak). Mark thin data or extrapolation (AcousticBrainz stops in 2022) as such.
    - **The brief names its subdivision** (era, region, strand) when the owner asks for one. A brief that names none aims at the modern era, and the producer chooses the subdivision within it that best fits the feeling (ORCHESTRATION.md standing rule 20).


## Era-appropriate targets

**Where each master target came from before 2026-11-25** [M: docs/agents/mastering.md, engine/genres.json] (since then every genre except `trap` defaults to a measured era target: `hiphop_2015`, `trance_2015`, `rock_2015`, `joc_taraf`, `caroling_ref`, `latinpop_ref`, `chamberscore_ref`, `dubstep_2015`; strand and era targets from the granularity research are in each genre's `master_by_strand`; "Era targets" below):
| Genre config | Curve | Source of the curve | Its period | Used by sessions |
|---|---|---|---|---|
| `trap` | `beat` | hand-tuned | (2026, by ear of the first sessions) | first releases of 001-006 |
| `hiphop` | `hiphop` | Pestana et al. 2013, Fig. 5 "hip-hop": UK/US number-one singles | in practice about 1990-2010 | remasters of 001-006; 011 |
| `trance`, `trance_radio` | `trance` | Pestana Fig. 5 "electronic": number-one singles tagged electronic (dance-pop, house-pop), **not trance** | 1950-2010, mostly 1980-2010 | 007, 013 |
| `rock` | `rock` | mean of Pestana's "pop" and "rock" | 1950-2010, leaning on 1960s-1980s | 008, 009 |
| `joc` | `rock` reused | none of its own | | 010 |
| `caroling` | `rock` reused, eq 0.5 | none of its own | | 012 |
| `latinpop` | `rock` reused, eq 0.6 | none of its own | | 014 |
| `chamberscore` | `rock` reused, eq 0.4 | none of its own | | 015 |

Pestana's curves have two properties that matter here. They pool six decades of number-one singles, and the paper itself shows spectra getting flatter, with more and deeper low end, over those decades. And they average *magnitude* spectra, which under-reads sounds that are loud briefly and quiet in between (kicks), while the engine's analyser and the catalogue data below average power.

**What the published research says about change over time** [B]:
- Spectra of hits became flatter and more extended at both ends from the 1950s to 2010, with a marked rise in low end after about 2000 (Pestana et al. 2013).
- Bass levels in popular recordings rose from 1955 to 2016 (Hove, Vuust and Stupacher, JASA 2019, as cited by Gerdes and Siedenburg 2023 and by Deruty et al.; the paper itself could not be opened from this sandbox). Deruty, Meredith and Lattner's own analysis of 30,435 tracks, 1961-2022, shows "a clear increase in power in the lowest two bands over time".
- Loudness: Billboard year-end top 30 averaged -12.5 LUFS in 1990, -8.0 in 2010 and -8.8 in 2020, with PLR falling from 12.6 to 9.3 dB (Țînț and Drăgulin 2025, docs/agents/mastering.md); mean loudness in the Million Song Dataset rose 1.2 dB per decade from the 1950s to the 2010s (Haghbayan, Coomes and Curran 2019).
- Lead vocals sat about 5 dB above the accompaniment in 1946 and fell to about 1-2 dB by 1975, where they stayed; by genre, 1990-2020: country +3.9 dB, rap +3.2, pop +2.7, rock +0.2, metal -3.1 (Gerdes and Siedenburg 2023). A measured per-genre target for the level of a voice or lead.
- Noisiness and inharmonicity of popular music rose until the mid-1980s and fell afterwards to 2022 (Deruty et al. 2023).
- No published numeric per-band spectrum exists for trance, or for any single genre after 2010: iZotope's targets ("Modern", "Bass Heavy", "Orchestral", and a 2024 hits curve) are plugin presets built from "numerous tracks" without published numbers; its Tonal Balance Control can build a custom target from a folder of the user's own files, which is the same idea as the proposal below.

**A measurement by period and genre, from open data** [R] (made for this brief, 2026-11-25). MusicBrainz recordings by genre tag and first-release year, 1995-2021, joined to AcousticBrainz's Essentia analysis (CC0 data from users' own files; no audio was downloaded): per track the mean energy per Bark band relative to its level at 510 Hz-2 kHz, then medians per five-year period. Spectre's masters and the engine's curves were put through a re-implementation of the same analysis, validated against AcousticBrainz on four Creative Commons tracks (agreement within 0.2-0.4 dB per band on average above 32 Hz). Full method, limits and the trance table: docs/genres/trance/README.md (S9); the other genres' tables: each genre doc.

| Genre (MusicBrainz tag), tracks 1995-2021 | What changed, late 1990s to 2015-21 | Curve used, against the 2015-21 median: kick/bass band 32-97 Hz; 97-183 Hz; 6.4-12 kHz; 12-15.5 kHz | Spectre's masters against the 2015-21 median, same bands |
|---|---|---|---|
| Trance (`trance`), 4,109 | 97-291 Hz down about 3 dB; top up about 1 dB; about 2 dB louder | `trance`: **-5.7**; +3.4 to +4.6; -0.9 to -4.3; -5.9 | 007, 013: **-7.1, -6.3**; +0.9 to +4.7; -2.5 to -5.2; -6.1, -5.8 |
| Hip hop (`hip hop`), 2,158 | under 32 Hz up nearly 4 dB (808s); 97-183 Hz down about 3 dB; top up 1-2 dB; about 2 dB louder | `hiphop`: **-5.0**; +3.4 to +3.6; -1.7 to -2.3; -2.4 (`beat`: -1.8; +0.5 to +1.1; -2.0 to -2.5; -0.6) | 001-006, 011: **-2.2 to -6.3**; +0.9 to +3.9; -1.6 to -4.2; -1.2 to -3.6 |
| Pop rock (`pop rock`), 1,387 | 32-97 Hz up 3.4 dB; 9.5-15.5 kHz up 2.4-2.9 dB | `rock`: **-3.3**; +2.6 to +3.4; -1.1 to -2.7; -3.3 | 008, 009: -2.5, -2.4; +1.4 to +2.6; -1.6 to -5.0; -5.4, -4.1 |
| Latin (`latin pop`, `bachata`, `bolero`, `latin`), 1,932 | 32-97 Hz up 3.5 dB, almost all after 2014 (the urbano years); top up about 1.5 dB | `rock` (borrowed): **-6.0**; +3.0 to +4.9; -1.9 to -4.8; -6.2 | 014: -4.5; +2.7 to +4.4; -5.0 to -5.6; **-11.3** |
| Soundtrack (`soundtrack`, `score`, `film score`), 1,852 | little net change; about 4 dB louder | `rock` (borrowed): -2.6; +3.8 to +5.5; **+8.1 to +9.1**; +7.6 (far too bright for scores) | 015: -2.3; +3.4 to +3.8; +4.4 to -3.0; -2.9 |
| Christmas, carol, choral (`christmas`, `carol`, `choral`), 1,195 | a mixed tag (choirs and pop Christmas): more low end and top in later years | `rock` (borrowed): **+7.1; +8.9 to +9.2; +10.6 to +11.1**; +10.9 (a choir has neither that low end nor that top) | 012: +4.5; +9.5, +8.6; +8.1 to +4.3; +4.8 |
| Folk (`folk`, `balkan`, `romanian folk`), 2,084 (to 2017) | 32-97 Hz up 3 dB and top up about 2 dB in 2015-17 | `rock` (borrowed): -2.5; +3.3 to +3.5; +1.1 to -1.0; -1.6 (the nearest fit of the borrowed uses) | 010: -1.2; +3.0, +1.7; +1.1 to -6.3; -7.6 |

Reading it:
1. **Every Pestana-derived curve shares one shape error against every genre measured:** too little in the kick-and-bass band (by 2.5-6 dB in the bass-driven genres) and 3-5 dB too much just above it, at 97-183 Hz. Its low-end hump sits a third of an octave to an octave too high. That it shows in all genres points at the method (magnitude averaging of sixty years of singles) more than at any one genre. In third-octave terms the interim fits put the peak at 63 Hz (trance, hip hop) or 100 Hz (pop rock) where the curves have it at 100-125 Hz.
2. **The top end error depends on the genre:** 2-6 dB too dark for trance, hip hop, pop rock and Latin; 8-11 dB too *bright* for orchestral scores and choirs, which borrow `rock`.
3. **Era matters less than genre and method.** Within one genre the periods differ by at most about 3.5 dB per band; the curves miss by more than that. The producer's question, "representative of the genre but not of today?", has the answer: representative of neither, mainly because of where the curves came from.
4. **Spectre's masters follow their curves,** as they should, and inherit the errors; where a mix lacks top-octave content the master ends up darker still, because the master may boost the top by at most 2 dB.
5. **Caveats, all of them:** tags are broad (`latin` includes reggaetón, `christmas` includes cathedral choirs, `folk` is mostly not Romanian, `soundtrack` is mostly large orchestra); the data are user-submitted and end in 2021 (thin after 2017); the lowest band is unreliable; nothing here measures 2023-2026. The `latin` tags pool strands that differ by 12-20 dB at 31.5-50 Hz (urbano vs banda and norteño) and by up to 13 dB at 12.5-16 kHz (bachata vs bolero): docs/LATIN_POP.md 'Granularity' splits them.

**Getting era-appropriate targets: three sources, in order of quality.**
1. *Reference masters measured locally* (recommended as the standard). For each active genre and period, 20-30 commercial tracks chosen with the owner (and, for trance, with the producer who gave the feedback), bought as lossless downloads, analysed by a new `tools/refcurve.py` with the engine's own analyser: gated 1/3-octave spectrum (mid and side), integrated and short-term loudness, true peak, PLR, LRA, side-minus-mid width, low-end L/R correlation, crest per band. The repo receives the medians and spreads per band, the list of tracks measured (artist, title, year, label: facts), and the script. The audio lives in `~/.cache/spectre/refs/<genre>/`, outside git, as the chamber-instrument recordings and the singing corpus already do (docs/MANUAL.md; `tools/humanref.py`).
2. *The open catalogue* (used above): free, legal without any purchase, reproducible, and good enough to show a curve is wrong by 5 dB; too coarse (Bark bands, mono, no data after 2022, broad tags) to be the final target. The reference-album variant (the albums each genre doc already lists, measured the same way) is in the genre docs (joc, caroling, Latin pop, chamber score): it changes the picture for those genres, where tags are too broad. Against their own reference albums, 012 is about 10 dB heavy at 97-183 Hz and 5-10 dB bright at 3.7-7.7 kHz, 015 is 3-6.5 dB bright from 1.7 to 7.7 kHz, 010 is 3-5 dB heavy at 97-291 Hz, and 014's dark top turns out to be normal for boleros and acoustic records. The borrowed `rock` curve is 7-12 dB too bright for choirs and scores above 4 kHz.
3. *Published numbers.* For per-genre spectra after 2010 there are none (above). Published loudness, PLR and width figures stay in use (docs/agents/mastering.md).

**The legal and ethical position, plainly** (not legal advice; the project works under EU law):
- *What is done:* a computer reads audio files the owner has lawfully bought and computes statistics (band energies, loudness). No audio, and nothing from which audio could be reconstructed, is stored in the repo, published, sampled, or used to train or prompt a generative model.
- *EU law:* Directive (EU) 2019/790, Article 4, obliges member states to allow "reproductions and extractions of lawfully accessible works" for text and data mining (the automated analysis of content to generate information such as patterns and trends); the copies may be kept as long as the mining needs them; the exception applies unless the rightholder has expressly reserved that use "in an appropriate manner, such as machine-readable means". The Danish implementation was not checked for this brief. Loading one's own purchased file into an analyser is in any case what every DJ program, loudness meter and reference-matching plugin does; iZotope ships a function that builds a target curve from a folder of the user's files.
- *Lines not to cross:* no ripping from streaming services or video sites (their terms forbid extraction, and it would not be "lawful access" in the sense above); no circumventing copy protection; no downloading from unlicensed sources; no committing, sharing or serving the files, even privately between agents; no excerpts on the website; no melodic, harmonic or arrangement material taken from a reference (standing rule 13); no claim that a Spectre track "matches" a named artist.
- *Publishing the results:* aggregate curves over 20 or more tracks and the list of titles measured are facts and may be published. A per-track spectrum is also a fact, but publish only aggregates: it is all the engine needs and it keeps the project clear of any appearance of copying one record's sound.
- *Ethics beyond law:* measuring what a genre's records have in common is how every mastering engineer learns a genre; reproducing one track's signature is not the aim, and the median over many tracks protects against it. The experiment's premise (music made by decisions, not by imitation of audio) is unaffected: the target is a ruler, not a source.
- **Recommendation:** adopt source 1 as the rule for every genre (and as item 4 of the new-genre checklist below); use the catalogue fits as interim targets only where they move a curve in a direction all the evidence agrees on (trance, hip hop, pop rock low end; scores and choirs top end); record each curve's provenance (tracks, years, method, date) next to it in `engine/genres.json`.


## Era targets: measurement and validation

**What they are.** One curve per genre measured on what that genre sounds like in its current period (trance, hip hop and pop rock: 2015-2021, the last years with open data) or on the reference records its genre doc chose (joc, caroling, Latin pop, chamber score), with provenance next to it. They are the interim targets docs/steps/SOURCES.md "Production research" recommends (source 2, the open catalogue); the definitive ones are reference masters measured locally (source 1), with the same tool.

**How they were made: `tools/refcurve.py`.**
- `catalogue`: MusicBrainz recordings by tag and first-release year (`--tag trance --years 2015-2021 --per-year 300`), by artist (`--artist "Taraf de Haïdouks" --limit 300`) or by release (`--release <mbid>`, repeatable), joined to AcousticBrainz low-level data (Essentia's analysis of users' own files, CC0; no audio is downloaded). Per track the mean energy in Essentia's 27 Bark bands, in dB relative to the track's level over 510 Hz-2 kHz (the mean of those eight bands' dB values); medians and interquartile ranges per band; tracks under 90 s are skipped for tag sets, under 30 s for album sets (film cues are short). Then a smooth 1/3-octave curve is fitted (least squares over all Bark bands, a second-difference smoothness penalty of 0.4; the band under 32 Hz, which reads unreliably, at half weight; 15.5-20.5 kHz at half weight on the lossless files only, when at least 20 are lossless, because lossy files are cut there) so that the curve, read through the same Bark analysis, reproduces the medians. The Bark reading of a curve is computed analytically: the expected Hann-windowed (2048-point) spectrum of noise shaped like the curve after this master's 28 Hz clean-up filter.
- `measure <files>`: the same output from local reference masters with this master's own analyser (gated 1/3-octave mid and side spectra, loudness, true peak, PLR, LRA, width, low-end correlation, crest per region, and the Bark reading for comparison with the catalogue). Analysis only: the files stay in `~/.cache/spectre/refs/<genre>/`, only medians, spreads and the list of titles enter the repo.
- `check <curve> --against <file>`: any curve read through the Bark analysis against a catalogue file's medians (the comparison tables in the genre docs). `add <file>`: puts a curve into `engine/targets.json` (never over a built-in curve).
Downloads are cached in `~/.cache/spectre/refs/catalogue/` (only the few numbers used); the run for all nine curves took about 20 minutes, mostly MusicBrainz's one-request-per-second limit. **The exact commands** for all nine: `python3 tools/catalogue_stats.py targets` prints them (`--run` runs them and adds the results); the tags, years, artist and release lists are in `data/catalogue_references.json`. Re-run on 2026-11-25 from the cache, `caroling_ref`, `chamberscore_ref`, `latinpop_dark`, `joc_taraf` and `hiphop_2015` came out identical to `engine/targets.json` (curve, n, loudness).

**Validation** (as the research did, plus two checks it did not have):
1. *The analysis equals AcousticBrainz's.* Three Creative Commons tracks with AcousticBrainz data (Nine Inch Nails, *Ghosts I-IV*, tracks 1, 2 and 4, CC BY-NC-SA, FLAC from archive.org; deleted after the check): the tool's Bark reading of the audio agrees with AcousticBrainz within 0.01-0.06 dB on average per band from 32 Hz to 15.5 kHz (at most 0.5 dB in one band); under 32 Hz -0.7 to +1.6 dB.
2. *The catalogue medians reproduce the research.* For all seven sets the research measured (trance, hip hop and pop rock 2015-21; the caroling, chamber-score and Latin albums; Taraf de Haïdouks), the medians agree with the tables in docs/genres/trance/README.md (S9) and the genre docs within 0.0-0.4 dB in every band checked (n differs by 0-8% because MusicBrainz's search results drift; the chamber-score set has 544 tracks against 502 because short cues are now kept).
3. *The curve model equals noise.* Noise shaped like a curve and analysed frame by frame reads within 0.1 dB of the analytic model in every band; this master's own analyser reads the same noise back within 0.7 dB of the curve.
4. *The fits.* Residuals from 32 Hz to 15.5 kHz: at most 0.5-1.5 dB, mean 0.13-0.52 dB per band. Against the research's interim fits (docs/genres/trance/README.md (S9) and the genre docs, made with a different, unkept script): within 2 dB from 50 Hz to 12.5 kHz (the largest differences at 50 Hz) and within 1.5 dB at 16 kHz; at 31.5-40 Hz these curves are 0.5-4.5 dB higher, the band both fits call uncertain (±3 dB: one Bark band, 32-97 Hz, and the unreliable one under it, decide it).

**The curves** (dB re 1 kHz per 1/3 octave; `engine/targets.json` also holds each band's spread):

| Hz | `trance_2015` | `hiphop_2015` | `rock_2015` | `joc_taraf` | `caroling_ref` | `chamberscore_ref` | `latinpop_ref` | `latinpop_dark` | `latinpop_bright` |
|---|---|---|---|---|---|---|---|---|---|
| 31.5 | +0.5 | +4.5 | -9 | -16 | -18.5 | -11.5 | -8.5 | -11 | -9.5 |
| 40 | +4 | +7 | -4.5 | -10 | -14 | -8.5 | -4 | -6 | -5 |
| 50 | +6.5 | +8.5 | -0.5 | -4.5 | -9.5 | -6 | 0 | -1.5 | -1 |
| 63 | +8 | +8.5 | +2.5 | +0.5 | -6.5 | -3 | +2.5 | +1.5 | +1.5 |
| 80 | +7.5 | +7.5 | +4 | +3 | -4.5 | -1 | +3.5 | +2.5 | +3 |
| 100 | +5.5 | +5.5 | +3.5 | +3.5 | -4 | +0.5 | +3 | +2 | +3 |
| 125 | +3.5 | +3.5 | +3 | +2.5 | -4.5 | +1 | +2 | +1 | +2.5 |
| 160 | +2 | +2.5 | +3 | +1 | -5 | +1.5 | +1.5 | +0.5 | +2 |
| 200 | +1 | +1.5 | +2.5 | +0.5 | -3.5 | +2.5 | +2 | +1 | +2 |
| 250 | +1 | +1 | +2 | +0.5 | -1 | +3.5 | +2 | +1.5 | +3 |
| 315 | +0.5 | +1 | +1.5 | +1 | 0 | +4 | +2 | +2 | +3.5 |
| 400 | +0.5 | +1.5 | +1.5 | +1.5 | +2 | +4.5 | +2 | +1.5 | +3 |
| 500 | +0.5 | +2.5 | +1.5 | +2 | +4 | +3.5 | +2.5 | +1.5 | +3 |
| 630 | +0.5 | +2 | +2 | +2 | +4 | +2.5 | +2.5 | +2.5 | +3.5 |
| 800 | +0.5 | +0.5 | +1 | +1 | +1.5 | +1.5 | +1.5 | +2 | +2 |
| 1000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1250 | -0.5 | -0.5 | -1 | -0.5 | -1.5 | -1.5 | -1 | -2.5 | -1.5 |
| 1600 | -1.5 | -1 | -1 | -1.5 | -4 | -3 | -2 | -4 | -2 |
| 2000 | -2 | -2 | -2 | -2.5 | -6.5 | -5 | -3 | -5 | -2.5 |
| 2500 | -3 | -3 | -3 | -4 | -7 | -6.5 | -4 | -6.5 | -3.5 |
| 3150 | -4 | -4 | -4 | -6 | -8.5 | -9 | -5.5 | -7.5 | -5.5 |
| 4000 | -4 | -5 | -5.5 | -8 | -13 | -12 | -6.5 | -9.5 | -7 |
| 5000 | -4.5 | -6 | -6.5 | -11 | -17 | -15 | -7.5 | -10.5 | -7.5 |
| 6300 | -4.5 | -5.5 | -7 | -14 | -18 | -18 | -6.5 | -11 | -5.5 |
| 8000 | -4 | -5.5 | -8 | -17 | -18 | -21.5 | -6.5 | -11.5 | -4.5 |
| 10000 | -4.5 | -7 | -10 | -20 | -20.5 | -24 | -7.5 | -13 | -5.5 |
| 12500 | -7 | -11 | -14 | -22.5 | -28 | -27 | -11.5 | -17.5 | -8.5 |
| 16000 | -11 | -16.5 | -20 | -27.5 | -36 | -32.5 | -17.5 | -22.5 | -12.5 |

Dubstep (2026-11-25, docs/genres/dubstep/master.md "What the catalogue measured"):

| Hz | `dubstep_2015` | `dubstep_2018` | `dubstep_2005` | `dubstep_2011` | `dubstep_riddim` | `dubstep_melodic` | `dubstep_brostep` |
|---|---|---|---|---|---|---|---|
| 31.5 | +5 | +6 | +7.5 | +6 | +8.5 | +2 | +5.5 |
| 40 | +6.5 | +7 | +9.5 | +8 | +8 | +4 | +7 |
| 50 | +8 | +8 | +11 | +9.5 | +7.5 | +5.5 | +8 |
| 63 | +8 | +8 | +11 | +9.5 | +6 | +5.5 | +7.5 |
| 80 | +6.5 | +6.5 | +9 | +7.5 | +4.5 | +4.5 | +6 |
| 100 | +4.5 | +4.5 | +6.5 | +5.5 | +3 | +2.5 | +3.5 |
| 125 | +2.5 | +2.5 | +4.5 | +3.5 | +2 | +1 | +2 |
| 160 | +2 | +2 | +3.5 | +2.5 | +1 | +0.5 | +1.5 |
| 200 | +1.5 | +1.5 | +2.5 | +2 | 0 | +0.5 | +1.5 |
| 250 | +1 | +1 | +1.5 | +1.5 | -0.5 | 0 | +0.5 |
| 315 | +1 | +1 | +1 | +1 | -1 | 0 | 0 |
| 400 | +1 | +1 | +0.5 | +0.5 | -1 | 0 | -0.5 |
| 500 | +1 | +1 | +0.5 | 0 | -1 | 0 | -0.5 |
| 630 | +0.5 | +1 | +0.5 | 0 | -0.5 | +0.5 | 0 |
| 800 | +0.5 | +0.5 | 0 | 0 | 0 | +0.5 | 0 |
| 1000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1250 | -0.5 | -1 | -0.5 | -0.5 | 0 | -1 | -0.5 |
| 1600 | -1.5 | -1.5 | -0.5 | -1 | 0 | -1.5 | -0.5 |
| 2000 | -2 | -2 | -1 | -1.5 | -0.5 | -2 | -1 |
| 2500 | -3 | -2.5 | -1.5 | -1.5 | -0.5 | -3 | -1.5 |
| 3150 | -3.5 | -3 | -2.5 | -2.5 | -1 | -3.5 | -1.5 |
| 4000 | -4 | -3.5 | -3 | -2.5 | -1 | -4 | -2 |
| 5000 | -4.5 | -4 | -3.5 | -2.5 | -1 | -4 | -2 |
| 6300 | -4.5 | -4 | -3.5 | -2.5 | -1.5 | -4 | -2 |
| 8000 | -5 | -4.5 | -4.5 | -3 | -1.5 | -4 | -2 |
| 10000 | -6 | -5.5 | -6 | -4 | -2.5 | -5 | -2.5 |
| 12500 | -8 | -7.5 | -8.5 | -6.5 | -4 | -7 | -5 |
| 16000 | -12.5 | -12 | -12.5 | -10 | -7 | -11 | -8.5 |

Granularity (2026-11-25, merged 2026-11-26): strand, era and scene targets from the genre docs' granularity sections. Caroling (docs/genres/caroling/README.md "Granularity"), chamber-score piano (docs/CHAMBER_SCORE.md "Granularity" F) and Latin strands (docs/LATIN_POP.md "Granularity" D):

| Hz | `caroling_choir` | `caroling_acappella` | `chamberscore_piano` | `latinpop_urbano` | `latinpop_mexicano` |
|---|---|---|---|---|---|
| 31.5 | -22.5 | -14 | -16 | +1.5 | -17.5 |
| 40 | -24 | -8.5 | -11.5 | +4 | -11.5 |
| 50 | -25 | -3.5 | -7.5 | +5.5 | -6 |
| 63 | -24.5 | +0.5 | -3.5 | +6 | -1.5 |
| 80 | -22 | +3 | -0.5 | +5.5 | +0.5 |
| 100 | -17.5 | +3.5 | +2 | +3.5 | +0.5 |
| 125 | -13 | +2 | +4.5 | +2 | -0.5 |
| 160 | -9.5 | +0.5 | +6.5 | +2 | -1 |
| 200 | -7 | 0 | +8 | +2 | -0.5 |
| 250 | -4.5 | +0.5 | +8.5 | +2 | +0.5 |
| 315 | -1.5 | +1 | +9 | +1 | 0 |
| 400 | +1.5 | +1 | +8.5 | +1 | 0 |
| 500 | +4 | +1.5 | +7 | +2 | +1 |
| 630 | +4 | +2 | +5 | +2.5 | +2 |
| 800 | +1.5 | +1.5 | +3 | +1 | +1 |
| 1000 | 0 | 0 | 0 | 0 | 0 |
| 1250 | -2 | -1.5 | -3.5 | -0.5 | -0.5 |
| 1600 | -6.5 | -2.5 | -6 | -1 | -1 |
| 2000 | -10 | -4.5 | -10.5 | -2 | -2.5 |
| 2500 | -10 | -6.5 | -15 | -3 | -4.5 |
| 3150 | -12 | -7.5 | -20 | -4 | -6 |
| 4000 | -20 | -10 | -24 | -5 | -7.5 |
| 5000 | -26.5 | -11.5 | -28 | -6 | -8.5 |
| 6300 | -27 | -11 | -31.5 | -6 | -9.5 |
| 8000 | -27 | -10 | -34.5 | -6.5 | -10 |
| 10000 | -30 | -10.5 | -37 | -7.5 | -10.5 |
| 12500 | -35 | -15 | -39 | -10.5 | -12.5 |
| 16000 | -41 | -22.5 | -40.5 | -17 | -15 |

Romanian folk scenes (docs/genres/romanian/master.md) and the Ukrainian and Latvian stop-gaps (docs/genres/ukrainian/README.md, docs/genres/latvian/README.md 'Granularity basis'; **stop-gap, thin**):

| Hz | `ro_fanfare` | `ro_fusion` | `ro_transylvania_revival` | `ua_dakhabrakha` | `lv_folk_nometal` |
|---|---|---|---|---|---|
| 31.5 | -20.5 | -4 | -20.5 | -8.5 | -4.5 |
| 40 | -13 | -0.5 | -14 | -3 | -0.5 |
| 50 | -5.5 | +3 | -8 | +1.5 | +3 |
| 63 | 0 | +5 | -3 | +5 | +5 |
| 80 | +2.5 | +6 | 0 | +5.5 | +5 |
| 100 | +2 | +5 | +1 | +4 | +4 |
| 125 | +0.5 | +4 | -0.5 | +2 | +2 |
| 160 | 0 | +2.5 | -2 | +1 | 0 |
| 200 | +0.5 | +2 | -1 | +0.5 | -1 |
| 250 | +1 | +1.5 | +0.5 | +1 | -1.5 |
| 315 | +1 | +1 | +1.5 | +1 | -1.5 |
| 400 | +1 | +1 | +1.5 | +1 | -1 |
| 500 | +0.5 | +2 | +1 | +1.5 | -1 |
| 630 | 0 | +2 | +0.5 | +2 | -0.5 |
| 800 | -0.5 | +1 | +0.5 | +2 | +0.5 |
| 1000 | 0 | 0 | 0 | 0 | 0 |
| 1250 | 0 | 0 | -0.5 | -1.5 | -0.5 |
| 1600 | -1 | -0.5 | -1.5 | -1.5 | 0 |
| 2000 | -2 | -1.5 | -2 | -3.5 | -1 |
| 2500 | -2.5 | -1.5 | -2.5 | -5 | -2.5 |
| 3150 | -3.5 | -2 | -3.5 | -4.5 | -4.5 |
| 4000 | -5 | -3 | -5 | -5.5 | -6 |
| 5000 | -7.5 | -4.5 | -8.5 | -9.5 | -7.5 |
| 6300 | -9 | -5.5 | -11.5 | -12.5 | -9 |
| 8000 | -10.5 | -6.5 | -14 | -13.5 | -10.5 |
| 10000 | -13 | -8.5 | -17 | -14.5 | -13 |
| 12500 | -17 | -11.5 | -22.5 | -17 | -16.5 |
| 16000 | -23 | -16.5 | -29 | -20 | -20.5 |

Hip hop by era and strand (docs/HIPHOP.md "Granularity" C, E) and pop rock by strand (docs/POP_ROCK.md "Eras, strands and the bleeding edge" B, H):

| Hz | `boombap_golden` | `boombap_2010` | `trap_2015` | `rock_punk` | `rock_altpop` |
|---|---|---|---|---|---|
| 31.5 | +4 | +0.5 | +6.5 | -5.5 | -4.5 |
| 40 | +6 | +3.5 | +7.5 | -2.5 | -1 |
| 50 | +8 | +6.5 | +8.5 | +0.5 | +2.5 |
| 63 | +9.5 | +8 | +8 | +3 | +4.5 |
| 80 | +9.5 | +8 | +6.5 | +4 | +4.5 |
| 100 | +8.5 | +7 | +4.5 | +4 | +3.5 |
| 125 | +6.5 | +5.5 | +2.5 | +3.5 | +2.5 |
| 160 | +5 | +4 | +1 | +3 | +2 |
| 200 | +3.5 | +3 | +0.5 | +2 | +1.5 |
| 250 | +2.5 | +2.5 | 0 | +1.5 | +2 |
| 315 | +1.5 | +1.5 | +0.5 | +0.5 | +2 |
| 400 | +1.5 | +2.5 | +1 | 0 | +2 |
| 500 | +2 | +3 | +1.5 | +0.5 | +1.5 |
| 630 | +1.5 | +2 | +1.5 | +1 | +2 |
| 800 | +0.5 | +1 | +0.5 | +1 | +1.5 |
| 1000 | 0 | 0 | 0 | 0 | 0 |
| 1250 | -0.5 | -0.5 | -0.5 | -0.5 | -1.5 |
| 1600 | -1 | -1 | -1 | -0.5 | -2.5 |
| 2000 | -1.5 | -2 | -2 | -0.5 | -3.5 |
| 2500 | -2.5 | -2.5 | -3 | -1 | -5 |
| 3150 | -3 | -3.5 | -3.5 | -2 | -6.5 |
| 4000 | -4 | -4.5 | -4.5 | -3.5 | -7.5 |
| 5000 | -5.5 | -5.5 | -5 | -5.5 | -9 |
| 6300 | -7 | -6 | -4.5 | -6.5 | -9.5 |
| 8000 | -9 | -7 | -5 | -7.5 | -10 |
| 10000 | -11.5 | -9 | -6.5 | -9.5 | -11.5 |
| 12500 | -14.5 | -13 | -10 | -13.5 | -15.5 |
| 16000 | -19 | -20.5 | -15 | -19.5 | -21.5 |

16 kHz rests on the smoothness term wherever fewer than 20 files are lossless (the Romanian fanfare and Transylvanian sets, the Ukrainian and Latvian sets, `latinpop_mexicano`); `boombap_golden` is 80% lossy files, whose top is 1.5-3 dB darker at 6.4-12 kHz than its 51 lossless files', so its top is uncertain by that much. `trap_2015` is within 1-1.5 dB of `hiphop_2015` (optional, not a default). The fanfare set is one band; the Transylvanian set is a proxy (Hungarian revival bands); period recordings of urban lăutari (56 tracks) were measured and rejected as a target (band-limited). Ukrainian electro-folk (Go_A, Onuka; n 23) reads within 3.5 dB of `hiphop_2015` and has no target of its own. Drill and every 2022-2026 strand: not measured.

Cinematic hybrid (2026-11-26, docs/CINEMATIC_HYBRID.md "Catalogue measurements"):

| Hz | `cinematic_2012` | `cinematic_2019` | `cinematic_choir` | `cinematic_film` |
|---|---|---|---|---|
| 31.5 | +0.5 | +2 | -1 | +9 |
| 40 | +2 | +2 | +0.5 | +8 |
| 50 | +3 | +2.5 | +2 | +7.5 |
| 63 | +3.5 | +2.5 | +3 | +7 |
| 80 | +4 | +3 | +3.5 | +6.5 |
| 100 | +3.5 | +2.5 | +3.5 | +6.5 |
| 125 | +2.5 | +2.5 | +2.5 | +6 |
| 160 | +1.5 | +1.5 | +1.5 | +5.5 |
| 200 | +1 | +1 | +1 | +5 |
| 250 | +1 | +1.5 | +1 | +4.5 |
| 315 | +1.5 | +2.5 | +1.5 | +4.5 |
| 400 | +2 | +2.5 | +2 | +4.5 |
| 500 | +2 | +2 | +2 | +3.5 |
| 630 | +1.5 | +1 | +2 | +2.5 |
| 800 | +1 | +1 | +1.5 | +1.5 |
| 1000 | 0 | 0 | 0 | 0 |
| 1250 | -1.5 | -1.5 | -1.5 | -1.5 |
| 1600 | -2.5 | -2 | -2 | -2.5 |
| 2000 | -3 | -2.5 | -3 | -3.5 |
| 2500 | -3.5 | -3.5 | -3.5 | -5 |
| 3150 | -5.5 | -5 | -5.5 | -7 |
| 4000 | -8 | -7.5 | -7.5 | -10 |
| 5000 | -10 | -10 | -10 | -13.5 |
| 6300 | -12 | -12.5 | -11.5 | -16.5 |
| 8000 | -14 | -15.5 | -13.5 | -19.5 |
| 10000 | -17 | -19 | -15.5 | -22.5 |
| 12500 | -20 | -22.5 | -18.5 | -26 |
| 16000 | -24 | -26.5 | -21 | -30.5 |

Techno (2026-11-26, docs/genres/techno/master.md):

| Hz | `techno_2015` | `techno_2018` | `techno_hard` | `techno_dub` | `techno_melodic` | `techno_2000` | `techno_1990` |
|---|---|---|---|---|---|---|---|
| 31.5 | +9 | +9 | +9.5 | +10.5 | +6 | +3 | +2 |
| 40 | +12 | +12 | +12.5 | +12.5 | +8.5 | +7 | +5.5 |
| 50 | +14.5 | +14 | +14.5 | +14 | +10.5 | +10.5 | +9 |
| 63 | +15 | +14.5 | +15 | +14 | +10.5 | +12 | +10.5 |
| 80 | +13.5 | +13.5 | +14 | +13 | +9 | +12 | +10.5 |
| 100 | +11 | +11 | +11.5 | +10.5 | +7 | +10.5 | +9 |
| 125 | +8.5 | +8.5 | +9 | +8.5 | +4.5 | +9 | +7.5 |
| 160 | +7 | +7 | +7 | +7 | +3.5 | +7.5 | +6 |
| 200 | +6 | +6 | +5.5 | +6.5 | +3 | +6 | +5 |
| 250 | +4.5 | +4.5 | +3.5 | +5.5 | +2.5 | +4 | +3.5 |
| 315 | +3.5 | +3.5 | +2 | +4.5 | +2.5 | +2 | +2 |
| 400 | +2.5 | +2.5 | +1 | +3.5 | +2 | +1 | +1 |
| 500 | +2 | +2 | +0.5 | +2.5 | +2 | +0.5 | +0.5 |
| 630 | +1.5 | +1.5 | +0.5 | +1.5 | +1.5 | +0.5 | +0.5 |
| 800 | +0.5 | +0.5 | 0 | +1 | +1 | 0 | 0 |
| 1000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1250 | -0.5 | -1 | -0.5 | -1 | -1 | 0 | -0.5 |
| 1600 | -1.5 | -1.5 | -0.5 | -2 | -2 | -0.5 | -0.5 |
| 2000 | -2 | -2 | -1 | -3.5 | -3 | -1 | -1.5 |
| 2500 | -3 | -3 | -1.5 | -4.5 | -4 | -1.5 | -1.5 |
| 3150 | -3.5 | -3.5 | -2 | -5.5 | -5 | -1.5 | -2 |
| 4000 | -3.5 | -3.5 | -2 | -6 | -5.5 | -1.5 | -2 |
| 5000 | -3.5 | -3.5 | -1.5 | -7 | -5.5 | -1.5 | -2.5 |
| 6300 | -3 | -3 | -1.5 | -7.5 | -5 | -1.5 | -2.5 |
| 8000 | -3 | -2.5 | -2 | -8.5 | -5 | -2.5 | -3.5 |
| 10000 | -4 | -4 | -4 | -10 | -6 | -4 | -5.5 |
| 12500 | -7.5 | -7 | -7.5 | -12.5 | -9 | -7 | -8.5 |
| 16000 | -13 | -12.5 | -12 | -17.5 | -14.5 | -11.5 | -13.5 |

| Target | Source (provenance) | Era | n | Est. loudness, median (middle half) | Against the curve it replaces (both laid over a mix at 500 Hz-2 kHz) |
|---|---|---|---|---|---|
| `trance_2015` | MusicBrainz tag `trance`, first release 2015-2021, up to 300 per year | 2015-2021 | 558 | -10.7 (-12.0 to -9.6) | `trance`: +8 to +12 dB at 31.5-63 Hz, -2 to -5 dB at 100-315 Hz, +2 to +7 dB at 8-16 kHz |
| `trance_2018` | tag `trance`, 2018-2021, up to 300 per year (the newest years with data; 2022-2026 extrapolated) | 2018-2021 | 172 | -11.0 (-11.9 to -9.9) | `trance_2015`: +1 to +1.5 dB at 50-200 Hz, 0.5 dB darker at 1.25-10 kHz, 1 dB at 16 kHz (a 2015-17 refit sits within about 1 dB of `trance_2015`); for briefs aimed at 2018-2026 with `--genre trance --target trance_2018` (docs/genres/trance/brief.md) |
| `hiphop_2015` | tag `hip hop`, 2015-2021, up to 100 per year | 2015-2021 | 347 | -10.6 (-12.1 to -9.4) | `hiphop`: +6 to +12 dB at 31.5-63 Hz, -2 to -5 dB at 100-250 Hz, +1 to +3 dB from 6.3 kHz; within about 1.5 dB of the hand-tuned `beat` curve below 6 kHz |
| `rock_2015` | tag `pop rock`, 2015-2021, up to 100 per year | 2015-2021 | 408 | too scattered to quote | `rock`: +6 to +7.5 dB at 31.5-63 Hz, -1 to -3.5 dB at 100-400 Hz, +1.5 to +3.5 dB at 6.3-16 kHz |
| `joc_taraf` | MusicBrainz artist Taraf de Haïdouks (the reference band of docs/genres/joc_tiganesc/README.md) | releases 1993-2015 | 103 | -13.1 (-15.5 to -12.1) | `rock` (borrowed): +2 to +4 dB at 40-80 Hz, -4 to -5 dB at 125-250 Hz, -3 to -7 dB from 4 kHz |
| `caroling_ref` | the five albums of docs/genres/caroling/README.md | 1986-2014 | 67 | -19.1 (-20.6 to -13.6) | `rock` (borrowed): -8 to -11 dB at 100-200 Hz, +2.5 dB at 500-630 Hz, -4 to -12 dB from 2 kHz |
| `chamberscore_ref` | the 30 albums of docs/CHAMBER_SCORE.md | 1981-2025 | 544 | -17.4 (-20.8 to -14.5) | `rock` (borrowed): -2 to -5 dB at 80-200 Hz, +2 dB at 400-500 Hz, -3 to -11 dB from 2.5 kHz |
| `latinpop_ref` | the 24 albums of docs/LATIN_POP.md with data | 1990-2025 | 301 | -11.1 (-15.0 to -9.5) | `rock` (borrowed): +6 to +8 dB at 31.5-63 Hz, -2.5 to -4.5 dB at 125-250 Hz, +2 to +6 dB from 6.3 kHz |
| `latinpop_dark` | boleros and acoustic: Luis Miguel's *Romance* trilogy, Natalia Lafourcade's *Musas* and *Hasta la raíz* | 1994-2017 | 66 | -11.9 (-14.1 to -11.1) | 4.5-6 dB darker than `latinpop_ref` at 6.3-12.5 kHz |
| `latinpop_bright` | bachata: Aventura, Romeo Santos, Prince Royce (two albums each) | 2002-2016 | 81 | -10.4 (-11.7 to -9.0) | 1-3 dB brighter than `latinpop_ref` at 6.3-12.5 kHz |
| `dubstep_2015` | MusicBrainz tag `dubstep`, first release 2015-2021, up to 300 per year | 2015-2021 | 927 | -10.3 (-12.3 to -8.5) | `trance_2015` reads within 1.2 dB of its Bark medians (mean 0.4 dB; 1 dB too bright at 7.7-12 kHz, 1 dB short at 32-97 Hz); `hiphop_2015` is 1-2 dB too dark at 3-12 kHz and 4 dB at 12-15.5 kHz (`refcurve.py check`) |
| `dubstep_2018` | tag `dubstep`, 2018-2021, up to 300 per year (2022-2026 extrapolated) | 2018-2021 | 346 | -9.6 (-11.8 to -8.2) | `dubstep_2015`: within 1 dB everywhere (+1 at 31.5 Hz, +0.5 at 2.5-10 kHz) |
| `dubstep_2005` | tag `dubstep`, 2005-2010 | 2005-2010 | 1,277 | -12.2 (-14.5 to -10.5) | `dubstep_2015`: +2.5 to +3 dB at 31.5-80 Hz, about +1 dB at 2-6 kHz |
| `dubstep_2011` | tag `dubstep`, 2011-2014 | 2011-2014 | 866 | -10.2 (-12.2 to -8.9) | `dubstep_2015`: +1.5 dB at 50-63 Hz, +1 to +2 dB at 3-10 kHz |
| `dubstep_riddim` | tag `riddim`, 2010-2021, up to 200 per year | 2010-2021 | 81 | -7.6 (-8.8 to -6.3) | `dubstep_2015`: +3.5 at 31.5 Hz, -2 dB at 63-100 Hz, -1.5 to -2 at 250-500 Hz, +3.5 to +5.5 dB at 5-16 kHz (thin: ±1 dB) |
| `dubstep_melodic` | tag `melodic dubstep`, 2010-2021 | 2010-2021 | 237 | -9.3 (-10.6 to -8.1) | `dubstep_2015`: -2.5 to -3 dB at 31.5-63 Hz, -1 dB at 250-500 Hz, +0.5 to +1.5 dB at 8-16 kHz |
| `dubstep_brostep` (installed; for era use `dubstep_2011`) | tag `brostep`, 2010-2021 | 2010-2021 | 605 | -8.7 (-10.3 to -7.4) | `dubstep_2015`: -1 dB at 80-125 Hz, +2 to +3.5 dB at 3-10 kHz |
| `cinematic_2012` | 21 MusicBrainz releases of trailer houses (Two Steps From Hell, Audiomachine, Really Slow Motion, Ivan Torrent, Fired Earth Music, Thomas Bergersen), 2012-2021 | 2012-2021 | 454 | -12.3 (-13.5 to -10.8) | `rock_2015`: within 2.3 dB below 2 kHz, 4-6 dB too bright at 5-15 kHz; `chamberscore_ref`: 5-7 dB too dark at 5-15 kHz, 6.5 dB short at 32-97 Hz; `trance_2015`: 7-13 dB too bright on top (`refcurve.py check`) |
| `cinematic_2019` | the 2019-2021 albums of the same houses with data (Two Steps From Hell *Dragon*, *Orion*; Audiomachine *Another Sky*; Bergersen *Seven*); **thin** | 2019-2021 | 58 | -11.8 (-12.6 to -10.8) | `cinematic_2012`: within 2.3 dB (1.5-2.3 dB darker at 8-15.5 kHz); 2022-2026 extrapolated |
| `cinematic_choir` | 14 epic-choir era albums with data (E.S. Posthumus, Immediate Music, X-Ray Dog, Globus, Two Steps From Hell to *Archangel*, Bergersen *Illusions*) | 2001-2011 | 273 | -12.1 (-13.1 to -11.2) | `cinematic_2012`: within 1.5 dB (mean 0.4) |
| `cinematic_film` | 7 hybrid film-score albums (*Inception*, *The Dark Knight Rises*, *Interstellar*, *Mad Max: Fury Road*, *Batman v Superman*, *Dunkirk*, *Tenet*) | 2010-2021 | 108 | -15.2 (-18.7 to -13.5) | `cinematic_2012`: +3 to +8.5 dB under 250 Hz, -5 to -6.5 dB above 8 kHz; `chamberscore_ref`: within 1.6 dB on average, up to 10 dB apart at the extremes |
| `techno_2015` | MusicBrainz tag `techno`, first release 2015-2021, up to 300 per year | 2015-2021 | 424 | -12.1 (-13.9 to -10.6) | `trance_2015` 7.4 dB short at 32-97 Hz, 4-4.9 dB short at 97-291 Hz, within 1.5 dB from 400 Hz to 12 kHz; `dubstep_2015` 6.8 / 5.5 / 3.7 dB short there; `hiphop_2015` 6.6 dB short at 32-97 Hz and 2.5-4 dB too dark above 4 kHz (`refcurve.py check`): the heaviest low end measured in the project |
| `techno_2018` | tag `techno`, 2018-2021, up to 300 per year (2022-2026 extrapolated) | 2018-2021 | 203 | -11.6 (-13.7 to -10.2) | `techno_2015`: within 0.5 dB everywhere |
| `techno_hard` | 16 MusicBrainz artists of the hard and industrial schools (Amelie Lens, Charlotte de Witte, I Hate Models, Dax J, Perc, Kobosil, SNTS, Paula Temple, Rebekah, Ansome, Clouds, 999999999, Chris Liebing, DJ Rush, Nico Moreno, Kwartz), up to 100 recordings each; 9% lossless | mostly 2010-2021 | 540 | -12.0 (-13.6 to -10.6) | `techno_2015`: +1 to +2 dB at 2-8 kHz, -1 to -1.5 dB at 250-500 Hz, the same sub; 16 kHz on the smoothness term |
| `techno_dub` | tag `dub techno`, 2005-2021, up to 200 per year | 2005-2021 | 792 | -15.1 (-16.9 to -12.9) | `techno_2015`: -3.5 to -5.5 dB from 5 kHz, -1.5 to -2 at 2-3 kHz |
| `techno_melodic` | tag `melodic techno`, 2005-2021 (**thin**, 92% lossless) | 2005-2021 | 51 | -11.3 (-11.7 to -10.5) | `techno_2015`: -4 to -4.5 dB at 50-160 Hz, -1.5 to -2 dB at 3-8 kHz |
| `techno_2000` | tag `techno`, 2000-2007 | 2000-2007 | 1,588 | -12.4 (-14.3 to -10.7) | `techno_2015`: -3 to -6 dB at 31.5-63 Hz, +2 dB at 3-5 kHz |
| `techno_1990` | tag `techno`, 1990-1999 | 1990-1999 | 2,206 | -14.9 (-17.5 to -12.4) | `techno_2015`: -4.5 to -7 dB at 31.5-63 Hz, +1 to +1.5 dB at 3-5 kHz |
| `psytrance_2015` | MusicBrainz tags `psytrance`, `psychedelic trance`, `psy-trance`, `full on`, `progressive psytrance`, first release 2015-2021, up to 300 per year (57% lossless) | 2015-2021 | 458 | -11.6 (-12.8 to -10.2) | `trance_2015`: +3.5 to +5 dB at 40-125 Hz, +1 dB at 160-250 Hz, within 1 dB from 400 Hz up (docs/genres/psytrance/README.md) |
| `psytrance_prog` | MusicBrainz artists Neelix, Ticon, Liquid Soul, Interactive Noise, Ace Ventura, Zen Mechanics, Captain Hook, up to 60 recordings each (60% lossless); strand `progressive` | 2000-2021 | 165 | -12.1 (-12.9 to -11.1) | `psytrance_2015`: +1 to +2 dB at 63-250 Hz, +1 to +1.5 dB at 6-12.5 kHz |
| `jazz_combo` | 14 MusicBrainz releases of vocal small-combo jazz (Salvant, Samara Joy, Swift, Horn, Porter, Elling, Krall, Russell, Aimée, Kent; data/catalogue_references.json `albums.jazz`) | 2013-2021 | 172 | -13.8 (-17.2 to -11.4) | no curve fitted: `chamberscore_ref` +2 to +3 dB at 63-100 Hz, -2 to -3 dB at 160-500 Hz, +6.5 to +8 dB at 8-16 kHz; `rock_2015` -3 to -8.5 dB from 2 kHz |
| `jazz_bigband` | 11 releases: big band / crooner (Bublé, Bennett & Gaga, MacFarlane, Porter) and jazz Christmas (Bublé, Krall, Connick, Jazz at Lincoln Center Orchestra, Elling, Cullum) | 2003-2020 | 145 | -12.0 (-14.7 to -10.1) | `jazz_combo`: -2 dB at 80-100 Hz, +2 to +3.5 dB at 3-6 kHz |
| `jazz_cool_modern` | 13 MusicBrainz releases of modern cool jazz (late Mulligan and Konitz, Quartet West, Hamilton, Brönner, Elias, Rava, Stańko, Cohen; data/catalogue_references.json `albums.jazz_cool`, strand modern; docs/genres/jazz_cool/README.md; the list is that research's selection) | 1990-2018 | 134 | -15.7 (-17.4 to -13.3) | `jazz_combo`: +1.5 dB at 315-500 Hz, -1.5 to -2.5 dB at 3-5 kHz, -3.5 to -5 dB at 6.3-10 kHz |
| `jazz_cool_classic` | 13 releases of the classic cool records (recorded 1949-1963: *Birth of the Cool*, Mulligan, Baker, Brubeck, Desmond, MJQ, Konitz, Tristano, Getz, Giuffre, Pepper; strand classic), **measured on reissues** | releases 1954-2018 | 113 | -16.7 (-20.3 to -14.8) | `jazz_cool_modern`: -3 to -4 dB below 63 Hz, +2 dB at 4-5 kHz, -4 dB at 10 kHz, -9 dB at 16 kHz |
| `jazz_contemporary_acoustic` | 12 releases of acoustic contemporary jazz (`albums.jazz_contemporary`, strand acoustic; docs/genres/jazz_contemporary/README.md) | 1999-2018 | 122 | -15.4 (-18.1 to -14.3) | `jazz_combo`: +6 to +9 dB at 63-100 Hz (partly the reference band: instrumental against vocal records), -2 dB at 2-2.5 kHz, within 3 dB from 4 kHz |
| `jazz_contemporary_groove` | 9 releases of groove-based contemporary jazz (strand groove) | 2007-2020 | 99 | -15.7 (-16.7 to -13.9) | `jazz_contemporary_acoustic`: +3 to +5.5 dB from 2 kHz, +3 to +6.5 dB below 50 Hz |
| `caroling_choir` | 23 choir albums of docs/genres/caroling/README.md "Granularity" (King's, St John's, Cambridge Singers, Tenebrae, VOCES8, Tallis Scholars; Chanticleer, Robert Shaw Chorale, Tabernacle Choir) | 1986-2012 | 106 | -22.3 (-24.3 to -19.7) | `caroling_ref`: -13.5 to -18 dB at 50-100 Hz, -7 to -9.5 dB at 4-12.5 kHz; strand choir (and brass) at -18 LUFS |
| `caroling_acappella` | 8 a cappella Christmas albums (Pentatonix, Straight No Chaser, Take 6) | 1991-2018 | 87 | -12.5 (-14.4 to -10.2) | `caroling_ref`: +6.5 to +7.5 dB at 63-125 Hz, +0.5 to +2 dB at 2-3.15 kHz, +3 to +13 dB from 4 kHz up |
| `chamberscore_piano` | 13 felt / close-miked neo-classical piano albums (docs/CHAMBER_SCORE.md "Granularity" F) | 2010-2019 | 150 | -17.0 (-18.6 to -14.6) | `chamberscore_ref`: -12 to -13.5 dB at 4-12.5 kHz, -5.5 to -11 dB at 2-3.15 kHz, +4 to +5.5 dB at 125-400 Hz; spread 12-15 dB at 3-6 kHz (a guard: `eq` 0.3) |
| `latinpop_urbano` | MusicBrainz tag `reggaeton`, 2015-2021, up to 150 per year (also fits the romantic dembow albums and a Latin trap artist set) | 2015-2021 | 262 | -10.3 (-13.0 to -8.7) | `latinpop_ref`: +5.5 to +10 dB at 31.5-50 Hz, +3.5 at 63, +1 to +1.5 dB at 2-5 kHz; `hiphop_2015`: about 3 dB less at 40-63 Hz, the same top |
| `latinpop_mexicano` | banda and norteño by artist (Banda El Recodo, Los Tigres del Norte, Calibre 50, Christian Nodal, Grupo Firme); **thin**, 8% lossless; tumbados extrapolated | mostly 2000-2019 | 75 | -9.6 (-12.7 to -7.8) | `latinpop_ref`: -9 to -6 dB at 31.5-50 Hz, -3 to -3.5 dB at 6.3-10 kHz, 2.5 dB brighter at 16 kHz |
| `ro_fanfare` | MusicBrainz artist Fanfare Ciocărlia (MBID; docs/genres/romanian/master.md) | releases 1997-2016 | 105 | -11.7 (-13.3 to -10.8) | `joc_taraf`: 4-8 dB brighter at 5-15 kHz, as heavy at 32-97 Hz, 1-2 dB lighter at 100-160 Hz |
| `fanfare_band` | 5 MusicBrainz releases: Fanfare Ciocărlia's own albums (data/catalogue_references.json `albums.fanfare`, strand `band`; docs/genres/fanfare/README.md); the target of the v2 genre `fanfare` | releases 1998-2016 | 77 | -12.2 (-13.7 to -11.2) | `ro_fanfare`: within 1.5 dB from 32 Hz to 15.5 kHz (Bark reading); `joc_taraf`: 3-5.5 dB brighter from 3 kHz up; `ro_fusion`: 3.5-7 dB darker from 5 kHz up |
| `transylvania_strings` | 4 MusicBrainz releases: Muzsikás (3 albums) and Ökrös Band (data/catalogue_references.json `albums.transylvania_strings`, strand `revival`; docs/genres/transylvania_strings/README.md); the target of the v2 genre `transylvania_strings`. Still a proxy in kind: no village-band recording has AcousticBrainz data | first releases 1986-1997 | 38 | -16.5 (-17.7 to -15.2) | `ro_transylvania_revival` (the interim proxy, which mixed in a cimbalom band): within 2.2 dB from 32 Hz to 15.5 kHz (Bark medians); no lossless file, so 16 kHz rests on the smoothness term |
| `caroling_crooner` | 15 MusicBrainz releases: crooner Christmas albums 1992-2020 (data/catalogue_references.json `albums.caroling_crooner`, strand `revival`; docs/genres/caroling_crooner/README.md); the target of the v2 genre `caroling_crooner` | 1992-2020 | 193 | -12.1 (-14.2 to -10.5) | `jazz_bigband`: within 1.5 dB everywhere (five albums are in both lists); instrumental records of the same sound measure 2-3 dB lower at 2.5-8 kHz |
| `caroling_crooner_classic` | 14 releases: crooner Christmas albums recorded 1942-1968, measured in reissues (strand `classic`) | 1958-2017 (reissues) | 163 | -14.1 (-15.8 to -12.6) | `caroling_crooner`: 7-11 dB less at 31.5-80 Hz and 3-11.5 dB less from 6.3 kHz up |
| `ro_fusion` | MusicBrainz artists Subcarpați, Zdob și Zdub, Mahala Raï Banda, Shukar Collective, Balkan Taksim, Dirty Shirt (MBIDs) | releases 1997-2022 | 138 | -10.9 (-13.0 to -9.1) | `joc_taraf`: 7-12 dB brighter at 5-15 kHz, 3-7.5 dB heavier at 50-80 Hz; `hiphop_2015`: within 2 dB from 160 Hz up, 1.5-8.5 dB less at 31.5-80 Hz |
| `ro_transylvania_revival` (interim proxy) | MusicBrainz artists Muzsikás, Kálmán Balogh (MBIDs): Hungarian revival musicians playing Transylvanian village music | releases 1986-2008 | 69 | -15.1 (-17.0 to -13.5) | `joc_taraf`: 2-3.5 dB lighter at 50-183 Hz, 2.5-3.5 dB brighter at 5-10 kHz, 2 dB darker above 12 kHz |
| `ua_dakhabrakha` (stop-gap, thin) | MusicBrainz artist DakhaBrakha (MBID), up to 300 recordings; 15% lossless | 2007-2021 | 48 | -11.8 (-13.2 to -10.3) | `hiphop_2015`: 6-7.4 dB darker at 6.4-12 kHz, 3.7 dB less at 32-97 Hz; for acoustic Ukrainian ethno-fusion, not folk-fusion trap |
| `lv_folk_nometal` (stop-gap, thin) | MusicBrainz artists Tautumeitas, Auļi (MBIDs; six other Latvian acts queried had no data); 4% lossless | 2005-2020 | 26 | -11.8 (-12.9 to -10.6) | `hiphop_2015`: 4-5 dB darker above 6 kHz, 2 dB less at 183-400 Hz, 3.4 dB less at 32-97 Hz; for Latvian band-led folk-pop |
| `boombap_golden` | tag `boom bap`, first release 1988-1999, up to 200 per year | 1988-1999 | 257 | -14.5 (-17.8 to -12.0) | `trap_2015` (trap 2015-2021): about 4 dB quieter, 3-4 dB heavier at 97-183 Hz, 3-6 dB darker above 6.4 kHz; target of `hiphop_golden` |
| `boombap_2010` | tag `boom bap`, 2010-2021, up to 200 per year | 2010-2021 | 193 | -10.3 (-11.7 to -9.5) | `trap_2015`: 5 dB less under 32 Hz, 2-3.5 dB darker above 6.4 kHz; target of `boombap` |
| `trap_2015` | tags `trap` AND `hip hop`, 2015-2021, up to 200 per year (the plain `trap` tag is mostly EDM and Latin trap) | 2015-2021 | 463 | -10.4 (-12.3 to -9.3) | `hiphop_2015`: within 1-1.5 dB; optional for a pure trap, drill or rage brief |
| `rock_punk` | tag `pop punk`, 2013-2021, up to 100 per year | 2013-2021 | 490 | -9.8 (-12.6 to -8.6) | `rock_2015`: +1 to +2 dB at 2-5 kHz, -1 to -1.5 dB at 315-500 Hz, +2 to +3.5 dB at 31.5-40 Hz; pop punk 1997-2012 within 1 dB |
| `rock_altpop` | tags `alt-pop`, `bedroom pop`, `indie pop`, 2015-2021, up to 100 per year (diluted by indie pop) | 2015-2021 | 464 | -10.6 (-12.2 to -9.5) | `rock_2015`: +2 to +4.5 dB at 31.5-63 Hz, -1.5 to -2.5 dB at 1.6-8 kHz |

Techno, also measured, not targets: 2008-2014 (1,369; within 0.5-1.5 dB of `techno_2015`), minimal techno (406; within 1.5 dB below 12 kHz), acid techno (77; within 1.5 dB below 12 kHz), detroit techno (28), industrial techno (238; the tag mixes industrial bands).

**Strands against eras (granularity research, 2026-11-25).** In some genres the strand moves the curve more than the period: pop rock (`rock_punk` and `rock_altpop` beside `rock_2015`; a 2018-2021 refit is within 1.5 dB of `rock_2015`, pop punk 1997-2012 within 1 dB of 2013-2021, so no period curve), Latin pop (12-20 dB apart at 31.5-50 Hz between urbano and banda / norteño, up to 13 dB at 12.5-16 kHz between bachata and bolero) and caroling (choir and a cappella 20-25 dB apart at 50-100 Hz). In hip hop the era does: golden-age boom-bap is about 4 dB quieter and 3-6 dB darker above 6.4 kHz than 2015-2021 trap. Mastering beyond the curve per strand (loudness, dynamics, low end, top, playback; what open data can and cannot measure) is in each genre doc's granularity section, e.g. docs/LATIN_POP.md 'Granularity' D: loudness differs little between Latin strands before 2022 (-9.6 to -11.6 LUFS, bolero -12.7) while the low end differs by 12-20 dB at 31.5-50 Hz.

**What they ask of a mix.** In trance, hip hop and pop rock: the kick-and-sub band about 5-9 dB over 1 kHz at 50-80 Hz (where the older curves had their hump at 100-125 Hz), less 100-300 Hz, and a top 2-7 dB brighter at 8-16 kHz. Session 007's kick fundamental was carved by 5-11 dB to satisfy the old `trance` curve (docs/genres/trance/README.md (S9)); with `trance_2015` that carving is no longer asked for. In the acoustic genres the top is far darker than the borrowed `rock` curve (caroling and chamber score -15 to -25 dB at 8-12.5 kHz) and the low mids leaner. **Unchanged rules:** the master boosts the top by at most +2 dB from 5 kHz up, so a brighter target must be met by the sounds (tonal content: saw harmonics, air layers, metallic hats), not by lifting synthesized noise (see "Top end"); the -8/+4 dB limits per band stay.

**Caveats.** Catalogue data are user-submitted files (12-51% lossless per set), mono, coarse (Bark bands) and end in 2021-2022: nothing here measures 2023-2026. Tags are broad (`trance` spans uplifting, progressive, psy and vocal; `hip hop` mixes boom-bap revival and trap). The reference-album sets are small (66-103 tracks for joc, caroling and the Latin strands) and wide (the middle half of the caroling albums spans 15-18 dB at the low end and on top; chamber score 9-21 dB above 4 kHz), which is why caroling, joc and chamber score keep a light `eq` (0.3-0.4) and caroling gets no low-end boosts at all. 31.5-40 Hz rest on one Bark band and the smoothness term (±3 dB); 16 kHz on the lossless files or, where fewer than 20 are lossless (joc, caroling, the two Latin strands), on the smoothness term (±2-4 dB). The caroling strands differ more from each other than any other genre's (20-25 dB at 50-100 Hz between choir and a cappella), which is why `caroling_ref` had its 15-18 dB spread; dynamics per strand rest on Essentia's dynamic_complexity, a loose proxy for LRA (r 0.44 on Spectre's masters). The granularity sets (2026-11-25) share every limit above and add their own: several are thin (`lv_folk_nometal` 26 tracks, `ua_dakhabrakha` 48, `ro_transylvania_revival` 69, `latinpop_mexicano` 75) or one act; AcousticBrainz stops in 2022, so no 2022-2026 strand is measured; and no subdivision of any genre has true-peak, PLR, LRA or width data anywhere (open or published). The cinematic sets are album lists of trailer houses whose library albums often have no AcousticBrainz data (Brand X Music, most Hidden Citizens, the *Humanity* chapters, all 2020-2021 Two Steps From Hell albums): the 2019-2021 curve rests on four albums; the sound-design (34 tracks) and pop-anthem (20) sets are lossy-only and are not targets.


## Sources

Marked where a source was cited through another or could not be opened from this sandbox.


**Change over time and targets**
- Pestana, Ma, Reiss, Barbosa, Black (2013), Spectral characteristics of popular commercial recordings 1950-2010, AES 135th Convention (docs/agents/mastering.md)
- E. Deruty, D. Meredith, S. Lattner (2023), The evolution of inharmonicity and noisiness in contemporary popular music, Journal of New Music Research 52(5): https://arxiv.org/pdf/2408.08127
- K. Gerdes and K. Siedenburg (2023), Lead-vocal level in recordings of popular music 1946-2020, JASA Express Letters 3(4), 043201, doi:10.1121/10.0017773 (summary: https://acoustics.org/lead-vocal-tracks-in-popular-music-go-quiet/)
- M. J. Hove, P. Vuust, J. Stupacher (2019), Increased levels of bass in popular music recordings 1955-2016 and their relation to loudness, JASA 145(4), 2247-2253 (cited through Gerdes and Siedenburg and Deruty et al.; not opened)
- H. Haghbayan, E. A. Coomes, D. Curran (2019), Temporal trends in the loudness of popular music over six decades, Journal of General Internal Medicine 35(1): https://pmc.ncbi.nlm.nih.gov/articles/PMC6957604
- iZotope, Tonal Balance Control, target curves and metering (custom targets from the user's own files): https://downloads.izotope.com/docs/tonal-balance-control/meters-and-target-curves/index.html ; iZotope (2024), Mastering trends: https://www.izotope.com/en/learn/mastering-trends ; (2025) dance/electronic analysis: https://www.izotope.com/en/learn/dance-electronic-analysis
- MusicBrainz search API: https://musicbrainz.org/doc/MusicBrainz_API/Search ; AcousticBrainz (CC0 data; Essentia low-level features; collection ended 2022): https://acousticbrainz.org/ ; validation audio: Nine Inch Nails, *Ghosts I-IV* (CC BY-NC-SA): https://archive.org/details/nineinchnails_ghosts_I_IV
- Directive (EU) 2019/790 on copyright in the Digital Single Market, Article 4 (text and data mining): https://www.legislation.gov.uk/eudr/2019/790/article/4

