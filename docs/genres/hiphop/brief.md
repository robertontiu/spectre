# Hip hop: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Source ids resolve in the genre's README.

## Ranges the brief is checked against

| Strand (`strand`) | Tempo (written) | Felt | Length | Master configuration | Source |
|---|---|---|---|---|---|
| `trap` (default: streaming trap; also folk-fusion's trap side) | **130-150**, median 144, middle half 140-150 | half time, about 70 | **2:30-3:30**; newest sound 2:00-3:00 | `hiphop` | [R S5, S2, S4] |
| `rage`, `pluggnb`, `jerk` | no measured figure (jerk "120-150", weak); use 130-160 and mark it | half time | 2:00-3:00 | `hiphop` or `--target trap_2015`, extrapolated | [R S24, S36]; hand-tuned |
| `drill_uk` (UK, Brooklyn, Bronx) | **138-151** | "woozy halftime" | as trap | `hiphop` (drill unmeasured) | [R S31] |
| `drill_chicago` | half-time trap tempos (no measured figure) | half time | as trap | `hiphop` | [R S31] |
| `boombap` (revival, drumless) | **80-95** (median 85 in 2018-21) | as written | **2:30-3:45** (median 2:49 in 2018-21, 3:42 in 2012-17) | `boombap` | [R M2] |
| `golden` (golden-age boom-bap, 1990s East Coast) | **85-100** for a hard pocket; catalogue 86-104 | as written | **3:30-4:30** (medians 4:05-4:19) | `hiphop_golden` | [R M2; S6]; craft |
| `gfunk` (West Coast 1992-97) | 90-100 | as written | as golden | `hiphop_golden` | [R S28] |
| `lofi` | 70-90 | as written | 2:30-3:30 | `boombap` at -12 to -14 LUFS (craft) | craft, unsourced |
| `phonk` | sources disagree (90-120, 140-160): none | | | `hiphop` | [R S33] |

The whole genre: tempo 70-160 written; hip hop's catalogue median is 105, middle half 92-130 [R S5]. Rage, plugg, Chicago drill and phonk tempos are **not sourced**; a brief in those strands carries a `deviation` entry saying so.

**Key:** minor by default (hip hop 69% minor keys, trap 57%) [R S5]; choose it so the 808's roots fall at 30-60 Hz [R S13].

## The newest sound (2024-2026)

For a brief that asks for "the newest sound" without naming a strand. **Engine** says what Spectre can do today.

| # | Element | Source | Engine |
|---|---|---|---|
| 1 | **Pick the strand first**: mainstream streaming trap, drill, or one of the underground waves (rage, pluggnb, jerk); the 2020s split is mainstream against underground, not city against city | [R S22, S24] | yes (a decision) |
| 2 | **Tempo**: trap 140-150 written, felt at 70-75 (median 143, middle half 140-150); hip hop as a whole drifts up (median 93 in 2003, 110 in 2026) | [R S5] | yes |
| 3 | **The 808 is distorted and is the lead**: overdriven, clipped 808s are the core of rage, terror plugg and jerk; parallel distortion on a duplicate 808 is the documented mix move | [R S24, S26, S30] | yes: `808` `drive`/`tone`, the 808 stack with a driven octave layer, `sat`, `clip` |
| 4 | **Rage leads**: stereo-widened, EDM- and trance-derived saw leads in short looped melodies; chiming bells | [R S24] | yes: `supersaw` model 2, `polysynth` unison with `spread`, `bell` |
| 5 | **Pluggnb palette**: dreamy R&B pads and chords, video-game square and xylophone tones, sparse swinging drums (claps on 2 and 4, sparse 8th hats), the 808 standing in for the kick, beat skips; the fastest-growing genre on Splice in 2024 | [R S24, S25] | yes: `polysynth`, `ep`, `bell`, `pluck`, drum patterns with gaps |
| 6 | **Jerk drums**: "fidgety rhythms, staggered snares", compressed snare patterns, sidechained bass, layered distortion | [R S24, S25, S26] | yes: written snare patterns, `sidechain`, `drive`/`clip` |
| 7 | **Irregular drums over a plain 4/4**: stop-start snares, syncopated kicks, pitched-up familiar fragments | [R S26] | patterns yes; pitched-up fragments only of Spectre's own rendered phrases (`sampler`) |
| 8 | **Samples are back in places**: Bronx sample drill and "sexy drill" on R&B and soul samples; soul samples on mainstream trap albums; drumless loops | [R S27, S31] | partly: no recordings; render Spectre's own "record" and chop it with `sampler` ([palette.md](palette.md) "What the engine has") |
| 9 | **Jersey club bounce** in drill and rap: five kicks on 16th steps 1, 5, 9, 12, 15, 130-145 bpm | [R S32] (weak) | kick pattern yes; the bed-squeak sample no |
| 10 | **Short songs**: hip hop lost 29 s from 2018 to 2024, the largest drop of any genre; aim 2:00-3:00 | [R S2] | yes |
| 11 | **Loud by clipping**: 808 and drum bus clipped before the limiter; chart masters mostly above 0 dBTP | [R S34, S9] | partly: `clip` on buses and tracks; the master's clipper is fixed and Spectre holds -1 dBTP on purpose ([master.md](master.md)) |
| 12 | **Narrow, mono low end**; width from doubles and the lead only | [R S9] | yes: `mseq` `side_hpf`, master mono below 120 Hz |
| 13 | **Tonal target**: `trap_2015` for streaming trap and drill, measured to 2021 and **extrapolated** to 2024-26 | [R M2] | yes |

## Rules

- **brief.hiphop.R1** [tool] `strand` is one of the values above and `pocket` is `boombap` (snare on 2 and 4) or `halftime` (snare on 3); `tempo_proposed` and `length` lie inside the strand's row, or the brief carries a `deviation` entry. *Check:* `brief.in_genre_range`. *Source:* table above [R].
- **brief.hiphop.R2** [judge] In `instrument` mode the brief names the lead instrument and where it leads (hook only, or hook and verse); in `vocal_ready` mode it says the beat is for a rapper or singer and names the sections left open. *Source:* V2 section 9 [R]; the beat's roles [R S4]; craft.
- **brief.hiphop.R3** [judge] An aggressive brief says which anger it is: controlled and close (hardcore boom-bap: weight, a swung pocket) or fast and cold (rage, drill: half time, distorted 808), and the pocket matches. *Source:* [R M5].
- **brief.hiphop.R4** [guide] A brief that names no era or strand aims at streaming trap; "boom bap" with an era means `golden`, without one `boombap`; "newest" means reading "The newest sound" above and picking mainstream, drill or an underground wave first. *Source:* [R M1, M2; S22, S24].
- **brief.hiphop.R5** [guide] A sampled strand is always an imitation: Spectre makes no recordings. Say in the brief that the "sample" is Spectre's own rendered phrase. *Source:* [R M9].
- **brief.hiphop.R6** [guide] Mode and tempo are the two strongest emotion cues; translate the feeling into pocket and tempo first, then timbre. *Source:* [B S38].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo and length against the strand's row; `pocket` present | strand table; error | [R S5; M2]; craft | R1; brief.general.R4 |
| `brief.fields` | adds `pocket` to the required fields | error | this config | R1 |
