# jazz_swing_combo: Parts

Genre config for [docs/steps/parts.md](../../steps/parts.md). Read that doc whole first. Here Parts writes what the rhythm section "improvises": **the bass line** (this genre's bass lives here), **the comping** with its voicings, ensemble kicks, and any support line under a lead. The drums are Groove's. The lead's lines and all solos are Performance's.

## Who owns which register (JAZZ.md "Layer roles") [R]

- The lead owns the melody and 1-4 kHz.
- The comper sits in the mids (200 Hz-2 kHz) under the lead and fills between its phrases.
- The bass owns 40-250 Hz and, with the ride, the time.
- The ride and the brushes own the top (3-12 kHz).
- The kick is a feathered pulse, not a low-end source.

A guitar trio has no piano left hand under the lead's register; a piano comper keeps its voicings above the bass and under the lead [R: JAZZ.md "Why A, and which A"].

## The bass

"A quarter-note based melody" that gives the metric and the harmonic foundation (Marshall University handout, via producer-workflow.md 5) [R]. Two feels, chosen per section by the form (`bass_feel`):

- **Two-feel:** half notes on 1 and 3, with a skip on the and of 2 or of 4 now and then. The first head, typically [R: JAZZ.md].
- **Walking:** quarters; chord tones on beats 1 and 3, the root on beat 1 at every chord change, chromatic or scale approach notes on beat 4 into the next bar [R: prompts/control/fixed-point.md, held by four runs; JAZZ.md per-player table].
- Dead notes and rakes on the and of 4 (a muted grace into the next downbeat) are the bass's ghost notes [R: JAZZ.md "Ghost notes"].
- Range E1-G2 for the time-keeping line (the upright's lowest string is E1); a bass solo may go higher [R: the control brief; the upper bound is hand-tuned].
- Up-tempo: in two, or walking very evenly. Modal sections: a pedal or an ostinato inside the mode.
- Its time feel (`swing8`, `push_ms` -2) is declared in the groove layer; Parts writes the notes.

Two things the control runs learned about walking lines [R]:
- A walking line that is all new material makes the track read as "two songs" to the coherence check. Session 027 rebuilt its walk from shapes heard earlier, inside the rules (entry 23). That is a good habit, not a requirement: the check is `warn` here ([form.md](form.md)).
- Bass detail followed the owner's ranking: distinct written velocities 2, 3, 12, 7 and articulation marks 0, 0, 3, 9 from the weakest to the strongest run (control-run1-analysis.md 4).

## The comping

- **Freddie Green** (when the band locks in): four short chords to the bar, 2 and 4 a little heavier, 3-note shells. A declared texture (`comp: four_to_the_bar`), not the default.
- **Bop comping** (the default): the Charleston (beat 1 and the and of 2), anticipations on the and of 4, short stabs, bars left empty [R: JAZZ.md per-player table].
- **Voicings:** shells (root or not, third, seventh) or rootless voicings around C4; drop-2 for a fuller sound. The root is the bass's. Short stabs (the engine's `stab_len` 2-3) [R: the control brief; JAZZ.md "Engine mapping"]. In modal sections, quartal voicings [B: Levine].
- **Never on all four beats** unless the texture is declared four-to-the-bar, and **never doubling the lead's melody** [R: the control brief, held by four runs].
- **Under the lead, not over it.** The engine's `shell` voicing at C4 put its top notes above the tune (up to A5 in the weakest control run); two runs printed what the voicing plays, saw it leap above the melody and rejected it [R: control-run1-analysis.md 4; session 027 entry 3].
- **It answers.** "The guitar (or piano) comps behind it and answers between phrases (fills)" [R: JAZZ.md]. Sparser under a solo than under the head [R: the control brief].
- **One comper at a time.** If two chord instruments are cast, one lays out per chorus [R: JAZZ.md, Levine].
- Comping variety followed the ranking: distinct comping bar rhythms over nine 8-bar sections 15, 19, 39, 48; bars left silent 2, 0, 11, 8 (control-run1-analysis.md 4) [R].

**Ensemble kicks:** where the form marks `kicks`, the comper hits the anticipation with the drums (the and of 4 into the next bar) [R: JAZZ.md].

**A support line under a second horn** (a duet): where one horn carries the tune alone, the other plays guide tones under it: thirds and sevenths moving by step, the root or fifth under held notes, subtoned, without vibrato, about 9 LU down; its answers slur out of that line. The owner called that blend "top notch" [R: LESSONS.md session 021].

**The order problem.** Comping is written here before the solo exists. Write solo-section comping sparse and let Performance ask for a second pass once the solo is there (X ↔ A: workflow.md).

## Lead modes

- `vocal_ready`: the comper's fills fall between the guide melody's phrases, and the 300 Hz-3 kHz window stays open (parts.general.R8).
- `voice`: as above; one comper only under the voice.

## Rules

- **parts.jazz_swing_combo.R1** [tool] In `walk` sections the bass plays quarter notes with a chord tone on beats 1 and 3 in at least 90% of cases, the root on beat 1 at every chord change, and on beat 4 a note within two semitones of the next bar's first note in at least 60% of bars. In `two` sections it plays on beats 1 and 3, with at most one skip note per bar. *Check:* `bass.walking`. *Source:* the control brief (held by four runs) [R]; JAZZ.md [R]; the shares are hand-tuned.
- **parts.jazz_swing_combo.R2** [tool] The time-keeping bass line stays between E1 and G2. A section whose `lead` is `bass` is exempt. *Check:* `parts.range`. *Source:* the control brief [R]; hand-tuned upper bound.
- **parts.jazz_swing_combo.R3** [tool] The comper does not play on all four beats of a bar in more than 10% of a section's bars, unless the section declares `comp: four_to_the_bar`; and at least one bar in eight is left silent or holds one stab only. *Check:* `parts.comp_density`. *Source:* the control brief; control-run1-analysis.md 4 (silent bars 2, 0, 11, 8) [R]; shares hand-tuned.
- **parts.jazz_swing_combo.R4** [tool] The comper does not double the lead: comp notes that start with a lead note at the same pitch class as the comp's top voice cover at most 10% of the lead's notes. *Check:* `parts.lead_doubling`. *Source:* the control brief [R]; hand-tuned.
- **parts.jazz_swing_combo.R5** [tool] While the lead sounds, the comper's top note is at or below the lead's pitch in at least 90% of comp onsets. *Check:* `parts.comp_below_lead`. *Source:* control-run1-analysis.md 4; session 027 entry 3 [R]; the share is hand-tuned.
- **parts.jazz_swing_combo.R6** [tool] When two compers are cast, at most one of them plays chords in any chorus, except in a section the form marks `shout`. *Check:* `parts.one_comper`. *Source:* JAZZ.md (Levine) [R].
- **parts.jazz_swing_combo.R7** [tool] Where the form marks `kicks`, the comper has an onset on each marked anticipation, within the grid position the drums use. *Check:* `parts.kicks_aligned`. *Source:* JAZZ.md "Ensemble kicks" [R].
- **parts.jazz_swing_combo.R8** [judge] The comping converses: in sections with a lead, most comp stabs start in the lead's rests or under its held notes, and where the lead plays a run the comper is silent or holds. Checked again after a Performance loop-back. *Source:* JAZZ.md "Role of the instrumental" (Berliner; Wikipedia "Comping") [R]; Monson via producer-workflow.md [R].
- **parts.jazz_swing_combo.R9** [judge] The comping follows the roadmap: it is sparser (fewer onsets per bar) in solo sections than in the head in, and thinnest or out in the valley, unless the ledger says why not. *Source:* the control brief [R].
- **parts.jazz_swing_combo.R10** [judge] A second horn under the lead is a support line, not a second melody: it moves mainly by step through thirds and sevenths, holds or rests where the lead moves, and the ledger names it as support. *Source:* LESSONS.md session 021 [R].
- **parts.jazz_swing_combo.R11** [guide] Print what a voicing plays before using it; choose rootless voicings against the horn's notes. *Source:* control-run1-analysis.md 4 [R].
- **parts.jazz_swing_combo.R12** [guide] Shape the bass like a player: accents on the roots, dead notes into downbeats, a line that climbs into the bridge. Velocities and articulations are free and they matter. *Source:* control-run1-analysis.md 4 [R].
- **parts.jazz_swing_combo.R13** [guide] Build later walking lines from shapes the bass has already played. *Source:* session 027 entry 23 [R].
- **parts.jazz_swing_combo.R14** [guide] Vary the comping rhythm bar by bar; the Charleston is a starting point, not a loop. *Source:* control-run1-analysis.md 4 [R].
- **parts.jazz_swing_combo.R15** [guide] Leave beat 1 to someone: if the tune avoids it, the comper can have it; if the tune lands on it, stay off. *Source:* session 027 [R].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed as bounds: the bass's range and its roots and chord tones, the comper never on all four beats, never on or over the lead, one comper at a time. Free: every note, rhythm, voicing, velocity and articulation. Tested as bounds: all four control runs held them, and comping variety and bass detail rose with the ranking (control-run1-analysis.md 4, 7) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| parts.general.R3 | defining tones: third and seventh (or sixth); allowed tensions from [harmony.md](harmony.md); the root may be absent from the comper | Levine [B] |
| parts.general.R4 | root on beat 1 at 95% of chord changes (`walk` and `two` sections) | the control brief; hand-tuned |
| parts.general.R5 | at most 10% (default), with R4 and R5 of this file added | shared |
| parts.general.R6 | core roles as in [palette.md](palette.md); low-mid crowd limit 4 (default). A combo's head with sax, bass, comper and hats put six sources within 10 dB at 150-400 Hz in session 022; the fix was an arrangement or EQ move, not a new limit | session 022 state.md [R] |
| parts.general.R7 | mean voice motion at most 2.5 semitones (default) for the comper's successive voicings | shared |

## Shared rules, overridden

- parts.general.R9: stays off (the default). Reason: comping voicings are not independent part writing.

## Ledger block, additions

- **Decisions:** the bass feel per section as played; the comping texture per section (bop, four-to-the-bar, laying out); the voicing type and register; where the kicks are.
- **Locked:** the bass's roots; the comper's register ceiling under the lead.
- **Open items:** solo sections whose comping is provisional until the solo exists.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.walking` (new) | per section by `bass_feel`: note values; chord tones on beats 1 and 3; approach on beat 4; skips in two-feel | 90%; 60%; at most 1 skip per bar; warn | the control brief; hand-tuned | R1 |
| `bass.follows_chart` | root on beat 1 at chord changes | at least 95%; error | the control brief; hand-tuned | R1, shared R4 |
| `parts.range` | bass E1-G2 outside bass solos; other parts against the pool range | error | the control brief | R2, shared R1 |
| `parts.comp_density` (new) | share of bars with comp onsets on all four beats; share of bars silent or with one stab | at most 10%; at least 1 in 8; warn | control runs; hand-tuned | R3 |
| `parts.lead_doubling` (new) | share of lead notes doubled at the onset by the comper's top voice | at most 10%; warn | the control brief; hand-tuned | R4 |
| `parts.comp_below_lead` (new) | share of comp onsets, while the lead sounds, whose top note is at or under the lead's pitch | at least 90%; warn | control runs; hand-tuned | R5 |
| `parts.one_comper` (new) | chord instruments sounding per chorus | at most 1 outside `shout`; error | JAZZ.md | R6 |
| `parts.kicks_aligned` (new) | comp onsets at the form's marked kicks | 100%; warn | JAZZ.md | R7 |
| `parts.chart_fidelity`, `parts.low_interval_limit`, `parts.lead_clearance`, `parts.voice_motion`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`, `parts.vocal_window` | as shared | shared defaults | shared | shared R2, R3, R5-R8 |

## Sources

- [R] docs/JAZZ.md "Configuration", "The swing feel in numbers" (per-player table, fills, ghost notes), "Layer roles and the EQ map", "Strands"; prompts/control/fixed-point.md; docs/v2/control-run1-analysis.md 2, 4, 7; docs/LESSONS.md session 021; sessions 022, 027; docs/v2/producer-workflow.md 5.
- [B] M. Levine (1995), *The Jazz Theory Book*; P. Berliner (1994), *Thinking in Jazz*. Not re-opened.
