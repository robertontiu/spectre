# jazz_bigband: Form

Genre config for [docs/steps/form.md](../../steps/form.md). Read that doc whole first. Here Form is the arranger's **plan of the chart**, made before a note of the arrangement is written: "By the time I've planned the form of my chart, I usually can hear most of it in my head ... an architectural design that makes the rest of the job as simple as painting by numbers" [V: Mossman, step 2].

## The chart's sections

"The first chorus of an arrangement introduces the melody and is followed by choruses of development. This development may take the form of improvised solos, written solo sections, and 'shout choruses'" [V: Wikipedia "Big band"]. The roadmap: "intro, theme, interludes, solos, solis, tuttis, recap and coda" [V: Mossman].

| Section | Length | What happens | Source |
|---|---|---|---|
| Intro | 8-16 bars in Rogers's counting; 4-8 bars of a 32-bar tune here | sets the mood from the tune's own material: a vamp, the last bars of the chart, a I-VI-II-V with a unison line. "Sometimes, just starting with the theme works just fine" | Rogers [V]; Mossman [V]; the 4-8 is hand-tuned to JAZZ.md's intro |
| Theme (first chorus) | one chorus | the tune, its colour changing by section: a solo horn or a section first, then more of the band, a new colour for the bridge, a fuller last A | scoredchanges.com [V] |
| Interlude or send-off | 4-8 bars, or scored over the first bars of the solo changes | joins sections, raises or lowers the energy, often for a modulation | Mossman [V]; Rogers [V] |
| Solos | half a chorus to two choruses | an improvised solo over the changes; the band enters behind it in stages ("solo instrument with just rhythm section for 8 bars, in the following 8 bars ... some backing") | scoredchanges.com [V]; Rogers [V] |
| Soli | 8-32 bars | one section (often the saxes) plays a written line together, in unison or harmonised: it "bring[s] the band back into the picture" | Mossman [V] |
| Shout chorus | 8 bars to a chorus (a course outline asks for at least 16) | "the most energetic, lively, and exciting" part and the piece's climax: full-band tutti, "extreme ranges, loud dynamics", the tune's motives as "short, accented riffs", call and response between brass and saxes or between the band and the drummer | Wikipedia "Shout chorus" [V]; Rogers, "The Shout Chorus" [V] |
| Recap (out chorus) | the bridge and last A, or the last A | the tune returns, not whole: "It is going to be very boring if you then use the whole tune again, so either go back to the middle 8 or reharmonise it" | scoredchanges.com [V] |
| Coda | 4-16 bars | a tag, the intro again, the last 4 bars repeated, a held chord or a "stinger" | Mossman [V]; Rogers [V] |

**Where the high point is.** The shout is "usually the last chorus of a big band arrangement" [V: Wikipedia], "about two-thirds through a chart" [V: Rogers]; "the whole piece should consist of a series of climaxes with the main climax occurring about 80% of the way through or even at the end" [V: scoredchanges.com]. The three sources agree on late and disagree on how late: this config allows 60% to the end.

**Energy.** "Look at the form with respect to the flow of energy (dynamics, density, range, tempo, etc) and see that the chart doesn't 'flat line'" [V: Mossman]. After the theme's climb comes a quieter section (a solo with rhythm only, or a soli), which then builds again [V: scoredchanges.com]. "Keep something in reserve" for the shout [V: same].

**Length arithmetic** [I]: at 126 bpm a 32-bar chorus lasts 61 s. Intro 8, theme 32, solo 32 (or 16 solo + 16 soli), shout 16, recap 16, coda 8 = 112 bars = 3:33, inside the measured 3:00-3:45.

## What the form declares per section

Besides the shared fields, so that Parts can write and Groove can follow:
- `chorus`: which chorus sections it covers (`AABA`, `BA`, `none` for intro, interlude, coda);
- `texture`: `solo_horn`, `section` (which one carries the tune), `soli`, `tutti`, `shout`, `solo` (improvised), `rhythm_only`;
- `backgrounds`: `none`, `pads`, `riffs`, `hits` (under a solo or a lead);
- `feel`: `swing`, `two`, `ballad`, with `drum_tools` `brushes` or `sticks`;
- `bass_feel`: `two`, `walk`, `pedal`, `tacet`;
- marks: `high_point`, `modulation`, `break`, `solo_peak`.

These are labels, not bars. What is played inside them is Parts' and Groove's.

## Lead modes

- `vocal_ready`: the theme and the recap carry the guide melody; the band plays fills between its phrases and backgrounds under it; the shout and the solos are the band's. This is the crooner chart as written [R: JAZZ.md strand B].
- `voice`: as above, with the voice in.

## Rules

- **form.jazz_bigband.R1** [tool] Every section that carries the tune or a solo covers whole sections of the chorus form; intro, interludes and coda are marked `chorus: none`. *Check:* `form.chorus_grid`. *Source:* Wikipedia "Big band" (strophic form) [V].
- **form.jazz_bigband.R2** [tool] The chart has a tutti or shout section marked `high_point`; it has the highest declared energy, it starts between 60% of the track's length and the last section before the coda, and after rendering it is the loudest section. *Check:* `form.high_point`. *Source:* Wikipedia "Shout chorus"; Rogers; scoredchanges.com [V]; the 60% bound is hand-tuned from the three.
- **form.jazz_bigband.R3** [tool] Successive sections differ in `texture` or `backgrounds`, and inside the first chorus the texture changes at least twice. *Check:* `form.chorus_change`. *Source:* scoredchanges.com (a new colour for each 8 bars of the tune); Mossman ("doesn't flat line") [V]; the count is hand-tuned.
- **form.jazz_bigband.R4** [tool] The energy has a valley before the high point: at least one section between the theme and the `high_point` is declared and measured at least 4 LU under it. *Check:* `form.energy_curve`. *Source:* scoredchanges.com ("a quieter section ... so you are varying the level of intensity") [V]; the 4 LU is hand-tuned (the combo control's span was 4-8 LU).
- **form.jazz_bigband.R5** [tool] The tune is not played whole twice: the recap covers at most three of the chorus's four sections, or is marked `reharmonised` or `modulation`. *Check:* `form.recap_partial`. *Source:* scoredchanges.com [V].
- **form.jazz_bigband.R6** [judge] The plan answers the arranger's form questions in the ledger: what must happen, where the high point is, what each soloist plays over and how they are accompanied, and how the chart ends; and the section list agrees with those answers. *Source:* Mossman, step 2 [V].
- **form.jazz_bigband.R7** [judge] Every solo section builds: its `backgrounds` go from `none` or lighter to heavier across the solo, or the ledger says the solo stays with the rhythm section only and why. *Source:* scoredchanges.com; Rogers ("Climax of the solo. Hits in the band and/or bigger backings") [V].
- **form.jazz_bigband.R8** [judge] Intro, interludes and coda are made from the tune or from each other: the ledger names the source of each (a motif, the last bars, the intro reused), or declares one as new material with a reason. *Source:* Mossman, step 6 ("Reuse your material!") [V].
- **form.jazz_bigband.R9** [guide] Plan as far as the end of the first chorus in detail, and the rest as an energy line; let the writing change the plan, and queue Form when it does. *Source:* scoredchanges.com [V].
- **form.jazz_bigband.R10** [guide] A vamp that adds sections one by one can stand in for a shout and take the chart out. *Source:* Mossman; McGuinness [V].
- **form.jazz_bigband.R11** [guide] Put a soli where the band has been out for a while: it balances the open solo sections. *Source:* Mossman [V].
- **form.jazz_bigband.R12** [guide] End shorter than you think; a stinger is an ending. *Source:* Mossman; scoredchanges.com [V].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the section kinds, the chorus grid, a late high point with a valley before it, a partial recap, the length. Free: which sections, in what order, who solos, the modulation, the surprise.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; a break or a pickup bar is `irregular` | shared |
| form.general.R3 | correlation at least 0.7; span at least 6 LU between the quietest and the loudest full section | hand-tuned; no track of ours exists to measure |
| form.general.R6 | `loops.run_bars` over 8 bars | shared |
| form.general.R8 | role cap raised to 7 in `tutti` and `shout` sections (three horn sections, bass, drums, piano, guitar); 5 elsewhere | Owsinski's limit is for pop textures; a tutti is by definition everyone [I]; hand-tuned |
| form.general.R13 | endings: a tag, a held chord, a stinger, the intro reused, a ritardando; no fade of running music | Mossman [V] |

## Shared rules, overridden

- form.general.R5: changed to `warn`. Reason: copied from `jazz_swing_combo`, where `coherence.two_songs` fired on 4 of 4 control first renders because a walking bass under the solos is new material by construction (control-run1-analysis.md 6, 8) [R]. A big-band chart has the same bass plan and, in addition, a reharmonised shout. Untested here.
- form.general.R6, the event part: changed to `warn`. Reason: as in the combo, an improvised solo chorus reads as one long change to the detector (sessions 023, 024, 027) [R]. `form.chorus_change` (R3) and `form.high_point` (R2) enforce the rate of change instead. Untested here: a written chart has more marked events than a combo, so this may be restored to `error` after the first track.
- form.general.R7: off. Reason: `tension.respiro_rise` is a DJ-genre check.

## Ledger block, additions

- **Decisions:** the roadmap with each section's declared fields; the high point; the modulation, if any; the ending.
- **Locked:** the roadmap; the high point's place.
- **Open items:** sections whose length Parts may change (interludes, the shout).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.chorus_grid` | tune and solo sections against the chorus form | 100%; error | Wikipedia [V] | R1 |
| `form.high_point` (new) | the `high_point` section: its texture, declared energy rank, start position, measured loudness rank | `tutti` or `shout`; highest; starts at 60% or later; loudest; error (the loudness part warn) | three sources [V]; hand-tuned | R2 |
| `form.chorus_change` | successive sections' `texture` and `backgrounds`; texture changes inside the first chorus | differ; at least 2; error | scoredchanges.com [V]; hand-tuned | R3 |
| `form.energy_curve` | declared against measured; a section at least 4 LU under the high point between theme and high point; span | 0.7; 4 LU; span at least 6 LU; warn | hand-tuned | R4 |
| `form.recap_partial` (new) | chorus sections covered by the recap | at most 3 of 4, unless marked; warn | scoredchanges.com [V] | R5 |
| `coherence.two_songs`, `events.drought_bars`, `events.highlight_drought` | existing | warn | combo control runs; untested here | (shared R5, R6, changed) |
| `seams.unprepared_swap`, `loops.run_bars`, `form.bar_counts`, `form.references_resolve`, `form.simultaneous_roles` | as shared, with the values above | see above | shared | shared R1, R2, R4, R6, R8 |

## Sources

- [V] Mossman; scoredchanges.com; Rogers, "Form & Structure", "The Shout Chorus"; Wikipedia "Big band", "Shout chorus"; McGuinness (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md "Form and arrangement", "Strands"; docs/v2/control-run1-analysis.md 6, 8.
