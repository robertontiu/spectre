# caroling_crooner: Form

Genre config for [docs/steps/form.md](../../steps/form.md). Read that doc whole first. Here the form is the **routine**: how many times the song is stated, who carries each statement, where the band takes over, and how it ends. It is planned before the orchestra is written ("Before you start writing, spend a little time planning the shape of your arrangement" [R: docs/genres/jazz_bigband/workflow.md, which opened scoredchanges.com]).

## The routine

What the reference records do [reference.md "The routine of the records"]:

| Section | Bars | Who | Evidence |
|---|---|---|---|
| **introduction** | 2-8 | the orchestra, with the seasonal colour | "the addition of flutes and celesta in the beginning" (Crosby, 1947) [V: Wikipedia "White Christmas (song)"]; "Nelson Riddle put an introductory riff on to the song and it became a hit" [V: The Irish Times]; arrangers add "instrumental introductions, new underscoring, and (sometimes) interludes" [search summary only: Teachout, Commentary; the page refused the request] |
| (a sectional verse) | 8-16, rubato or in tempo | the lead, lightly accompanied | Wikipedia "Thirty-two-bar form" [V]; most records drop it |
| **first statement** | one chorus | the lead, stated plainly; rhythm section and pads | |
| **handover** | 4-16 (half a chorus or less) | the band, a second voice, or a wordless chorus carries the tune | "The recording is noted for Crosby's whistling during the second chorus" [V: Wikipedia]; "the second half of the song is performed by a choir" [V: Classic FM, on the same record]; the interludes of Teachout's list |
| **return** | the rest of the chorus (from the bridge or the last A), optionally a tone or semitone up | the lead, freer; the fullest orchestra | Wikipedia "Modulation (music)" (a late whole-step rise) [V] |
| **tag and ending** | 2-8 | the lead's last phrase repeated or stretched; a ritardando; a held chord with the colour's last word | docs/JAZZ.md "Tag ending" [R] |

How many choruses fit depends on the feel: a ballad at 70 has room for one chorus and a half in three minutes; a swing tune at 130 for two and a half. The catalogue's lengths are in [brief.md](brief.md).

**Per section the form declares** (in `form.marks.sections`, read by the checks and by later steps): `chorus` (which letters of the chorus form it covers), `lead` (who carries the tune: the lead track's name, another track, or `band`), `interlude` (true for a band passage), `statement` (`plain` or `paraphrase`), `drum_tools` (`brushes` or `sticks`), `bass_feel` (`two`, `walk`, `pedal`, `tacet`), `chart` (the harmony chart, which carries the section's key) and `energy`.

**Something changes at every statement**: who carries the tune, the drummer's tools, the bass feel, how much of the orchestra plays [R: docs/JAZZ.md "something changes every chorus"]. The orchestra grows across the routine; the lead does not get louder to compete with it ([parts.md](parts.md)).

**In `vocal_ready` mode** the routine is unchanged: the guide stands where the lead would, and the handover is the band's as written. **In `voice` mode** the singer takes the lead's statements; the handover goes to an instrument or the wordless chorus.

## Rules

- **form.caroling_crooner.R1** [tool] Every section between the introduction and the tag covers whole sections of the chorus form (a full chorus, or named parts such as `BA`), and their chords are the chart's. *Check:* `form.chorus_grid`. *Source:* Wikipedia "Thirty-two-bar form" [V]; docs/JAZZ.md "Form and arrangement" [R].
- **form.caroling_crooner.R2** [tool] The routine states between one and three choruses in all. *Check:* `form.chorus_total`. *Source:* the catalogue's track lengths against a 32-bar chorus at the measured tempos ([reference.md](reference.md) "Catalogue measurements") [R]; the edges are hand-tuned.
- **form.caroling_crooner.R3** [tool] At most one key lift, up by a semitone or a tone, not before 40% of the track. *Check:* `form.key_lift`. *Source:* Wikipedia "Modulation (music)" ("at or near the end of a musical piece"; a whole step in its example) [V]; the semitone, the count and the 40% are hand-tuned.
- **form.caroling_crooner.R4** [tool] In a routine of one and a half choruses or more, one passage of 4 to 16 bars is handed to the band or a second voice (`lead` not the main lead, or `interlude`), and the lead carries the last statement. *Check:* `form.lead_handover`. *Source:* Wikipedia "White Christmas (song)"; Classic FM [V]; the bar range is hand-tuned, so the check warns.
- **form.caroling_crooner.R5** [tool] Each statement differs from the one before it in at least one declared field (`lead`, `drum_tools`, `bass_feel`, `statement`, or the in/out map). *Check:* `form.chorus_change`. *Source:* docs/JAZZ.md "something changes every chorus" [R].
- **form.caroling_crooner.R6** [judge] The lead states the tune first and plainly: the first chorus-mapped section is the lead's, its `statement` is `plain`, and no handover or lift comes before the tune has been heard once in full. A departure is named in the ledger with its reason. *Source:* the routine above [V, R]; the control brief of the swing combo ("stated plainly first") [R].
- **form.caroling_crooner.R7** [judge] The track ends as a band ends: a tag, a ritardando or a held chord, played. A fade of running music is used only in strand `classic`, and then the ledger says so. *Source:* docs/JAZZ.md "Tag ending" [R]; the fade as a period device is [I].
- **form.caroling_crooner.R8** [guide] Hold something back for the return: the full strings, the walk, the lift, the lead's top note. One of them is enough. *Source:* docs/LESSONS.md "What transfers everywhere" [R].
- **form.caroling_crooner.R9** [guide] Give the handover to the instrument that has been answering the lead all along; the listener already knows its voice. *Source:* [I].
- **form.caroling_crooner.R10** [guide] A ballad does not need a second full chorus. Go from the handover straight to the bridge or the last A. *Source:* the lengths of the ballad sides ([reference.md](reference.md)) [R].
- **form.caroling_crooner.R11** [guide] Do not steer the form by the event meter. Give each statement its change and each phrase end its fill, and read the meter as context. *Source:* control-run1-analysis.md 6 [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the section kinds, the chorus grid, the number of choruses, the bounds of the lift and the handover, the length. Free: which routine, who takes the handover, whether there is a lift, the introduction's idea, the ending.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; the introduction and the tag may be 2 or 6 bars, declared `irregular` | above |
| form.general.R3 | rank correlation at least 0.7; span at least 3 LU between the quietest and loudest full-band sections | the records' dynamic complexity is lower than the swing combo's ([reference.md](reference.md)); hand-tuned |
| form.general.R6 | `loops.run_bars`: over 8 bars, unchanged | docs/PRODUCTION.md 4c [R] |
| form.general.R8 | at most 6 roles at once: lead, comper, bass, drums, pad, answer | hand-tuned (one more than the shared default: the orchestra adds a pad under a band of four) |
| form.general.R13 | endings: tag, ritardando, held chord; a fade only in strand `classic` | R7 above |

## Shared rules, overridden

- form.general.R5: changed to `warn`. Reason: the routine changes the bass feel and brings the orchestra in between statements by design, which is the construction that made "two songs" fire on the first full render of all four control runs of the swing combo (docs/v2/control-run1-analysis.md 6, 8). Untested in this genre; the result goes to the reviewer as context. `coherence.two_songs` is `"warn"`.
- form.general.R7: off. Reason: `tension.respiro_rise` is a DJ-genre check; a quiet statement here is not a breakdown that must rise. `tension.respiro_rise` is `"off"`.

## Ledger block, additions

- **Decisions:** the routine, one line per section with its declared fields; the handover and who takes it; the lift, if any; the ending.
- **Locked:** the routine and its per-section fields; the tempo ramp of the ending.
- **Open items:** stops and set-ups for Groove; the fills and the handover's tune for Parts; the `paraphrase` statements for Performance.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.chorus_grid` | each section between introduction and tag maps to whole sections of the chorus form | 100%; error | Wikipedia [V] | R1 |
| `form.chorus_total` (new) | the chorus-form letters the sections cover, over the form's length | 1 to 3 choruses; error | catalogue lengths; hand-tuned | R2 |
| `form.key_lift` (new) | key changes between sections (the charts' declared keys): count, size, position | at most 1; up 1 or 2 semitones; not before 40%; error | Wikipedia [V]; hand-tuned | R3 |
| `form.lead_handover` (new) | a chorus-mapped section not carried by the main lead; its bars; the lead's return | 4-16 bars; from 1.5 choruses; warn | Wikipedia; Classic FM [V]; hand-tuned | R4 |
| `form.chorus_change` | declared fields that differ between successive statements | at least 1; error | docs/JAZZ.md | R5 |
| `form.energy_curve` | declared against measured section loudness | correlation 0.7; span 3 LU; warn | hand-tuned | shared R3 |
| `coherence.two_songs` | existing | warn | this file | (shared R5, changed) |
| `tension.respiro_rise` | n/a | off | this file | (shared R7, off) |
| `form.bar_counts`, `form.references_resolve`, `seams.unprepared_swap`, `events.drought_bars`, `events.highlight_drought`, `loops.run_bars`, `form.simultaneous_roles` | as shared | shared defaults (roles: 6) | shared | shared R1, R2, R4, R6, R8 |

## Sources

- [V] Wikipedia, "White Christmas (song)", "Thirty-two-bar form", "Modulation (music)"; Classic FM; The Irish Times (URLs and dates in [reference.md](reference.md) "Sources"). Teachout's sentence was read as a search summary only (the page refused the request); scoredchanges.com was opened by the big-band research, not here.
- [R] docs/JAZZ.md "Form and arrangement"; docs/LESSONS.md; docs/v2/control-run1-analysis.md 6, 8; docs/genres/jazz_swing_combo/form.md.
