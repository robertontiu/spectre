# Pop rock: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). The kit, played by one person. The bass is **not** here (Parts). Evidence: [reference.md](reference.md) "Tempo and the kit", "Configuration" (Meter and groove), D and E (Groove, Drums), G 1, 10, "What session 008 learned". The drum patterns, hat and ride usage, fills and half-time are **unsourced craft** in the v1 brief ("Configuration", last paragraph) and are marked so.

## The kit's language

| Thing | Practice | Source |
|---|---|---|
| Backbeat | snare on 2 and 4 | genre definition (unsourced in v1); reference.md C |
| Kick | on 1 and 3 with pushes (for example `x.......x.x.....` or `x...x...x.x.....`) | craft |
| Hats and ride | 8ths on the hat in verses, accents on the beat; a half-open washy hat or the **ride** in choruses (the bell for cut); a pedal "chick" on 2 and 4 in quiet sections; open hats choked by the closed hat | craft |
| Crash | on the one of every chorus and big section, often with the kick | craft |
| Fills | into choruses, in the last bar of the pre-chorus: snare 16ths, then toms falling high to floor | craft |
| Half time | snare on 3 only, for bridges and big outros: the same tempo feels twice as heavy | craft |
| Feel | straight 8ths (swing 50%), a human hand: 4-8 ms of timing variation on the drums, a little push on the snare for a laid-back backbeat; steady tempo (records have played to a click since about 1979) | craft; Carter & von Appen 2025 |
| Time feel as meaning | a section 20-30 ms behind the beat reads as weight; on top reads as momentum | LESSONS.md session 008 |
| `punk` | the double-time "skate" beat at about 165-185: fast 8ths on hat or ride, snare on every upbeat at a half-time pulse; half-time choruses or bridges | reference.md E, G 10 (Melodics; Drumeo) |
| `folkpop` | kick on every beat (the stomp), claps on 2 and 4 | reference.md E |
| `altpop` | drum-machine loops or programmed kits "if they're there at all" | reference.md E (Yamaha) |
| 2020s | programmed first, then played feel on top ("pulling and pushing"); sampled kicks, snares and small clicks layered in | reference.md G 1 (Nigro) |

## Rules

- **groove.pop_rock.R1** [tool] The backbeat holds: snare on beats 2 and 4 in at least 85% of bars not marked half-time, fill or break; in bars marked half-time, on beat 3. *Check:* `groove.backbeat_share`. *Source:* [R: reference.md C "A backbeat in 4/4"]; 85% hand-tuned. The `punk` skate beat is declared as double time and checked at its own pulse.
- **groove.pop_rock.R2** [tool] The kit is played, not gridded: swing 50%; every kit voice humanized with a structured model at 3-8 ms SD; the snare's placement 0 to +15 ms, or up to +30 ms in a section declared `behind`. *Checks:* `groove.feel_declared`, `groove.microtiming_range`, `groove.humanize_structure`. *Source:* "`humanize_ms` 4-8 on drums, a little `push_ms` on the snare" (craft) and 20-30 ms behind as weight [R: reference.md "Tempo and the kit"; LESSONS.md session 008]; steady tempo [R: Carter & von Appen 2025 via reference.md]; structure [R: steps/groove.md R3]. Off for `altpop` machine kits, which declare `mechanical`.
- **groove.pop_rock.R3** [tool] The kit differs between section forms: the verse pattern and the chorus pattern differ in at least one of hat or ride voice, kick pattern or density. *Check:* `groove.section_patterns`. *Source:* hats in verses, ride in choruses (craft) [R: reference.md "Tempo and the kit"]; dynamics between sections [R: reference.md "Song form"].
- **groove.pop_rock.R4** [tool] One drummer: at no instant do more than four kit voices start together, and hat and ride do not play 8ths at the same time. *Check:* `groove.playable_kit`. *Source:* "The drums are a kit played by one person" [R: reference.md opening]; the limb count is arithmetic. Layered samples and percussion overdubs (tambourine, claps) are separate tracks and exempt.
- **groove.pop_rock.R5** [tool] Fills are bounded: at most one fill per 4 bars, each at most one bar, and each ends on a downbeat with a crash or a kick. *Check:* `groove.fill_density`. *Source:* fills into choruses in the last bar of the pre-chorus [R: reference.md "Tempo and the kit"]; the v1 "fill density" writing check; values hand-tuned.
- **groove.pop_rock.R6** [judge] The kit builds across the song the way the brief moves: the ledger gives the kit's state per section form (out, pedal hat only, kick and hat, full kit, ride, half-time) and those states rise into the choruses and differ between verse 1 and verse 2 or between the first and last chorus. *Source:* "drums entering in stages (pedal hat, then kick, then the full kit)" [R: reference.md "Getting through depression", Musical tools]; "the drums returning one at a time did more than a key change would have" [R: LESSONS.md session 008].
- **groove.pop_rock.R7** [guide] Crash on the one of a chorus; leave it off once so that its return is felt. *Source:* craft [R: reference.md]; groove.general.R16 [R].
- **groove.pop_rock.R8** [guide] Put feelings in the kit's time: half-time with a late snare for blur; the heartbeat stopping for a bar for fear. *Source:* [R: LESSONS.md "Put each feeling in time (009)"].
- **groove.pop_rock.R9** [guide] A kick on 1 and 3 alone can drift toward a soldier's two-step; the pushes and the hats keep it a band. *Source:* [R: LESSONS.md session 006] [I for this genre].
- **groove.pop_rock.R10** [guide] Tempo may move by a beat per minute between sections if the song breathes better. *Source:* [V: Sound On Sound, Nigro]; [R: reference.md G 3].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred there). Fixed: the backbeat, a played feel, one drummer, patterns that differ by section, bounded fills. Free: every pattern, push and fill. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1 | swing 50%; placement and humanizing as R2 | reference.md (craft) |
| groove.general.R4 | ghost notes 0.15-0.45; at least 3 hat levels (accents on the beat) | shared; reference.md |
| groove.general.R5 | syncopation above 0 (kick pushes) and under the base limit | Witek et al.; hand-tuned |
| groove.general.R10 | `loops.run_bars` over 8 | PRODUCTION.md 4c (song genres) |

## Shared rules, overridden

- groove.general.R8, R9: off. Reason: the bass is in Parts; kick against bass is checked there ([parts.md](parts.md) R2, R3).
- groove.general.R11: off. Reason: Song locks tempo and key.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.backbeat_share` | snare on 2 and 4 (3 in half-time bars) | at least 85% of unmarked bars; error | reference.md C; value hand-tuned | R1 |
| `groove.feel_declared`, `groove.microtiming_range`, `groove.humanize_structure` | swing; SD per voice; placement; structure | 50%; SD 3-8 ms; snare 0 to +15 ms (+30 where `behind`); autocorrelation at least 0.2; error, error, warn | craft values; shared | R2 |
| `groove.section_patterns` (new) | whether verse and chorus kit patterns differ in hat or ride voice, kick pattern or density | differ; warn | reference.md | R3 |
| `groove.playable_kit` (new) | simultaneous kit-voice onsets; hat and ride both on 8ths | at most 4; never both; error | arithmetic | R4 |
| `groove.fill_density` (new) | fills per 4 bars; fill length; what follows | at most 1; at most 1 bar; a crash or kick on the next downbeat; warn | the v1 writing check; hand-tuned | R5 |
| `groove.velocity_levels`, `groove.syncopation_index`, `groove.roll_rate`, `ring.tone`, `loops.run_bars` | as shared | shared | shared | groove.general |
