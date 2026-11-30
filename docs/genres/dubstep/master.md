# Dubstep: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Settings come from `engine/genres.json` `dubstep` (`master`, `master_by_strand`, `era_targets`). Evidence: [reference.md](reference.md) "Catalogue measurements" (tonal curves per era and strand, loudness by era and tag), "Mastering per subdivision" and [MANUAL.md](../../MANUAL.md) "Mastering a loud drop".

## Settings by strand

| Brief | `--strand` | Target | LUFS | dBTP | Why |
|---|---|---|---|---|---|
| modern, no strand named (default) | `modern` | `dubstep_2015` (927 tracks, 2015-21) | -8 | -1 | between the whole-track median (-10.3; upper quartile -8.5) and the loud previews (-6); **tested in the engine**: the drop lands at -6.5 LUFS short-term, PLR 7.1 |
| newest sound (2019-26) | `newest` | `dubstep_2018` (346 tracks; within 1 dB of `dubstep_2015`; 2022-26 extrapolated) | -8 | -1 | |
| riddim, tearout, briddim | `riddim` | `dubstep_riddim` (81 tracks: thin) | -7 | -1 | whole tracks -7.6; **only with clipped drum and bass buses**; the engine test at -7 gave a -5.3 drop (PLR 6.2), louder than the releases measured: check the drop and back off |
| melodic, colour bass | `melodic` | `dubstep_melodic` (237 tracks) | -8.5 | -1 | whole tracks -9.3 |
| deep / 140, UK roots | `deep` | `dubstep_2005` (1,277 tracks 2005-10) | -10 | -1 | 2005-10 whole tracks -12.2, future garage -12.4; the newer 140 scene unmeasured; -10 hand-tuned |
| a long quiet section | `quiet_section` | as the strand | -8.5 | -1 | a 16-bar quiet outro lifts the drop only 0.2-0.4 dB; lower `--lufs` instead of letting the master push the drops |

`eq` 0.7 and `translate` 0.4 (as trance, hand-tuned); `mono_below` 150 Hz; dynamics path `normal` (clipper, then true-peak limiter). All [R: reference.md "Settings per kind of brief"; engine/genres.json; MANUAL.md]. **Not measured for this genre:** true peak of releases, PLR, LRA and width by strand (club masters commonly exceed 0 dBTP; Spotify asks -1) [R: reference.md "What was measured and what was not"].

## Rules

- **master.dubstep.R1** [tool] The loudest drop's short-term loudness lies in the band for the strand: -7.5 to -6.0 LUFS (median over the drop) for `modern`, `newest`, `riddim`, `melodic`; -9.5 to -7.5 for `deep`. *Check:* `master.loud_section_lufs`. *Source:* store previews of the loud part: median -6, middle half -6.5 to -4 (Mixgraph, 29 previews); the engine reaches -6.5 cleanly and -5.3 is "louder than the releases measured; don't" [R: reference.md "Configuration"; MANUAL.md "Mastering a loud drop"]. The upper bound -6.0 follows the engine test, not the previews' upper quartile; the `deep` band is hand-tuned (no preview figure).
- **master.dubstep.R2** [tool] The integrated loudness equals the strand's target within ±0.5 LU, unless R1 required lowering it, which is listed as an override. *Check:* `master.lufs`. *Source:* table above [R].
- **master.dubstep.R3** [tool] PLR is at or above 6.5 dB. *Check:* `master.plr`. *Source:* the engine test: PLR 7.1 at -8 (inside the releases' loudness), 6.2 at -7 and 5.7 at -6.5 (both louder than the releases) [R: MANUAL.md "Mastering a loud drop"]; 6.5 is hand-tuned between 7.1 and 6.2; warn.
- **master.dubstep.R4** [tool] The limiter takes at most 3 dB (the test took at most 2.6 dB). *Check:* `master.limiter_gr`. *Source:* [R: MANUAL.md "Mastering a loud drop"].
- **master.dubstep.R5** [tool] Quiet sections stay quiet: sections the form declares at the lowest energy level are not raised against the premaster by more than 1.5 LU relative to the track. *Check:* `master.contour_delta`. *Source:* "the outro's absence must not be pulled up" [R: reference.md "Settings for this brief"]; shared threshold.
- **master.dubstep.R6** [judge] The ledger reports the drop's short-term loudness beside the integrated figure, and where the two pulled apart (a long quiet section) says which was followed and what `--lufs` was used. *Source:* "Read the drop's short-term loudness in the master report, not the integrated figure" [R: MANUAL.md "Mastering a loud drop"].
- **master.dubstep.R7** [guide] If the EQ sits at its limit only below the track's root (31.5-40 Hz under an F♯1 root), leave it: do not write a note there to please the curve. *Source:* [R: LESSONS.md session 017].
- **master.dubstep.R8** [guide] One master serves club and streaming as far as any source shows; streaming turns it down to -14. *Source:* [R: reference.md "Shared, varying"].

## Rule room

**Fixed 100%**, as shared: settings come from the strand; the one judgment is between the integrated target and the drop's short-term loudness, and it is recorded. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R3 | ceiling -1 dBTP | Spotify, via MASTERING.md |
| master.general.R5 | PLR at least 6.5 (R3); LRA: no band set (unmeasured), check `warn` outside 3-12 LU, hand-tuned | MANUAL.md; none for LRA |
| master.general.R7 | mono point 150 Hz | Futureproof |
| master.general.R8 | laptop loss at most 4 LU (a sub-led genre loses more under a 180 Hz high-pass) | hand-tuned |
| master.general.R9 | width: shared range, `warn` | no genre measurement |
| master.general.R11 | 3 dB (`normal` path) | MANUAL.md |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.loud_section_lufs` (new) | median short-term loudness over the loudest drop section (report: short-term trace by section) | -7.5 to -6.0 (deep: -9.5 to -7.5); error above the band, warn below | Mixgraph; engine test; deep hand-tuned | R1 |
| `master.lufs` | integrated against the strand target | ±0.5 LU; error | genres.json | R2 |
| `master.plr` | PLR | at least 6.5; warn | engine test; hand-tuned | R3 |
| `master.limiter_gr` | largest limiter gain reduction | at most 3 dB; warn | engine test | R4 |
| `master.contour_delta` | section loudness relative to the track, master minus premaster | within 1.5 LU; warn | shared | R5 |
| `master.settings_from_genre`, `master.true_peak`, `master.eq_at_limit`, `spectrum.target_dev`, `master.lra`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width`, `master.head_tail` | as shared, values in the configured table | | | master.general |
