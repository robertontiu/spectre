# game_loop: Master

Genre config for [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `game_loop`. Source ids resolve in [README.md](README.md).

## Settings

| `strand` | Target | LUFS | Other | Evidence |
|---|---|---|---|---|
| `folk_orchestral` (default) | `gameloop_ref` | -16 | true peak -1 dBTP, `eq` 0.4, `translate` 0.2, mono below 100 Hz, no low-end boost (`max_low_boost_db` 0), no boost at 2-5 kHz (`no_boost_hz` 2000-5000), `dynamics` keep | 365 soundtrack tracks, est. -15.4 LUFS (middle half -17.1 to -13.8) [R M2]; 80 open-licensed tracks measured: -14.8 (-17.1 to -13.5), PLR 14.6, LRA 10.5 [R M1] |

- **The level is a hand-over level, not a loudness target of the game.** The standard measures the game's whole mix (-24 LKFS on home systems, -18 on portable ones, over at least 30 minutes of play, true peak -1 dBTP) [V S8, excerpt]; the music bus is set by the game. -16 LUFS lies inside the measured range of shipped and released game music and at the top of the portable window, so the game always turns the asset down and never has to boost it. Hand-tuned inside measured bounds.
- **True peak -1 dBTP** is the standard's ceiling [V S8, excerpt] and the engine's.
- **`dynamics` keep**: the acoustic path (no multiband, a light glue, the limiter for the rare peak). The references keep a PLR of 13-17 dB [R M1].
- **No low-end boost.** The target's low end comes from orchestral records; the music leaves the sub to the effects, so the master may cut toward the target below 200 Hz but not boost (hand-tuned).
- **No boost in the effects' window, 2-5 kHz** (`no_boost_hz`, since 2026-12-11, retro 032 G7): the mix keeps 2-5 kHz at -6 to +1 dB of the target for the game's effects ([mix.md](mix.md) R2), and the closed EQ loop used to boost a premaster that sat under the target there back up to the +4 dB limit (032: 4 kHz at +4.0, `master.eq_at_limit` failed). The master may cut toward the target in that window but never boosts it; the band is the same as R2's `window_hz` (tools/test_game_loop.py holds them equal), and at this step `spectrum.target_dev` does not count deficits there. Hand-tuned: the window is R2's.
- `eq`, `translate` and the mono point are hand-tuned. No level here has been validated by the owner's ear or in the owner's game.

## What is delivered

1. **The one-pass master** (`tools/v2.py master`): the cycle played once from a cold start with its natural tail. It is the session's master for the checks and the listening file.
2. **The loop** (`tools/game_loop.py`, docs/MANUAL.md "Game loops"): the arrangement rendered twice and mastered whole, the second cycle cut on its bar lines, so that its first samples hold the first cycle's tails; with the layer stems (`pulse`, `bed`, `drums`, `melody`: `mix.marks.loop_layers`), each of the loop's exact length, and `loop.json` (the length in samples, the tempo, every bar line, loudness as played on repeat, the seam report, the stems' sum against the loop).
3. With `intro: one_shot` in the brief: the `intro` section as its own file before the loop point.

Stems carry the master's static part (the clean-up filters and its tonal EQ) and no compressor or limiter of their own; they share one trim so that their sum stays under the ceiling [R S9].

## The loop seam

What a mechanical check must measure on the rendered loop is specified in README "Seamless-loop rendering" (items 1-3, 5 and 6: click, level step, cut tails, exact and equal lengths, the codec's sample count). The check is `master.loop_seam` (engine/checks/genre_loopseam.py, docs/MANUAL.md "Game loops"), on as an error at this step: it reads the export `tools/game_loop.py` writes for the render and holds the wrap against the loop's own bar lines. It judges the wrap only against this track's other bar lines, so a wide track passes easily: R2 still asks for the readout in the ledger, and the wrap is heard. Since 2026-12-11 (retro 032 G8) it also fails on any stem whose WAV is not the loop's length or whose Ogg is not sample-exact or is over the ceiling, naming the stem, and on `loop.ogg` or `loop.m4a` inexact or over the ceiling; it reports the stems' sum against the loop. The export trims each format's encoder input so the decoded files stay under the -1 dBTP ceiling (G9) and writes the M4A so it decodes to exactly the loop's length where the player honours the MP4 edit list (G10).

## Rules

- **master.game_loop.R1** [tool] The master names the genre and the brief's strand, and its target and loudness are the row above within ±0.5 LU, unless an override is listed with a reason. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* [R M1, M2]; the level is hand-tuned inside the measured range.
- **master.game_loop.R2** [judge] The loop and its stems are made and reported: the ledger gives the loop's length in bars and in samples, states that every stem has the same number of samples, gives the stems' sum against the loop and the true peak of the loop as played on repeat, and quotes the seam report's verdict at the wrap (click, level step, cut tail) against the loop's other bar lines. A failed or missing item is an open item, not a pass. *Source:* README "Seamless-loop rendering" [V S9, excerpts; R S9]; layers of equal length in "perfect synchronization" [V S5].
- **master.game_loop.R3** [tool] PLR is at least 12 dB and the loudness range lies in 4-10 LU. *Checks:* `master.plr`, `master.lra`. *Source:* the references: PLR 14.6 (13.4 to 16.9), LRA 10.5 (8.2 to 14.8) [R M1]; the lower half of the range is chosen for music under effects; hand-tuned; warn.
- **master.game_loop.R4** [judge] The master did not add what the mix kept out: no override raises the top end or the 2-5 kHz band, widens the stereo image or changes the dynamics path, unless the ledger gives a measured reason. *Source:* [mix.md](mix.md) R2; master.general.R14 made specific.
- **master.game_loop.R5** [guide] If the limiter works on more than the odd peak, the fault is a transient in the mix: send it back. A loop's limiter moves are heard at the same place on every pass. *Source:* master.general.R11; [I].
- **master.game_loop.R6** [guide] Judge the loop on repeat, not once: let it wrap three times before deciding anything. *Source:* [V S9, excerpts].

## Rule room

**Fixed 100% / free 0%.** The shared value: the settings come from the genre.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R2 (`master.lufs`) | -16 LUFS ±0.5 | hand-tuned inside [R M1, M2] |
| master.general.R3 (`master.true_peak`) | -1 dBTP | [V S8, excerpt]; genres.json |
| master.general.R4 (`master.eq_at_limit`) | counted from 50 Hz up | the target is unreliable under 50 Hz and low boosts are capped at 0 dB |
| master.general.R5 (`master.plr`, `master.lra`) | PLR at least 12; LRA 4-10; warn | [R M1]; hand-tuned |
| master.general.R7 (`master.low_end_mono`) | mono below 100 Hz | hand-tuned |
| master.general.R9 (`master.width`) | -12 to -3 LU; warn | [R M1]; range hand-tuned |
| master.general.R10 (`master.head_tail`) | shared, on the one-pass master (the loop file has neither a head nor a tail and is not read by this check) | shared |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre`, `master.lufs` | shared | the row above; error | measured range, level hand-tuned | R1 |
| `master.plr`, `master.lra` | shared | 12 dB; 4-10 LU; warn | measured, floors hand-tuned | R3 |
| `master.width` | shared | -12 to -3 LU; warn | measured, range hand-tuned | shared R9 |
| `master.eq_at_limit` | shared | from 50 Hz; error | above | shared R4 |
| `master.loop_seam` | the wrap against the loop's other bar lines (click, loudness step, short-term loudness, flux); exact length; sample-exact Ogg | engine defaults; error | README "Seamless-loop rendering", items 1-3, 5, 6; margins hand-tuned | R2 |
