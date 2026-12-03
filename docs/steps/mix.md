# Step 10: Mix

Balance, space, EQ, dynamics. The mix makes every part that was written audible in its place, on every playback system, and hands the master a premaster that needs little done to it.

Conventions: [README.md](README.md).

## What the step owns

- **Writes:** the `mix` layer: track and bus gains, pans and widths, EQ, compression and saturation per track and bus, sends and returns (reverbs, delays and their filters and ducking), sidechain and dynamic EQ routing. Static values only: section automation (level, filter and send rides, throws) is Detail's (`auto` belongs to the detail layer); Mix builds the returns those rides feed, such as a tempo-synced throw delay.
- **Reads:** everything; the genre's EQ map and target curve; the performance ledger (dynamics to keep) and the detail ledger (silences to keep).
- **Does not:** change notes, voicings, octaves, sounds or the form. Those fix most mix problems, so the mix **queues** them: Mix to Parts and Mix to Palette are the commonest real loop-backs [R S2]. It does not master: no loudness target, no limiter on the mix bus.

## How to work

**The order of remedies.** When two things fight, the fixes in order of quality are: change the arrangement (not yours: queue it); balance; pan; EQ; carve in time; and last, compress [R S10]. In a listening test of masking fixes, listeners preferred the ones that panned the two tracks apart over EQ alone; panning does nothing in mono, so both are needed [R S10, S15]. Numbers find the candidates, ears confirm: objective masking measures are poorly suited to *perceived* masking in music [R S10, S14], and the reviewer and the checker cannot hear. So this step works toward measurable floors and leaves the last word to the owner's ear.

1. **Set the balance first, in order of importance.** Build the mix from the most important element down, and cut each new track where it masks the earlier ones; cuts get firmer as tracks get less important [R S10, S12]. State the hierarchy (in most genres: lead, then the rhythm foundation, then harmony, then decoration; the genre config gives its own).
2. **Low end before anything else.** Low frequencies use most of a mix's headroom [R S10, S12]. Decide who owns the sub and the bass band; keep kick and bass apart by tuning, register and time (ducking, or better a dynamic EQ cut keyed from the kick at its tune) rather than by a static notch [R S4]. High-pass what does not need lows. Keep the low end in the centre [R S33].
3. **Mix toward the genre's target regions by building them**, not by EQ at the end. If the top octave is empty, a brighter master cannot fill it: the master may boost the top by at most 2 dB [R S16]. If a role is empty, queue Parts or Palette.
4. **Place things in space.** Distance is the ratio of direct to reverberant sound; pre-delay keeps a source in front of its reverb; a short ambience glues, long tails decorate [R S83]. Treat effects as sources: filter the returns (high-pass and low-pass) and duck them under what feeds them [R S10]. Acoustic genres want one believable room [R S58]. Every genre wants the band in one shared space, with the lead in front of it by level and pre-delay, not in a room of its own (mix.general.R27, R28) [R S12, S42, S44].
5. **Width above the low mids, a solid centre.** Main layer centred, support wide; clear the centre of supporting stereo sources and leave their sides [R S9].
6. **Dynamics with a purpose.** Glue a stack or a bus so it reads as one instrument (around 2:1, 2-4 dB) [R S9]. Compress to control or to shape a transient, not by default: stacks plus heavy multiband compression flattened the transients in one remix [R S4]. Keep what Performance shaped.
7. **Where not to carve.** In orchestral and acoustic ensemble music, EQ is gentle and broad, and balance comes from orchestration; giving each instrument its own slot "breaks up the natural blend" [R S10].
8. **Check the translations:** mono, the phone view, quiet sections, the loudest section against the target, each stack summed. Measure unclipped per-track peaks: solo renders that clip hide the real crest problem [R S3].

## Rules

- **mix.general.R1** [tool] The premaster's spectrum lies near the genre target before mastering: in each region the deviation from the target curve (laid over the mix at its level around 1 kHz) is inside the limit, so the master's EQ will not run to its limits; a trial master of the premaster with the release's settings puts no EQ band at its limit, keeps the limiter within the master's limit and passes the phone check (the master step's own thresholds). *Checks:* `spectrum.target_dev`, `mix.trial_master`. *Source:* [R S33, S34]; the default mix limit of ±4 dB per region, and no deficit over 2 dB above 5 kHz, follows from those and is otherwise hand-tuned.
- **mix.general.R2** [tool] Nothing important is buried: the lead's masked share in each section it plays is at or below the genre's maximum, and no stem is more than 90% masked anywhere it plays. *Check:* `clarity.masked_share`. *Source:* [R S10, S13]; the lead default of 35% is hand-tuned.
- **mix.general.R3** [tool] The low mids are not a crowd, and no core role is empty in a peak section. *Checks:* `clarity.lowmid_crowd`, `clarity.role_empty`. *Source:* [R S10].
- **mix.general.R4** [tool] The low end is mono: below the genre's mono point (default 120 Hz) the left-right correlation is at or above the threshold. *Check:* `mix.low_end_mono`. *Source:* [R S33]; the 0.9 correlation default is hand-tuned.
- **mix.general.R5** [tool] The mix survives mono: folded to mono, the integrated loudness falls by no more than the limit, and the lead's level relative to the rest changes by no more than the limit. *Check:* `mix.mono_fold`. *Source:* [R S10, S11]; defaults (3 LU; 2 dB) are hand-tuned.
- **mix.general.R6** [tool] Headroom is kept and nothing clips: no track, bus or return exceeds 0 dBFS (measured unclipped), and the premaster's true peak is at or below the limit. *Check:* `mix.headroom`. *Source:* [R S3]; the -1 dBTP premaster default is hand-tuned (the master solves its own input drive).
- **mix.general.R7** [tool] The lead sits where the genre puts it: the lead stem's loudness against the sum of the rest, in the sections it plays, lies in the genre's range. *Check:* `mix.lead_level`. *Source:* [R S16, S83]; ranges for instrumental leads are the genre's and start hand-tuned; a range set for the earlier reading (unweighted stem RMS, the lead against every other stem) is converted by the difference between the two readings measured on the same renders and marked "converted from hand-tuned" (the measurements are in the genre's checks.json note).
- **mix.general.R8** [tool] The top end holds on a phone and nothing rings. *Checks:* `phone.top_end`, `ring.tone`. *Source:* [R S3, S23].
- **mix.general.R9** [tool] The mix keeps the form's dynamics: each section's loudness relative to the track stays within the limit of what the arrangement render had before mixing, unless the ledger names the section. *Check:* `mix.section_contour`. *Source:* [R S31]; the 1.5 LU default is hand-tuned from that.
- **mix.general.R10** [tool] Returns are filtered: every reverb and delay return has a high-pass at or above the genre's minimum and a low-pass. *Check:* `mix.returns_filtered`. *Source:* [R S10, S83]; the 150 Hz default is from those sources.
- **mix.general.R11** [tool] Stereo width lies in the genre's range (side minus mid loudness). *Check:* `mix.width`. *Source:* [R S35]; ranges per genre, hand-tuned where unmeasured.
- **mix.general.R12** [tool] Transients survive: per-region crest of the mix in the peak section is at or above the genre's minimum. *Check:* `clarity.crest`. *Source:* [R S4, S10]; minimums per genre, hand-tuned.
- **mix.general.R13** [tool] No extreme static EQ: no single EQ band on a track cuts or boosts by more than the limit. Larger moves are a sign the fix belongs elsewhere. *Check:* `mix.eq_extreme`. *Source:* [R S4]; the 6 dB default is hand-tuned; warn.
- **mix.general.R14** [judge] Arrangement problems are sent back, not mixed over: for every stem the checks show as masked beyond the limit, every empty role and every `mix.eq_extreme` warning, the ledger records a mix move that removed it, a queued request to Parts, Palette or Groove, or a stated reason to leave it. *Source:* [R S10, S2].
- **mix.general.R15** [judge] The balance follows a stated hierarchy: the ledger lists the order of importance of the main elements, and the measured stem loudness in the peak section does not contradict it (an element ranked lower is not louder than one ranked two places higher), except where the genre config says the foundation leads. *Source:* [R S10, S12].
- **mix.general.R16** [judge] The space has a concept: the ledger states it in one or two lines (how many spaces, which sources are near and which far), and the sends and returns agree with it: the lead is not wetter than the sources stated as further away, unless the brief asks for distance. *Source:* [R S83].
- **mix.general.R17** [judge] The mix keeps what earlier steps locked: the lead's dynamic span from Performance is not flattened by compression beyond what the genre config allows, and the silences and stops Detail locked are not filled by tails. *Source:* [R S1, S3].
- **mix.general.R18** [guide] Cut before boosting; a smaller boost on the primary sound with a smaller cut on the secondary one. "There are no specific frequencies that will always work." *Source:* [R S10, S11, S12].
- **mix.general.R19** [guide] Carve in time as well as in frequency: ducking from the kick, better a dynamic EQ keyed from the competing source. *Source:* [R S10].
- **mix.general.R20** [guide] Fix low end by tuning, not EQ; undo carving in steps (halve before removing). *Source:* [R S4].
- **mix.general.R21** [guide] EQ a stack summed, not each layer in solo; glue it on a bus. *Source:* [R S9].
- **mix.general.R22** [guide] A move that measures as nothing comes out again. *Source:* [R S4].
- **mix.general.R23** [guide] In acoustic genres leave the 150-400 Hz body to the arrangement and keep EQ broad and gentle. *Source:* [R S10, S4].
- **mix.general.R24** [guide] Shape noise sources in the mix (lower, low-passed), not in the master: the master cannot turn down one noise in one section. *Source:* [R S3].
- **mix.general.R25** [guide] Aggression without volume: keep the harder tone, pull the level back to the clean sound's. *Source:* [R S3].
- **mix.general.R26** [tool] The seams Form prepared are still prepared in the mixed render: no section boundary is a broad, unprepared swap unless the section is declared `"seam": "cut"`. Steps after Form (Parts, Performance, Detail, the mix's own levels) can break a seam, and a genre that skips Detail would otherwise not hear it again before the holistic pass, where the layers that fix it are locked; a fail is fixed by a mix move (a level or send into the boundary) or queued to the step that owns the content (mix.general.R14). *Check:* `seams.unprepared_swap`. *Source:* [R S22, S6].
- **mix.general.R27** [tool] Front and back are set by level first: the lead (the top of the hierarchy) sits over the drums by at least the genre's margin in every section it plays, read as K-weighted gated loudness of the lead against the drums (their drum-only bus where there is one, so its compression and saturation count). Level is the strongest single distance cue: a source loses about 6 dB per doubling of distance, and listeners judge distance more accurately from level alone than from the direct-to-reverberant ratio alone [R S43]. This is a different number from mix.general.R7 (the lead against everything else); both can hold at once, since in 64 student mixes of 8 songs the lead vocal sat about 0.8 LU over the rest and about 6.4 LU over the drums' sum [R S41]. A fail is fixed by the drums' bus level or its glue, then the lead (inside R7's range), not by EQ. The base sets no margin (skip); a genre sets `min_lu`. *Check:* `mix.front_back`. *Source:* [R S41, S43, S5].
- **mix.general.R28** [tool] The band plays in one space: the reverb returns together sit -20 to -9 LU under the dry mix (relative reverb loudness, RRL), at least 60% of the band's power (bass roles exempt) feeds one common reverb, and where the genre asks it, the lead feeds that reverb too (a small send; its place in front comes from level and pre-delay, not from a room of its own). Sources with no shared ambience, or each in a reverb of its own, read as recorded in different rooms; a shared send "reconnects tracks that have no inherent connection" [R S12]. Delays are not counted as spaces. This is the band's space; the lead's own wet-to-dry is `mix.wet_dry` (the genre's R on it, mix.general.R16). *Check:* `mix.shared_space`. *Source:* [R S42, S12, S44, S5]; the 60% share is hand-tuned.
- **mix.general.R29** [tool] No stage folds audibly: every nonlinear stage (the `drive` and `sat` fx, the guitar and bass amps' waveshapers), run on its real input in the loudest section as the engine runs it (oversampled since 2026-12-01, MANUAL "Oversampled distortion"), aliases at most -10 dB as an A-weighted noise-to-mask ratio (ANMR) against the same stage oversampled 32x. Aliasing puts inharmonic tones under the notes, heard as beating and a "broken" or out-of-tune top, and it grows with the drive and with the level and brightness of what goes in (a high shelf before a drive feeds it). A fail is fixed by less input level or a darker input (move the brightness after the stage), or queued to Palette (palette.general.R19); a fail on an oversampled stage is an engineering request (a higher factor for that stage in engine/oversample.py). An EQ that sounds "broken" is checked here before the EQ itself is blamed. *Check:* `mix.aliasing`. *Source:* [R S45, S5]; the 75 dB SPL listening level is hand-tuned.
- **mix.general.R30** [judge] The depth plan is written and the moves follow it: the ledger names the sources in front and those behind, and for every source behind gives the moves that put it there (level, more shared-room send relative to dry, pre-delay, high-frequency cut), with the `mix.front_back` and `mix.shared_space` figures; every warning from `mix.front_back`, `mix.shared_space` or `mix.aliasing` has a mix move that removed it, a queued request (Palette for a stage that aliases), or a stated reason. *Source:* [R S43, S44].
- **mix.general.R31** [guide] In a ported track the v1 mix and master are not targets: none of their levels, pans, effects or loudness is copied or matched; the mix is made for the new palette from the genre's own rules and checks. The v1 render, if anyone has it, is a reminder of the theme, not a reference to A/B against. *Source:* [R S84].
- **mix.general.R32** [guide] Before the ledger names what a corrective device does (a clip, a gate, a limiter or a narrow cut put on a track for one event), measure the stem with and without it over the whole track: how many notes it acts on, by how much, and what it changes in each band; write those counts down. A device set for one peak that reaches most of the notes is a tone decision and is named as one. *Source:* retro of session 030-anyway, P1 [R: docs/v2/retros.md].
- **mix.general.R33** [tool] The mix keeps the events Form and Detail built: a stop or a dip that Form or Detail counted as a highlight is still one after the mix's levels (raising the parts that play through a kit-only stop fills it), so the droughts hold as at Detail; where a genre runs `detail.dropout_depth`, its declared drop-outs stay as deep. *Checks:* `events.highlight_drought`, `events.drought_bars` (and the genre's `detail.dropout_depth`). *Source:* [R S23] (as detail.general.R4); retro of session 031-crawl-out, G17 [R: docs/v2/retros.md].

## Rule room

**Fixed 50% / free 50%.** First value; evidence: tested.

The fixed share is the genre target, the lead's margin, headroom, locked dynamics and any level budget a brief sets. Free: the balance inside the budget, the space, EQ and bus choices, and pans unless the genre fixes a stage layout.

The control ran this step at about 50%: 4 of 4 clean masters. Two findings shape the value. Its fixed pans narrowed every mix (side minus mid -16.7 to -17.8 LU). And its "within ±3 dB" budget was read two ways, with two runs exceeding it through section automation: a level budget must say that it counts track gain plus automation. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Mixing over an arrangement problem**: a 9 dB notch where a part should move an octave.
- **Carving sounds to fit a wrong target** (a kick notched at its own fundamental to match a borrowed curve).
- **A lead wetter than its band.**
- **Every source in a space of its own**, or almost none shared: a band that sounds recorded in different rooms [R S5].
- **The drums level with the lead**, competing with it instead of standing behind it [R S5].
- **A bright input into a drive or amp**, folding back as inharmonic tones that sound like broken EQ [R S5].
- **Everything compressed**, the performance's dynamics gone.
- **Separation that exists only in stereo.**
- **A premaster the master has to rescue**: EQ at its limits, the top octave empty.
- **Tails filling the silences.**
- **Levels assumed, not measured**: read the per-stem levels after the first full render; a motor part can be missing from the audio and a soloist the loudest thing in the peak [R S3].
- **Gain on a track that feeds a clipped bus**: it barely moves the bus (+3 dB on four tracks moved the drop's bands by 0.3-0.5 dB); put the gain at the end of the bus chain [R S3].
- **EQ on a band no instrument owns**: check which instrument owns a band before equalising it; an empty band is a casting question for Palette or Parts [R S3].
- **A static notch where the kick and bass collide**: key the bass's (or 808's) ducking from every kick track with a dynamic EQ at the kick's tune, -6 to -8 dB, cutting only when they collide; a shorter kick tail under the bass also helps [R S4].
- **A low end checked only on the master**: read 31 Hz and 40 Hz in the stems before the first trial master (a kick with nothing under 50 Hz, a bass spilling into 40 Hz), and fix it by tuning before notching [R S3].
- **The clarity check read as a stereo picture**: it sums to mono and reads stems before buses, so hard-panned parts count as masked and bus processing has to be measured on the mix [R S4].
- **Carving an acoustic ensemble as if it were a synth stack.**

## Ledger block

- **Decisions:** the hierarchy; the low-end plan (who owns what, how kick and bass share); the space concept; the bus structure; notable moves with their measured effect.
- **Locked:** the premaster version handed to the master; the lead's level range.
- **Open items:** masks and empty roles sent back or left, with reasons; anything the owner's ear must settle.
- **Render and readout:** premaster version; spectrum deviation per region; masked share of the lead and worst stem; mono fold loss; low-end correlation; width; phone result; section loudness table.

## Views (V2 6.1, "Mix")

- **Spectrum against the genre target** (per region, premaster).
- **Masking:** the clarity table and stack view per peak section.
- **Stereo:** width and low-end correlation; the mono fold-down numbers.
- A spectrogram where a number needs explaining (V2: spectrograms mostly belong to mix and master).

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | existing spectrum-against-target (as in the master report), run on the premaster: deviation per region with the curve laid at the mix's 1 kHz level | within ±4 dB per region; no deficit over 2 dB above 5 kHz; warn | derived from the master's limits; hand-tuned | R1 |
| `mix.trial_master` | the genre's master chain run on the premaster (`engine/master.py --trial`, the release's genre, strand and overrides; closed EQ loop capped at one run): EQ bands at their limit, the limiter's largest gain reduction, the phone check of its output | `master.eq_at_limit`, `master.limiter_gr` and `phone.top_end` (at the master) as the genre sets them, with their severities (an EQ band at its limit fails; limiter over the limit warns where the master check warns; a phone note, such as the loudest-hiss moment over 6 dB after the master's top boost, fails) | [R S34] | R1 |
| `clarity.masked_share` | existing `listen --clarity` | lead at most 35% (warn); any stem over 90% (error) | [R S10, S13]; lead value hand-tuned | R2 |
| `clarity.lowmid_crowd` | existing clarity warning | more than 4 sources within 10 dB at 150-400 Hz; warn | [R S10] | R3 |
| `clarity.role_empty` | existing clarity warning | a core role empty in a peak section (the sections at the form's highest declared energy where three or more declare one; else within 3 dB of the loudest); where `form.marks.sections` gives the section to a soloist (`soloist`, or `lead` naming `comp`, `bass` or a track), the soloist fills the lead role, and only it does | [R S10] | R3 |
| `mix.low_end_mono` | left-right correlation of the premaster below the mono point (the master report's low-end correlation, run earlier) | at least 0.9 below 120 Hz; error | [R S33]; value hand-tuned | R4 |
| `mix.mono_fold` | integrated loudness stereo minus mono; lead-against-rest level in stereo and mono | at most 3 LU; at most 2 dB; warn | hand-tuned | R5 |
| `mix.headroom` | unclipped peak per track, bus and return; premaster true peak | under 0 dBFS; at most -1 dBTP; error | [R S3]; value hand-tuned | R6 |
| `mix.lead_level` | lead stem loudness minus the loudness of the rest of the mix, per section: BS.1770 gated loudness (LU) of the render's K-weighted envelopes (`k_rms`; the rest is every track on no bus, every top-level bus less the lead, every return; a render without `k_rms` falls back to unweighted stem RMS and says so). `range_by_kind` {kind: range} by the section's form kind, `range_db` for kinds it does not name; with `range_for: "voice"` only when the lead is a voice; where a genre sets `comp_range_db`, also the lead minus the comper (stem RMS) (the chord tracks that are not the lead) in the sections where both sound and no soloist is declared | the genre's range; warn | [R S16]; per genre otherwise | R7 |
| `phone.top_end` | existing `listen --phone` | existing thresholds | [R S80] | R8 |
| `ring.tone` | existing `listen --ring` | existing thresholds | [R S23] | R8 |
| `seams.unprepared_swap` | existing `listen --seams` flag, re-run on the premaster (as at Form and Detail) | existing thresholds; error | [R S22] | R26 |
| `mix.section_contour` | per section: loudness relative to the track, premaster minus the pre-mix arrangement render: the latest render of the current pass with the mix layer empty whose sections, bars and play lists equal the current form's (Detail's auto may differ; an earlier pass's renders are another cast and never count); with none (a reopened pass, whose renders carry the earlier mix layer), a render of the current layers with the mix layer emptied, made by the check in memory and kept per project (the note names which) | within 1.5 LU; warn | [R S31]; hand-tuned | R9 |
| `mix.returns_filtered` | each return's high-pass and low-pass settings read from the mix layer | high-pass at least 150 Hz; a low-pass present; warn | [R S11] | R10 |
| `mix.width` | side minus mid integrated loudness of the premaster | the genre's range; warn | [R S33]; per genre | R11 |
| `clarity.crest` | existing clarity measure: per-region crest in the peak section | the genre's minimum; warn | [R S10]; per genre | R12 |
| `mix.eq_extreme` | largest static EQ gain or cut per band per track, read from the mix layer | at most 6 dB; warn | hand-tuned | R13 |
| `performance.loudness_span` | re-run on the premaster's lead stem: loudest minus quietest phrase (see [performance.md](performance.md)) | the genre's minimum; not less than half the span Performance recorded; warn (context for the reviewer) | hand-tuned | R17 |
| `mix.front_back` | per section the lead plays (a lead note starts in it: a tail ringing on from the section before is not judged): the lead's K-weighted gated loudness minus the drums' (their top drum-only bus where there is one, plus drum tracks on no such bus), from the render's `k_rms` | the genre's `min_lu` (base: none, skip); warn | [R S41, S43] | R27 |
| `mix.shared_space` | relative reverb loudness: mean of the reverb returns' minus the dry mix's loudness in 400 ms blocks [R S42]; the band's power share (bass roles exempt) in the most shared reverb; optionally whether the lead feeds it | RRL -20 to -9 LU; share at least 0.6; lead not required (genre `lead_in_common`); warn | [R S42, S12, S44]; share hand-tuned | R28 |
| `events.highlight_drought`, `events.drought_bars` | re-run on the mixed render (as at Form and Detail) | over 32; over 16; error | [R S23] | R33 |
| `mix.aliasing` | each `drive`, `sat` and guitar or bass amp stage, captured on its real input in a window render of the loudest section, run as the engine runs it (oversampled) and at 32x; the difference as an A-weighted noise-to-mask ratio (Terhardt threshold in quiet, 25 Bark bands, Schroeder spreading, offset 14.5 + z dB) | at most -10 dB; warn | [R S45]; listening level hand-tuned | R29 (and palette.general.R19) |
