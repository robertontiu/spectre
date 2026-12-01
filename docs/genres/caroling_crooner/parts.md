# caroling_crooner: Parts

Genre config for [docs/steps/parts.md](../../steps/parts.md). Read that doc whole first. This is the genre's **main step**: the arrangement around the lead. It writes the bass line, the comping, and everything the orchestra plays: pads, fills, counter-lines, doublings, the handover's tune, the introduction and the ending. It runs after Groove (the rhythm section's time exists) and before Performance.

## The one principle: the orchestra answers, it does not talk over

- "The horns fill in the gaps, usually punctuating rhythmically in between vocal entries." "If there are horns underneath a vocal, it's usually long-note or pad-based material so as not to detract from the vocal line." [V: Tom Walsh, Sound On Sound, "Top Brass" part 4]
- "Don't step on the singer." [V: Wayne Jackson of the Memphis Horns, same article]
- Too much writing lets bands "clutter up a number and get in a singer's way" [V: Marty Paich].
- Backgrounds "leave room for the soloist"; "Don't clutter up the backgrounds so much the soloist has to fight them"; unisons and octaves "to keep the texture light"; they "usually begin the second time around the A section" [V: Evan Rogers, "Solos & Backgrounds"].

The lead here is an instrument by default, and the same holds for it: where it sounds, the orchestra holds or rests; where it rests, the orchestra may move.

## The functions

Every track's function is named per section (parts.general.R10). The functions of this genre:

| Function | What it plays | Who | Notes |
|---|---|---|---|
| **bass** | `two` (beats 1 and 3, a skip note at most) or `walk` (quarters, chord tones on 1 and 3, an approach note on 4), as the form says | upright bass | E1-G2 for the time-keeping line [R: docs/genres/jazz_swing_combo/parts.md] |
| **comp** | sparse chords under the lead, a fill between its phrases | piano or guitar | not on all four beats; never doubling the tune; one comper at a time |
| **pad** | long notes: the chord, voiced close, moving by step from chord to chord | strings, trombones, flutes and clarinets, the wordless chorus | under the lead "long-note or pad-based material" [V: Walsh] |
| **fill / answer** | a short figure in the lead's rest: a string run up to the next phrase, two muted-brass notes, a celesta arpeggio, a flute turn | the answering voice the palette named; the seasonal colours | starts after the lead's note ends, finishes before its next entry |
| **counter-line** | a slow line against the tune, mostly in thirds and sixths with it or in contrary motion, in another register | violins above, or cellos and horns below | holds where the lead moves, moves where the lead holds [R: parts.general.R11] |
| **doubling** | the tune itself, at the unison or the octave, for a phrase | celesta or glockenspiel over the lead; flutes over violins | a colour for a phrase, not for a chorus [I] |
| **the handover's tune** | the tune, carried by the band while the lead rests | the answering voice, the string section, or the wordless chorus | the form names the section and the carrier |
| **introduction and ending** | the arranger's own idea, from the song's harmony | the orchestra and the colours | "an introductory riff" can be what the record is known by [V: The Irish Times, on Riddle] |

**The build.** The orchestra grows across the routine: rhythm section and one pad under the first statement, fills from the second A ("backgrounds 2nd time" [V: Rogers]), the fullest scoring for the return. "They help add excitement to the A theme's repetition and build" [V: Rogers]. The lead does not have to get louder for the return to be bigger.

**Voicing a pad.** Close position in the middle register; the top voice moves by step; the third and seventh (or sixth) present; no thirds below about F3 and no seconds below C3 (parts.general.R2). A string pad may sit above an instrument lead in the middle register (violins an octave over a tenor) or below a high one; it never shares the lead's octave on the same notes (parts.general.R5) [B: Adler, *The Study of Orchestration*, not re-opened; I].

**The wordless chorus** is an instrument (V2 section 9): "oohs" and "aahs" as a pad, or a phrase answer on a vowel. In the engine: the `choir` or `vox2` synth, or a singer track with `vox: "instrument"` whose parts carry vowels as `lyrics`.

## Modes

- `vocal_ready`: the guide stands in for the lead; every rule here reads the guide's notes. The vocal window (300 Hz-3 kHz) stays open under it (parts.general.R8).
- `voice`: as written; the instrument that would have led may be the answering voice.

## Rules

- **parts.caroling_crooner.R1** [tool] In `walk` sections the bass plays quarter notes with a chord tone on beats 1 and 3 in at least 90% of cases and the root on beat 1 at every chord change; in `two` sections it plays on beats 1 and 3 with at most one skip note per bar. *Check:* `bass.walking`. *Source:* the control brief of the swing combo [R]; hand-tuned, warn.
- **parts.caroling_crooner.R2** [tool] The comper does not play on all four beats of a bar in more than 10% of a section's bars, and at least one bar in eight is left silent or holds one stab. *Check:* `parts.comp_density`. *Source:* docs/v2/control-run1-analysis.md 4 [R]; hand-tuned, warn.
- **parts.caroling_crooner.R3** [tool] The orchestra's moving notes (shorter than a half note) start in the lead's rests: at most 40% of them start while a lead note sounds. Unison and octave doublings of the tune are not counted. *Check:* `parts.fills_in_gaps`. *Source:* Sound On Sound, "Top Brass" part 4 [V]; the 40% and the half-note line are hand-tuned, so the check warns until it is calibrated on a track.
- **parts.caroling_crooner.R4** [tool] The comper does not double the lead: comp notes that start with a lead note at the pitch class of the comp's top voice cover at most 10% of the lead's notes. *Check:* `parts.lead_doubling`. *Source:* the control brief of the swing combo [R]; hand-tuned, warn.
- **parts.caroling_crooner.R5** [tool] When two compers are cast, at most one of them plays chords in any statement. *Check:* `parts.one_comper`. *Source:* docs/JAZZ.md (Levine) [R].
- **parts.caroling_crooner.R6** [judge] Under the lead the orchestra holds or rests: in sections where the lead carries the tune, each orchestral track's declared function is pad, counter-line or doubling while the lead sounds, and its fills are placed in the lead's rests. Checked again after a Performance loop-back. *Source:* Sound On Sound, "Top Brass" part 4; Paich [V].
- **parts.caroling_crooner.R7** [judge] The orchestra builds across the routine: the return has more sounding orchestral tracks, or a higher top voice, than the first statement, and the first A of the first statement has no fills. The ledger names the reason for any departure. *Source:* Rogers, "Solos & Backgrounds" [V].
- **parts.caroling_crooner.R8** [judge] The handover's tune is played: in every section the form hands over, the track the form names as `lead` carries the tune (or the phrase the ledger names) and the main lead is silent. *Source:* [form.md](form.md) R4; Wikipedia "White Christmas (song)" [V].
- **parts.caroling_crooner.R9** [judge] The seasonal colours are punctuation: each sounds in fewer than half of the track's bars, and the ledger names where (the introduction, turnarounds, a doubled phrase, the ending). *Source:* [palette.md](palette.md) "Nearest wrong sounds" [I]; the half is hand-tuned.
- **parts.caroling_crooner.R10** [guide] Write the fills as questions and answers with the tune: take the tune's last interval and turn it. A fill that could follow any phrase belongs to none. *Source:* docs/steps/parts.md (counter-melodies complement the lead) [R]; [I].
- **parts.caroling_crooner.R11** [guide] One idea for the introduction, and bring it back in the ending. *Source:* The Irish Times on Riddle's introductory riff [V].
- **parts.caroling_crooner.R12** [guide] Shape the bass like a player: accents on the roots, a line that climbs into the bridge. *Source:* docs/v2/control-run1-analysis.md 4 [R].
- **parts.caroling_crooner.R13** [guide] Use unison and octaves for a moving line and voiced chords for impact; "know when to break out from unison ... into voiced chords" [V: Walsh].
- **parts.caroling_crooner.R14** [guide] "Simpler is better": when a background seems thin, try it against the lead before adding to it. *Source:* Mossman via docs/genres/jazz_bigband/workflow.md [R].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the bass feel per section, the comper's bounds, where moving notes may start, the build's direction, the handover. Free: every voicing, every fill, the counter-line, the introduction's idea, which colour sounds where.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| parts.general.R3 | defining tones: third and seventh (or sixth); the root may be absent from the comper | Levine [B] |
| parts.general.R4 | root on beat 1 at 95% of chord changes | the swing combo [R]; hand-tuned |
| parts.general.R5 | at most 10% (default); doublings named in the ledger are exempt | shared |
| parts.general.R6 | core roles as in [palette.md](palette.md); low-mid crowd limit 5 (bass, comper, lead, a string pad and trombones can all be there; the fix is the voicing, not the count) | hand-tuned |
| parts.general.R7 | mean voice motion at most 2.5 semitones for pads and comping | shared |

## Shared rules, overridden

- parts.general.R9: stays off (the default). Reason: pads and comping voicings are not independent part writing; a counter-line against the lead is checked by parts.general.R11.

## Ledger block, additions

- **Decisions:** per section, each track's function; the answering voice; the introduction's idea; the doubled phrases; where each colour sounds.
- **Locked:** the bass line; the pads' voicings; the handover's tune.
- **Open items:** fills that depend on how the lead phrases (for the X ↔ A loop-back); lines exposed enough to need Performance (the handover's carrier, the introduction).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.walking` | quarters, chord tones on 1 and 3, approach notes (`walk`); beats 1 and 3 (`two`) | 90%, 60%, 1 skip; warn | the swing combo; hand-tuned | R1 |
| `parts.comp_density` | bars with comp onsets on all four beats; silent or one-stab bars | at most 10%; at least 1 in 8; warn | control runs; hand-tuned | R2 |
| `parts.fills_in_gaps` (new) | share of the orchestra's moving notes that start while the lead sounds | at most 40%; warn | Sound On Sound [V]; hand-tuned | R3 |
| `parts.lead_doubling` | comp onsets doubling the lead's pitch class | at most 10%; warn | hand-tuned | R4 |
| `parts.one_comper` | compers playing chords per statement | at most 1; error | docs/JAZZ.md | R5 |
| `bass.follows_chart` | root on beat 1 | 95%; warn | hand-tuned | shared R4 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz | at most 5; warn | hand-tuned | shared R6 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `clarity.masked_share`, `clarity.role_empty`, `parts.voice_motion`, `parts.vocal_window` | as shared | shared defaults | shared | shared R1-R3, R5-R8 |

## Sources

- [V] Sound On Sound, "Top Brass" part 4; "Marty Paich: Arranging for Vocalists"; E. Rogers, "Solos & Backgrounds"; The Irish Times; Wikipedia "White Christmas (song)" (URLs and dates in [reference.md](reference.md) "Sources").
- [R] docs/genres/jazz_swing_combo/parts.md; docs/genres/jazz_bigband/workflow.md (Mossman); docs/v2/control-run1-analysis.md 4; docs/JAZZ.md; docs/V2.md section 9.
- [B] S. Adler, *The Study of Orchestration*; M. Levine (1995). Not re-opened.
