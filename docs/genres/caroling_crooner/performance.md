# caroling_crooner: Performance

Genre config for [docs/steps/performance.md](../../steps/performance.md). Read that doc whole first. Here Performance makes the lead **croon**: an instrument played the way these singers sang, then the exposed orchestral lines. No solo is improvised in this genre; the nearest thing is the freer second statement.

## What crooning is, for an instrument

- "A crooner is a singer who performs with a smooth, intimate style"; "The microphone made a more personal style possible"; before it, "singers had to project to the rear seats of a theater" [V: Wikipedia "Crooner"]. The style is close and quiet, never projected.
- A reviewer of the revival's best-selling Christmas record: "smooth and steady, his lines wrap around these familiar pieces like fine ribbon" [V: BBC, quoted in Wikipedia "Christmas (Michael Bublé album)"].
- For the instrument that takes the singer's place this means: legato, the soft end of the tone (breath, subtone), long notes that start straight and take a vibrato late, phrases that end early enough to breathe, and a placement a little behind the beat.

**Placement and swing (carried from the jazz research).** Soloists and singers sit behind the beat by a steady amount and swing less than the drums: downbeats about 25-30 ms late at medium tempo, the swung offbeats landing with the ride's; soloists mostly under 1.5:1 [R: docs/JAZZ.md, from Friberg & Sundström 2002 and Nelias et al. 2022; carried in reference.md]. The numbers were measured on jazz soloists; a crooner's "back phrasing" is usually described as larger and freer [B: W. Friedwald, *Sinatra! The Song Is You*, not opened], and no measurement of it was found. The bands below are therefore wide and the check warns.

| Feel | Lead `push_ms` | Lead `swing8` |
|---|---|---|
| `swing`, `bounce` (100-170) | +15 to +40 | at least 0.04 under the ride's; at most 0.64 |
| `ballad` (60-100) | +15 to +60; single phrases the ledger marks `float` up to +80 | straight or as the brushes |
| `waltz` | +15 to +40 | as `swing` |

**The two statements.** The first is the tune as written: "stated plainly first" [R: the control brief of the swing combo]. The return may be bent where the form marks `paraphrase`: entries delayed or anticipated by up to a beat, a note held over, a turn before a long note. The pitches and their order stay (performance.general.R8).

**Dynamics.** The lead's loud end is used once, in the return. The orchestra makes the return bigger ([parts.md](parts.md) "The build").

**The exposed lines** (performance.general.R15): the handover's carrier, the introduction's figure, a counter-line in the strings. Each is phrased like a lead for as long as it is exposed: a dynamic shape, a breath or a bow change at the phrase end.

## Voice mode (experimental; only when the prompt asks Spectre to sing words)

The sung vocal replaces the instrument lead (V2 section 9); this genre keeps no instrument lead beside it. What applies:
- **Voices.** `hanami-male` (dark, soft, covered; "tender, calm, sincere, intimate; ballad"; write B2-E4) is the nearest thing to a crooner the catalogue has; `hanami` (female, warm, clear; A3-D5) for a female lead [R: docs/voice/VOICES.md]. There is no trained male singer in `hanami-male`: "expect a soft" voice, not a baritone's ring [R: same].
- **Timing.** The singer track goes through the same `push_ms` and `swing8` as any track; keep `humanize_ms` at 2-4. One to three syllables a second; no syllable on a note shorter than a swung eighth [R: docs/genres/jazz_swing_combo/performance.md "Voice mode"].
- **No scoop and no delayed vibrato** exist as controls; `svs_vibrato` at 0.6-0.8 gives a straighter tone [R: same; untested on this material].
- **Mixing the voice, intelligibility and the choir research:** [docs/voice/MIXING.md](../../voice/MIXING.md) and, for carol words, [docs/genres/caroling/reference/voice-mode.md](../caroling/reference/voice-mode.md). The checks marked for voice mode switch on (`performance.breath` for the voice family, the voice's range in `melody.range`).
- **Terms:** the voicebank's terms allow religious works unless they proselytise [R: docs/genres/jazz_swing_combo/performance.md]. A carol's own words are within that; ask the owner when unsure.
- **Honest status:** no track of this genre has been sung by the engine. Session 012 (a caroling track with a choir texture) and session 021 (a swing carol, released instrumental after the sung version did not convince the owner) are the nearest evidence [R: docs/LESSONS.md].

A wordless chorus is not voice mode: it is an instrument and is performed like a pad ([parts.md](parts.md)).

## Rules

- **performance.caroling_crooner.R1** [tool] The lead sits behind the beat by a steady amount: its `push_ms` is in the band of the table above for the tempo. *Check:* `performance.offbeat_lock`. *Source:* Nelias et al. 2022; Friberg & Sundström 2002, via docs/JAZZ.md [R]; the bands are widened by hand for this genre, so the check warns.
- **performance.caroling_crooner.R2** [tool] In a swing feel the lead's swing is lighter than the ride's: its `swing8` is at least 0.04 under the ride's and not above 0.64. *Check:* `groove.swing_spread`. *Source:* soloists swing less than the drums [R: docs/JAZZ.md]; values hand-tuned, warn.
- **performance.caroling_crooner.R3** [tool] The lead leaves space: its sounding share is at most 0.85 over any statement. *Check:* `melody.sounding_share`. *Source:* the swing combo's control runs [R]; warn.
- **performance.caroling_crooner.R4** [tool] No one inflection is a habit: ornaments sit on at most 15% of the lead's notes, and the same ornament ends at most a quarter of its phrases. *Check:* `performance.ornament_density`. *Source:* docs/v2/control-run1-analysis.md 4 (45 falls against one) [R]; "smooth and steady" [V]; the limits are hand-tuned.
- **performance.caroling_crooner.R5** [judge] The first statement is plain and the return may be bent: in a statement marked `plain` the performed onsets stay at their written places apart from the steady placement, and ornaments are few; any moved note is in a statement the form marks `paraphrase`, where pitches and their order still hold. *Source:* the control brief of the swing combo [R]; Berliner via docs/JAZZ.md "Paraphrase" [R].
- **performance.caroling_crooner.R6** [judge] The handover's carrier is performed as a lead for as long as it carries the tune: it has phrase dynamics (more than two velocity levels per phrase) and a gap at each phrase end. *Source:* performance.general.R15; docs/v2/control-run1-analysis.md 4 (the unperformed second soloist of the weakest run) [R].
- **performance.caroling_crooner.R7** [guide] Sing on the instrument: breath, a note held with a late vibrato, a phrase that ends before the bar does. *Source:* prompts/control/fixed-point.md [R].
- **performance.caroling_crooner.R8** [guide] Start the return's phrases a little later than the first statement's and let them catch up by the phrase end. If the delay can be heard as lateness, it is too big. *Source:* Nelias et al. via docs/JAZZ.md [R]; Friedwald [B].
- **performance.caroling_crooner.R9** [guide] Keep the soft end for the first statement and give the one loud phrase to the return's top note. *Source:* session 027 of the swing combo [R].
- **performance.caroling_crooner.R10** [guide] Leave the last word to the colour: let the lead's final note fade under the celesta or the chime, not over it. *Source:* [I].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: the placement band, the swing relation, the space, the plain first statement. Free: every phrase's shape, every inflection, how the return is bent.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| performance.general.R2 | a declared constant placement (R1); SD around it at most 8 ms; maximum 60 ms (a `float` phrase up to 80) | docs/JAZZ.md [R]; hand-tuned |
| performance.general.R4 | wind and voice leads: at most 10 s without a gap of 250 ms (default) | shared |
| performance.general.R5 | vibrato with a delayed onset on long notes; default shares | docs/JAZZ.md "Late vibrato" [R] |
| performance.general.R6 | ornament band 0-15% (R4 above) | above |
| performance.general.R7 | lead loudness span at least 4 LU (default) | shared |
| performance.general.R8 | 100% for a given tune and for `plain` statements; in `paraphrase` statements pitch order 100%, onsets may move by up to one beat | docs/JAZZ.md [R]; the beat is hand-tuned |

## Shared rules, overridden

- performance.general.R9: off at this step. Reason: no solo is improvised in this genre; the lead plays the composed tune, whose fit is checked in Song (`melody.chord_fit` at harmony and melody). `melody.chord_fit` is `"off"` at the performance step.

## Ledger block, additions

- **Decisions:** the lead's `push_ms` and `swing8` per feel; how the return differs from the first statement; the exposed lines and how each was phrased.
- **Locked:** the lead's placement.
- **Open items:** fills that now collide with a delayed entry (for the X ↔ A loop-back).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.offbeat_lock` | the lead's `push_ms` against the tempo band | 55-100: +15 to +60; 100-180: +15 to +40; warn | docs/JAZZ.md; hand-tuned | R1 |
| `groove.swing_spread` | ride `swing8` minus lead `swing8`; the lead's value | at least 0.04; at most 0.64; warn | docs/JAZZ.md; hand-tuned | R2 |
| `melody.sounding_share` | the lead's sounding time per statement | at most 0.85; warn | control runs | R3 |
| `performance.ornament_density` | ornaments per note; runs of one kind | 0-15%; warn | hand-tuned | R4 |
| `performance.timing_feel` | lead onsets against nominal positions | SD at most 8 ms; max 60; error | docs/JAZZ.md; hand-tuned | shared R2 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.breath`, `performance.long_note_motion`, `performance.loudness_span`, `performance.melody_intact`, `performance.vocal_ready` | as shared | shared defaults | shared | shared R1, R3-R5, R7, R8, R10 |
| `melody.chord_fit` (at this step) | n/a | off | this file | (shared R9, off) |

## Sources

- [V] Wikipedia, "Crooner", "Christmas (Michael Bublé album)" (URLs and dates in [reference.md](reference.md) "Sources").
- [R] docs/JAZZ.md "The swing feel in numbers", "Paraphrase", "Late vibrato"; docs/genres/jazz_swing_combo/performance.md; docs/voice/VOICES.md, MIXING.md; docs/genres/caroling/reference/voice-mode.md; docs/LESSONS.md sessions 012, 021; docs/v2/control-run1-analysis.md 4.
- [B] W. Friedwald (1995), *Sinatra! The Song Is You*. Not opened.
