# jazz_swing_combo: Form

Genre config for [docs/steps/form.md](../../steps/form.md). Read that doc whole first. Here Form writes **the roadmap**: how many choruses, who leads each, and what changes from one chorus to the next. The chorus's own shape (AABA, 12 bars) was fixed by Harmony.

## The head arrangement

A head arrangement is agreed, not scored: "a memorized (unwritten) arrangement", "worked out by the players themselves" [V S16]. The roadmap below is sourced practice; the bar counts are hand-tuned [B S87, S88].

| Section | Length | What happens |
|---|---|---|
| Intro | 4-8 bars, or a rubato verse | the comper alone (or with the bass) plays the tune's last 4 bars or a ii-V vamp; or the lead states the first lines rubato with the comper, then the band counts off |
| Head in | one chorus (a strophic tune: 2-3 verses) | the lead states the tune close to the written one; drums on brushes, bass in two, the comper soft; from the bridge or the second verse the bass walks and the brushes swing harder |
| Solo choruses | 1-2 choruses each | a solo over the changes; drums go to sticks on the ride, the bass walks; the head's lead rests or becomes the soloist |
| Trading fours (optional) | one chorus | a soloist and the drums alternate 4-bar phrases over the form |
| Head out ("out chorus") | a whole chorus, or its last half (bridge and last A) | the lead returns with more freedom; ensemble kicks; optionally a shout section for the band. Usually the loudest point |
| Tag | the last 2-4 bars three times, or a turnaround vamp | the "three-times tag"; a ritardando over its last bars |
| Ending | 1-2 bars | a held final chord (6/9 or maj7), a soft cymbal roll |

**Rate of change: something changes every chorus** (the texture, the drummer's tools, the bass feel, who leads). Inside a chorus the comping answers the lead phrase by phrase [R S1].

**Length arithmetic** [R S1; partly hand-tuned]: at 140 bpm a 16-bar verse lasts 27 s; three verses, one solo chorus, an intro and a tag come to about 2:50-3:10. For a longer track add a second solo chorus or trading fours; do not stretch the tune. The control form (intro 4, head in 32, sax solo 32, piano solo 16, head out 16, tag 6, ending 2 = 108 bars at 126 bpm) runs 3:26 [R S2].

**Devices of the roadmap** (each is declared in the form, then played by Groove, Parts and Performance):
- **The break:** the band stops on beat 1 (one short hit together) and the soloist plays a pickup alone into the next chorus, usually over the head's last 2 bars. It gave all four control runs a working surprise [R S13]. The 30 + 2 split of a 32-bar chorus is the `irregular` case of form.general.R1: mark the break section `irregular` with the reason `break` [R S13].
- **The valley:** one section clearly quieter than the rest (a piano or bass solo on soft brushes, no fills). In the control it made the head out read as a peak [R].
- **Ensemble kicks:** the comper and the drums hit the anticipation together (the and of 4 into the next bar), mostly in the head out [R S1].
- **The shout** (optional in a combo): a band passage as the climax of the head out [R S1].
- **A one-beat stop** of the whole band at a phrase end, approached by a fill [R S12].
- **The ritardando** of the tag is a tempo ramp in the form (the control went from 126 to about 104 over 2 bars). The held ending follows the tempo the ramp landed on [R S7].

## What the form declares per section

So that Groove, Parts and Performance can play the roadmap without guessing, each section carries, besides the shared fields:
- `chorus`: which chorus of the roadmap it is, and which sections of the chorus form it covers (`AABA`, `BA`, ...);
- `lead`: who carries it (`lead`, `comp`, `bass`, `drums`, `trade`, `none`);
- `drum_tools`: `brushes` or `sticks`;
- `bass_feel`: `two`, `walk`, `pedal` or `tacet`; `walk_bars`: the bars of a two-feel section the bass walks (`[8]`: into the next section);
- `statement` (heads only): `plain` or `paraphrase`;
- optional marks: `break`, `kicks` (a bar number is the and of 4 before that bar, `{"bar": 8, "beat": 1}` a landing on the beat), `stop`, `shout`, `solo_peak` (the part of the chorus where the solo tops).

These say **which tools and which feel**, never which bar pattern. The patterns, fills and velocities are Groove's and Parts' [R S17].

## Energy

From the control brief, held by all four runs [R S13]:
- the valley is the quietest full-band section, the head out the loudest, the solo louder than the head in;
- the span between the quietest and the loudest full-band section is **4-8 LU**. Measured on the four masters: 4.4 to 6.9 LU; on the mix renders 5.6 to 7.5. The master narrowed it by 0.1 to 1.3 LU, so the order is checked again after mastering ([master.md](master.md)).

These dynamics are played (velocities, comp density, the drummer's tools), not mixed [R S7].

## Lead modes

- `vocal_ready`: the heads carry the guide melody; the comper's fills are placed between its phrases (V2 section 12). Solo choruses stay instrumental.

## Rules

- **form.jazz_swing_combo.R1** [tool] Every section between the intro and the tag covers whole sections of the chorus form (a full chorus, or named parts of it such as `BA`), and their chords are the chart's. *Check:* `form.chorus_grid`. *Source:* [R S1]; [V S16]
- **form.jazz_swing_combo.R2** [tool] Each chorus differs from the one before it in at least one declared field: `lead`, `drum_tools`, `bass_feel`, `statement`, or the in/out map. *Check:* `form.chorus_change`. *Source:* [R S1]
- **form.jazz_swing_combo.R3** [tool] The declared energy has one quietest and one loudest full-band section, and the rendered span between them is 4 to 8 LU. *Check:* `form.energy_curve`. *Source:* the control brief; [R S18]; the band is hand-tuned.
- **form.jazz_swing_combo.R4** [tool] Intro 4-8 bars (or one marked `rubato`), tag 4-8 bars, ending 1-2 bars; a break is 2 bars and marked `irregular` with the reason `break`. A length outside these is a departure: `irregular` with its reason. *Check:* `form.bar_counts`. *Source:* [R S19; bar counts hand-tuned]
- **form.jazz_swing_combo.R5** [judge] The roadmap is head, solos, head: the head is stated before any solo, at least one solo chorus follows, and the head (or its last part) returns before the tag. A departure is named in the ledger with its reason. *Source:* [R S1]
- **form.jazz_swing_combo.R6** [judge] The track ends as a combo ends: a tag, a turnaround vamp, a held chord or a ritardando, played by the band. A fade-out of running music is not available; a fade of the last chord's ring is. *Source:* [R S1]; [R S20]; [R S7]
- **form.jazz_swing_combo.R7** [judge] Every solo section names its soloist and where its peak lies (`solo_peak`), and no solo is given to an instrument the palette did not cast. *Source:* [R S21]
- **form.jazz_swing_combo.R8** [guide] Hold the drummer's sticks and the bass's walk back, and say where each is given. Brushes to sticks is the arrangement's biggest lever. *Source:* [R S22]
- **form.jazz_swing_combo.R9** [guide] Build your own idea onto a conventional section instead of restating the convention as the plan: a horn that never plays beat 1 until the downbeat after the break; a tag that answers the cadence with another note. *Source:* [R S13]
- **form.jazz_swing_combo.R10** [guide] Put a valley before the last head; subtraction makes the out chorus a peak without playing it harder. *Source:* the control brief; [R S23]
- **form.jazz_swing_combo.R11** [guide] A crowd-raising solo can be its own arc: the band stops and the horn takes the stage, sparse backing first, then the band joining, brushes to sticks to a rimshot backbeat, shout hits. *Source:* [R S24]
- **form.jazz_swing_combo.R12** [guide] Do not steer the form by the event meter. Give each chorus its change and each phrase end its set-up, and read the meter as context. *Source:* [R S7]; [R S13]

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the section kinds, the chorus grid, the energy order and span, the length. Free: the number of solo choruses and who takes them, the surprise, the seams, the through-line, where the break or the stop falls. Tested: a fixed section plan and loudness order gave every control run its arc [R S13].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; breaks are `irregular`; length from the brief's strand | above |
| form.general.R3 | rank correlation at least 0.7; span 4-8 LU between the quietest and loudest full-band sections (the intro and the ending are left out) | the control brief [R]; hand-tuned |
| form.general.R6 | `loops.run_bars`: over 8 bars (song genres), unchanged | [R S25]|
| form.general.R8 | at most 5 roles at once (default); a combo has four or five | shared |
| form.general.R13 | endings this genre allows: tag, turnaround vamp, held chord, ritardando; no fade of running music | R6 above |

## Shared rules, overridden

- form.general.R5: changed to `warn`. Reason: the genre's own roadmap sets the check off. With the bass in two in the head and walking from the solos on, the walking line is about half of all later cells: "two songs" fired on the first full render of all four control runs (54%, 37%, 26% and 45% of later cells heard before the solo, against a 58% line), one run bent a fixed item to clear it, and the two weaker runs spent a third to a half of their iterations on flags of this kind [R S13]. `coherence.two_songs` is `"warn"` in `checks.json`. What the check protects [R S26] is covered by performance.jazz_swing_combo.R9 and by `coherence.lead_on_head` in [performance.md](performance.md), which counts the lead alone.
- form.general.R6, the event part: changed to `warn`. Reason: in an improvised chorus nothing loops, so the detector reads one long change and finds no highlights. `events.highlight_drought` fired on 33-46-bar stretches of good choruses, its verdict once turned on 5.95 against a 6.0 dB threshold, and six renders aimed at it produced nothing measurable [R S13]. `events.drought_bars` and `events.highlight_drought` are `"warn"`. The genre's rate of change is enforced by R2 of this file (`form.chorus_change`) and by Groove's fill placement instead. The `loops.run_bars` part of R6 stays `error`.
- form.general.R7: off. Reason: `tension.respiro_rise` is a DJ-genre check (off by default outside them); a jazz valley is a quiet chorus, not a breakdown that must rise.

## Ledger block, additions

- **Decisions:** the roadmap, one line per section with its declared fields; the valley and the peak; the devices used (break, stop, kicks, trading) and their bars; the ending.
- **Locked:** the roadmap and its per-section fields; the tempo ramp of the tag.
- **Open items:** kicks and stops for Groove and Parts to play; the solo's `solo_peak` for Performance.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.chorus_grid` (new) | each section between intro and tag maps to whole sections of the declared chorus form, in order | 100%; error | [R S1]| R1 |
| `form.chorus_change` (new) | per pair of successive choruses, the number of declared fields that differ | at least 1; error | [R S1]| R2 |
| `form.energy_curve` | declared against measured section loudness; span quietest to loudest full-band section | correlation at least 0.7; span 4-8 LU; warn | [R S27]; band hand-tuned | R3 |
| `form.bar_counts` | intro, tag, ending and break lengths; total against the brief | intro 4-8, tag 4-8, ending 1-2, break 2, or `irregular` / `rubato` with a reason; error | [R S19; hand-tuned]| R4 |
| `coherence.two_songs` | existing | warn | [R S27]| (shared R5, changed) |
| `events.drought_bars`, `events.highlight_drought` | existing | over 16 and over 32 bars; warn | [R S12]| (shared R6, changed) |
| `loops.run_bars` | existing | over 8 bars; error | [R S25]| shared R6 |
| `seams.unprepared_swap` | existing; a break and a one-beat stop are declared `"seam": "cut"` | existing thresholds | [R S25]| shared R4 |
| `tension.respiro_rise` | n/a | off | this file | (shared R7, off) |
| `form.references_resolve`, `form.simultaneous_roles` | as shared | shared defaults | shared | shared R2, R8 |
