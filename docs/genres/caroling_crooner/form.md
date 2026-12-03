# caroling_crooner: Form

Genre config for [docs/steps/form.md](../../steps/form.md). Read that doc whole first. Here the form is the **routine**: how many times the song is stated, who carries each statement, where the band takes over, and how it ends. It is planned before the orchestra is written ("Before you start writing, spend a little time planning the shape of your arrangement" [R S16]).

## The routine

What the reference records do [V S17, S20, S24]:

| Section | Bars | Who | Evidence |
|---|---|---|---|
| **introduction** | 2-8 | the orchestra, with the seasonal colour | [V S17]; [V S18]; [B S19]|
| (a sectional verse) | 8-16, rubato or in tempo | the lead, lightly accompanied | [V S20]; most records drop it |
| **first statement** | one chorus | the lead, stated plainly; rhythm section and pads | |
| **handover** | 4-16 (half a chorus or less) | the band, a second voice, or a wordless chorus carries the tune | [V S21]; [V S22]; [B S23]|
| **return** | the rest of the chorus (from the bridge or the last A), optionally a tone or semitone up | the lead, freer; the fullest orchestra | [V S24]|
| **tag and ending** | 2-8 | the lead's last phrase repeated or stretched; a ritardando; a held chord with the colour's last word | [R S9]|

How many choruses fit depends on the feel: a ballad at 70 has room for one chorus and a half in three minutes; a swing tune at 130 for two and a half. The catalogue's lengths are in [brief.md](brief.md).

**Per section the form declares** (in `form.marks.sections`, read by the checks and by later steps): `chorus` (which letters of the chorus form it covers), `lead` (who carries the tune: the lead track's name, another track, or `band`), `interlude` (true for a band passage), `statement` (`plain` or `paraphrase`), `drum_tools` (`brushes` or `sticks`), `bass_feel` (`two`, `walk`, `pedal`, `tacet`), `chart` (the harmony chart, which carries the section's key) and `energy`.

**Something changes at every statement**: who carries the tune, the drummer's tools, the bass feel, how much of the orchestra plays [R S9]. The orchestra grows across the routine; the lead does not get louder to compete with it ([parts.md](parts.md)).

**In `vocal_ready` mode** the routine is unchanged: the guide stands where the lead would, and the handover is the band's as written.

## Rules

- **form.caroling_crooner.R1** [tool] Every section between the introduction and the tag covers whole sections of the chorus form (a full chorus, or named parts such as `BA`), and their chords are the chart's. *Check:* `form.chorus_grid`. *Source:* [V S20]; [R S9]
- **form.caroling_crooner.R2** [tool] The routine states between one and three choruses in all. *Check:* `form.chorus_total`. *Source:* [R S25]; the edges are hand-tuned.
- **form.caroling_crooner.R3** [tool] At most one key lift, up by a semitone or a tone, not before 40% of the track. *Check:* `form.key_lift`. *Source:* [V S24]; the semitone, the count and the 40% are hand-tuned.
- **form.caroling_crooner.R4** [tool] In a routine of one and a half choruses or more, one passage of 4 to 16 bars is handed to the band or a second voice (`lead` not the main lead, or `interlude`), and the lead carries the last statement. *Check:* `form.lead_handover`. *Source:* [V S17]; Classic FM [V]; the bar range is hand-tuned, so the check warns.
- **form.caroling_crooner.R5** [tool] Each statement differs from the one before it in at least one declared field (`lead`, `drum_tools`, `bass_feel`, `statement`, or the in/out map). *Check:* `form.chorus_change`. *Source:* [R S9]
- **form.caroling_crooner.R6** [judge] The lead states the tune first and plainly: the first chorus-mapped section is the lead's, its `statement` is `plain`, and no handover or lift comes before the tune has been heard once in full. A departure is named in the ledger with its reason. *Source:* the routine above [V, R]; [R S26]
- **form.caroling_crooner.R7** [judge] The track ends as a band ends: a tag, a ritardando or a held chord, played. A fade of running music is used only in strand `classic`, and then the ledger says so. *Source:* [R S9]; the fade as a period device is [I].
- **form.caroling_crooner.R8** [guide] Hold something back for the return: the full strings, the walk, the lift, the lead's top note. One of them is enough. *Source:* [R S15]
- **form.caroling_crooner.R9** [guide] Give the handover to the instrument that has been answering the lead all along; the listener already knows its voice. *Source:* [I].
- **form.caroling_crooner.R10** [guide] A ballad does not need a second full chorus. Go from the handover straight to the bridge or the last A. *Source:* [R S27]
- **form.caroling_crooner.R11** [guide] Do not steer the form by the event meter. Give each statement its change and each phrase end its fill, and read the meter as context. *Source:* [R S28]

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the section kinds, the chorus grid, the number of choruses, the bounds of the lift and the handover, the length. Free: which routine, who takes the handover, whether there is a lift, the introduction's idea, the ending.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; the introduction and the tag may be 2 or 6 bars, declared `irregular` | above |
| form.general.R3 | rank correlation at least 0.7; span at least 3 LU between the quietest and loudest full-band sections | [R S29]; hand-tuned |
| form.general.R6 | `loops.run_bars`: over 8 bars, unchanged | [R S30]|
| form.general.R8 | at most 6 roles at once: lead, comper, bass, drums, pad, answer | hand-tuned (one more than the shared default: the orchestra adds a pad under a band of four) |
| form.general.R13 | endings: tag, ritardando, held chord; a fade only in strand `classic` | R7 above |

## Shared rules, overridden

- form.general.R5: changed to `warn`. Reason: the routine changes the bass feel and brings the orchestra in between statements by design, which is the construction that made "two songs" fire on the first full render of all four control runs of the swing combo [R S31]. Untested in this genre; the result goes to the reviewer as context. `coherence.two_songs` is `"warn"`.
- form.general.R7: off. Reason: `tension.respiro_rise` is a DJ-genre check; a quiet statement here is not a breakdown that must rise. `tension.respiro_rise` is `"off"`.

## Ledger block, additions

- **Decisions:** the routine, one line per section with its declared fields; the handover and who takes it; the lift, if any; the ending.
- **Locked:** the routine and its per-section fields; the tempo ramp of the ending.
- **Open items:** stops and set-ups for Groove; the fills and the handover's tune for Parts; the `paraphrase` statements for Performance.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.chorus_grid` | each section between introduction and tag maps to whole sections of the chorus form | 100%; error | [V S21]| R1 |
| `form.chorus_total` (new) | the chorus-form letters the sections cover, over the form's length | 1 to 3 choruses; error | [R S32]; hand-tuned | R2 |
| `form.key_lift` (new) | key changes between sections (the charts' declared keys): count, size, position | at most 1; up 1 or 2 semitones; not before 40%; error | [V S21]; hand-tuned | R3 |
| `form.lead_handover` (new) | a chorus-mapped section not carried by the main lead; its bars; the lead's return | 4-16 bars; from 1.5 choruses; warn | [V S21]; Classic FM [V]; hand-tuned | R4 |
| `form.chorus_change` | declared fields that differ between successive statements | at least 1; error | [R S9]| R5 |
| `form.energy_curve` | declared against measured section loudness | correlation 0.7; span 3 LU; warn | hand-tuned | shared R3 |
| `coherence.two_songs` | existing | warn | this file | (shared R5, changed) |
| `tension.respiro_rise` | n/a | off | this file | (shared R7, off) |
| `form.bar_counts`, `form.references_resolve`, `seams.unprepared_swap`, `events.drought_bars`, `events.highlight_drought`, `loops.run_bars`, `form.simultaneous_roles` | as shared | shared defaults (roles: 6) | shared | shared R1, R2, R4, R6, R8 |
