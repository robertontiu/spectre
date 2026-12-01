# Step 9: Detail

Transitions, fills as effects, risers, automation, ear candy. A real late stage in electronic and pop production ("sweetening"); in jazz, folk and chamber music it is not a separate act, because fills are the drummer's performance and transitions are the orchestration. **Skippable**: a genre's workflow file may leave it out (V2 2.1, 2.2).

Conventions: [README.md](README.md). Background this doc condenses: [PRODUCTION.md](../PRODUCTION.md) 4b, 4c; [CRAFT.md](../CRAFT.md) 7.

## What the step owns

- **Writes:** the `detail` layer: transition devices (risers, downlifters, impacts, reverse cymbals, sweeps, stops, tape stops, drop-outs of a beat or a bar), section automation of existing sounds (filter, level, send and effect rides across sections), effect fills (rolls as build devices, stutters, throws: `auto.<track>.sends` windows that open a send into a named return, MANUAL "Send rides"; a return Mix has not built yet is pending: the ride is left out of the render with a notice until Mix adds it to `mix.returns`, so name the return and what it should be (a tempo-synced delay, its time) in an open item for Mix), one-shots and ear candy.
- **Reads:** everything, above all the form's seam declarations and its open items.
- **Does not:** add a theme, a chord or a section (queue the owner); rewrite a drum pattern (Groove) or a part (Parts); set static levels and EQ (Mix). If a transition needs an extra bar or a cut point, queue Form (the Detail to Form loop-back: producer-workflow.md 4).

## How to work

**Detail makes the form's promises audible.** The Form step declared how each seam is prepared and where the energy rises; this step builds the passages that do it. A seam is a passage you compose, not a line between two sections written separately [R: LESSONS.md, "How the two seams were fixed"].

1. **Start from the form's list of seams and rests**, not from a box of effects. For each: what changes here, and how is the listener led to it?
2. **Use the five ways of preparing a change** [R: PRODUCTION.md 4b]:
   - a **ramp** toward the new state in the bars before (filter, level, density, a riser);
   - an element of the next section **entering early**;
   - a sound **carried across** (an overlapping tail, a pad that stays), continuing from where it was;
   - a **return** to a state heard before;
   - a **signal** on the line (a fill, a crash, an impact, a beat of silence).
3. **Build every rest as a rise.** The build-up's tools are known: an uplifter (rising pitch, a noise swell), a filter opening, the kick and bass removed, a roll that accelerates, rising level and density, more reverb, sometimes a short gap before the drop [R: PRODUCTION.md 4c (a), Solberg 2014]. The strongest measured response went to a contrasting breakdown with long uplifters and a drum roll [R: Solberg & Dibben 2019].
4. **Place moments inside the grooves.** A highlight every 8-16 bars: a stop of a beat or a bar, a throw, a hit, a one-shot. The quick freeze withdraws the groove so that the next downbeat lands as a small drop; it works when it is **approached** (a reverse cymbal, a filter dip, a roll, a tag that fills the hole) and reads as a glitch when bare [R: PRODUCTION.md 4c (b)].
5. **Give an approach time.** A one-bar dip reads as the event itself; two bars read as a lead-in [R: LESSONS.md, session 019 v037].
6. **Make ear candy out of the track.** A fragment of the lead reversed, the snare's tail thrown into a delay, the pad's chord frozen: details that belong to the track's sounds hold it together; imported ones pull it apart.
7. **Ride what is already there.** Automation of an existing sound's filter or send across 8-32 bars is often the best transition, and it is free of new material. Let every carried sound continue from the value it had [R: LESSONS.md, session 019].
8. **Then check that the planned events exist in the audio.** A surprise buried in the mix is only a plan [R: PRODUCTION.md 4, point 6].

## Rules

- **detail.general.R1** [tool] After this step no seam is a broad, unprepared swap, unless declared a cut in the form. *Check:* `seams.unprepared_swap`. *Source:* PRODUCTION.md 4b, calibrated [R].
- **detail.general.R2** [tool] Automated parameters of sounds carried across a boundary do not jump: no carried filter or gain steps by more than the threshold at a section line, unless the seam is a declared cut. *Check:* `seams.carried_jump`. *Source:* PRODUCTION.md 4b (a carried sound whose filter jumps two octaves breaks its stream; Bregman) [R]; the defaults (1 octave of cutoff, 6 dB of gain) are hand-tuned inside the existing seams measure.
- **detail.general.R3** [tool] No freeze or kick stop is bare: each has an approach (a riser, filter dip, fill or roll, or swell) in the bars before it. *Check:* `events.bare_freeze`. *Source:* PRODUCTION.md 4c (b), calibrated [R].
- **detail.general.R4** [tool] In genres that enable it, highlights occur at the genre's rate: no stretch longer than the limit without a highlight, and none longer than the limit without any event. *Checks:* `events.highlight_drought`, `events.drought_bars`. *Source:* PRODUCTION.md 4c, calibrated (32 and 16 bars) [R].
- **detail.general.R5** [tool] In genres that enable it, every rest rises into what follows. *Check:* `tension.respiro_rise`. *Source:* PRODUCTION.md 4c (a) [R].
- **detail.general.R6** [tool] Noise instruments are not rolled faster than sixteenth notes, in build rolls as in grooves. *Check:* `groove.roll_rate`. *Source:* LESSONS.md, session 019 v041 [R].
- **detail.general.R7** [tool] Noise-based effects (risers, sweeps, impacts' tails) stay under the genre curve on the phone view. *Check:* `phone.top_end`. *Source:* LESSONS.md "The top end is where synthesized noise gives itself away" [R].
- **detail.general.R8** [tool] Detail does not bury the lead: the lead stem's masked share in any section rises by no more than the threshold against the render before this step. *Check:* `detail.lead_mask_delta`. *Source:* masked share [R: PRODUCTION.md 2]; the default of 10 percentage points is hand-tuned.
- **detail.general.R9** [tool] Detail adds no pitched material outside the harmony: pitched one-shots, risers' landing pitches and tuned effects are in the key or chord sounding where they land, unless marked `clash` with a reason. *Check:* `detail.in_key`. *Source:* [I]; a tuned hit off the key reads as a wrong note. Warn.
- **detail.general.R10** [judge] Every device has a job at a place: each riser, fill, stop, sweep or impact either leads into a boundary or event the form or groove marks, or is itself a planned highlight listed in the ledger. Devices that sit at arbitrary bars with nothing after them fail. *Source:* PRODUCTION.md 4b, 4c [R]; "rolls point at something" [R: CRAFT.md 2].
- **detail.general.R11** [judge] A device keeps the meaning the track taught it: a device that has resolved the same way several times is not used to land somewhere else (a brake that always came home is not used to arrive in a new key), unless the ledger names that as the track's planned surprise. *Source:* LESSONS.md, session 019 v041; PRODUCTION.md 4b recalibration [R].
- **detail.general.R12** [judge] Devices are varied and rare enough to read as events: the same device with the same settings is not placed at every phrase line of a section, and a device added only to satisfy a meter is not copied across the track. *Source:* LESSONS.md, session 019 v041 ("copied into every kick stop, so its flaw ran throughout the song"; "rare, varied big stops carry a track better than one device every 8 bars") [R].
- **detail.general.R13** [judge] Detail introduces no new musical idea: no new theme or motif, no new lead sound, no chord the chart does not have. Ear candy made from the track's own material passes. *Source:* V2 section 5 (ownership); PRODUCTION.md 4b (new material must be foreshadowed) [R].
- **detail.general.R14** [guide] Prefer the ride to the sample: moving an existing sound toward the next section beats laying an effect over the join. *Source:* LESSONS.md, "How the two seams were fixed" [R].
- **detail.general.R15** [guide] Silence needs designing. True silence before a release works when tails stop with it; a frozen moment needs level and length or it reads as a dropout; a hole needs something ringing under it. *Source:* LESSONS.md sessions 007, 014, 016 [R].
- **detail.general.R16** [guide] "Stop and go" needs both halves: the brake takes everything including the returns, and the go accelerates inside the breath. A stop in a dense mix only reads if more than the kick leaves. *Source:* LESSONS.md, session 019 v041 [R].
- **detail.general.R17** [guide] Put a highlight where there is room: a stab or throw where the kick drops out. *Source:* LESSONS.md, session 019 v037 [R].
- **detail.general.R18** [guide] The emotional reading of transitions: build and release reads as hope; a drop-out with no return as loss; endlessly delayed resolution as longing; abrupt cuts as shock; elements leaving one by one as fading. Choose by the brief. *Source:* CRAFT.md 7 [R].
- **detail.general.R19** [guide] Less in acoustic genres: where the workflow keeps this step at all, it is a cymbal swell or a room change, not a riser. *Source:* producer-workflow.md 3 [R].

## Rule room

**Fixed 25% / free 75%.** First value; evidence: hand-tuned.

The fixed share is caps and safety: no bare freeze, no buried lead, no new material (R1-R3, R7-R9, R13). Which devices, where and how many stay free.

The control's genre (jazz) skips this step and no run used an engine device, so 024-027 give no value. One indirect point: six renders aimed at the event meter in session 024 produced no gain their own agent could measure, which supports keeping R4 genre-enabled only. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **A riser on every boundary**, the same one.
- **A device added to satisfy a check**, then copied everywhere (session 019).
- **A bare stop**: a glitch, not a moment.
- **A one-bar approach** that reads as the event.
- **Effects from another track's world.**
- **Noise sweeps bright on a phone.**
- **A snapped filter on a carried sound.**
- **A new hook smuggled in as ear candy.**
- **Sweetening in a genre that has none.**

## Ledger block

- **Decisions:** each seam and how it was built; the highlights and where; the automation rides.
- **Locked:** the stops and silences (Mix must not fill them with tails); the rides' end values where a later section starts from them.
- **Open items:** seams still flagged, with the reason; bars requested from Form.
- **Render and readout:** version; seams table (score and preparation per boundary), events and highlights per 16 bars, tension rise per rest, phone result.

## Views

V2 6.1 lists none for Detail by name. The "Arrangement" views apply, with the overlays that exist today:
- **Energy curve per bar** with the tension curve of `listen --tension`;
- **Instrument map** with the events and seams marked (`ride.png`, `seams.png`).

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `seams.unprepared_swap` | existing `listen --seams` flag | existing thresholds | PRODUCTION.md 4b, calibrated | R1 |
| `seams.carried_jump` | from `listen --seams`: the step of a carried sound's automated filter and gain at a boundary | at most 1 octave; at most 6 dB; warn | hand-tuned | R2 |
| `events.bare_freeze` | existing `listen --events` flag: a freeze or kick stop with no approach | any bare freeze | PRODUCTION.md 4c, calibrated | R3 |
| `events.highlight_drought` | existing: bars without a highlight | over 32 | PRODUCTION.md 4c, calibrated | R4 |
| `events.drought_bars` | existing: bars without any event | over 16 | PRODUCTION.md 4c, calibrated | R4 |
| `tension.respiro_rise` | existing `listen --tension` flag | existing thresholds; off outside DJ genres by default | PRODUCTION.md 4c | R5 |
| `groove.roll_rate` | shortest inter-onset interval of noise instruments | no shorter than a sixteenth | LESSONS.md session 019 | R6 |
| `phone.top_end` | existing `listen --phone` | existing thresholds | MANUAL.md | R7 |
| `detail.lead_mask_delta` | the lead stem's masked share per section, after minus before this step | at most +10 points; warn | hand-tuned | R8 |
| `detail.in_key` | pitch classes of tuned detail events against the chord or key sounding at their landing | in the chord or key; warn | [I] | R9 |

## Sources

- [R] docs/PRODUCTION.md 4, 4b, 4c and their source lists (Solberg 2014; Solberg & Dibben 2019; Butler 2006; Huron 2006; Bregman 1990; Snoman); docs/CRAFT.md 2, 7; docs/LESSONS.md "Across genres" (sessions 007, 014, 016, 019, 020); docs/v2/producer-workflow.md 3, 4.
- [B] R. J. Burgess, *The Art of Music Production* ("sweetening" as a late overdub stage).
