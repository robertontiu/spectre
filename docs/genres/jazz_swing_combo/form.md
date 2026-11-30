# jazz_swing_combo: Form

Genre config for [docs/steps/form.md](../../steps/form.md). Read that doc whole first. Here Form writes **the roadmap**: how many choruses, who leads each, and what changes from one chorus to the next. The chorus's own shape (AABA, 12 bars) was fixed by Harmony.

## The head arrangement

A head arrangement is agreed, not scored: "a memorized (unwritten) arrangement", "worked out by the players themselves" [V: Wikipedia "Head arrangement"]. The roadmap below is carried from JAZZ.md "Form and arrangement" (Berliner 1994; Riley 1994; Rayburn Wright 1982; the bar counts are hand-tuned there) [R].

| Section | Length | What happens |
|---|---|---|
| Intro | 4-8 bars, or a rubato verse | the comper alone (or with the bass) plays the tune's last 4 bars or a ii-V vamp; or the lead states the first lines rubato with the comper, then the band counts off |
| Head in | one chorus (a strophic tune: 2-3 verses) | the lead states the tune close to the written one; drums on brushes, bass in two, the comper soft; from the bridge or the second verse the bass walks and the brushes swing harder |
| Solo choruses | 1-2 choruses each | a solo over the changes; drums go to sticks on the ride, the bass walks; the head's lead rests or becomes the soloist |
| Trading fours (optional) | one chorus | a soloist and the drums alternate 4-bar phrases over the form |
| Head out ("out chorus") | a whole chorus, or its last half (bridge and last A) | the lead returns with more freedom; ensemble kicks; optionally a shout section for the band. Usually the loudest point |
| Tag | the last 2-4 bars three times, or a turnaround vamp | the "three-times tag"; a ritardando over its last bars |
| Ending | 1-2 bars | a held final chord (6/9 or maj7), a soft cymbal roll |

**Rate of change: something changes every chorus** (the texture, the drummer's tools, the bass feel, who leads). Inside a chorus the comping answers the lead phrase by phrase [R: JAZZ.md].

**Length arithmetic** [R: JAZZ.md, hand-tuned arithmetic]: at 140 bpm a 16-bar verse lasts 27 s; three verses, one solo chorus, an intro and a tag come to about 2:50-3:10. For a longer track add a second solo chorus or trading fours; do not stretch the tune. The control form (intro 4, head in 32, sax solo 32, piano solo 16, head out 16, tag 6, ending 2 = 108 bars at 126 bpm) runs 3:26 [R: prompts/control/fixed-point.md].

**Devices of the roadmap** (each is declared in the form, then played by Groove, Parts and Performance):
- **The break:** the band stops on beat 1 (one short hit together) and the soloist plays a pickup alone into the next chorus, usually over the head's last 2 bars. It gave all four control runs a working surprise [R: control-run1-analysis.md 6]. The 30 + 2 split of a 32-bar chorus is the `irregular` case of form.general.R1: mark the break section `irregular` with the reason `break` [R: control-run1-analysis.md 8].
- **The valley:** one section clearly quieter than the rest (a piano or bass solo on soft brushes, no fills). In the control it made the head out read as a peak [R].
- **Ensemble kicks:** the comper and the drums hit the anticipation together (the and of 4 into the next bar), mostly in the head out [R: JAZZ.md "Fills, kicks and trading"].
- **The shout** (optional in a combo): a band passage as the climax of the head out [R: JAZZ.md, Rayburn Wright].
- **A one-beat stop** of the whole band at a phrase end, approached by a fill (sessions 022, 023) [R].
- **The ritardando** of the tag is a tempo ramp in the form (the control went from 126 to about 104 over 2 bars). The held ending follows the tempo the ramp landed on [R: session 024, "Decisions for the record"].

## What the form declares per section

So that Groove, Parts and Performance can play the roadmap without guessing, each section carries, besides the shared fields:
- `chorus`: which chorus of the roadmap it is, and which sections of the chorus form it covers (`AABA`, `BA`, ...);
- `lead`: who carries it (`lead`, `comp`, `bass`, `drums`, `trade`, `none`);
- `drum_tools`: `brushes` or `sticks`;
- `bass_feel`: `two`, `walk`, `pedal` or `tacet`;
- `statement` (heads only): `plain` or `paraphrase`;
- optional marks: `break`, `kicks`, `stop`, `shout`, `solo_peak` (the part of the chorus where the solo tops).

These say **which tools and which feel**, never which bar pattern. The patterns, fills and velocities are Groove's and Parts' (fix bounds, not bars: docs/steps/README.md "Rule room") [R].

## Energy

From the control brief, held by all four runs [R: control-run1-analysis.md 2]:
- the valley is the quietest full-band section, the head out the loudest, the solo louder than the head in;
- the span between the quietest and the loudest full-band section is **4-8 LU**. Measured on the four masters: 4.4 to 6.9 LU; on the mix renders 5.6 to 7.5. The master narrowed it by 0.1 to 1.3 LU, so the order is checked again after mastering ([master.md](master.md)).

These dynamics are played (velocities, comp density, the drummer's tools), not mixed [R: session 027 state.md].

## Lead modes

- `vocal_ready`: the heads carry the guide melody; the comper's fills are placed between its phrases (V2 section 12). Solo choruses stay instrumental.
- `voice`: the voice sings the heads and rests in the solos; the last head may paraphrase.

## Rules

- **form.jazz_swing_combo.R1** [tool] Every section between the intro and the tag covers whole sections of the chorus form (a full chorus, or named parts of it such as `BA`), and their chords are the chart's. *Check:* `form.chorus_grid`. *Source:* JAZZ.md "Form and arrangement" (Berliner) [R]; Wikipedia "Head arrangement" [V].
- **form.jazz_swing_combo.R2** [tool] Each chorus differs from the one before it in at least one declared field: `lead`, `drum_tools`, `bass_feel`, `statement`, or the in/out map. *Check:* `form.chorus_change`. *Source:* "something changes every chorus" [R: JAZZ.md].
- **form.jazz_swing_combo.R3** [tool] The declared energy has one quietest and one loudest full-band section, and the rendered span between them is 4 to 8 LU. *Check:* `form.energy_curve`. *Source:* the control brief; measured on four runs [R]; the band is hand-tuned.
- **form.jazz_swing_combo.R4** [tool] Intro 4-8 bars (or one marked `rubato`), tag 4-8 bars, ending 1-2 bars; a break is 2 bars and marked `irregular` with the reason `break`. *Check:* `form.bar_counts`. *Source:* JAZZ.md (bar counts hand-tuned there) [R].
- **form.jazz_swing_combo.R5** [judge] The roadmap is head, solos, head: the head is stated before any solo, at least one solo chorus follows, and the head (or its last part) returns before the tag. A departure is named in the ledger with its reason. *Source:* JAZZ.md "Form and arrangement" [R].
- **form.jazz_swing_combo.R6** [judge] The track ends as a combo ends: a tag, a turnaround vamp, a held chord or a ritardando, played by the band. A fade-out of running music is not available; a fade of the last chord's ring is. *Source:* JAZZ.md "Tag ending" [R]; "recorded live in one room" (current-practice checklist) [R]; session 027 (the ring faded) [R].
- **form.jazz_swing_combo.R7** [judge] Every solo section names its soloist and where its peak lies (`solo_peak`), and no solo is given to an instrument the palette did not cast. *Source:* the control brief ("the solo's loudest, highest point is in its B section") [R].
- **form.jazz_swing_combo.R8** [guide] Hold the drummer's sticks and the bass's walk back, and say where each is given. Brushes to sticks is the arrangement's biggest lever. *Source:* JAZZ.md checklist [R].
- **form.jazz_swing_combo.R9** [guide] Build your own idea onto a conventional section instead of restating the convention as the plan: a horn that never plays beat 1 until the downbeat after the break; a tag that answers the cadence with another note. *Source:* control-run1-analysis.md 4 ("the stronger runs used it as material") [R].
- **form.jazz_swing_combo.R10** [guide] Put a valley before the last head; subtraction makes the out chorus a peak without playing it harder. *Source:* the control brief; LESSONS.md "What transfers everywhere" [R].
- **form.jazz_swing_combo.R11** [guide] A crowd-raising solo can be its own arc: the band stops and the horn takes the stage, sparse backing first, then the band joining, brushes to sticks to a rimshot backbeat, shout hits. *Source:* LESSONS.md session 021 [R].
- **form.jazz_swing_combo.R12** [guide] Do not steer the form by the event meter. Give each chorus its change and each phrase end its set-up, and read the meter as context. *Source:* session 027 entry 26; control-run1-analysis.md 6 [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the section kinds, the chorus grid, the energy order and span, the length. Free: the number of solo choruses and who takes them, the surprise, the seams, the through-line, where the break or the stop falls. Tested: a fixed section plan and loudness order gave every control run its arc (control-run1-analysis.md 6, 7) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; breaks are `irregular`; length from the brief's strand | above |
| form.general.R3 | rank correlation at least 0.7; span 4-8 LU between the quietest and loudest full-band sections (the intro and the ending are left out) | the control brief [R]; hand-tuned |
| form.general.R6 | `loops.run_bars`: over 8 bars (song genres), unchanged | PRODUCTION.md 4c [R] |
| form.general.R8 | at most 5 roles at once (default); a combo has four or five | shared |
| form.general.R13 | endings this genre allows: tag, turnaround vamp, held chord, ritardando; no fade of running music | R6 above |

## Shared rules, overridden

- form.general.R5: changed to `warn`. Reason: the genre's own roadmap sets the check off. With the bass in two in the head and walking from the solos on, the walking line is about half of all later cells: "two songs" fired on the first full render of all four control runs (54%, 37%, 26% and 45% of later cells heard before the solo, against a 58% line), one run bent a fixed item to clear it, and the two weaker runs spent a third to a half of their iterations on flags of this kind (control-run1-analysis.md 6, 8) [R]. `coherence.two_songs` is `"warn"` in `checks.json`. What the check protects (a solo that leaves the tune: LESSONS.md session 021) is covered by performance.jazz_swing_combo.R9 and by `coherence.lead_on_head` in [performance.md](performance.md), which counts the lead alone.
- form.general.R6, the event part: changed to `warn`. Reason: in an improvised chorus nothing loops, so the detector reads one long change and finds no highlights. `events.highlight_drought` fired in sessions 023 (46 bars), 024 (41) and 027 (33, against 32), its verdict in 027 turned on 5.95 against a 6.0 dB threshold, and six renders aimed at it in 024 produced nothing their agent could measure (control-run1-analysis.md 6; session 027 entries 24-31) [R]. `events.drought_bars` and `events.highlight_drought` are `"warn"`. The genre's rate of change is enforced by R2 of this file (`form.chorus_change`) and by Groove's fill placement instead. The `loops.run_bars` part of R6 stays `error`.
- form.general.R7: off. Reason: `tension.respiro_rise` is a DJ-genre check (off by default outside them); a jazz valley is a quiet chorus, not a breakdown that must rise.

## Ledger block, additions

- **Decisions:** the roadmap, one line per section with its declared fields; the valley and the peak; the devices used (break, stop, kicks, trading) and their bars; the ending.
- **Locked:** the roadmap and its per-section fields; the tempo ramp of the tag.
- **Open items:** kicks and stops for Groove and Parts to play; the solo's `solo_peak` for Performance.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.chorus_grid` (new) | each section between intro and tag maps to whole sections of the declared chorus form, in order | 100%; error | JAZZ.md | R1 |
| `form.chorus_change` (new) | per pair of successive choruses, the number of declared fields that differ | at least 1; error | JAZZ.md | R2 |
| `form.energy_curve` | declared against measured section loudness; span quietest to loudest full-band section | correlation at least 0.7; span 4-8 LU; warn | control runs, measured; band hand-tuned | R3 |
| `form.bar_counts` | intro, tag, ending and break lengths; total against the brief | intro 4-8, tag 4-8, ending 1-2, break 2; error | JAZZ.md (hand-tuned there) | R4 |
| `coherence.two_songs` | existing | warn | control runs (fired 4 of 4 by construction) | (shared R5, changed) |
| `events.drought_bars`, `events.highlight_drought` | existing | over 16 and over 32 bars; warn | sessions 023, 024, 027 | (shared R6, changed) |
| `loops.run_bars` | existing | over 8 bars; error | PRODUCTION.md 4c | shared R6 |
| `seams.unprepared_swap` | existing; a break and a one-beat stop are declared `"seam": "cut"` | existing thresholds | PRODUCTION.md 4b | shared R4 |
| `tension.respiro_rise` | n/a | off | this file | (shared R7, off) |
| `form.references_resolve`, `form.simultaneous_roles` | as shared | shared defaults | shared | shared R2, R8 |

## Sources

- [V] Wikipedia, "Head arrangement": https://en.wikipedia.org/wiki/Head_arrangement (opened 2026-11-30).
- [R] docs/JAZZ.md "Configuration", "Form and arrangement", "Fills, kicks and trading", "Bleeding edge and current practice"; prompts/control/fixed-point.md; docs/v2/control-run1-analysis.md 2, 4, 6, 7, 8; docs/LESSONS.md session 021; sessions 022, 023, 024, 027.
- [B] P. Berliner (1994), *Thinking in Jazz*; J. Riley (1994), *The Art of Bop Drumming*; R. Wright (1982), *Inside the Score*. Not re-opened.
