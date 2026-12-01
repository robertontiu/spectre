# Pop rock: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Settings come from `engine/genres.json` `rock` (`master`, `master_by_strand`). Evidence: [reference.md](reference.md) "Configuration", "Mastering (industry practice)", "Era assessment", B, F, H; [MASTERING.md](../../MASTERING.md).

## Settings by brief

| Brief | `--genre rock --strand` | Target | LUFS | dBTP | Source |
|---|---|---|---|---|---|
| no subdivision named; arena / radio, indie, folk-pop, ballad; 2010s; newest | `current` | `rock_2015` (408 tracks tagged pop rock, 2015-21; a 2018-21 refit within 1.5 dB; 2022-26 extrapolated) | -8.5 | -1 | 2020-26 band records -8.2 to -7.7; chart averages -8.0 to -8.8 |
| pop-punk, emo, 2000s post-grunge and heavy radio rock (any period) | `punk` | `rock_punk` (490 tracks, pop punk 2013-21; +1.5 to +2 dB at 2-5 kHz, leaner 300-500 Hz; stable since 1997) | -8.5 | -1 | catalogue about -9.5 (estimate) |
| alt-pop / bedroom crossover | `altpop` | `rock_altpop` (464 tracks; +2 to +3.5 dB at 40-63 Hz, darker at 1.6-8 kHz) | -8.5; to -7.5 only after an engine test | -1 | crossover singles -5.1 to -6.8 on the chart; untested in the engine |
| 1990s (Britpop, alt-rock radio) | `1990s` | `rock_2015` (Britpop within 1.7 dB of it) | -11 (hand-tuned between 1990's -12.5 and the late-decade ramp) | -1 | Țînț & Drăgulin 2025 |
| 2000s (peak loudness) | the strand's | the strand's | -8.5 (the period's -8 and its clipping are not copied) | -1 | Deruty 2011 |
| released sessions 008, 009 | `--published` | `rock` (Pestana-based) | -8.5 | -1 | reference.md "Configuration" |

`eq` 0.7, `translate` 0.3 (hand-tuned); mono below 120 Hz; dynamics path **`contour`** (since 2026-12-01; `--published` keeps `normal`). **Tested in the engine** (`examples/poprock-test.json`, `normal`): -8.5 LUFS, -1.04 dBTP, PLR 7.5, LRA 4.0; the clipper shaves 5 dB of drum peaks, limiter reduction 0.8 dB; a 320 kbps MP3 peaks at -0.79 dBTP; -8 is possible (PLR 7.0) [R: reference.md "Mastering", For Spectre]. An unchanged LRA did not mean the contrast survived: measured section by section on track 029's v030 premaster (2026-12-01), the `normal` chain moved each section's loudness relative to the track by -1.06 (the last chorus) to +2.61 LU (the intro; verses +1.0 to +1.7), past master.pop_rock.R4's 1.5 LU. Stage by stage (intro / last chorus): EQ +0.48 / -0.12, after the multiband +1.48 / -0.63, after the glue +2.22 / -0.97, after the clipper and limiter +2.61 / -1.06, so the multiband and the glue do most of it; the `keep` path at -8.5 is worse (+4.04 / -1.51, the limiter taking 9.4 dB). The re-run of poprock-test, measured the same way, moved its verse +1.33 LU. `contour` runs the normal chain, then a slow gain (3 s short-term loudness, ±6 dB, up to 4 solves through the clipper and limiter) that puts each moment back where the premaster had it: 029 v030 every section within 0.10 LU (`normal` 2.61), -8.5 LUFS, -1.03 dBTP, PLR 7.5, LRA 7.6 (`normal` 4.8), limiter 1.2 dB (1.0), no EQ band at its limit; poprock-test within 0.69 LU (its 4 s ending, a decay; `normal` 1.33), PLR 7.5, limiter 0.9 dB. It costs about twice the master's time (029: 121 s against 53 s). The window, the ±6 dB cap and the run count are hand-tuned; 3 s is the EBU short-term window. **Targets differ by strand, not by period** [R: reference.md B, H]. **Not measured:** anything tonal after 2021; indie, folk-pop and ballad strands; the pop rock tag's own loudness (too scattered).

## Rules

- **master.pop_rock.R1** [tool] The strand and the period select the settings as in the table. *Check:* `master.settings_from_genre`. *Source:* [R: reference.md H].
- **master.pop_rock.R2** [tool] PLR is at or above 7.0 dB (`1990s`: 10 dB). *Check:* `master.plr`. *Source:* the engine's tested 7.5 at -8.5 and 7.0 at -8; chart hits 9.3 dB since 2010, 12.6 dB in 1990 [R: reference.md "Mastering"]; the 1990s floor is hand-tuned under 12.6; warn.
- **master.pop_rock.R3** [tool] Loudness range is 4-8 LU for band records (`ballad`: 6-17). *Check:* `master.lra`. *Source:* LRA 4.1-6.2 LU for 2020-26 band records, most chart songs 4-6, a whispered-to-full ballad 17 [R: reference.md F]; the engine's tested 4.0 sits on the floor; the upper bounds are hand-tuned; warn.
- **master.pop_rock.R4** [tool] No dynamic inversion: every chorus stays louder than the verse before it on the master, and section loudness relative to the track is within 1.5 LU of the premaster's. *Checks:* `master.contour_delta`, `master.no_inversion`; the `contour` dynamics path (Settings above) keeps it. *Source:* "Watch for 'dynamic inversions', where limiting makes verses louder than choruses" (iZotope 2025) [R: reference.md "Mastering", Opinion].
- **master.pop_rock.R5** [tool] The limiter takes at most 3 dB (the test took 0.8 dB; 029 v030 on `contour` 1.2 dB). *Check:* `master.limiter_gr`. *Source:* [R: reference.md "Mastering", For Spectre]; shared value.
- **master.pop_rock.R6** [judge] Where the master's top-end boost sits at its +2 dB cap or the EQ at its limit, the ledger sends it back to the mix or the arrangement with what is missing (little in the mix above 6 kHz but the lead, snare and cymbals), or accepts it with the measurement; it does not raise the EQ strength. *Source:* Spectre's pop rock masters were 1.6-5.4 dB dark from 6.4 kHz up because "little in these mixes is up there to boost" [R: reference.md "Era assessment", "Where Spectre stands"]; master.general.R12 [R].
- **master.pop_rock.R7** [guide] Rides of fractions of a dB into choruses (about +0.4 dB) are mastering practice; larger moves belong to the mix. *Source:* [R: reference.md "Mastering" (Calbi)].
- **master.pop_rock.R8** [guide] Loudness now buys density, not level: a -8 master plays at -14 on normalised streaming like a -12 one. "Streaming era" is not "quiet master", and the alt-pop crossover's -5 to -7 is not copied. *Source:* [R: reference.md F].
- **master.pop_rock.R9** [guide] The master's compression brings reverb up between phrases and a top-end lift raises sibilance: set the lead's reverb a little lower than sounds right on the premaster. *Source:* [R: reference.md "Mixing the voice", Mastering].
- **master.pop_rock.R10** [guide] Short-term loudness at or under about -9 LUFS at the loudest moments is one engineer's advice for dense guitar music, while chart songs average -5.3; the two disagree and neither is a rule here. *Source:* [R: reference.md "Mastering" (Shepherd; iZotope 2025)].

## Rule room

**Fixed 100%**, as shared (tested there).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R4 | EQ limits and the top-end deviation counted from 50 Hz: refitting rock_2015 from its catalogue with the unreliable under-32 Hz Bark band left out moves its 31.5 and 40 Hz by 7.3 and 4.2 dB on the lossless files (8.6 and 5.0 on all 442), more than the EQ's +4 dB boost; 50 Hz moves 1.4 dB. Bands under it at the limit are reported, not counted (`min_hz` 50 on `master.eq_at_limit`, `spectrum.target_dev`; `mix.trial_master` reads the first) | measured with tools/refcurve.py (targets.json rock_2015 fit note: 31.5-40 Hz rest on one Bark band and the unreliable band under 32 Hz) |
| master.general.R3 | -1 dBTP (chart masters at or over 0 dBTP are not copied; lossy codecs add about 0.5 dB) | reference.md F |
| master.general.R5 | R2, R3 | |
| master.general.R7 | mono point 120 Hz | engine default |
| master.general.R9 | width -11 to -7 LU | reference.md "Mastering" |
| master.general.R11 | 3 dB | engine test |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against the strand and period map | error | reference.md H | R1 |
| `master.plr` | PLR | at least 7.0 (10 for `1990s`); warn | engine test; hand-tuned | R2 |
| `master.lra` | loudness range | 4-8 LU (`ballad` 6-17); warn | iZotope 2025 via reference.md; hand-tuned | R3 |
| `master.contour_delta` | section loudness, master minus premaster | within 1.5 LU; warn | shared | R4 |
| `master.no_inversion` (new) | each chorus minus the verse before it, on the master | above 0 LU; error | iZotope 2025 | R4 |
| `master.limiter_gr` | largest limiter gain reduction | at most 3 dB; warn | engine test | R5 |
| `master.lufs`, `master.true_peak`, `master.eq_at_limit`, `spectrum.target_dev`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width`, `master.head_tail` | as shared, values in the configured table | | | master.general |
