# Chamber score: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `chamberscore` (`master`, `master_by_strand`). Every strand takes the dynamic path (`dynamics` keep: no multiband, a light 1.5:1 glue, no clipper, the true-peak limiter alone). Source ids resolve in the genre's README.

## Settings by strand

| `strand` | Target | LUFS | Other | Evidence |
|---|---|---|---|---|
| `default`, `score` | `chamberscore_ref` | -15 | `eq` 0.4, `translate` 0.2, mono below 80 Hz, `dynamics` keep | 30 albums, 544 tracks; score albums since 2005 -14.9 [R M1, M3] |
| `score` of the European or Japanese school; game chamber; a minimalist score that is not piano-led | `chamberscore_ref` | -16 | as above | -15.9, -17.3, -18.7 [R M2] |
| `piano` | `chamberscore_piano` | -16.5 | `eq` 0.3, mono below 60 Hz, `dynamics` keep | 13 albums, 150 tracks, -17.0 [R M3] |

All: true peak -1 dBTP. `eq`, `translate`, the mono points and the loudness choices inside the measured ranges are hand-tuned. A track that leans on the solo piano may go to -16, one that leans on the swell to -14: only with a reason.

**Not measured for the genre:** PLR, LRA and true peak of commercial score and piano albums. Dynamic complexity (Essentia) is the one dynamics measure with data: 5.2-7.5 in every chamber subdivision [R M2, S21].

## Rules

- **master.chamber_score.R1** [tool] The master's strand is the brief's; target, loudness (±0.5 LU) and `dynamics` keep are that strand's row, unless an override is listed with a reason. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* [R M3] ("Master targets by subdivision" below).
- **master.chamber_score.R2** [tool] The dynamics are a score's: PLR at least 13 dB, loudness range at least 9 LU, and dynamic complexity at least 5.0. *Checks:* `master.plr`, `master.lra`, `master.dynamic_complexity` (new). *Source:* dynamic complexity 5.2-7.5 measured for the genre against 3.6 for pop rock [R M2]; a past track read 3.96 (4.77 on the `keep` path), PLR 13.9, LRA 8.2 (10.6 on `keep`) [R M5]; PLR 14 or more [R M2, S16]. The complexity floor is measured; the PLR and LRA floors are hand-tuned from the one track. All warn: the master can only keep what the arrangement has.
- **master.chamber_score.R3** [judge] A shortfall in dynamics is sent back, not processed: if `master.dynamic_complexity`, `master.lra` or `master.contour_delta` warns, the ledger records a queued request to Form or Parts (keep the quiet passages quiet, thin to the piano alone) or a stated reason to accept it; no setting is changed to raise quiet sections. *Source:* "the arrangement should keep its quiet passages quiet ... and the master should not ride them up" [R M2, M5] ("How the mastering differs by subdivision" below). It makes shared master.general.R12 specific.
- **master.chamber_score.R4** [guide] Mastering louder than about -15 only means limiting: a dynamic master plays at most at -1 minus its PLR on a normalising service. *Source:* [R S16], derived ("How the mastering differs by subdivision" below).
- **master.chamber_score.R5** [guide] Expect the EQ at its limit at 31.5-63 Hz when there is no bass instrument: record it as accepted. Do not chase the sub with an 808-like bass; give the piano's left hand and the low strings body at 100-250 Hz. Configured since 2026-12-13 (033): `master.eq_at_limit` counts from 80 Hz in this genre (`min_hz` 80), so `mix.trial_master` and the master report 31.5-63 Hz at the limit as not counted. *Source:* the v1 test master [R M4].
- **master.chamber_score.R6** [guide] One master EQ follows the loudest section: bringing the swell onto the curve left a past track's opening darker than published. Check the quiet opening after any EQ decision. *Source:* [R M5].
- **master.chamber_score.R7** [guide] In the `piano` strand the darkness comes from the piano and the room, not from the master: the curve is a guard at `eq` 0.3. *Source:* [R M3] ("Master targets by subdivision" below).

## Rule room

**Fixed 100% / free 0%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1, R2 | the table above | genres.json |
| master.general.R3 (`master.true_peak`) | -1 dBTP | [R S16] |
| master.general.R4 (`master.eq_at_limit`, `spectrum.target_dev`) | bands at 63 Hz and below may sit at the limit without failing (warn); top-end deviation limit 4 dB at 1-16 kHz | the v1 test [R M4]; rule of room 3; 4 dB hand-tuned from the wide spread |
| master.general.R5 (`master.plr`, `master.lra`) | R2 | hand-tuned |
| master.general.R7 (`master.low_end_mono`) | 80 Hz; 60 Hz in `piano`, warn | [R S15, S18] |
| master.general.R9 (`master.width`) | off (no data; a natural stage) | [R S15] |
| master.general.R11 (`master.limiter_gr`) | 7 dB (`keep`: a past track measured up to 6.2 dB on the loudest transients) | [R M5] |

## The target and how it was found

**Loudness.** The score albums released since 2005 sit at a median of -14.9 LUFS and neo-classical since 2005 at -16.7 [R M1]; the film-music range starts at -14 and the dynamic classical range ends at -16 [R S15]. -15 sits between them, so the solo-piano passages can stay quiet.

**The curve.** The first chamber master borrowed the `rock` curve (pop and rock number-one singles [R S27]) at `eq` 0.4. Measured against scores it asked for 4.4 dB more at 97-183 Hz, about 2 dB less at 291-510 Hz (where pianos and strings live) and 3-11 dB more from 2 kHz up: 10 dB too bright at 6.4-12 kHz, since acoustic scores fall away steeply above 2 kHz [R M3]. A past track mastered to it was pulled 2.7-4 dB heavy at 97-183 Hz and 3-6.5 dB bright at 1.7-7.7 kHz against its own reference albums [R M5]. **`chamberscore_ref`** (the 30 albums, 544 tracks) replaced it on 2026-11-25 [R M3]:

| Band (Hz) | the `soundtrack`/`score` tags, 2015-21 | the 30 albums (middle-half width) | `rock` curve |
|---|---|---|---|
| 32-97 | +8.8 | +4.5 (10.5 dB) | +6.2 |
| 97-140 | +5.3 | +4.7 | +9.1 |
| 183-291 | +5.4 | +7.8 | +9.2 |
| 291-400 | +5.3 | +7.4 | +6.0 |
| 2320-2700 | -5.4 | -6.5 | -3.0 |
| 4400-5300 | -12.4 | -13.6 (9 dB) | -6.0 |
| 6400-7700 | -16.7 | -18.8 (11 dB) | -8.6 |
| 9500-12000 | -21.4 | -22.8 (13 dB) | -12.3 |

(dB relative to each track's level at 510 Hz-2 kHz, medians.) The middle half of the albums is 9-16 dB wide above 4 kHz (a felt piano record and a full studio orchestra): a curve can only be a loose guard, hence the low `eq`. The released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

**The v1 test** [R M4] (eight waltz bars at quarter = 168: felt piano, glockenspiel, music box, pizzicato, guitar, a whistle stand-in, strings) reached -15.0 LUFS with the EQ at its boost limit at 31.5-63 Hz: no bass instrument, the curve's demand, not a mix fault. Give the piano's left hand and the low strings body at 100-250 Hz and accept the rest.

## How the mastering differs by subdivision

| | Film / animation score album | Film or series in picture | Felt / neo-classical piano | Game | Trailer (contrast) |
|---|---|---|---|---|---|
| Integrated loudness | -15 to -16 median, middle half about -18 to -13 [R M2] | stems at -14 to -10 for the mixer [R S15]; the programme is dialogue-gated, -27 LKFS ±2 [R S17] | -15.5 to -17 median [R M2]; classical -20 to -16 [R S15] | in-game -24 ±2 LKFS on consoles, -18 ±2 portable [R S17]; OST albums -18.7 [R M2] | -11.4 [R M2] |
| True peak | -1 dBTP [R S16] | -2 dBTP [R S17] | -1 dBTP [R S16] | -1 dBTP [R S17] | |
| Dynamics (dynamic complexity) | about 6.6 [R M2] | the dub stage keeps a right score mix essentially untouched [R S18] | about 6.8 [R M2] | 5.6 [R M2] | 5.1 [R M2] |
| How the level is reached | mild peak limiting on the album bus, a little extra glue, the album mix a little more contained than the theatrical one [R S18] | no master: stems to the re-recording mixer | about 0.5-1 dB of steady compression, little limiting [R S15] | the game engine's mix bus | limiting and processing as part of the sound |
| Low end and width | a wide orchestral stage; keep the low side image [R S15] | 5.1 / Atmos stems | the piano spread across the image by a close pair, bass strings to one side [R S18] | stems for interactive mixing | mono sub, hand-tuned |
| Top end (6.4-7.7 kHz, dB re mids) | -16 to -20 [R M2] | | **-31.5**: no added air [R M2] | -17.4 [R M2] | -12.8 [R M2] |

A Spectre track is always a standalone stereo release, so the album column applies, never the picture or game ones:
- **The loudness a listener hears is set by the peaks.** On a normalising service a master of PLR *p* plays at most at -1 - *p* LUFS (positive gain stops 1 dB under full scale) [R S16]. A dynamic score master with PLR 14-16 therefore plays at about -15 to -17 whatever level it was mastered to: mastering it louder only means limiting it. -15 for score and blend briefs; -16 to -17 for a felt-piano brief.
- **Dynamics are the gap.** A past track mastered to `chamberscore_ref` at -15 read dynamic complexity 3.96, PLR 13.9 and LRA 8.2 LU: fine peaks, but its loudness moved around its mean like a pop-rock record (3.6), not like a score (5.6-6.8) [R M5, M2]. Every chamber subdivision sits above 5: the arrangement keeps its quiet passages quiet (thin to the piano alone) and the master does not ride them up. The `dynamics` keep path (no multiband, a light 1.5:1 glue, no clipper) raised that track to 4.77.
- **Width and low end:** mono below 80 Hz (hand-tuned; keep the low side image [R S15]); a felt-piano brief can go lower (60) or off, since the piano's bass strings are deliberately on one side [R S18].

## Master targets by subdivision

Measured with `tools/refcurve.py catalogue` on 2026-11-25 [R M3]: **`chamberscore_film`**, 27 film, animation and indie-film score albums of 2008-2019 (423 tracks, est. -16.1 LUFS), and **`chamberscore_piano`**, 13 felt or close-miked neo-classical piano albums of 2010-2019 (150 tracks, est. -17.0 LUFS). Fit residuals at most 0.6 dB.
| Hz | 63 | 125 | 200 | 315 | 500 | 1k | 2k | 3.15k | 4k | 5k | 6.3k | 8k | 10k | 12.5k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `chamberscore_ref` (30 albums, the blend) | -3 | +1 | +2.5 | +4 | +3.5 | 0 | -5 | -9 | -12 | -15 | -18 | -21.5 | -24 | -27 | -32.5 |
| `chamberscore_film` (measured; not used) | -1.5 | 0 | +1 | +3.5 | +3 | 0 | -4.5 | -9 | -11.5 | -15 | -18 | -21 | -23.5 | -26 | -30 |
| `chamberscore_piano` | -3.5 | +4.5 | +8 | +9 | +7 | 0 | -10.5 | -20 | -24 | -28 | -31.5 | -34.5 | -37 | -39 | -40.5 |
| piano set, middle-half width (dB) | 12 | 6.7 | 6.3 | 6.4 | 6.4 | 3.3 | 7.7 | 12.7 | 15 | 15.3 | 14.7 | 12.4 | 12.5 | 10.4 | 10.8 |

- **Scores need no curve of their own.** The 27 score albums land within 1.5 dB of `chamberscore_ref` from 250 Hz to 12.5 kHz: the pooled reference already is a score curve. Hollywood is 1.5-4 dB brighter at 4-12.5 kHz and the European school up to 3 dB darker; both inside the 8-13 dB spread, so they are orchestration choices, not targets.
- **The piano strand does.** Against `chamberscore_ref`: 12-13.5 dB darker at 4-12.5 kHz, 5.5-11 dB darker at 2-3.15 kHz, 4-5.5 dB heavier at 125-400 Hz, on firm medians (150 tracks: a standard error of about 1 dB). The master caps boosts at +2 dB above 5 kHz, so `eq` 0.3 makes the curve a guard, not a mould: the darkness has to come from the piano (`felt`, the register) and the room.

| Brief | `--target` | Loudness | Other | Why |
|---|---|---|---|---|
| The blend, any score idiom or school, any brief that names no strand | `chamberscore_ref` | -15 | `eq` 0.4, mono below 80 | the 30-album pool and the 27 score albums agree within 1.5 dB over most of the range [R M3] |
| Felt / neo-classical piano | `chamberscore_piano` | -16.5 | `eq` 0.3, mono below 60 | the strand's median (-17.0) nudged toward the 2015-21 `modern classical` tag (-15.6) [R M2, M3], hand-tuned; the classical range -20 to -16 [R S15] |
| Minimalist-influenced score | `chamberscore_piano` if piano-led, else `chamberscore_ref` | -16 | | between the two (4 albums, 44 cues: thin) [R M2] |
| European or Japanese school | `chamberscore_ref` | -16 | | quieter than Hollywood by 1-2.5 dB (-15.9, -17.3 against -15.0) [R M2]; their tonal differences belong in the orchestration |
| Video-game chamber | `chamberscore_ref` | -16 | | more sub only (+3 to +6 dB below 183 Hz), the top the same within 1.5 dB; OST albums quieter still (-18.7) [R M2] |
| 2024-2026 practice | as its strand | as its strand | | no data after 2022: the 2015-21 numbers are extrapolated |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | shared; includes `dynamics` keep | error | genres.json | R1 |
| `master.lufs` | shared | the strand's value ±0.5 LU; error | [R M1, M3] | R1 |
| `master.plr` | shared | at least 13 dB; warn | hand-tuned | R2 |
| `master.lra` | shared | at least 9 LU; warn | hand-tuned | R2 |
| `master.dynamic_complexity` (new) | Essentia's dynamic complexity of the master (average absolute deviation of loudness from its global level, dB) | at least 5.0; warn | [R M2, S21] | R2 |
| `master.eq_at_limit` | shared | warn at 63 Hz and below; error above | [R M4] | shared R4 |
| `master.low_end_mono` | shared | 0.9 below 80 Hz (60 in `piano`, warn) | hand-tuned | shared R7 |
| `master.limiter_gr` | shared | at most 7 dB; warn | [R M5] | shared R11 |
