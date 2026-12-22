# jazz_swing_combo: Parts

Genre config for [docs/steps/parts.md](../../steps/parts.md). Read that doc whole first. Here Parts writes what the rhythm section "improvises": **the bass line** (this genre's bass lives here), **the comping** with its voicings, ensemble kicks, and any support line under a lead. The drums are Groove's. The lead's lines and all solos are Performance's.

## Who owns which register [R S1]

- The lead owns the melody and 1-4 kHz.
- The comper sits in the mids (200 Hz-2 kHz) under the lead and fills between its phrases.
- The bass owns 40-250 Hz and, with the ride, the time.
- The ride and the brushes own the top (3-12 kHz).
- The kick is a feathered pulse, not a low-end source.

A guitar trio has no piano left hand under the lead's register; a piano comper keeps its voicings above the bass and under the lead [R S1].

## The bass

"A quarter-note based melody" that gives the metric and the harmonic foundation [R S77]. Two feels, chosen per section by the form (`bass_feel`):

- **Two-feel:** half notes on 1 and 3, with a skip on the and of 2 or of 4 now and then. The first head, typically [R S1].
- **Walking:** quarters; chord tones on beats 1 and 3, the root on beat 1 at every chord change, chromatic or scale approach notes on beat 4 into the next bar [R S2, S78].
- Dead notes and rakes on the and of 4 (a muted grace into the next downbeat) are the bass's ghost notes [R S1].
- Range E1-G2 for the time-keeping line (the upright's lowest string is E1); a bass solo may go higher [R S21; the upper bound is hand-tuned].
- Up-tempo: in two, or walking very evenly. Modal sections: a pedal or an ostinato inside the mode.
- Its time feel (`swing8`, `push_ms` -2) is declared in the groove layer; Parts writes the notes.

Two things the control runs learned about walking lines [R]:
- A walking line that is all new material makes the track read as "two songs" to the coherence check. Session 027 rebuilt its walk from shapes heard earlier, inside the rules (entry 23). That is a good habit, not a requirement: the check is `warn` here ([form.md](form.md)).
- Bass detail followed the owner's ranking: distinct written velocities 2, 3, 12, 7 and articulation marks 0, 0, 3, 9 from the weakest to the strongest run [R S13].

## The comping

- **Freddie Green** (when the band locks in): four short chords to the bar, 2 and 4 a little heavier, 3-note shells. A declared texture (`comp: four_to_the_bar`), not the default.
- **Bop comping** (the default): the Charleston (beat 1 and the and of 2), anticipations on the and of 4, short stabs, bars left empty [R S78].
- **Voicings:** shells (root or not, third, seventh) or rootless voicings around C4; drop-2 for a fuller sound. The root is the bass's. Short stabs (the engine's `stab_len` 2-3) [R S21, S1]. In modal sections, quartal voicings [B S46].
- **Never on all four beats** unless the texture is declared four-to-the-bar, and **never doubling the lead's melody** [R S21].
- **Under the lead, not over it.** The engine's `shell` voicing at C4 put its top notes above the tune [R S79]; two runs printed what the voicing plays, saw it leap above the melody and rejected it [R S13, S7].
- **It answers.** "The guitar (or piano) comps behind it and answers between phrases (fills)" [R S1]. Sparser under a solo than under the head [R S21].
- **One comper at a time.** If two chord instruments are cast, one lays out per chorus [R S1].
- Comping variety followed the ranking: distinct comping bar rhythms over nine 8-bar sections 15, 19, 39, 48; bars left silent 2, 0, 11, 8 [R S13].

**Ensemble kicks:** where the form marks `kicks`, the comper hits the anticipation with the drums (the and of 4 into the next bar) [R S1].

**A support line under a second horn** (a duet): where one horn carries the tune alone, the other plays guide tones under it: thirds and sevenths moving by step, the root or fifth under held notes, subtoned, without vibrato, about 9 LU down; its answers slur out of that line. The owner called that blend "top notch" [R S24].

**The order problem.** Comping is written here before the solo exists. Write solo-section comping sparse and let Performance ask for a second pass once the solo is there [R S80].

## Lead modes

- `vocal_ready`: the comper's fills fall between the guide melody's phrases, and the 300 Hz-3 kHz window stays open (parts.general.R8).

## Rules

- **parts.jazz_swing_combo.R1** [tool] In `walk` sections the bass plays quarter notes with a chord tone on beats 1 and 3 in at least 90% of cases, the root on beat 1 at every chord change, and on beat 4 a note within two semitones of the next bar's first note in at least 60% of bars. In `two` sections it plays on beats 1 and 3, with at most one skip note per bar, but in the bars the form names in `walk_bars`. *Check:* `bass.walking`. *Source:* the control brief (held by four runs) [R]; [R S1]; the shares are hand-tuned.
- **parts.jazz_swing_combo.R2** [tool] The time-keeping bass line stays between E1 and G2. A section whose `lead` is `bass` is exempt. *Check:* `parts.range`. *Source:* the control brief [R]; hand-tuned upper bound.
- **parts.jazz_swing_combo.R3** [tool] The comper does not play on all four beats of a bar in more than 10% of a section's bars, unless the section declares `comp: four_to_the_bar`; and at least one bar in eight is left silent or holds one stab only. *Check:* `parts.comp_density`. *Source:* the control brief; [R S13]; shares hand-tuned.
- **parts.jazz_swing_combo.R4** [tool] The comper does not double the lead: comp notes that start with a lead note at the same pitch class as the comp's top voice cover at most 10% of the lead's notes. *Check:* `parts.lead_doubling`. *Source:* the control brief [R]; hand-tuned.
- **parts.jazz_swing_combo.R5** [tool] While the lead sounds, the comper's top note is at or below the lead's pitch in at least 90% of comp onsets. *Check:* `parts.comp_below_lead`. *Source:* [R S13]; [R S7]; the share is hand-tuned.
- **parts.jazz_swing_combo.R6** [tool] When two compers are cast, at most one of them plays chords in any chorus, except in a section the form marks `shout`. *Check:* `parts.one_comper`. *Source:* [R S1]
- **parts.jazz_swing_combo.R7** [tool] Where the form marks `kicks`, the comper has an onset on each marked anticipation (or on the beat the mark names), within the grid position the drums use. *Check:* `parts.kicks_aligned`. *Source:* [R S1]
- **parts.jazz_swing_combo.R8** [judge] The comping converses: in sections with a lead, most comp stabs start in the lead's rests or under its held notes, and where the lead plays a run the comper is silent or holds. Checked again after a Performance loop-back. *Source:* [R S1]; [R S81]
- **parts.jazz_swing_combo.R9** [judge] The comping follows the roadmap: it is sparser (fewer onsets per bar) in solo sections than in the head in, and thinnest or out in the valley, unless the ledger says why not. *Source:* the control brief [R].
- **parts.jazz_swing_combo.R10** [judge] A second horn under the lead is a support line, not a second melody: it moves mainly by step through thirds and sevenths, holds or rests where the lead moves, and the ledger names it as support. *Source:* [R S24]
- **parts.jazz_swing_combo.R11** [guide] Print what a voicing plays before using it; choose rootless voicings against the horn's notes. *Source:* [R S13]
- **parts.jazz_swing_combo.R12** [guide] Shape the bass like a player: accents on the roots, dead notes into downbeats, a line that climbs into the bridge. Velocities and articulations are free and they matter. *Source:* [R S13]
- **parts.jazz_swing_combo.R13** [guide] Build later walking lines from shapes the bass has already played. *Source:* [R S7]
- **parts.jazz_swing_combo.R14** [guide] Vary the comping rhythm bar by bar; the Charleston is a starting point, not a loop. *Source:* [R S13]
- **parts.jazz_swing_combo.R15** [guide] Leave beat 1 to someone: if the tune avoids it, the comper can have it; if the tune lands on it, stay off. *Source:* [R S7]

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed as bounds: the bass's range and its roots and chord tones, the comper never on all four beats, never on or over the lead, one comper at a time. Free: every note, rhythm, voicing, velocity and articulation. Tested as bounds: all four control runs held them, and comping variety and bass detail rose with the ranking [R S13].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| parts.general.R3 | defining tones: third and seventh (or sixth); allowed tensions from [harmony.md](harmony.md); the root may be absent from the comper | [B S46]|
| parts.general.R4 | root on beat 1 at 95% of chord changes (`walk` and `two` sections) | the control brief; hand-tuned |
| parts.general.R5 | at most 10% (default), with R4 and R5 of this file added | shared |
| parts.general.R6 | core roles as in [palette.md](palette.md); low-mid crowd limit 4 (default). A combo's head with sax, bass, comper and hats once put six sources within 10 dB at 150-400 Hz; the fix was an arrangement or EQ move, not a new limit | [R S7]|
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
| `parts.comp_density` (new) | share of bars with comp onsets on all four beats; share of bars silent or with one stab | at most 10%; at least 1 in 8; warn | [R S27]; hand-tuned | R3 |
| `parts.lead_doubling` (new) | share of lead notes doubled at the onset by the comper's top voice | at most 10%; warn | the control brief; hand-tuned | R4 |
| `parts.comp_below_lead` (new) | share of comp onsets, while the lead sounds, whose top note is at or under the lead's pitch | at least 90%; warn | [R S27]; hand-tuned | R5 |
| `parts.one_comper` (new) | chord instruments sounding per chorus | at most 1 outside `shout`; error | [R S1]| R6 |
| `parts.kicks_aligned` (new) | comp onsets at the form's marked kicks | 100%; warn | [R S1]| R7 |
| `parts.chart_fidelity`, `parts.low_interval_limit`, `parts.lead_clearance`, `parts.voice_motion`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`, `parts.vocal_window` | as shared | shared defaults | shared | shared R2, R3, R5-R8 |
