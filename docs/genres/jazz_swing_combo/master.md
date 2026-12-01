# jazz_swing_combo: Master

Genre config for [docs/steps/master.md](../../steps/master.md). Read that doc whole first. A jazz master reaches its loudness "barely": the dynamics are kept, the limiter only catches peaks, and the target curve is the measured one.

## Settings

`studio.py master vNNN --genre jazz` today (engine/genres.json `jazz`; the v2 genre id is `jazz_swing_combo`). Carried from JAZZ.md "Configuration" and "Mastering per strand" and from MASTERING.md's genre table [R].

| Brief `strand` | Target curve | LUFS | True peak | Dynamics | `eq` | `translate` | Mono below | Label |
|---|---|---|---|---|---|---|---|---|
| `null` (default; v1 strand A) | **`jazz_combo`** | **-14** | -1 dBTP | `keep` (no multiband, light glue, no clipper; a true-peak limiter only) | 0.4 | 0.2 | 80 Hz | curve and loudness measured; -14, `eq`, `translate` and the mono point hand-tuned |
| `xmas` (v1 strand C) | `jazz_bigband` | -12 | -1 | `keep` | 0.4 | 0.2 | 80 Hz | measured -12.2 est. LUFS (middle half -13.8 to -10.7); the curve pools big-band and Christmas albums. **A combo-sized Christmas brief may keep the default master** (engine/genres.json note) |
| `classic` (v1 strand D) | `jazz_combo` | -15 | -1 | `keep` | 0.4 | 0.2 | 80 Hz | measured on one album only (*A Charlie Brown Christmas*, 2014 reissue, 11 tracks, -15.2); no target of its own. Narrower stereo, because the 1960s records were often mono or hard-panned: hand-tuned, no value set |

Why these [R: JAZZ.md]:
- **The target is the curve of the strand, measured.** No older target fits: against `chamberscore_ref`, `jazz_combo` has 2-3 dB more at 63-100 Hz, 2-3 dB less at 160-500 Hz and 6.5-8 dB more at 8-16 kHz (the cymbals); against `rock_2015` it is 3-8.5 dB darker from 2 kHz up; against `caroling_ref` it has 5.5-6.5 dB more at 63-125 Hz.
- **-14 LUFS** is the combo median (-13.8) rounded, and the streaming level. A quieter master (-16 to -18, like the Porter and Krall records) is as idiomatic and costs nothing on platforms that normalise. A louder one (-10, like the Swift or Russell records) would need the normal dynamic path, which the measured dynamics argue against.
- **`dynamics: keep`** for every variant, as for the chamber score and the choir carols: the combo albums' dynamic complexity (median 6.1, middle half 5.2-7.9) is above the 3.3-4.8 of the pop-dynamic strands of other genres and inside the chamber-score range (5.6-6.8). Dynamic complexity is a loose proxy for LRA (r 0.44 on Spectre's masters, docs/CAROLING.md).
- **How loudness is reached:** light bus compression (about 1.1-2:1, 2-4 dB on peaks) and a limiter that only catches peaks (Senior 2008; White 2019, about -13 LUFS; iZotope).
- Streaming normalises to -14 (Spotify, YouTube), -16 (Apple) and -15 (Deezer); a -14 master plays at its own level everywhere except Apple, which turns it down 2 dB. Web guidance puts jazz masters at -14 to -20 LUFS; iZotope notes some jazz CDs reach -9.
- AcousticBrainz has no true-peak, LRA or stereo data, so those values rest on sourced practice and on our own masters.

**The target curve** (`tools/refcurve.py catalogue`, dB re 1 kHz, Bark bands fitted to third octaves; fit residual at most 1.1 dB) [R: JAZZ.md, measured]:

| band (Hz) | 31.5 | 50 | 63 | 80 | 100 | 125 | 200 | 315 | 500 | 800 | 1k | 1.6k | 2.5k | 4k | 6.3k | 10k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `jazz_combo` (14 albums, 172 tracks, 2013-2021) | -21 | -7 | -1 | +2 | +2.5 | +1 | -0.5 | +1.5 | +1.5 | +1 | 0 | -3.5 | -7 | -12.5 | -15.5 | -16.5 | -24.5 |
| `jazz_bigband` (11 albums, 145 tracks, 2003-2020; used by `xmas`) | -15.5 | -4.5 | -1 | +0.5 | 0 | -1 | 0 | +1.5 | +2.5 | +1.5 | 0 | -2 | -5.5 | -9.5 | -12 | -15.5 | -23.5 |

The combo curve has a bass hump at 80-100 Hz (the upright), a plain midrange and a top that falls steeply from 1.6 kHz: at 4 kHz as dark as the acoustic targets, with 6-8 dB more cymbal air at 8-16 kHz than `chamberscore_ref`. Big band and Christmas have 2 dB less at 80-100 Hz, 1 dB more at 400-800 Hz and are 2-3.5 dB brighter at 3-6 kHz.

## What our own masters measured (sessions 021-027) [R]

| | 021 | 022 | 023 | 024 | 025 | 026 | 027 |
|---|---|---|---|---|---|---|---|
| LUFS / dBTP | -14.0 / -1.09 | -14.1 / -1.08 | -14.1 / -1.09 | -14.0 / -1.09 | -14.0 / -1.09 | -14.1 / -1.09 | -14.1 / -1.09 |
| PLR | | 13.0 | 13.0 | | | | 13.0 |
| LRA (LU) | | | about 5.4 | 6.8 | 5.8-5.9 | 6.5 | 5.2 |
| limiter, largest gain reduction (dB) | | 4.1 | **9.1** (one bar; warned) | 2.5 | 2.6 | 2.7 | 3.8 |
| laptop loss (dB) | | -1.2 | -1.7 | | | | -1.4 |

Empty cells: not recorded in the files read for this config. None of these levels had been tested in the engine when JAZZ.md was written; they have now been reached seven times without a dynamics warning except 023's single peak.

Lessons from those masters:
- **The EQ band at 31.5 Hz sat at its +4 dB limit in all four control masters**, because the target has energy there (-21 dB re 1 kHz) and an acoustic combo has nothing below the bass's E1 at 41 Hz. It is not an agent's fault; all four noted it and none chased it [R: control-run1-analysis.md 4, 8]. See the genre setting below.
- **The master moves the form.** It narrowed the valley-to-peak span by 0.1 to 1.3 LU, and tonal EQ did it, not the limiter: piano-led sections came up about 1 LU against horn-led ones. Only one run measured the section order on the master, found 3.7 LU and replayed the valley softer [R: control-run1-analysis.md 2; session 027 entries 36-37]. The order and span are therefore checked on the master.
- **A limiter reading over about 7 dB is one event, not a setting**: find the bar and send it back (Master → Mix) [R: sessions 023, 027].
- **The release master carried no end fade** until one agent applied the render's fade to the premaster by hand; applying it twice is a fault [R: session 027 entry 37]. An engine matter; until fixed, the check on the tail is what catches it.
- The largest EQ moves seen: -4.9 dB at 50 Hz and -4.6 at 5 kHz (022); -5 to -6 dB at 50-63 Hz (023, the bass's sub weight); -8.7 dB at 12.5 kHz in the best-ranked control track, whose source was not traced (027). Cuts near the 8 dB limit are a mix matter.

## The 31.5 Hz band: the genre setting

`master.eq_at_limit` (master.general.R4) would fail every master of this genre as the target stands. Setting for `jazz_swing_combo`: **the band at 31.5 Hz is left out of the at-limit test and out of `spectrum.target_dev`; both count from 40 Hz up.** Evidence: 4 of 4 control masters at the limit there with nothing in the ensemble able to fill it [R]. Engine follow-up (not done here): either the jazz master does not equalise below 40 Hz, or the `jazz_combo` target is cut at 40 Hz; a +4 dB boost of an empty band only lifts noise. The catalogue's own energy at 31.5 Hz probably comes from the records' rooms and kick drums, not from a note anyone played [I].

## Rules

- **master.jazz_swing_combo.R1** [tool] The master uses the row of the settings table for the brief's `strand`: target, -14, -12 or -15 LUFS, -1 dBTP, `dynamics` keep, `eq` 0.4, `translate` 0.2, mono below 80 Hz. A level between -18 and -12 with a reason from the brief is an allowed override; the dynamics path is not overridable. *Check:* `master.settings_from_genre` (the row, overrides with a reason); `master.locked_settings` (the strand's row, the level range, dynamics not overridable). *Source:* JAZZ.md "Mastering per strand" (measured curves and loudness; hand-tuned levels) [R].
- **master.jazz_swing_combo.R2** [tool] The dynamics are kept: PLR at least 11 dB and loudness range between 4 and 10 LU. *Checks:* `master.plr`, `master.lra`. *Source:* our masters (PLR 13.0 three times; LRA 5.2-6.8) [R]; the catalogue's dynamic complexity [R]; the floors are hand-tuned under the measured values.
- **master.jazz_swing_combo.R3** [tool] The limiter only catches peaks: its largest gain reduction is at most 6 dB. *Check:* `master.limiter_gr`. *Source:* sessions 022-027 (2.5-4.1 dB when clean; 7.2 and 9.1 dB when one event was at fault) [R]; "a limiter that only catches peaks" (Senior; White) [R]; the 6 dB line is hand-tuned between the two groups.
- **master.jazz_swing_combo.R4** [tool] The form's order survives: on the master, the sections keep the declared energy order, and the span between the quietest and the loudest full-band section is still at least 4 LU. *Check:* `form.energy_curve`, run on the master. *Source:* control-run1-analysis.md 2, 8 [R].
- **master.jazz_swing_combo.R5** [tool] The file ends on the ring of the last chord, faded once: the last 100 ms are under -60 dBFS and the tail is not cut while the cymbal still sounds. *Check:* `master.head_tail`. *Source:* session 027 entry 37 [R].
- **master.jazz_swing_combo.R6** [judge] An EQ cut of 6 dB or more in the report is traced: the ledger names the stem and section it comes from and either a queued Mix request or the reason it stays. *Source:* session 027 (the untraced -8.7 dB at 12.5 kHz) [R]; master.general.R12.
- **master.jazz_swing_combo.R7** [guide] No air shelf to reach the curve: a natural top, brighter and closer than a 1960s record, but no pop "air". *Source:* JAZZ.md checklist; iZotope [R].
- **master.jazz_swing_combo.R8** [guide] Measure the section order on the master, not on the render, before calling it done. *Source:* session 027 [R].
- **master.jazz_swing_combo.R9** [guide] For `classic`, narrow the image before the master rather than in it, and say how. *Source:* JAZZ.md (hand-tuned) [R].

## Rule room

**Fixed 100% / free 0%.** The shared value. Tested: the four control masters landed within 0.1 LU and 0.01 dB of each other with no warning; the acts that mattered were checks (control-run1-analysis.md 7) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| master.general.R2 | target ±0.5 LU (default) | shared |
| master.general.R3 | -1 dBTP | JAZZ.md [R] |
| master.general.R4 | the at-limit test and the deviation test count from 40 Hz up; top-end deviation at most 2 dB at 1-16 kHz (default), with a deficit at 8-12.5 kHz in brush sections reported, not failed | control-run1-analysis.md 4, 6, 8 [R] |
| master.general.R5 | PLR at least 11; LRA 4-10 LU | R2 above |
| master.general.R6 | contour within 1.5 LU (default), plus R4 above | shared |
| master.general.R7 | mono below 80 Hz; correlation at least 0.9 | JAZZ.md [R] |
| master.general.R8 | laptop loss at most 3 LU (measured 1.2-1.7) | sessions 022, 023, 027 [R] |
| master.general.R9 | as [mix.md](mix.md): side minus mid -16 to -8 LU; `warn`; no upper narrowing value for `classic` | hand-tuned |
| master.general.R11 | 6 dB (R3 above) instead of the `keep` path's 7 | sessions 022-027 [R] |
| master.general.R13 | strands `null`, `xmas`, `classic`; `keep` always | above |

## Ledger block, additions

- **Decisions:** the strand row used; any level override with its reason; the section order and span measured on the master.
- **Open items:** anything for the owner's ear, with times (AGENTS.md rule 11: nothing is published without approval by ear).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | the strand's row; overrides with reasons | error | JAZZ.md | R1 |
| `master.locked_settings` | the release strand for the brief's strand; `dynamics` keep whatever the overrides say; level -18 to -12 | warn while this genre is the pilot (the rule's severity is error) | JAZZ.md; hand-tuned | R1 |
| `master.lufs` | integrated loudness | -14 (`xmas` -12, `classic` -15) ±0.5 LU; error | measured medians; levels hand-tuned | R1, shared R2 |
| `master.true_peak` | WAV and MP3 | at most -1 dBTP; error | JAZZ.md | shared R3 |
| `master.plr`, `master.lra` | report | at least 11 dB; 4-10 LU; warn | our masters; hand-tuned | R2 |
| `master.limiter_gr` | largest gain reduction | at most 6 dB; warn | sessions 022-027; hand-tuned | R3 |
| `form.energy_curve` (on the master) | declared order against measured section loudness; span | order kept; span at least 4 LU; warn | control runs | R4 |
| `master.head_tail` | head silence; the last 100 ms | at most 0.5 s; under -60 dBFS; warn | session 027 | R5 |
| `master.eq_at_limit` | bands at their limit, 40 Hz and up | none; error | control runs (31.5 Hz exempt) | shared R4 |
| `spectrum.target_dev` | deviation, 40 Hz and up | at most 2 dB at 1-16 kHz; warn | shared | shared R4 |
| `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width` | as shared, with the values above | see above | shared; JAZZ.md | shared R6-R9 |

## Sources

- [R] docs/JAZZ.md "Configuration", "Catalogue measurements", "Mastering per strand"; docs/MASTERING.md (genre table; "Era targets" rows `jazz_combo`, `jazz_bigband`); engine/genres.json `jazz`; docs/LESSONS.md session 021; sessions 022-027 (master reports as quoted in journals and state files); docs/v2/control-run1-analysis.md 2, 4, 6, 7, 8; prompts/control/README.md.
