# Trance: Master

Genre config for step 12 (Master). Read the shared doc [docs/steps/master.md](../../steps/master.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Inside 2015-2026 the strand changes the master more than the year does [M S11]. One master per release: a radio cut uses its extended mix's settings (measured: radio edits are a median 0.0 dB louder than their long versions over 70 pairs) [M S2, S11].

## Settings by kind of brief

[M S11]; integrated values are choices against the measured loud sections (all `--tp -1`, mono below 120 Hz; the loudest-2-minutes figure is what to check in the master, as `listen` or a 2-minute window):
| Brief | `--target` | `--lufs` (whole track) | Loudest 2 min, aim | Why |
|---|---|---|---|---|
| No strand named, or 2015-2017 | `trance_2015` | -9 | about -8.3 | unchanged default; between Main Floor (-7.5) and the progressive neighbours (-10.1) |
| **Progressive / melodic, any sub-era** | `trance_2018` (2018-2026) | **-9** | -8.5 to -8 | progressive trance is 0.6 dB quieter and more dynamic than trance overall (whole tracks), its neighbours' loud sections -10.1 to -10.5, Main Floor's -7.5: -9 lands between them; its tonal offset from `trance_2018` (about +1 dB at 32-97 Hz, 0.5 dB darker on top) is inside the curve's uncertainty, so no strand curve |
| Uplifting, vocal, tech (Main Floor) | `trance_2018` (2018-2026) or `trance_2015` | **-8.5** | about -7.7 | Main Floor loud sections -7.5; uplifting and tech the loudest and flattest trance whole tracks; reached by the engine with PLR about 7.5 (table) |
| Hard revival | `trance_2018` (extrapolated) | **-8** (only with the kick bus clipped in the mix) | about -7.3 | Hard Techno loud sections -7.3, hard trance the loudest whole tracks (-9.7); PLR about 7 at that level |
| Melodic-techno crossover, deep | `trance_2018` with `--eq 0.5`, the mix itself darker | **-11** | about -10.3 | Melodic House & Techno -10.5, the darkest and among the quietest whole tracks; the -7 of engineer advice is not what is released |
| Pop-trance | per the pop genre's configuration | | | a song form for streaming: not a `trance` master |
| Radio edit | as its extended mix | as its extended mix | | radio edits measure as loud as their long versions [M S2] |

Engine strand keys: `era_2015` and no strand (first row), `progressive`, `mainfloor`, `hard`, `melodic_techno` (`engine/genres.json`). Measured per subdivision: whole-track loudness, dynamic complexity, centroid and loud sections [M S11]. Not sourced: true peak or width per strand, anything tonal after 2021, deep and hypnotic trance. Spectre's earliest published trance tracks were mastered to the older `trance` curve; `--published` reproduces them [R S13].

## What the engine's trance chain reaches

[M S12] (a 13.9 s second-wave drop with the stacked kick and its bus clipper, mastered with `trance_2018`, `--tp -1`; the excerpt's integrated level is the loud-section figure):
| `--lufs` (drop) | out LUFS | true peak | PLR | short-term max | limiter GR max | master clip drive | width (side - mid) | low-end correlation |
|---|---|---|---|---|---|---|---|---|
| -10 | -10.1 | -1.07 | 9.1 | -10.0 | 0.7 dB | -1.7 dB | -8.6 LU | 1.00 |
| -9 | -9.0 | -1.06 | 8.0 | -8.9 | 0.8 | -0.5 | -8.6 | 1.00 |
| -8.5 | -8.6 | -1.07 | 7.5 | -8.4 | 0.8 | +0.1 | -8.6 | 1.00 |
| -8 | -8.1 | -1.05 | 7.0 | -7.9 | 0.9 | +0.7 | -8.6 | 1.00 |
| **-7.5** | **-7.6** | -1.04 | **6.6** | -7.4 | 0.9 | +1.3 | -8.6 | 1.00 |
| -7 | -7.1 | -1.03 | 6.1 | -7.0 | 1.0 | +1.9 | -8.5 | 1.00 |
With the kick built as a stack and soft-clipped in the mix (palette.md recipes), the master reaches the Main Floor loud-section median (-7.5) with under 1 dB of limiting and 1.3 dB into the clipper; a single `clubkick` cost 8-9 dB of clipping for the same move [M S12]. Width and the mono low end do not change with loudness. So the engine is no longer the limit at -8.5; PLR under about 7 dB (drops louder than -8) is where the kick starts to lose its bite to the clipper (the transient argument of mastering practitioners [S S11]); the threshold is hand-tuned.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| master.general.R2 `master.lufs` | -9 (no strand, `era_2015`, `progressive`); -8.5 (`mainfloor`); -8 (`hard`); -11 with `eq` 0.5 (`melodic_techno`) | [M S11] for the loud sections; the integrated values are choices against them (`engine/genres.json`) |
| master.general.R3 true peak | -1 dBTP (commercial club masters are often above 0 dBTP; Spectre masters streaming-safe) | [M/S S11] |
| master.general.R5 `master.plr` | at least 6.5 dB (the engine chain: 8.0 at -9, 7.5 at -8.5, 7.0 at -8; one dance hit measured 7.5; hits since 2010 average 9.3) | [M S11, S1]; the floor is hand-tuned |
| master.general.R5 `master.lra` | reported, not enforced (chart dance masters: 3.5-13.8 LU) | [M S11] |
| master.general.R7 mono point | 120 Hz | [R S11] |
| master.general.R9 `master.width` | -9 to -6 LU (no trance figure exists); warn | [R S11]; hand-tuned |
| master.general.R11 `master.limiter_gr` | 3 dB; the chain measured 0.7-1.0 dB with a stacked, bus-clipped kick | [M S11] |

## Rules

- **master.trance.R1** [tool] The loudest two minutes land in the strand's band: no strand and `era_2015` -9.0 to -7.5 LUFS (aim about -8.3); `progressive` -9.0 to -7.8; `mainfloor` -8.2 to -7.0 (aim about -7.7); `hard` -8.2 to -6.5 (aim about -7.3); `melodic_techno` -11.5 to -9.2 (aim about -10.3). *Check:* `master.loud_section`. *Source:* [M S11, S1]; band edges hand-tuned around the aims.
- **master.trance.R2** [tool] The `hard` strand's -8 is used only when the mix clips the kick bus: the limiter's largest gain reduction stays at or under 3 dB. *Check:* `master.limiter_gr`. *Source:* [M S11].
- **master.trance.R3** [tool] A radio cut's master settings equal those its extended cut would use. *Check:* `master.settings_from_genre`. *Source:* [M S2, S11].
- **master.trance.R4** [guide] In a radio cut watch the PLR and the crest of the drops, not only the integrated number: it spends more of its time in drops and the limiter works harder. *Source:* [R S2, S11].
- **master.trance.R5** [guide] Measurement over advice: melodic techno is advised at about -7 LUFS and released at -10.5. *Source:* [M S11] against [S S11].
- **master.trance.R6** [guide] The top end is supplied by the mix; the master boosts it by at most 2 dB. *Source:* [R S11].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, the loud-section band, -1 dBTP. Free: nothing beyond listed overrides with a measured reason. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `master.loud_section` | integrated loudness of the loudest 120 s window | the strand's band; warn | [M S11]; edges hand-tuned | R1 |
| `master.limiter_gr` | shared | 3 dB; warn (error in `hard`) | [M S11, S12] | R2 |
| `master.settings_from_genre` | shared; a `radio` cut reads the same entry as `extended` | error | [M S2] | R3 |
