# Dubstep: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Settings come from `engine/genres.json` `dubstep` (`master`, `master_by_strand`, `era_targets`).

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## Settings by strand

| Brief | `--strand` | Target | LUFS | dBTP | Why |
|---|---|---|---|---|---|
| modern, no strand named (default) | `modern` | `dubstep_2015` (927 tracks, 2015-21) | -8 | -1 | between the whole-track median (-10.3; upper quartile -8.5) and the loud previews (-6); **tested in the engine**: the drop lands at -6.5 LUFS short-term, PLR 7.1 |
| newest sound (2019-26) | `newest` | `dubstep_2018` (346 tracks; within 1 dB of `dubstep_2015`; 2022-26 extrapolated) | -8 | -1 | |
| riddim, tearout, briddim | `riddim` | `dubstep_riddim` (81 tracks: thin) | -7 | -1 | whole tracks -7.6; **only with clipped drum and bass buses**; the engine test at -7 gave a -5.3 drop (PLR 6.2), louder than the releases measured: check the drop and back off |
| melodic, colour bass | `melodic` | `dubstep_melodic` (237 tracks) | -8.5 | -1 | whole tracks -9.3 |
| deep / 140, UK roots | `deep` | `dubstep_2005` (1,277 tracks 2005-10) | -10 | -1 | 2005-10 whole tracks -12.2, future garage -12.4; the newer 140 scene unmeasured; -10 hand-tuned |
| a long quiet section | `quiet_section` | as the strand | -8.5 | -1 | a 16-bar quiet outro lifts the drop only 0.2-0.4 dB; lower `--lufs` instead of letting the master push the drops |

`eq` 0.7 and `translate` 0.4 (as trance, hand-tuned); `mono_below` 150 Hz; dynamics path `normal` (clipper, then true-peak limiter). All [R S7, S9; engine/genres.json]. **Not measured for this genre:** true peak of releases, PLR, LRA and width by strand (club masters commonly exceed 0 dBTP; Spotify asks -1) [R S2].

## What the catalogue measured

Whole-track loudness (estimated, to 2021) [R S2]: 2005-07 -12.7, 2008-10 -11.8, 2011-13 -10.3, 2014-16 -10.5, 2017-19 -9.8, 2020-21 -9.9 (the loudest year 2019, -8.7); by strand: riddim -7.6, brostep -8.7, melodic -9.3, colour bass -9.7 (21 tracks), the UK neighbour future garage -12.4. The loud section (store previews) is the loudest club genre measured, -6 [R S1].

Tonal balance, read across the targets [R S2]:
1. The roots carry the most sub (+11 dB at 50-63 Hz over 1 kHz in 2005-10), the brostep years (2011-14) the brightest top; the modern catalogue sits between, about 3 dB less sub than the roots.
2. 2018-21 is within 1 dB of 2015-21 in every band: the 2019 turn shows in tempo, length and loudness, not tone.
3. The strands differ more than the years: riddim is the flattest and brightest (3.5-5.5 dB more at 5-16 kHz than `dubstep_2015`, 2 dB less at 63-100 Hz, more under 40 Hz); melodic has 2.5-3 dB less sub at 31.5-63 Hz; brostep is 2-3.5 dB brighter at 3-10 kHz.

How the loudness is reached, by strand [R S3, S7]: the deep strand keeps weight over level and its reverb and delay tails (sound-system playback); every heavy strand clips before it limits, with clipped drum groups and a mono sub; riddim clips harder for a flat, dense motif; tearout adds multiband OTT and distortion in the mix; melodic stays clean and wide.

## Rules

- **master.dubstep.R1** [tool] The loudest drop's short-term loudness lies in the band for the strand: -7.5 to -6.0 LUFS (median over the drop) for `modern`, `newest`, `riddim`, `melodic`; -9.5 to -7.5 for `deep`. *Check:* `master.loud_section_lufs`. *Source:* store previews of the loud part: median -6, middle half -6.5 to -4 (29 previews); the engine reaches -6.5 cleanly, and -5.3 is louder than the releases measured [R S1, S9]. The upper bound -6.0 follows the engine test, not the previews' upper quartile; the `deep` band is hand-tuned (no preview figure).
- **master.dubstep.R2** [tool] The integrated loudness equals the strand's target within ±0.5 LU, unless R1 required lowering it, which is listed as an override. *Check:* `master.lufs`. *Source:* table above [R].
- **master.dubstep.R3** [tool] PLR is at or above 6.5 dB. *Check:* `master.plr`. *Source:* the engine test: PLR 7.1 at -8 (inside the releases' loudness), 6.2 at -7 and 5.7 at -6.5 (both louder than the releases) [R S9]; 6.5 is hand-tuned between 7.1 and 6.2; warn.
- **master.dubstep.R4** [tool] The limiter takes at most 3 dB (the test took at most 2.6 dB). *Check:* `master.limiter_gr`. *Source:* [R S9].
- **master.dubstep.R5** [tool] Quiet sections stay quiet: sections the form declares at the lowest energy level are not raised against the premaster by more than 1.5 LU relative to the track. *Check:* `master.contour_delta`. *Source:* the outro's absence must not be pulled up [R S10]; shared threshold.
- **master.dubstep.R6** [judge] The ledger reports the drop's short-term loudness beside the integrated figure, and where the two pulled apart (a long quiet section) says which was followed and what `--lufs` was used. *Source:* the drop's short-term loudness in the master report, not the integrated figure, tells whether the drop arrived [R S9].
- **master.dubstep.R7** [guide] If the EQ sits at its limit only below the track's root (31.5-40 Hz under an F♯1 root), leave it: do not write a note there to please the curve. *Source:* [R S11].
- **master.dubstep.R8** [guide] One master serves club and streaming as far as any source shows; streaming turns it down to -14. *Source:* [R S3].

## Rule room

**Fixed 100%**, as shared: settings come from the strand; the one judgment is between the integrated target and the drop's short-term loudness, and it is recorded. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R3 | ceiling -1 dBTP | [R S7] |
| master.general.R5 | PLR at least 6.5 (R3); LRA: no band set (unmeasured), check `warn` outside 3-12 LU, hand-tuned | [R S9]; none for LRA |
| master.general.R7 | mono point 150 Hz | [R S7] |
| master.general.R8 | laptop loss at most 4 LU (a sub-led genre loses more under a 180 Hz high-pass) | hand-tuned |
| master.general.R9 | width: shared range, `warn` | no genre measurement |
| master.general.R11 | 3 dB (`normal` path) | [R S9] |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.loud_section_lufs` | median short-term loudness over the loudest drop section (report: short-term trace by section) | -7.5 to -6.0 (deep: -9.5 to -7.5); error above the band, warn below | [R S1, S9]; deep hand-tuned | R1 |
| `master.lufs` | integrated against the strand target | ±0.5 LU; error | [R S9] | R2 |
| `master.plr` | PLR | at least 6.5; warn | [R S9]; hand-tuned | R3 |
| `master.limiter_gr` | largest limiter gain reduction | at most 3 dB; warn | [R S9] | R4 |
| `master.contour_delta` | section loudness relative to the track, master minus premaster | within 1.5 LU; warn | shared | R5 |
| `master.settings_from_genre`, `master.true_peak`, `master.eq_at_limit`, `spectrum.target_dev`, `master.lra`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width`, `master.head_tail` | as shared, values in the configured table | | | master.general |
