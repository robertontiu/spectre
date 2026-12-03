# Pop rock: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). The kit, played by one person. The bass is **not** here (Parts). The drum patterns, hat and ride usage, fills and half-time below are **unsourced craft** and are marked so. Source ids resolve in the genre's README.

## The kit's language

| Thing | Practice | Source |
|---|---|---|
| Backbeat | snare on 2 and 4 (`kitsnare`) | genre definition; shared core of every strand |
| Kick | on 1 and 3 with pushes (for example `x.......x.x.....` or `x...x...x.x.....`), following the bass | craft |
| Hats and ride | 8ths on the hat in verses (`kithat`, accents on the beat); a half-open washy hat or the **ride** in choruses (`kitride`, the bell for cut); a pedal "chick" on 2 and 4 in quiet sections (`P`/`p` steps on the hat track, or a track with `"pedal": true`); open hats choked by the closed hat (`"choke_by"`) | craft |
| Crash | on the one of every chorus and big section (`kitcrash`), often with the kick | craft |
| Fills | into choruses, in the last bar of the pre-chorus: snare 16ths, then toms falling high to floor (`kittom` rack 150-180, floor 85-100); a section `fill` | craft |
| Half time | snare on 3 only, for bridges and big outros: the same tempo feels twice as heavy | craft |
| Feel | straight 8ths (swing 50%), a human hand: 4-8 ms of timing variation on the drums, a little push on the snare for a laid-back backbeat; steady tempo (hit records have played to a click since about 1979: tempo CV 0.2-0.5) | craft; [R S5] |
| Time feel as meaning | a section 20-30 ms behind the beat reads as weight; on top reads as momentum | [R M3] |
| `punk` | the double-time "skate" beat at about 165-185: fast 8ths on hat or ride, snare on every upbeat at a half-time pulse; half-time choruses or bridges | [R S36] |
| `folkpop` | kick on every beat (the stomp), claps on 2 and 4 | [R S35] |
| `altpop` | drum-machine loops or programmed kits, if drums are there at all | [R S37] |
| By period | 1990s-2000s: a played kit to a click, edited in large chunks, weak hits replaced by the kit's own samples; 2010s: the played kit mixed with loops and programmed kick and snare; 2020s: programmed drums made to sound played (one live hi-hat over a programmed track), then programmed first with a drummer "pulling and pushing" on top, or a fully played room kit; sampled kicks, snares and small clicks layered in | [R S28, S34, S30, S32, S31] |

## Rules

- **groove.pop_rock.R1** [tool] The backbeat holds: snare on beats 2 and 4 in at least 85% of bars not marked half-time, fill or break; in bars marked half-time, on beat 3. *Check:* `groove.backbeat_share`. *Source:* a backbeat in 4/4 is the shared core of every period and strand [R S1, S36]; 85% hand-tuned. The `punk` skate beat is declared as double time and checked at its own pulse.
- **groove.pop_rock.R2** [tool] The kit is played, not gridded: swing 50%; every kit voice humanized with a structured model at 3-8 ms SD; the snare's placement 0 to +15 ms, or up to +30 ms in a section declared `behind`. *Checks:* `groove.feel_declared`, `groove.microtiming_range`, `groove.humanize_structure`. *Source:* 4-8 ms of humanizing and a little snare push (craft); 20-30 ms behind as weight [R M3]; steady tempo [R S5]; structure steps/groove.md R3. Off for `altpop` machine kits, which declare `mechanical`.
- **groove.pop_rock.R3** [tool] The kit differs between section forms: the verse pattern and the chorus pattern differ in at least one of hat or ride voice, kick pattern or density. *Check:* `groove.section_patterns`. *Source:* hats in verses, ride in choruses (craft); dynamics between sections [R S1].
- **groove.pop_rock.R4** [tool] One drummer: at no instant do more than four kit voices start together, and hat and ride do not play 8ths at the same time. *Check:* `groove.playable_kit`. *Source:* the drums are a kit played by one person; the limb count is arithmetic. Layered samples and percussion overdubs (tambourine, claps) are separate tracks and exempt.
- **groove.pop_rock.R5** [tool] Fills are bounded: at most one fill per 4 bars, each at most one bar, and each ends on a downbeat with a crash or a kick. *Check:* `groove.fill_density`. *Source:* fills into choruses in the last bar of the pre-chorus (craft); values hand-tuned.
- **groove.pop_rock.R6** [judge] The kit builds across the song the way the brief moves: the ledger gives the kit's state per section form (out, pedal hat only, kick and hat, full kit, ride, half-time) and those states rise into the choruses and differ between verse 1 and verse 2 or between the first and last chorus. *Source:* drums entering in stages (pedal hat, then kick, then the full kit) is how these songs lift [I]; the drums returning one at a time did more than a key change would have [R M3].
- **groove.pop_rock.R7** [guide] Crash on the one of a chorus; leave it off once so that its return is felt. *Source:* craft; groove.general.R16.
- **groove.pop_rock.R8** [guide] Put feelings in the kit's time: half-time with a late snare for blur; the heartbeat stopping for a bar for fear. *Source:* [R M4].
- **groove.pop_rock.R9** [guide] A kick on 1 and 3 alone can drift toward a soldier's two-step; the pushes and the hats keep it a band. *Source:* [R M10] [I for this genre].
- **groove.pop_rock.R10** [guide] Tempo may move by a beat per minute between sections if the song breathes better (a verse slowed by 1 bpm against the chorus); set it with section `bpm`. *Source:* [R S30, S32].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred there). Fixed: the backbeat, a played feel, one drummer, patterns that differ by section, bounded fills. Free: every pattern, push and fill.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1 | swing 50%; placement and humanizing as R2 | craft |
| groove.general.R4 | ghost notes 0.15-0.45; at least 3 hat levels (accents on the beat) | shared; craft |
| groove.general.R5 | syncopation above 0 (kick pushes) and under the base limit | shared; hand-tuned |
| groove.general.R10 | `loops.run_bars` over 8 | calibrated on the owner's verdicts (song genres) [R] |

## Shared rules, overridden

- groove.general.R8, R9: off. Reason: the bass is in Parts; kick against bass is checked there ([parts.md](parts.md) R2, R3).
- groove.general.R11: off. Reason: Song locks tempo and key.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.backbeat_share` | snare on 2 and 4 (3 in half-time bars) | at least 85% of unmarked bars; error | hand-tuned | R1 |
| `groove.feel_declared`, `groove.microtiming_range`, `groove.humanize_structure` | swing; SD per voice; placement; structure | 50%; SD 3-8 ms; snare 0 to +15 ms (+30 where `behind`); autocorrelation at least 0.2; error, error, warn | craft values; shared | R2 |
| `groove.section_patterns` (new) | whether verse and chorus kit patterns differ in hat or ride voice, kick pattern or density | differ; warn | craft | R3 |
| `groove.playable_kit` (new) | simultaneous kit-voice onsets; hat and ride both on 8ths | at most 4; never both; error | arithmetic | R4 |
| `groove.fill_density` (new) | fills per 4 bars; fill length; what follows | at most 1; at most 1 bar; a crash or kick on the next downbeat; warn | hand-tuned | R5 |
| `groove.velocity_levels`, `groove.syncopation_index`, `groove.roll_rate`, `ring.tone`, `loops.run_bars` | as shared | shared | shared | groove.general |
