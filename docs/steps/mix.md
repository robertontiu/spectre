# Step 10: Mix

Balance, space, EQ, dynamics. The mix makes every part that was written audible in its place, on every playback system, and hands the master a premaster that needs little done to it.

Conventions: [README.md](README.md). Background this doc condenses: [PRODUCTION.md](../PRODUCTION.md) 2; [CRAFT.md](../CRAFT.md) 8; [MASTERING.md](../MASTERING.md) "Principles"; for a voice, [voice/MIXING.md](../voice/MIXING.md) plugs in.

## What the step owns

- **Writes:** the `mix` layer: track and bus gains, pans and widths, EQ, compression and saturation per track and bus, sends and returns (reverbs, delays and their filters and ducking), sidechain and dynamic EQ routing. Static values only: section automation (level, filter and send rides, throws) is Detail's (`auto` belongs to the detail layer); Mix builds the returns those rides feed, such as a tempo-synced throw delay.
- **Reads:** everything; the genre's EQ map and target curve; the performance ledger (dynamics to keep) and the detail ledger (silences to keep).
- **Does not:** change notes, voicings, octaves, sounds or the form. Those fix most mix problems, so the mix **queues** them: Mix to Parts and Mix to Palette are the commonest real loop-backs ([producer-workflow.md](../v2/producer-workflow.md) 4). It does not master: no loudness target, no limiter on the mix bus.

## How to work

**The order of remedies.** When two things fight, the fixes in order of quality are: change the arrangement (not yours: queue it); balance; pan; EQ; carve in time; and last, compress [R: PRODUCTION.md 2, "How producers carve"]. In a listening test of masking fixes, listeners preferred the ones that panned the two tracks apart over EQ alone; panning does nothing in mono, so both are needed [R: PRODUCTION.md 2, Wakefield & Dewey 2015]. Numbers find the candidates, ears confirm: objective masking measures are poorly suited to *perceived* masking in music [R: PRODUCTION.md 2, Hafezi & Reiss 2015], and the reviewer and the checker cannot hear. So this step works toward measurable floors and leaves the last word to the owner's ear.

1. **Set the balance first, in order of importance.** Build the mix from the most important element down, and cut each new track where it masks the earlier ones; cuts get firmer as tracks get less important [R: PRODUCTION.md 2, Senior]. State the hierarchy (in most genres: lead, then the rhythm foundation, then harmony, then decoration; the genre config gives its own).
2. **Low end before anything else.** Low frequencies use most of a mix's headroom [R: PRODUCTION.md 2, Senior]. Decide who owns the sub and the bass band; keep kick and bass apart by tuning, register and time (ducking, or better a dynamic EQ cut keyed from the kick at its tune) rather than by a static notch [R: LESSONS.md, remix pass]. High-pass what does not need lows. Keep the low end in the centre [R: MASTERING.md "Principles"].
3. **Mix toward the genre's target regions by building them**, not by EQ at the end. If the top octave is empty, a brighter master cannot fill it: the master may boost the top by at most 2 dB [R: PRODUCTION.md 3, section 6]. If a role is empty, queue Parts or Palette.
4. **Place things in space.** Distance is the ratio of direct to reverberant sound; pre-delay keeps a source in front of its reverb; a short ambience glues, long tails decorate [R: voice/MIXING.md 1]. Treat effects as sources: filter the returns (high-pass and low-pass) and duck them under what feeds them [R: PRODUCTION.md 2, point 5]. Acoustic genres want one believable room [R: JAZZ.md "Mixing"].
5. **Width above the low mids, a solid centre.** Main layer centred, support wide; clear the centre of supporting stereo sources and leave their sides [R: PRODUCTION.md 1, 2].
6. **Dynamics with a purpose.** Glue a stack or a bus so it reads as one instrument (around 2:1, 2-4 dB) [R: PRODUCTION.md 1]. Compress to control or to shape a transient, not by default: stacks plus heavy multiband compression flattened the transients in one remix [R: LESSONS.md, remix pass, session 007]. Keep what Performance shaped.
7. **Where not to carve.** In orchestral and acoustic ensemble music, EQ is gentle and broad, and balance comes from orchestration; giving each instrument its own slot "breaks up the natural blend" [R: PRODUCTION.md 2, point 7].
8. **Check the translations:** mono, the phone view, quiet sections, the loudest section against the target, each stack summed. Measure unclipped per-track peaks: solo renders that clip hide the real crest problem [R: LESSONS.md session 007].

## Rules

- **mix.general.R1** [tool] The premaster's spectrum lies near the genre target before mastering: in each region the deviation from the target curve (laid over the mix at its level around 1 kHz) is inside the limit, so the master's EQ will not run to its limits; a trial master of the premaster with the release's settings puts no EQ band at its limit and keeps the limiter within the master's limit (the master step's own thresholds). *Checks:* `spectrum.target_dev`, `mix.trial_master`. *Source:* "fix in the mix when you can" [R: MASTERING.md]; the master's EQ limits are -8/+4 dB per band and +2 dB for top-end boosts [R: MASTERING.md "Implementation"]; the default mix limit of ±4 dB per region, and no deficit over 2 dB above 5 kHz, follows from those and is otherwise hand-tuned.
- **mix.general.R2** [tool] Nothing important is buried: the lead's masked share in each section it plays is at or below the genre's maximum, and no stem is more than 90% masked anywhere it plays. *Check:* `clarity.masked_share`. *Source:* PRODUCTION.md 2 (Aichinger et al. 2011: at 10% or less of solo loudness an instrument is not identified) [R]; the lead default of 35% is hand-tuned.
- **mix.general.R3** [tool] The low mids are not a crowd, and no core role is empty in a peak section. *Checks:* `clarity.lowmid_crowd`, `clarity.role_empty`. *Source:* PRODUCTION.md 2 and section 6 item 2 [R].
- **mix.general.R4** [tool] The low end is mono: below the genre's mono point (default 120 Hz) the left-right correlation is at or above the threshold. *Check:* `mix.low_end_mono`. *Source:* "keep everything below about 120-200 Hz mono" [R: MASTERING.md "Principles"]; the 0.9 correlation default is hand-tuned.
- **mix.general.R5** [tool] The mix survives mono: folded to mono, the integrated loudness falls by no more than the limit, and the lead's level relative to the rest changes by no more than the limit. *Check:* `mix.mono_fold`. *Source:* panning does nothing in mono, so separation must not depend on it alone [R: PRODUCTION.md 2, Houghton]; defaults (3 LU; 2 dB) are hand-tuned.
- **mix.general.R6** [tool] Headroom is kept and nothing clips: no track, bus or return exceeds 0 dBFS (measured unclipped), and the premaster's true peak is at or below the limit. *Check:* `mix.headroom`. *Source:* LESSONS.md session 007 [R]; the -1 dBTP premaster default is hand-tuned (the master solves its own input drive).
- **mix.general.R7** [tool] The lead sits where the genre puts it: the lead stem's loudness against the sum of the rest, in the sections it plays, lies in the genre's range. *Check:* `mix.lead_level`. *Source:* measured lead-vocal levels by genre (Gerdes & Siedenburg 2023) [R: PRODUCTION.md 3; voice/MIXING.md 1]; ranges for instrumental leads are the genre's and start hand-tuned. A range set for the earlier reading (unweighted stem RMS, the lead against every other stem) is converted by the difference between the two readings measured on the same renders of the genre, or of its nearest measured band, and marked "converted from hand-tuned" (2026-12-01; the measurements are in each genre's checks.json note).
- **mix.general.R8** [tool] The top end holds on a phone and nothing rings. *Checks:* `phone.top_end`, `ring.tone`. *Source:* LESSONS.md; PRODUCTION.md 4c (d) [R].
- **mix.general.R9** [tool] The mix keeps the form's dynamics: each section's loudness relative to the track stays within the limit of what the arrangement render had before mixing, unless the ledger names the section. *Check:* `mix.section_contour`. *Source:* "keep the dramaturgy measurable: section loudness contour within about 1 LU" [R: PRODUCTION.md section 6, remix rule 4]; the 1.5 LU default is hand-tuned from that.
- **mix.general.R10** [tool] Returns are filtered: every reverb and delay return has a high-pass at or above the genre's minimum and a low-pass. *Check:* `mix.returns_filtered`. *Source:* PRODUCTION.md 2, point 5; voice/MIXING.md 1 (roll reverbs off below about 150-200 Hz) [R]; the 150 Hz default is from those sources.
- **mix.general.R11** [tool] Stereo width lies in the genre's range (side minus mid loudness). *Check:* `mix.width`. *Source:* MASTERING.md "Stereo width" (2024 top-10 set: mean -8.5 LU, half between -10.9 and -6) [R]; ranges per genre, hand-tuned where unmeasured.
- **mix.general.R12** [tool] Transients survive: per-region crest of the mix in the peak section is at or above the genre's minimum. *Check:* `clarity.crest`. *Source:* PRODUCTION.md 2 (crest per region) and LESSONS.md remix pass (mid crest fell to 4.5 dB under stacked OTT) [R]; minimums per genre, hand-tuned.
- **mix.general.R13** [tool] No extreme static EQ: no single EQ band on a track cuts or boosts by more than the limit. Larger moves are a sign the fix belongs elsewhere. *Check:* `mix.eq_extreme`. *Source:* LESSONS.md, remix pass ("undo the old-curve carving first": notches of 5-11 dB at a kick's own fundamental caused most misses) [R]; the 6 dB default is hand-tuned; warn.
- **mix.general.R14** [judge] Arrangement problems are sent back, not mixed over: for every stem the checks show as masked beyond the limit, every empty role and every `mix.eq_extreme` warning, the ledger records a mix move that removed it, a queued request to Parts, Palette or Groove, or a stated reason to leave it. *Source:* PRODUCTION.md 2, point 1; producer-workflow.md 4 [R].
- **mix.general.R15** [judge] The balance follows a stated hierarchy: the ledger lists the order of importance of the main elements, and the measured stem loudness in the peak section does not contradict it (an element ranked lower is not louder than one ranked two places higher), except where the genre config says the foundation leads. *Source:* PRODUCTION.md 2 (Senior) [R].
- **mix.general.R16** [judge] The space has a concept: the ledger states it in one or two lines (how many spaces, which sources are near and which far), and the sends and returns agree with it: the lead is not wetter than the sources stated as further away, unless the brief asks for distance. *Source:* voice/MIXING.md 1 ("a voice far wetter than its band" was a recurring fault) [R].
- **mix.general.R17** [judge] The mix keeps what earlier steps locked: the lead's dynamic span from Performance is not flattened by compression beyond what the genre config allows, and the silences and stops Detail locked are not filled by tails. *Source:* V2 section 4 (locks) [R]; LESSONS.md session 007 (true silence before the release) [R].
- **mix.general.R18** [guide] Cut before boosting; a smaller boost on the primary sound with a smaller cut on the secondary one. "There are no specific frequencies that will always work." *Source:* PRODUCTION.md 2 (Houghton; Senior) [R].
- **mix.general.R19** [guide] Carve in time as well as in frequency: ducking from the kick, better a dynamic EQ keyed from the competing source. *Source:* PRODUCTION.md 2, point 4 [R].
- **mix.general.R20** [guide] Fix low end by tuning, not EQ; undo carving in steps (halve before removing). *Source:* LESSONS.md session 008 and remix pass [R].
- **mix.general.R21** [guide] EQ a stack summed, not each layer in solo; glue it on a bus. *Source:* PRODUCTION.md 1 [R].
- **mix.general.R22** [guide] A move that measures as nothing comes out again. *Source:* LESSONS.md, remix pass, session 012 [R].
- **mix.general.R23** [guide] In acoustic genres leave the 150-400 Hz body to the arrangement and keep EQ broad and gentle. *Source:* PRODUCTION.md 2, point 7; LESSONS.md remix pass [R].
- **mix.general.R24** [guide] Shape noise sources in the mix (lower, low-passed), not in the master: the master cannot turn down one noise in one section. *Source:* LESSONS.md [R].
- **mix.general.R25** [guide] Aggression without volume: keep the harder tone, pull the level back to the clean sound's. *Source:* LESSONS.md session 011 [R].
- **mix.general.R26** [tool] The seams Form prepared are still prepared in the mixed render: no section boundary is a broad, unprepared swap unless the section is declared `"seam": "cut"`. Steps after Form (Parts, Performance, Detail, the mix's own levels) can break a seam, and a genre that skips Detail would otherwise not hear it again before the holistic pass, where the layers that fix it are locked; a fail is fixed by a mix move (a level or send into the boundary) or queued to the step that owns the content (mix.general.R14). *Check:* `seams.unprepared_swap`. *Source:* PRODUCTION.md 4b [R]; the first v2 retro (session 028: a solo-into-valley seam at bar 69 surfaced only at the holistic pass) [R: docs/v2/retros.md].

## Rule room

**Fixed 50% / free 50%.** First value; evidence: tested.

The fixed share is the genre target, the lead's margin, headroom, locked dynamics and any level budget a brief sets. Free: the balance inside the budget, the space, EQ and bus choices, and pans unless the genre fixes a stage layout.

The control ran this step at about 50%: 4 of 4 clean masters. Two findings shape the value. Its fixed pans narrowed every mix (side minus mid -16.7 to -17.8 LU). And its "within ±3 dB" budget was read two ways, with two runs exceeding it through section automation: a level budget must say that it counts track gain plus automation. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Mixing over an arrangement problem**: a 9 dB notch where a part should move an octave.
- **Carving sounds to fit a wrong target** (v1's kick, cut to match a borrowed curve).
- **A lead wetter than its band.**
- **Everything compressed**, the performance's dynamics gone.
- **Separation that exists only in stereo.**
- **A premaster the master has to rescue**: EQ at its limits, the top octave empty.
- **Tails filling the silences.**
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
| `mix.trial_master` | the genre's master chain run on the premaster (`engine/master.py --trial`, the release's genre, strand and overrides; closed EQ loop capped at one run): EQ bands at their limit, the limiter's largest gain reduction | `master.eq_at_limit` and `master.limiter_gr` as the genre sets them, with their severities (an EQ band at its limit fails; limiter over the limit warns where the master check warns) | MASTERING.md "Trial master" (measured on 028) | R1 |
| `clarity.masked_share` | existing `listen --clarity` | lead at most 35% (warn); any stem over 90% (error) | Aichinger et al. via PRODUCTION.md; lead value hand-tuned | R2 |
| `clarity.lowmid_crowd` | existing clarity warning | more than 4 sources within 10 dB at 150-400 Hz; warn | PRODUCTION.md | R3 |
| `clarity.role_empty` | existing clarity warning | a core role empty in a peak section (the sections at the form's highest declared energy where three or more declare one; else within 3 dB of the loudest); where `form.marks.sections` gives the section to a soloist (`soloist`, or `lead` naming `comp`, `bass` or a track), the soloist fills the lead role, and only it does | PRODUCTION.md | R3 |
| `mix.low_end_mono` | left-right correlation of the premaster below the mono point (the master report's low-end correlation, run earlier) | at least 0.9 below 120 Hz; error | MASTERING.md; value hand-tuned | R4 |
| `mix.mono_fold` | integrated loudness stereo minus mono; lead-against-rest level in stereo and mono | at most 3 LU; at most 2 dB; warn | hand-tuned | R5 |
| `mix.headroom` | unclipped peak per track, bus and return; premaster true peak | under 0 dBFS; at most -1 dBTP; error | LESSONS.md session 007; value hand-tuned | R6 |
| `mix.lead_level` | lead stem loudness minus the loudness of the rest of the mix, per section: BS.1770 gated loudness (LU) of the render's K-weighted envelopes (`k_rms`; the rest is every track on no bus, every top-level bus less the lead, every return; a render without `k_rms` falls back to unweighted stem RMS and says so). `range_by_kind` {kind: range} by the section's form kind, `range_db` for kinds it does not name; with `range_for: "voice"` only when the lead is a voice; where a genre sets `comp_range_db`, also the lead minus the comper (stem RMS) (the chord tracks that are not the lead) in the sections where both sound and no soloist is declared | the genre's range; warn | Gerdes & Siedenburg for voices; per genre otherwise | R7 |
| `phone.top_end` | existing `listen --phone` | existing thresholds | MANUAL.md | R8 |
| `ring.tone` | existing `listen --ring` | existing thresholds | PRODUCTION.md 4c | R8 |
| `seams.unprepared_swap` | existing `listen --seams` flag, re-run on the premaster (as at Form and Detail) | existing thresholds; error | PRODUCTION.md 4b, calibrated on 6 tracks | R26 |
| `mix.section_contour` | per section: loudness relative to the track, premaster minus the pre-mix arrangement render (the latest render with the mix layer empty whose sections, bars and play lists equal the current form's; Detail's auto may differ) | within 1.5 LU; warn | PRODUCTION.md remix rule 4; hand-tuned | R9 |
| `mix.returns_filtered` | each return's high-pass and low-pass settings read from the mix layer | high-pass at least 150 Hz; a low-pass present; warn | Houghton; White (via the repo docs) | R10 |
| `mix.width` | side minus mid integrated loudness of the premaster | the genre's range; warn | MASTERING.md; per genre | R11 |
| `clarity.crest` | existing clarity measure: per-region crest in the peak section | the genre's minimum; warn | PRODUCTION.md 2; per genre | R12 |
| `mix.eq_extreme` | largest static EQ gain or cut per band per track, read from the mix layer | at most 6 dB; warn | hand-tuned | R13 |
| `performance.loudness_span` | re-run on the premaster's lead stem: loudest minus quietest phrase (see [performance.md](performance.md)) | the genre's minimum; not less than half the span Performance recorded; warn (context for the reviewer) | hand-tuned | R17 |

## Sources

- [R] docs/PRODUCTION.md 1, 2, 3, 6 and its source list (Senior 2008; Houghton 2022; Ronan et al.; Aichinger et al. 2011; Hafezi & Reiss 2015; Wakefield & Dewey 2015; Thinkspace; Gerdes & Siedenburg 2023).
- [R] docs/LESSONS.md "Across genres" and "Remix pass"; docs/MASTERING.md "Principles", "Implementation", "Loudness"; docs/voice/MIXING.md 1; docs/CRAFT.md 8; docs/JAZZ.md "Mixing"; docs/v2/producer-workflow.md 2-4.
- [B] M. Senior, *Mixing Secrets for the Small Studio* (arrangement and editing as mix preparation); R. Izhaki, *Mixing Audio*; B. Owsinski, *The Mixing Engineer's Handbook*.
- [V, existence only] P. Pestana, J. Reiss (2014), Intelligent audio production strategies informed by best practices, AES 53rd International Conference (a grounded-theory study of mixing best practice; its findings could not be opened this session and no rule here rests on it).
