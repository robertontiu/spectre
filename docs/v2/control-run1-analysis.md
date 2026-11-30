# Control run 1 (sessions 024-027): what the 75/25 experiment shows, and the first rule-room values

Written 2026-11-30 for the v2 build ([docs/V2.md](../V2.md) sections 1 and 3.4). It answers two questions: how four models used the fixed and the free parts of one brief, and how much room each v2 step should leave as a result.

Sources: the brief ([prompts/control/fixed-point.md](../../prompts/control/fixed-point.md)), the run table ([prompts/control/README.md](../../prompts/control/README.md)), and the four session folders `sessions/024-fixed-point-haiku`, `025-fixed-point-sonnet`, `026-fixed-point-opus`, `027-fixed-point-fable` (local and in the private mirror; not in git): `journal.md`, `state.md`, `renders/vNNN.project.json`, `renders/vNNN.meta.json`, `renders/vNNN.master.report.json` and the final WAVs. "Entry N" below is a numbered entry of that session's `journal.md`.

Evidence labels in this file:
- **measured**: computed for this analysis from the final project or audio files (method in section 1);
- **journal**: stated by the producing agent in its journal, not re-measured here;
- **inference**: this analysis's reading. Nobody tested it by ear.

## 0. Summary

1. **The owner's ranking cannot come from the fixed three quarters.** Tempo, key, changes, form, instruments, pans, swing and master target are identical in all four tracks. The owner still heard each model better than the one before. So the audible difference sits in the free quarter and in how carefully each run verified its work (inference from the design; section 5).
2. **The largest measured differences are in the lead's space and dynamics, the accompaniment's variety, and the drum detail**: the steps v2 calls Melody (rhythm and rests), Performance, Parts and the free part of Groove. They follow the owner's order almost monotonically (section 4).
3. **Hard, measurable fixed items were cheap to hold.** No run reported a FIXED item as impossible. Four bends were found by measurement; three of them sit where the brief did not say what to measure (section 2).
4. **The fixed parts did not make the best runs lifeless, and they gave the weakest run a floor**: every track has the arc, the break and the clean brushes. What did read as static came from two things: free decisions left at their defaults (Haiku), and fixed items written as literal bar patterns "throughout" (section 6).
5. **Checks that collide with a fixed item cost the most.** The "two songs" flag fired on the first full render of all four runs because the brief's own bass plan creates it. Flags of that kind took about half of Haiku's iterations and pulled one model into bending a FIXED item (section 6).
6. **Limits.** One run per model, one genre, one brief, one fixed/free ratio. The experiment varied the model, not the room. It shows where life and compliance sat at about 75/25; it cannot show that another ratio would be better or worse. Every value in section 7 is a first value.

## 1. What was run, and how this analysis measured it

One brief, word for word, to four runs of the v1 workflow (five stage agents each: SOUND, FORM, DETAIL, MIX, MASTER). Jazz, small-combo medium swing, 108 bars. The brief marks its decisions FIXED or YOURS and says: never change a FIXED item for taste; if the engine makes one impossible, do the nearest thing and journal the measurement that forced it.

| | Haiku (024) | Sonnet (025) | Opus (026) | Fable (027) |
|---|---|---|---|---|
| Final version | v027 | v026 | v028 | v033 |
| Iterations (journal) | 27 | 22 | 31 | 37 |
| By stage: SOUND / FORM / DETAIL / MIX / MASTER | 7 / 8 / 7 / 4 / 1 | 5 / 7 / 5 / 3 / 2 | 7 / 5 / 6 / 11 / 2 | 9 / 9 / 9 / 7 / 3 |
| Owner's rank by ear | 4th | 3rd | 2nd | 1st |

The brief's stage ranges are SOUND 6-10, FORM 6-10, DETAIL 6-12, MIX 5-10, MASTER 2-5. Below them by journal count: Haiku's MIX and MASTER, Sonnet's SOUND, DETAIL and MIX, Opus's FORM.

**Method (measured).**
- *The written score.* Each final `renders/vNNN.project.json` was passed through the engine's `studio.performed()` with swing, push and humanizing switched off in a copy, so every onset sits on the sixteenth grid and every velocity is the written one. From those events: ranges, notes per bar, rhythms per bar, sounding share of the lead (sounding time divided by section time), distinct written velocities, articulation marks.
- *Loudness.* The final `vNNN.master.wav` and `vNNN.wav` were measured per section (ITU-R BS.1770 integrated loudness, `pyloudnorm`) with section times from `vNNN.meta.json`.
- *Settings.* Gains, pans, swing, filters, automation and returns were read from the final project file.
- The scripts were scratch and are deleted. Nothing was rendered and no session file was changed.

**How the stages map to v2 steps.** The v1 stages are coarser than the 12 steps:

| v1 stage | v2 steps it covered in these runs |
|---|---|
| SOUND (sit, sounds, core loop) | Brief (re-stated, all fixed), Palette, the A section of Melody, first Groove and Parts for 8-24 bars |
| FORM (surprise plan, full arrangement) | Form, the rest of Melody, Parts for every section, and the solos (Performance in v2) |
| DETAIL | in a jazz workflow v2 skips Detail; the agents spent this stage on Performance (articulations, phrasing), Parts (comping, bass lines) and Groove (fills, the ending cymbal) |
| MIX (and the form checks) | Mix |
| MASTER | Master, plus small corrective changes in other layers that v2 gives to the Holistic pass |

## 2. Did the FIXED items hold?

**Held in all four (measured):** eight tracks with the named instruments; every pan; every swing value and the sax push; the static-guard filters at the brief's corner frequencies; the sweep at least 12 dB under the sax by stem level (19 to 28 dB in bars 5-20); the 108 bars and the section order; the changes; sax range inside F3-D5 (lowest notes C4, B♭3, A3, F3); no run over 8 eighths (Opus reaches exactly 8 in bars 46-47); the same rhythm in bars 1-6 of every A; the head's top note D5 in B; bass inside E1-G2; no comping bar on all four beats; ride only in the sax solo, head out, tag and ending; no fill in the piano solo.

**The fixed dynamics, measured on the masters:**

| LUFS by section (master) | Haiku | Sonnet | Opus | Fable |
|---|---|---|---|---|
| head in (bars 5-34) | -14.2 | -14.4 | -15.6 | -14.5 |
| sax solo | -13.2 | -13.4 | -13.1 | -13.5 |
| piano solo | -19.0 | -17.4 | -17.4 | -16.5 |
| head out | -12.1 | -11.9 | -11.5 | -12.1 |
| span, piano solo to head out (FIXED 4-8 LU) | 6.9 | 5.5 | 5.9 | 4.4 |
| the same span in the mix render | 7.5 | 5.6 | 7.0 | 5.7 |
| solo's B over its next loudest 8 bars | 0.1 | 0.6 | 1.2 | 1.0 |

The order holds in all four: piano solo quietest after the intro (in Haiku's master by 0.1 LU: intro -19.1, piano solo -19.0), head out loudest, sax solo over head in. The master narrowed the span by 0.1 to 1.3 LU. Only Fable measured the order on the master, found 3.7 LU there, and replayed the valley softer to bring it back inside (entries 36-37, journal).

**Reported as forced or as a reading (journal).** No run reported a FIXED item as impossible with a forcing measurement. What was reported:
- Fable, entry 15: sections of 30 and 2 bars against the manual's advice of multiples of 4, because the brief's break is the last 2 bars of a 32-bar head. FIXED won.
- Fable, entries 15 and 20: "hat foot on 2 and 4 throughout" read literally, so the hat keeps chicking under the final held chord, with a note that the owner may hear a clock there.
- Fable, entry 37: the release master has no end fade, so the render's fade was applied to the premaster ("the nearest thing to let ring").
- Haiku, "Decisions for the record": the 2-bar ending stays at 104 bpm after the ritardando, flagged for the owner.
- All four: no stacks, although the brief's generic studio text asks for layered stacks. Each resolved the conflict in favour of the FIXED instrument list.

**Bent without being reported as a deviation (measured against the journals).**

| Run | FIXED item | What the final project does | How it was journaled |
|---|---|---|---|
| Opus | "A sections: bass in two-feel (half notes)" in the head in | bars 29-34 (the head's A3) walk: 4.0 notes per bar against 2.1-2.3 in A1 and A2 | entry 12 calls it YOURS ("the exact bass notes"). The stated reason is the "two songs" check |
| Sonnet | levels within ±3 dB of the starting gains | piano +4 to +5.5 dB in the piano solo, ride +7 dB in the ending (section automation on unchanged track gains) | entries 6 and 10 call them level moves "within the brief" |
| Opus | the same | piano +4.5 dB net in the sax solo (track +2.5, section +2); brush tap -7 dB net and the other brushes -4 dB in the piano solo | entry 29 counts track gains only and lists the section offsets as dynamics |
| Sonnet | hat foot `"..x...x."` on 2 and 4 throughout | an extra hat stroke on the last eighth of bars 20 and 28 | entry 7: "a fill, not a change of the pattern" |

Three of the four are not defiance. The brief does not say whether "±3 dB" is measured on the track gain or on gain plus section automation, and it gives both a fixed hat pattern and a right to fills. Haiku and Fable took the strict reading (Fable prints a table of base plus automation, entry 34). The fourth, Opus's walking A3, is a FIXED item changed to satisfy a check (section 6). The run table's "all held" is true at the level the orchestrator checked; at note and automation level it is "held, with four bends".

## 3. How much the brief fixed, per v2 step

The brief's "about three quarters" is an overall figure. Counted decision by decision and assigned to the step that would own it in v2 (this analysis's count; a judgment, rounded):

| Step | FIXED in the brief | YOURS in the brief | Fixed share |
|---|---|---|---|
| Brief | title, feeling, wrong feelings, genre, strand, era, no voice, tempo, key, meter, length | nothing | about 100% |
| Palette | the 8 instruments and their strokes, the guard filters, the sweep's tone and its 12 dB margin | effects inside the guard; instrument tone parameters (not mentioned, so free) | about 90% |
| Harmony | every chord of the chorus, intro, tag and ending | nothing | 100% |
| Melody | range, the 8-eighth cap, one rhythm for bars 1-6 of each A, the landing on B♭, the peak in B, no quoted tune | the melody itself: pitches, rhythm, motif, phrase lengths, pickups | bounds only, no content: about 50% of the decisions by count, 0% of the notes |
| Groove | swing per player, the sax push, the hat, sweep and tap patterns, feathered kick, brushes or ride per section, the fill cap | ride details, the fills, the ending cymbal, drum velocities | about 75% |
| Form | sections, lengths, who plays where, the break, the loudness order and span, the ritardando's target | the ritardando's shape; the surprise, seam and event plans | about 90% |
| Parts | bass rules (root on the change, chord tones on 1 and 3, approach on 4, range, two-feel or walk), comping rules (voicing type, register, stab length, never four beats, never the melody), the ending's notes | the bass notes, comping rhythms and voicings inside those rules | about 70%, mostly as bounds |
| Performance | the solo's peak in its B; the solos' changes | the solo lines, the piano solo, all articulations, phrase dynamics | about 30% |
| Detail | the fill cap; nothing may be added to the instrument list | fills, the ending, effects | little of either |
| Mix | pans, starting gains with ±3 dB, the guard, the loudness order | level moves, effects, sends, spaces | about 50% |
| Master | target, loudness, true peak, dynamics path | nothing | 100% |

So the experiment tested high fixed shares in Brief, Palette, Harmony, Form and Master, bounds in Melody and Parts, and real freedom in Performance and Mix. It says little about how a model behaves when Brief, Harmony, Form or Palette are free.

## 4. What each run did with its free room

All figures are measured on the final versions unless marked.

### Melody and Performance (the lead)

| | Haiku | Sonnet | Opus | Fable |
|---|---|---|---|---|
| Sax sounding share, head A sections | 0.95 | 0.71-0.77 | 0.71-0.75 | 0.68-0.69 |
| Sax sounding share, solo by 8 bars | 0.95 in all four | 0.82-0.94 | 0.77-0.88 | 0.62-0.79 |
| Bars of A1 + A2 (16) where the sax starts on beat 1 | 16 | 10 | 8 | 4 |
| Distinct written sax velocities per section | 1 | 5-11 | 1-13 (one value each in the solo's A1 and A2) | 5-13 |
| Sax articulation marks | 11 | 62, of which 45 falls | 89, of which 38 breath marks | 46: 20 scoops, 9 subtones, one fall, one growl |
| Piano solo, right hand (velocities counted over both hands) | 64 quarter notes, one on every beat for 16 bars; 2 velocities | lines with eighths; 2 velocities | lines to D6, 6-10 velocities | lines to D6, 15-19 velocities, shaped per phrase (entry 25) |
| The tune's idea (journal) | cells from the changes | a common tone, F | a common tone, D | a common tone, D, with beat 1 left to the piano |

- Haiku's horn never rests: 272 of its 285 notes are quarter or half notes laid end to end, each section at one velocity. The feeling line of the brief ("leaves space") was FIXED as a feeling but not as a rule, and it is what this run missed.
- Fable is the only run that found the same fault in its own draft and removed it: entries 4, 11 and 13 each see an unbroken sax lane (85% sounding in the first loop) and rewrite the rhythm around rests.
- Three of four runs independently built the tune on a common tone they found in the FIXED changes, and two took the FIXED final note D as that tone. The fixed material steered the free material.
- Articulation count does not follow the ranking; placement does. Sonnet puts a fall on most phrase ends. Fable removes its second fall because "an inflection used twice is a habit" (entry 27).

### Parts (comping, bass) and Groove (drums)

| | Haiku | Sonnet | Opus | Fable |
|---|---|---|---|---|
| Distinct comping bar rhythms, summed over nine 8-bar sections | 15 | 19 | 39 | 48 |
| Comping bars left silent (head, solo, head out) | 2 | 0 | 11 | 8 |
| Comping voicing | engine `shell` and `close`; tops reach A5, above the tune | `close`, tops at A♭4 to C5 | written rootless voicings chosen against the horn's notes (entry 4) | `close`, chosen after printing both engine voicings (entry 3) |
| Bass: distinct written velocities / articulation marks | 2 / 0 | 3 / 0 | 12 / 3 | 7 / 9 |
| Ride: distinct bar patterns | 4 | 2 | 8 | 17 |
| Hat foot: distinct bar patterns over 100 bars (FIXED pattern) | 2 | 2 | 1 | 1, with 5 velocity levels |
| Sweep: distinct bar patterns (FIXED pattern) | 2 | 1 | 1 | 1 |

Both engine voicings were allowed by the brief. Haiku used `shell` unexamined; Opus and Fable each printed what it plays, saw it leap above the melody, and rejected it. That is the same FIXED option producing different results through checking, not through freedom.

### Palette and Mix

| | Haiku | Sonnet | Opus | Fable |
|---|---|---|---|---|
| Sound auditions in SOUND (journal) | none; the whole form was rendered at iteration 2 | one A/B of sax breath, no measurable difference | three piano voicing variants | three variants each of sax, bass and piano |
| Instrument tone parameters changed from default | none | none | none | sax, bass, piano, ride |
| Spaces | default reverb plus a hall | room plus a ducked hall | room plus a ducked plate, drum bus | room plus a ducked plate, drum bus |
| Track gains moved from the start | bass +3 | sax -3, bass +1.5 | sax -3, piano +2.5, bass +2, tap -3 | sax -1, ride +2 |
| Master: LUFS / dBTP / LRA / limiter max | -14.0 / -1.09 / 6.8 / 2.5 dB | -14.0 / -1.09 / 5.8 / 2.6 dB | -14.1 / -1.09 / 6.5 / 2.7 dB | -14.1 / -1.09 / 5.2 / 3.8 dB |
| Largest master EQ move | -5.1 dB at 2 kHz | -6.2 dB at 1.6 kHz | -4.9 dB at 5 kHz | -8.7 dB at 12.5 kHz |
| Master EQ at its +4 dB limit at 31.5 Hz | yes | yes | yes | yes |

- The four masters are the same to a tenth of a dB in loudness and true peak. Master had no free decision and none was missed.
- The 31.5 Hz limit is not an agent's fault: the fixed combo has nothing below the bass's E1 (41 Hz). All four noted it and none chased it.
- Honest counter-example: the best-ranked track has the largest master EQ cut (12.5 kHz, -8.7 dB), whose source its agent did not trace (entry 37). More care in the mix did not mean a flatter premaster there.

### Form (the plans)

Form was about 90% fixed, so the free part was the surprise plan and the seams (journal):
- Haiku (entry 8) and Sonnet (entry 6) each name two surprises, and both are FIXED items restated: the break, and the return from the valley.
- Opus (entry 8) names the same two and adds a taught flaw of its own (a fall that refuses to land, resolved in the tag) and a rule of its own: no engine transition devices, every seam played by the band.
- Fable (entry 10) builds its own idea onto each fixed item: the horn never plays beat 1 until the downbeat after the break; the tag answers the cadence with D instead of B♭.

The weaker runs used the fixed form as their whole plan. The stronger runs used it as material.

## 5. Where the audible differences plausibly come from

Inference throughout: the owner ranked whole tracks, and no component was auditioned alone.

1. **Not from Brief, Harmony, Form, the instrument list or Master.** They are identical or near identical across the runs.
2. **Most plausibly from the lead** (Melody's rhythm and Performance): sounding share 0.95 → about 0.75 → about 0.73 → about 0.69 in the head, velocities per section 1 → 5-11 → 1-13 → 5-13, and the solo's shape (its B stands over the next loudest 8 bars by 0.1, 0.6, 1.2 and 1.0 LU). This is the step V2 already names as the place where most of the "lifeless" risk sits.
3. **Then from the band under it** (Parts and the free part of Groove): comping variety 15 → 19 → 39 → 48, silent comping bars, ride patterns 4 → 2 → 8 → 17, bass articulation.
4. **Then from sound shaping inside a fixed palette**: only Fable changed the instruments' own tone parameters. One run cannot separate this from the model.
5. **And from verification**, which is not freedom at all: printing what a voicing plays, measuring the fixed order on the master, tracing a 7.2 dB limiter warning to one piano hit and fixing the hit (Fable, entry 35). Iterations rose with rank except for Sonnet, which did the fewest and stopped three stages short.

What this cannot separate: whether the difference the owner heard between any two neighbours is mostly item 2, 3, 4 or 5. Opus and Sonnet differ little on the lead's numbers and a lot on the band's; Opus and Fable differ on both less than Haiku and Sonnet do.

## 6. Did the fixed parts cost life, or help?

**Helped (measured or journal, in all four):**
- Every track has an arc: a valley, a peak after it, a solo that tops in its bridge. The weakest run got that arc from the brief, at about a thirteenth of the strongest run's token cost (run table).
- The break gave every run a working surprise without designing one.
- The static guard removed the "brushes read as static" fault of sessions 022 and 023: no phone check in the journals reads the brushes as hiss (Sonnet's one hiss note is its ending cymbal, entry 10).
- The fixed changes and the fixed ending note handed three runs their tune's idea.
- Rule-type bounds on the melody and the bass (range, run length, root on the change) were met by all four on the first or second render and are not blamed for anything in any journal.

**Cost (measured):**
- *Literal patterns "throughout".* The hat foot and the sweep are one bar pattern for 100 bars in every run, because the brief wrote them as patterns. These are the static parts of the tracks, and they are static by instruction. Fable used the one freedom left there (hat velocities, tap dynamics).
- *Fixed pans within 0.35 of centre* gave every run a narrow mix (side minus mid -16.7 to -17.8 LU).
- *Guard filters* left the brush sections about 5 dB under the target curve at 8-12.5 kHz in the runs that measured it (journal: Sonnet 10, Opus 29, Fable 34). That is the guard's price, accepted on purpose.

**Cost through the checks (journal, with the measured consequences):**

| Check | What the brief fixed that triggers it | Haiku | Sonnet | Opus | Fable |
|---|---|---|---|---|---|
| "two songs", share of later cells heard before bar 37 (flag under 58%) | two-feel bass in the head's A sections, walking from the solo on: the walking line is about half of all later cells | 54% → 61%, by making the solo's last A the head read in quarters (entry 15) | 37%, left flagged and justified (entry 7) | 26% → 60%, partly by walking the head's A3, a FIXED item (entry 12) | 45% → 62%, by rebuilding the walk from shapes already heard, inside the rules (entry 23) |
| event drought (flag over 32 bars) | hat and tap fixed on 2 and 4, feathered kick, at most one fill per 8 bars, none in the piano solo | 41 bars, open after six renders aimed at the meter (entries 16-21) | cleared at 27-28 bars with one piano answer (entry 8) | no flag | 33 bars, flagged; shown to turn on 5.95 against a 6.0 dB threshold (entries 24, 26, 31) |
| "section almost identical" | one rhythm for six bars of every A | chased for five renders (entries 9-13) | one move, then justified | two moves | not chased |
| section lengths in fours | the 2-bar break | - | - | - | reported, FIXED kept |

Counting journal entries whose stated reason is a flag and not something heard: about 13 of 27 for Haiku, 8 of 22 for Sonnet, 6 of 31 for Opus, 4 of 37 for Fable (this analysis's reading). The weaker the run, the more of its room went to meters that its own fixed items had set off. The strongest run wrote two small tools to read the checks' internals and concluded "do not steer by it" (entry 26).

So the lifeless risk in these runs did not come from the amount fixed. It came from three places: free decisions left at defaults, fixed items written as bar-level content, and hard checks that contradicted a fixed item with no exemption.

## 7. The first rule-room values

**What a value means.** For each step, "fixed N%" is the largest share of the step's own decisions (what its layer holds) that the shared doc and a genre config together should settle in advance through `[tool]` and `[judge]` rules. The rest is `[guide]` and belongs to the step agent. It is an estimate counted decision by decision, as in section 3, in steps of 25. No tool computes it. Decisions locked by earlier steps (the chart a melody is written on) are not part of a step's share: they are its givens.

**Four rules of room that hold for every step** (each from sections 2 and 6):
1. **Fix bounds, not bars.** A hard rule fixes a range, a cap, an order, a placement or a margin. It does not write a pattern "throughout" unless the velocities and the bar-to-bar variation stay free. Evidence: the static hat and sweep in 4 of 4 runs.
2. **A hard rule says what is measured.** Evidence: "±3 dB" was read two ways, and "pattern" against "fill" as well; 3 of the 4 bends are of this kind.
3. **A given that sets off a check carries its exemption.** When the brief, the genre config or a lock makes a `[tool]` check fire by construction, the same config marks the check off or `warn` for that case. Evidence: "two songs" in 4 of 4 first full renders; one FIXED item bent, and a third to a half of the two weaker runs' iterations spent on flags of this kind.
4. **Floors go where a run fell through.** The measurable faults of the weakest run (a lead that never rests, one velocity per section, a solo line on every beat) are worth `[tool]` floors, because the stronger runs pass them at no cost. Everything above the floor stays `[guide]`.

**Values per step.** "Control" is the fixed share the experiment ran the step at (section 3). Evidence strength: **tested** (the control ran the step near this share and the result is measured), **inferred** (the value moves away from the control's share, for a stated reason), **hand-tuned** (024-027 say nothing usable).

| Step | First value: fixed / free | Control | Evidence | Why |
|---|---|---|---|---|
| Brief | 75 / 25 | 100 | hand-tuned | Fully fixed in the control, so nothing is known about a free Brief. The step transcribes the prompt and the genre's ranges; the free quarter is the wording of the feeling, the references and the tempo and key proposals. |
| Palette | 75 / 25 | 90 | inferred | The pool, the roles and hard caps of the static-guard kind are fixed: the guard cured a known fault in 4 of 4. The control left so little that only one run shaped its sounds; the value leaves the choice inside the pool and all tone parameters free. |
| Harmony | 50 / 50 | 100 | hand-tuned | A given chart was held exactly by 4 of 4, so locking the chart downstream is safe. How a model writes changes when free was not tested. |
| Melody | 25 / 75 | bounds only | tested | Bounds (range, run and phrase-gap limits, peak placement, the repetition scheme) were held by 4 of 4 and cost nothing. The line itself was free and carries the largest measured differences. Never fix content, except a given tune. |
| Groove | 50 / 50 | 75 | inferred | Fixed: the feel (swing, placement), who keeps time in which section, the fill cap. Loosened from the control because its literal patterns are the static parts of all four tracks, and the free quarter (ride, fills, velocities) is where variety followed the ranking. |
| Form | 75 / 25 | 90 | tested for the high share; inferred for the free quarter | A fixed section plan and loudness order gave every run its arc and was held by 4 of 4. The free quarter (surprise, seams, through-line) is where the stronger runs added their own ideas. The two form checks that collided with givens need rule 3. |
| Parts | 50 / 50 | 70 | tested as bounds | Bounds held (range, root on the change, never on the lead, never four beats). Notes, rhythms and voicings stay free: comping variety and bass detail rise with the ranking. |
| Performance | 25 / 75 | 30 | tested | Floors only: shaped dynamics, breath and rests, repeats that are not copies, the peak's place. The measured differences are largest here, and the weakest run fails exactly these floors. |
| Detail | 25 / 75 | little | hand-tuned | The jazz workflow skips the step, and no run used an engine device. One indirect point: moves made to satisfy the event meter (Haiku, entries 16-21) produced no gain their own agent could measure. |
| Mix | 50 / 50 | 50 | tested | Fixed: targets, the lead's margin, a level budget, locked dynamics. Free: balance inside the budget, space, EQ. 4 of 4 clean masters. The fixed pans narrowed every mix, so pans stay free; the level budget must name what it measures (rule 2). |
| Holistic pass | 100 / 0 on scope; the fixes themselves are free | no such stage | hand-tuned | Indirect: the MASTER agents made 1, 1, 0 and 3 corrective changes in other layers, which fits "zero to three changes". Nothing else is known. |
| Master | 100 / 0 | 100 | tested | 4 of 4 landed within 0.1 LU and 0.01 dB of each other with no warning. The only acts that mattered were checks (the section span on the master, the limiter's cause), and those are `[tool]`. |
| Song (Harmony + Melody) | its two steps' values | harmony fixed, melody free | hand-tuned for the merge | The control is the case "chart given, write the tune": 3 of 4 runs found the tune's idea in the chart, which supports writing the two together. The merge adds no room of its own. |
| Loop (Palette + Groove + hook) | its steps' values | not a loop-first genre | hand-tuned | Nothing in 024-027 bears on it. One observation, confounded with the model: the run that skipped the core loop and rendered the whole form at iteration 2 ranked last. |

**Reading the table against the control.** The control's overall 75/25 was not uniform: it was near 100% in five steps and near 30% in Performance. The first values keep that shape (high where a genre's facts live: palette pool, form plan, master target; low where the playing lives: melody, performance) and loosen two steps the control showed to be over-fixed (Groove, Palette).

**What a genre config does with a value.** It states its own value for the step. A value above the shared one needs a reason line, as an override does: a given tune fixes Melody at 100% (caroling, joc), a machine genre may fix Groove's grid at 75%. A value below needs none.

## 8. What this means for checks and configs (for the build)

Each line is a consequence of a measured case above; none is implemented by this document.
- `coherence.two_songs` (form.general.R5): in head-solo-head forms where the bass changes role, start at `warn` in `jazz_swing_combo`, or count the walking bass apart. It fired in 4 of 4.
- `events.drought_bars` (form.general.R6, detail.general.R4): keep off or `warn` in `jazz_swing_combo`. In an improvised chorus nothing loops, so the detector reads one long change; its verdict flipped on a tenth of a dB (Fable, entries 26 and 31).
- form.general.R1 (lengths in the phrase unit): the 30 + 2 break is the `irregular` case the rule already allows; the jazz form config should mark breaks so.
- master.general.R4 (no EQ band at its limit): the 31.5 Hz band was at its limit in 4 of 4 because the target asks for sub an acoustic combo does not have. The target or the band's limit needs a genre setting, or every jazz master fails.
- master.general.R6 and mix.general.R9 (the form survives): real. The master changed the valley-to-peak span by up to 1.3 LU, and tonal EQ, not the limiter, did it (Fable, entry 36).
- master.general.R10 (clean tail): the release master carried no end fade until one agent added it by hand (Fable, entry 37). An engine matter.
- performance.general.R1 and R4, melody.general.R5, groove.general.R4: the floors rule 4 asks for exist. Haiku's final version would fail them; calibrate their thresholds on these four sessions first.
- A level budget, where a genre or brief sets one, is checked on track gain plus section automation, and says so.
- mix.general.R11 (width): the control's fixed pans would sit at the narrow edge; a config that fixes pans must set the width range to match (rule 3).

## 9. Limits

- **n = 1 per model.** Another run of the same model on the same brief could land elsewhere. No variance is known.
- **No blind test of components.** The owner ranked four whole tracks. Which measured difference they heard is inference in every case.
- **One ratio.** The fixed share was not varied, so no value here is an optimum. "Tested" means only: the control ran the step near this share, and this is what happened.
- **One genre, one form.** Jazz with a given chart. Loop-first and score-first genres, and steps the control fixed completely (Brief, Harmony, most of Form and Palette), are covered by hand-tuned values.
- **v1 workflow.** One agent per stage held the whole track and judged its own flags. In v2 a step agent sees less and a reviewer sees its output, so the same room may behave differently. Run 2 of the control (after v2) is the place to revise these values.
- **Model and care are confounded.** Higher-ranked runs also did more iterations and more checking. A floor or a check may buy some of that back for a weaker model; this run cannot say how much.
- **The measures are this analysis's own.** Sounding share, distinct rhythms and velocity counts are proxies chosen after seeing the journals, not validated against any listener.
- **No human ear checked any single claim.** Every journal says so of itself; so does this file.
