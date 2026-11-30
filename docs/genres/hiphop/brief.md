# Hip hop: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Evidence: [reference.md](reference.md) "Configuration", "Granularity" A-D, F, H and CRAFT 2.

## Ranges the brief is checked against

| Strand (`strand`) | Tempo (written) | Felt | Length | Master configuration | Source |
|---|---|---|---|---|---|
| `trap` (default: streaming trap; also folk-fusion's trap side) | **130-150**, median 144, middle half 140-150 | half time, about 70 | **2:30-3:30**; newest sound 2:00-3:00 | `hiphop` | Mixgraph (178 trap tracks); Chartmetric; eMastered |
| `rage`, `pluggnb`, `jerk` | no measured figure (jerk "120-150", weak); use 130-160 and mark it | half time | 2:00-3:00 | `hiphop` or `--target trap_2015`, extrapolated | reference.md C, F |
| `drill_uk` (UK, Brooklyn, Bronx) | **138-151** | "woozy halftime" | as trap | `hiphop` (drill unmeasured) | reference.md D (Wikipedia "UK drill"; MusicRadar 2022) |
| `drill_chicago` | half-time trap tempos (no measured figure) | half time | as trap | `hiphop` | reference.md D |
| `boombap` (revival, drumless) | **80-95** (median 85 in 2018-21) | as written | **2:30-3:45** (median 2:49 in 2018-21, 3:42 in 2012-17) | `boombap` | catalogue, reference.md C |
| `golden` (golden-age boom-bap, 1990s East Coast) | **85-100** for a hard pocket; catalogue 86-104 | as written | **3:30-4:30** (medians 4:05-4:19) | `hiphop_golden` | catalogue; CRAFT 2; Berklee Today |
| `gfunk` (West Coast 1992-97) | 90-100 | as written | as golden | `hiphop_golden` | Wikipedia "G-funk" via reference.md D |
| `lofi` | 70-90 | as written | 2:30-3:30 | `boombap` at -12 to -14 LUFS (craft) | CRAFT 2, 8 (unsourced craft) |
| `phonk` | sources disagree (90-120, 140-160): none | | | `hiphop` | reference.md D |

The whole genre: tempo 70-160 written; hip hop's catalogue median is 105, middle half 92-130 [R: reference.md "Configuration" (Mixgraph, 1,185 tracks)]. Rage, plugg, Chicago drill and phonk tempos are **not sourced**; a brief in those strands carries a `deviation` entry saying so.

**Key:** minor by default (hip hop 69% minor keys, trap 57%) [R: reference.md B (Mixgraph keys)]; choose it so the 808's roots fall at 30-60 Hz [R: reference.md "EQ map", 808].

## Rules

- **brief.hiphop.R1** [tool] `strand` is one of the values above and `pocket` is `boombap` (snare on 2 and 4) or `halftime` (snare on 3); `tempo_proposed` and `length` lie inside the strand's row, or the brief carries a `deviation` entry. *Check:* `brief.in_genre_range`. *Source:* table above [R].
- **brief.hiphop.R2** [judge] In `instrument` mode the brief names the lead instrument and where it leads (hook only, or hook and verse); in `vocal_ready` mode it says the beat is for a rapper or singer and names the sections left open; in `voice` mode it names the voice's role (hook fragment, ad-libs, chops, choir pad). *Source:* V2 section 9 [R]; the beat's roles [R: reference.md "Configuration", Role; "Mixing the voice"].
- **brief.hiphop.R3** [judge] An aggressive brief says which anger it is: controlled and close (hardcore boom-bap: weight, a swung pocket) or fast and cold (rage, drill: half time, distorted 808), and the pocket matches. *Source:* [R: reference.md "Aggressive hip hop", "Two pockets of aggression"].
- **brief.hiphop.R4** [guide] A brief that names no era or strand aims at streaming trap; "boom bap" with an era means `golden`, without one `boombap`; "newest" means reading reference.md F and picking mainstream, drill or an underground wave first. *Source:* [R: reference.md H; F 1].
- **brief.hiphop.R5** [guide] A sampled strand is always an imitation: Spectre makes no recordings. Say in the brief that the "sample" is Spectre's own rendered phrase. *Source:* [R: reference.md G 1].
- **brief.hiphop.R6** [guide] Mode and tempo are the two strongest emotion cues; translate the feeling into pocket and tempo first, then timbre. *Source:* [R: reference.md CRAFT 4 (Eerola et al. 2013; Micallef-Grimaud 2022)].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo and length against the strand's row; `pocket` present | strand table; error | Mixgraph, catalogue, CRAFT via reference.md | R1; brief.general.R4 |
| `brief.fields` | adds `pocket` to the required fields | error | this config | R1 |
