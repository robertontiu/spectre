# jazz_swing_combo: Melody

Genre config for [docs/steps/melody.md](../../steps/melody.md). Read that doc whole first. Here the melody is **the head**: the composed tune, one chorus long, written on the changes Harmony locked. The solos are not written here: they are created in Performance (V2 2.1).

## The head

- **One chorus, in the chorus form's sections.** In an AABA form the three A sections are the same tune with different endings; the bridge contrasts. The control brief fixed this as: every A section uses the same rhythm for its first 6 bars, the last A's bars 7-8 may differ and land on the tonic, and the head's highest note is in the bridge [R: prompts/control/fixed-point.md; held by all four runs].
- **Stated plainly.** The head is written so it can be played straight the first time and bent the last time; the bending (paraphrase, scoops, lay-back) is Performance's [R: JAZZ.md "The voice", Berliner].
- **Written in even eighths.** The swing is not in this layer. Groove sets each player's ratio and Performance places the lead (melody.general.R8). Write the eighth-note grid; a triplet or a sixteenth figure is an ornament and belongs to Performance.
- **It breathes.** A horn or a singer has to breathe, and the comper answers in the gaps. In session 027 every phrase left beat 1 empty for the piano, and every answer had a beat of nothing before and after it [R: session 027 entries 1, 4, 12].
- **Not a run.** No more than 8 eighth notes in a row at medium tempo: more reads as "bebop showing off", the brief's wrong feeling [R: the control brief]. The `idiom: bebop` config lifts this to 16 [hand-tuned].
- **Room at the top.** The head stays under the instrument's ceiling so the solo can go higher: the control brief kept the tenor between F3 and D5 sounding, inside its A♭2-E5 [R]. The `sax` has no altissimo [R: LESSONS.md session 021].

**A given tune** (`tune: given`): the notes are parsed from the owner's file, never retyped, and whichever instrument carries the tune plays exactly those notes (session 021: 395 of 395 within 0.4 semitone) [R: LESSONS.md session 021]. melody.general.R7 and R12 apply unchanged. Transposition to suit the lead's range is declared.

**A duet** (two leads): the head belongs to one horn at a time; the support line under it (guide tones) is a Part, not a second melody [R: LESSONS.md session 021]. See [parts.md](parts.md).

## Lead modes

- `vocal_ready`: the head is the guide melody. Keep it inside the brief's voice range and to rhythms a singer can carry: 1-3 syllables a second, **never sixteenths**; a swung eighth at 150 bpm lasts about 150 ms and is the shortest note that can take a syllable [R: JAZZ.md "What the engine's voice can do"].
- `voice`: as `vocal_ready`, plus the voicebank's range. For `hanami-ro` write A3-D5 (F#4-B4 the sweet spot); female only, since no male Romanian voice exists; put long notes on a, o, e and ă, keep î/â short and low, give the final non-syllabic i no note, and put stress on strong beats or long notes [R: JAZZ.md "What the engine's voice can do"; docs/voice/languages/ro.md].

## Rules

- **melody.jazz_swing_combo.R1** [tool] The head lies inside the lead's writing range: for the tenor F3-D5 sounding, for other leads the pool range less a major second at the top. *Check:* `melody.range`. *Source:* the control brief [R]; LESSONS.md session 021 (no altissimo) [R]; the margin is hand-tuned.
- **melody.jazz_swing_combo.R2** [tool] No run of more than 8 consecutive eighth notes (16 with `idiom: bebop`). *Check:* `melody.eighth_run`. *Source:* the control brief [R]; hand-tuned.
- **melody.jazz_swing_combo.R3** [tool] In a chorus form with repeated sections, each repeat of a section shares the first statement's onset rhythm over at least its first three quarters (6 of 8 bars). *Check:* `melody.section_rhythm_match`. *Source:* the control brief [R]; hand-tuned.
- **melody.jazz_swing_combo.R4** [tool] The head's highest note falls in the contrasting section (the bridge of an AABA) or, in a form without one, in the last third of the chorus. A given tune is exempt. *Check:* `melody.climax`. *Source:* the control brief [R]; hand-tuned.
- **melody.jazz_swing_combo.R5** [tool] The head has a rest of at least one beat in every 4-bar phrase when the lead is a wind instrument or a voice. *Check:* `melody.phrase_rests`. *Source:* breath; session 027 [R]; the length is hand-tuned.
- **melody.jazz_swing_combo.R6** [judge] The head's sections map onto the chorus form of the harmony layer: every section of the form has its melody, repeats of a section restate the same material (a changed ending is allowed), and the contrasting section is audibly different material (another rhythm or register). *Source:* JAZZ.md "Form and arrangement" [R]; the control brief [R].
- **melody.jazz_swing_combo.R7** [judge] The head is the session's own tune unless the brief says `tune: given`: the ledger does not name a source tune, and where it names a given tune the layer is the parsed file. *Source:* ORCHESTRATION.md standing rule 13 (via the control brief) [R]; LESSONS.md session 021 [R].
- **melody.jazz_swing_combo.R8** [guide] Find the note that is in every chord and let the tune keep coming back to it. *Source:* session 027 [R].
- **melody.jazz_swing_combo.R9** [guide] Call and answer inside the tune: a phrase, then a shorter answer, with a beat of nothing between them. The comper gets the gaps. *Source:* session 027 [R]; JAZZ.md "Role of the instrumental" [R].
- **melody.jazz_swing_combo.R10** [guide] Let a held note say more than a run. *Source:* prompts/control/fixed-point.md, "Your hand" [R].
- **melody.jazz_swing_combo.R11** [guide] One note of the key can be withheld from the tune and given late (the tonic only at the very end). *Source:* session 022 [R].
- **melody.jazz_swing_combo.R12** [guide] Blue notes (the flat third, fifth and seventh over a major or dominant chord) are colour, not errors; use them where the feeling is the blues. *Source:* [B: Levine 1995].

- **melody.jazz_swing_combo.R13** [tool] The head leaves space: over each section of the chorus the lead sounds for at most 85% of the time. A given tune is exempt. *Check:* `melody.sounding_share`. *Source:* measured on the control runs: 0.68-0.77 in the three better-ranked runs, 0.95 in the weakest, whose horn "never rests" (control-run1-analysis.md 4) [R]; the 85% line is hand-tuned between them.

## Rule room

**Fixed 25% / free 75%** for an original head (the shared value). Fixed: bounds only (range, run length, rests and sounding share, where the top note is, the repetition scheme of the sections). Free: the line. All four control runs held bounds of this kind at no cost, and the line itself carries the largest measured differences between them (control-run1-analysis.md 4, 7) [R].

**Fixed 100%** for a given tune. Reason: the notes are the parsed file's (melody.general.R7).

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| melody.general.R1 | the writing range of R1 above; span at most 19 semitones | above |
| melody.general.R4 | at least 70% on beats 1 and 3, with the tension table of [harmony.md](harmony.md); blue notes count as allowed when the brief names the blues | Levine [B]; hand-tuned |
| melody.general.R5 | longest run without a rest: 4 bars; the rest at least one beat (wind and voice leads) | R5 above |
| melody.general.R6 | at least 40% of the head's 4-note cells recur (default) | shared |
| melody.general.R9 | highest pitch at most 2 times per chorus; position as R4 above | the control brief |

## Ledger block, additions

- **Decisions:** the head's motif; the note it returns to, if any; where its top note is; the rests left for the comper.
- **Locked:** the head's pitches and rhythm. Performance may paraphrase it only where the form marks a statement `paraphrase` ([performance.md](performance.md)).
- **Open items:** the octave Parts must keep clear; phrases a singer could not breathe (in `vocal_ready`).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | the head against the lead's writing range | tenor F3-D5; else the pool range less 2 semitones at the top; error | the control brief; hand-tuned | R1 |
| `melody.eighth_run` (new; also Performance) | the longest run of consecutive eighth notes (or shorter values) with no rest and no longer note | at most 8 (16 with `idiom: bebop`); error | the control brief; hand-tuned | R2 |
| `melody.section_rhythm_match` (new) | per repeated section, the share of bars whose onset pattern equals the first statement's | at least 75% of bars; warn | the control brief; hand-tuned | R3 |
| `melody.climax` | position of the highest pitch in the chorus | in the section marked contrasting, or the last third; at most 2 times; warn | the control brief; hand-tuned | R4 |
| `melody.phrase_rests` | the longest stretch without a rest of one beat | at most 4 bars; error | hand-tuned | R5 |
| `melody.sounding_share` (new; also Performance) | the lead's sounding time over section time, from the written notes | at most 0.85 per section of the head; warn until calibrated | control runs, measured; line hand-tuned | R13 |
| `melody.chord_fit` | strong-beat notes against chord tones and allowed tensions | at least 70%; warn | hand-tuned | shared R4 |
| `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence`, `melody.given_intact`, `melody.notes_only` | as shared | shared defaults | shared | shared R2, R3, R6-R8 |

## Sources

- [R] prompts/control/fixed-point.md (writing rules); docs/JAZZ.md "The voice", "Form and arrangement"; docs/LESSONS.md session 021; sessions 022, 027 (journals, state.md); docs/voice/languages/ro.md.
- [B] M. Levine (1995), *The Jazz Theory Book*. Not re-opened.
