# Chamber score: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `chamberscore` (`master`, `master_by_strand`). Every strand takes the dynamic path (`dynamics` keep: no multiband, a light 1.5:1 glue, no clipper, the true-peak limiter alone).

## Settings by strand

| `strand` | Target | LUFS | Other | Evidence |
|---|---|---|---|---|
| `default`, `score` | `chamberscore_ref` | -15 | `eq` 0.4, `translate` 0.2, mono below 80 Hz, `dynamics` keep | 30 albums, 544 tracks; score albums since 2005 -14.9 [R] |
| `score` of the European or Japanese school; game chamber; a minimalist score that is not piano-led | `chamberscore_ref` | -16 | as above | -15.9, -17.3, -18.7 [R: F below] |
| `piano` | `chamberscore_piano` | -16.5 | `eq` 0.3, mono below 60 Hz, `dynamics` keep | 13 albums, 150 tracks, -17.0 [R] |

All: true peak -1 dBTP. `eq`, `translate`, the mono points and the loudness choices inside the measured ranges are hand-tuned. A track that leans on the solo piano may go to -16, one that leans on the swell to -14: only with a reason.

**Not measured for the genre:** PLR, LRA and true peak of commercial score and piano albums. Dynamic complexity (Essentia) is the one dynamics measure with data: 5.2-7.5 in every chamber subdivision [R: reference.md B].

## Rules

- **master.chamber_score.R1** [tool] The master's strand is the brief's; target, loudness (±0.5 LU) and `dynamics` keep are that strand's row, unless an override is listed with a reason. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* [R: F below; MASTERING.md "Dynamics"].
- **master.chamber_score.R2** [tool] The dynamics are a score's: PLR at least 13 dB, loudness range at least 9 LU, and dynamic complexity at least 5.0. *Checks:* `master.plr`, `master.lra`, `master.dynamic_complexity` (new). *Source:* dynamic complexity 5.2-7.5 measured for the genre against 3.6 for pop rock; session 015 read 3.96 (4.77 on the `keep` path), PLR 13.9, LRA 8.2 (10.6 on `keep`) [R: E below; MASTERING.md "Measured on 015"]; "PLR 14 or more" [R: reference.md G, row 9]. The complexity floor is measured; the PLR and LRA floors are hand-tuned from the one track. All warn: the master can only keep what the arrangement has.
- **master.chamber_score.R3** [judge] A shortfall in dynamics is sent back, not processed: if `master.dynamic_complexity`, `master.lra` or `master.contour_delta` warns, the ledger records a queued request to Form or Parts (keep the quiet passages quiet, thin to the piano alone) or a stated reason to accept it; no setting is changed to raise quiet sections. *Source:* "the arrangement should keep its quiet passages quiet ... and the master should not ride them up" [R: E below]. It makes shared master.general.R12 specific.
- **master.chamber_score.R4** [guide] Mastering louder than about -15 only means limiting: a dynamic master plays at most at -1 minus its PLR on a normalising service. *Source:* [R: E below, derived there from Spotify's rule].
- **master.chamber_score.R5** [guide] Expect the EQ at its limit at 31.5-63 Hz when there is no bass instrument: record it as accepted. Do not chase the sub with an 808-like bass; give the piano's left hand and the low strings body at 100-250 Hz. *Source:* [R: "The mastering decision" below].
- **master.chamber_score.R6** [guide] One master EQ follows the loudest section: bringing the swell onto the curve left 015's opening darker than published. Check the quiet opening after any EQ decision. *Source:* LESSONS.md remix pass, "One master EQ follows the loudest section (015)" [R].
- **master.chamber_score.R7** [guide] In the `piano` strand the darkness comes from the piano and the room, not from the master: the curve is a guard at `eq` 0.3. *Source:* [R: F below].

## Rule room

**Fixed 100% / free 0%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1, R2 | the table above | genres.json [R] |
| master.general.R3 (`master.true_peak`) | -1 dBTP | [R: E below] |
| master.general.R4 (`master.eq_at_limit`, `spectrum.target_dev`) | bands at 63 Hz and below may sit at the limit without failing (warn); top-end deviation limit 4 dB at 1-16 kHz | the borrowed-curve test [R: below]; rule of room 3; 4 dB hand-tuned from the wide spread |
| master.general.R5 (`master.plr`, `master.lra`) | R2 | hand-tuned |
| master.general.R7 (`master.low_end_mono`) | 80 Hz; 60 Hz in `piano`, warn | [R] |
| master.general.R9 (`master.width`) | off (no data; a natural stage) | [R] |
| master.general.R11 (`master.limiter_gr`) | 7 dB (`keep`: 015 measured up to 6.2 dB on the loudest transients) | MASTERING.md [R] |

## Carried from v1: the mastering decision

#### The mastering decision: `chamberscore`, the `rock` curve reused lightly, -15 LUFS
- **Loudness -15 LUFS.** The score albums released since 2005 sit at a median of -14.9 and neo-classical since 2005 at -16.7; Sage Audio's film range starts at -14, its classical range ends at -16. -15 sits between them, quieter than every Spectre genre but caroling's neighbour, so the solo-piano passages can stay quiet. A track that leans on the solo piano may go to `--lufs -16`, one that leans on the cinematic swell to `-14`: only with a reason, noted in the journal.
- **Curve: `rock`, reused, at `eq` 0.4** (hand-tuned): the measured curve with the steepest top (closest to an acoustic record's natural decay), applied lighter than any other genre because it was measured on pop and rock and asks for 100-400 Hz body and 31-63 Hz sub that a chamber ensemble does not have. `translate` 0.2: little bass-harmonic enhancement. **Status: reused measured curve, hand-tuned EQ strength, mono point and loudness choice; replace with a curve measured on scores or neo-classical records when one exists.**
- **Test** (`examples/chamberscore-test.json`: eight waltz bars at quarter = 168 on the 12-step grid: felt piano, `bell` as glockenspiel, `musicbox`, `violin` pizzicato, steel `acguitar`, `nai` as a whistle, `strings`): `master --genre chamberscore` reaches **-15.0 LUFS, -4.3 dBTP**, PLR 10.7, top end within 3.7 dB of the curve after the closed loop, phone check on the curve (-0.2 dB). The EQ sits at its +4 dB limit at **31.5-63 Hz** (no bass instrument: the borrowed curve, not a mix fault, as in caroling) and at 1.6 and 2.5-3.15 kHz (a sparse eight-bar test). Don't chase the sub with an 808-like bass; give the piano's left hand and any low strings body at 100-250 Hz and accept the rest.

## Carried from v1: era assessment of the master target

#### Era assessment of the master target (2026-11-25)
**What the current target is.** `chamberscore` reuses the `rock` curve (Pestana et al. 2013, pop and rock number-one singles 1950-2010) at `eq` 0.4 and -15 LUFS ("The mastering decision" above: "replace with a curve measured on scores or neo-classical records when one exists").

**Measured** [M] (method, validation and limits in docs/genres/trance/README.md (S9); AcousticBrainz Bark-band data, medians, dB relative to each track's level at 510 Hz-2 kHz). Two yardsticks: the MusicBrainz tags `soundtrack`, `score`, `film score` (1,852 tracks 1995-2021, mostly large orchestra), and the **30 albums of "Catalogue measurements" below** (502 tracks with data: the animation and indie-film scores and the neo-classical piano records this brief is built on).
| Band (Hz, as analysed) | tags, 2015-21 | the 30 albums (middle-half width) | `rock` curve | 015 Again, Again |
|---|---|---|---|---|
| 32-97 | +8.8 | +4.5 (10.5 dB) | +6.2 | +6.5 |
| 97-140 | +5.3 | +4.7 | **+9.1** | **+8.7** |
| 140-183 | +2.7 | +3.9 | **+8.2** | +6.5 |
| 183-291 | +5.4 | +7.8 | +9.2 | +9.1 |
| 291-400 | +5.3 | +7.4 | +6.0 | +4.6 |
| 400-510 | +4.5 | +6.1 | +3.8 | +3.4 |
| 2320-2700 | -5.4 | -6.5 | -3.0 | -2.7 |
| 3150-3700 | -7.6 | -9.2 | -4.0 | -6.0 |
| 4400-5300 | -12.4 | -13.6 (9 dB) | **-6.0** | **-7.9** |
| 6400-7700 | -16.7 | -18.8 (11 dB) | **-8.6** | **-12.2** |
| 7700-9500 | -18.7 | -20.9 (12 dB) | -9.8 | -18.0 |
| 9500-12000 | -21.4 | -22.8 (13 dB) | -12.3 | -24.4 |
| 12000-15500 | -24.2 | -25.8 (16 dB) | -16.6 | -27.0 |

- **The curve against scores:** `rock` asks for 4.4 dB more at 97-183 Hz, about 2 dB less at 291-510 Hz (where pianos and strings actually live), and 3-11 dB more from 2 kHz up than the 30 albums have: at 6.4-12 kHz it is 10 dB too bright. Acoustic scores fall away steeply above 2 kHz; a rock curve does not.
- **015 Again, Again** was pulled toward it even at `eq` 0.4: 2.7-4 dB more at 97-183 Hz and about 3-6.5 dB more in most bands from 1.7 to 7.7 kHz than its own reference albums (the glockenspiel and celesta; the master's EQ sat at its boost limit at 4 kHz and at 31.5-80 Hz), while above 9.5 kHz it sits with them. Estimated loudness of the albums: median -17.4 LUFS (middle half -20.8 to -14.4); 015 is at -15, the loud end.
- **Spread:** the middle half of the albums is 9-16 dB wide above 4 kHz (a felt piano record and a full Pixar orchestra). A curve can only be a loose guard; the existing low `eq` is right, the curve under it is not.
- **A current target.** *Interim* [M, fitted to the 30 albums as in docs/genres/trance/README.md (S9); adopted 2026-11-25 as `chamberscore_ref`, below]: 31.5 Hz -16, 40 -12.5, 50 -8, 63 -4.5, 80 -1, 100 +1, 125 +1.5, 160 +1.5, 200 +2, 250 +4, 315 +4, 400 +4.5, 500 +3.5, 630 +3, 800 +1.5, 1k 0, 1.25k -1.5, 1.6k -3, 2k -5, 2.5k -6.5, 3.15k -9, 4k -11.5, 5k -15, 6.3k -18, 8k -21, 10k -24, 12.5k -26, 16k -33 (dB re 1 kHz). Keep `eq` at 0.3-0.4 [H]. *Definitive:* the same albums, or 20-30 tracks chosen with the owner, measured locally in stereo with `master.py`'s analyser (PRODUCTION.md "Era-appropriate targets"); the catalogue data are mono and coarse.
- **Adopted (2026-11-25): `chamberscore_ref`**, the default target of `--genre chamberscore` (the 30 albums, 544 tracks with data), `eq` 0.4 kept: against the borrowed `rock` curve -2 to -5 dB at 80-200 Hz, +2 dB at 400-500 Hz, -3 to -11 dB from 2.5 kHz up. It is the same measurement refit by `tools/refcurve.py` (which reproduces the medians above within 0.4 dB; curve, n, spread and validation in docs/MASTERING.md "Era targets", provenance in engine/genres.json); the released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

## Carried from v1: how the mastering differs by subdivision; master targets by subdivision

#### E. How the mastering differs by subdivision
| | Film / animation score album | Film or series in picture | Felt / neo-classical piano | Game | Trailer (contrast) |
|---|---|---|---|---|---|
| Integrated loudness | -15 to -16 median, middle half about -18 to -13 [M] | music stems at -14 to -10 for the mixer ([Sage](https://www.sageaudio.com/articles/mastering-music-for-film-and-video)); the programme is dialogue-gated: Netflix -27 LKFS ±2 ([Netflix](https://backlothelp.netflix.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-5)) [S] | -15.5 to -17 median [M]; classical "-20 LUFS to -16 LUFS is a reasonable range" (Sage) [S] | in-game -24 ±2 LKFS on consoles, -18 ±2 portable (Sony ASWG-R001 as reported in [ITU-R BS.2434](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf)); OST albums -18.7 [M] | -11.4 [M] |
| Loudest section | the swell; no measurement exists | | | | the final act |
| True peak | -1 dBTP (streaming) [S] | -2 dBTP (Netflix) [S] | -1 dBTP; Spotify raises a quiet master only as far as its peaks allow, keeping 1 dB headroom ([Spotify](https://support.spotify.com/artists/article/loudness-normalization/)) [S] | -1 dBTP (Wwise guidance for mobile) [S] | |
| Dynamics | DC about 6.6 [M] | the dub stage keeps the stems "essentially untouched" when the score mix is right (SOS, *Encanto*) [S] | DC about 6.8 [M] | DC 5.6 [M] | DC 5.1 [M] |
| How the level is reached | "mild peak-limiting" on the album bus, "a little extra glue", the album mix "a little more contained" than the theatrical one so it works in cars and headphones (SOS, *Encanto*) [S] | no master: stems to the re-recording mixer [S] | "about .5 to 1dB of steady compression", "little limiting" (Sage) [S] | the game engine's mix bus [S] | limiting and processing as part of the sound [S] |
| Low end and width | a wide orchestral stage; keep the low side image (Sage) [S] | 5.1 / Atmos stems | the piano spread across the image by a close pair (bass strings to one side, treble to the other), narrowable later ([SOS piano guide](https://www.soundonsound.com/techniques/sos-guide-capturing-great-acoustic-piano-sound)) [S] | stems for interactive mixing | mono sub [H] |
| Top end | -16 to -20 dB at 6.4-7.7 kHz [M] | | **-31.5** [M]: no added air | -17.4 [M] | -12.8 [M] |
| Made for | headphones, cars, streaming (the album mix) [S] | cinema and home theatre | quiet listening, playlists, headphones [S] | game consoles, TVs, handhelds | trailers in cinemas and online |

**What this means for Spectre's settings** (a Spectre track is always a standalone stereo release, so the album column applies, never the picture or game ones):
- **The loudness a listener hears is set by the peaks.** On Spotify a master of PLR *p* plays at most at -1 - *p* LUFS (positive gain stops 1 dB under full scale; Spotify's own example: a -20 LUFS master with -5 dBTP peaks is raised only to -16). A dynamic score master with PLR 14-16 therefore plays at about -15 to -17 whatever integrated level it was mastered to [S, derived]. Mastering it louder than about -15 only means limiting it; quieter than that it plays quieter than the playlist around it. **-15 LUFS stays right for score and blend briefs; -16 to -17 for a felt-piano brief** (the strand's median, and its classical-range advice) [M, S].
- **Dynamics are the gap.** 015 *Again, Again* (master v030, `chamberscore_ref`, -15 LUFS) has **DC 3.96** (Essentia 2.1-b6 on the released MP3, run 2026-11-25), PLR 13.9 and LRA 8.2 LU: its peaks are fine, but its loudness moves around its mean like a pop-rock record (3.6), not like a score (5.6-6.8) [M]. One track, and DC mixes the arrangement with the processing (and AcousticBrainz ran Essentia 2.1-beta2), but every chamber subdivision sits above 5: the arrangement should keep its quiet passages quiet (thin to the piano alone, as "The idiom" says) and the master should not ride them up. The engine's master always applies its 2:1 glue (1-2 dB) and the soft clipper; a gentler path is an engine proposal (G, gaps).
- **Width and low end:** `mono_below` 80 stays (hand-tuned; Sage: keep the low side image); a felt-piano brief can go lower (60) or off, since the piano's bass strings are deliberately on one side [S, H].
- **Targets:** see F.

#### F. Master targets by subdivision
Two curves were measured for this section with `tools/refcurve.py catalogue` (2026-11-25): **`chamberscore_film`**, the 27 film, animation and indie-film score albums (the 16 above plus 11 more, 2008-2019: Desplat, Giacchino, Newman, Hisaishi, Marianelli; 423 tracks, est. -16.1 LUFS, 54% lossless), and **`chamberscore_piano`**, 13 felt / close-miked neo-classical piano albums of 2010-2019 (Frahm, Arnalds, O'Halloran, Beving, Rani, Albanese, Lambert, Einaudi's *Elements*, Goldmund; 150 tracks, est. -17.0 LUFS, 79% lossless). Fit residuals at most 0.6 dB.
| Hz | 63 | 125 | 200 | 315 | 500 | 1k | 2k | 3.15k | 4k | 5k | 6.3k | 8k | 10k | 12.5k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `chamberscore_ref` (now; 30 albums, the blend) | -3 | +1 | +2.5 | +4 | +3.5 | 0 | -5 | -9 | -12 | -15 | -18 | -21.5 | -24 | -27 | -32.5 |
| `chamberscore_film` (measured; **not proposed**) | -1.5 | 0 | +1 | +3.5 | +3 | 0 | -4.5 | -9 | -11.5 | -15 | -18 | -21 | -23.5 | -26 | -30 |
| **`chamberscore_piano`** (proposed) | -3.5 | +4.5 | +8 | +9 | +7 | 0 | -10.5 | -20 | -24 | -28 | -31.5 | -34.5 | -37 | -39 | -40.5 |
| piano set, middle-half width (dB) | 12 | 6.7 | 6.3 | 6.4 | 6.4 | 3.3 | 7.7 | 12.7 | 15 | 15.3 | 14.7 | 12.4 | 12.5 | 10.4 | 10.8 |

- **Scores need no curve of their own.** The 27 score albums land within 1.5 dB of `chamberscore_ref` from 250 Hz to 12.5 kHz (1-1.5 dB less at 125-200 Hz, 2.5 dB more at 16 kHz, the least certain band) [M]: the pooled reference already is a score curve, because the piano records are a minority of it. The Hollywood albums alone are 1.5-4 dB brighter at 4-12.5 kHz and the European ones up to 3 dB darker; both differences sit inside the 8-13 dB spread, so they are orchestration choices, not targets.
- **The piano strand does.** Against `chamberscore_ref`: **12-13.5 dB darker at 4-12.5 kHz**, 5.5-11 dB darker at 2-3.15 kHz, **4-5.5 dB heavier at 125-400 Hz** [M]. The gap is as large as the piano set's own middle-half width up there (12-15 dB) and the medians are firm (150 tracks: a standard error of about 1 dB), so it is a real difference of the typical record, not of every record. Mastering a felt-piano track to `chamberscore_ref` would ask for 12 dB more air than its genre has; the master caps boosts at +2 dB above 5 kHz, so in practice it would leave the top alone and lift 125-400 Hz less than the strand has. Use `eq` 0.3: a guard, not a mould, as for caroling. The darkness has to come from the piano (`felt`, the register) and the room, not from the master.

| Brief | `--target` | Loudness | Other settings | Why |
|---|---|---|---|---|
| The blend (score frame, neo-classical piano at the centre, indie-folk colours: session 015's brief), any score idiom or school, and any brief that names no strand | `chamberscore_ref` (as now) | -15 | `eq` 0.4, `mono_below` 80 | the 30-album pool and the 27 score albums agree within 1.5 dB over most of the range [M] |
| **Felt / neo-classical piano** (piano-led, close, intimate; the playlist strand) | **`chamberscore_piano`** (proposed) | **-16.5** | `eq` 0.3, `mono_below` 60 | the curve above; -16.5 = the strand's median (-17.0) nudged toward the 2015-21 `modern classical` tag (-15.6) [M, H]; Sage's classical range -20 to -16 [S] |
| Minimalist-influenced score | `chamberscore_piano` if piano-led, else `chamberscore_ref` | -16 | | between the two (4 albums, 44 cues: thin) [M] |
| European or Japanese school | `chamberscore_ref` | -16 | | quieter than Hollywood by 1-2.5 dB (-15.9, -17.3 against -15.0) [M]; their tonal differences belong in the orchestration (fewer low instruments for the Japanese bass floor, a darker room for the European top) [M, H] |
| Video-game chamber | `chamberscore_ref` | -16 | | more sub only (+3 to +6 dB below 183 Hz), top the same within 1.5 dB; OST albums are quieter still (-18.7) [M] |
| Trailer hybrid (a contrast, not a chamber-score brief) | none proposed | | | -11.4 LUFS and a pop-like top: a different genre; measure it properly if a brief ever asks [M] |
| 2024-2026 practice | as its strand | as its strand | | no data after 2022: the 2015-21 numbers are **extrapolated** |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | shared; includes `dynamics` keep | error | genres.json | R1 |
| `master.lufs` | shared | the strand's value ±0.5 LU; error | measured [R] | R1 |
| `master.plr` | shared | at least 13 dB; warn | hand-tuned | R2 |
| `master.lra` | shared | at least 9 LU; warn | hand-tuned | R2 |
| `master.dynamic_complexity` (new) | Essentia's dynamic complexity of the master (average absolute deviation of loudness from its global level, dB) | at least 5.0; warn | measured: 5.2-7.5 in the genre [R] | R2 |
| `master.eq_at_limit` | shared | warn at 63 Hz and below; error above | [R] | shared R4 |
| `master.low_end_mono` | shared | 0.9 below 80 Hz (60 in `piano`, warn) | hand-tuned | shared R7 |
| `master.limiter_gr` | shared | at most 7 dB; warn | MASTERING.md | shared R11 |
