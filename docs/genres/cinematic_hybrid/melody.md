# Cinematic hybrid: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). Runs inside Song. Source ids resolve in the genre's README. The theme is the lead and must be singable: heard first small (one instrument, a soloist, a piano), then answered by everyone [R S4].

## Rules

- **melody.cinematic_hybrid.R1** [tool] The theme's range is at most 14 semitones. *Check:* `melody.range`, span 14. *Source:* singable [R S4]; a verified model theme spans one octave and moves almost entirely by step [R M5, S21]; 14 is hand-tuned; warn. A given tune is exempt (it is what it is).
- **melody.cinematic_hybrid.R2** [judge] The theme stands alone and has a head: it is complete as a single line (it needs no chord or second voice to be itself), it is stated whole in 4 to 16 bars, and the ledger names its head (the first one or two bars) as the fragment that may stand for it. *Source:* the shared core 2 [R S4]; the head as the hook (two bars are enough to name a tune: reasoned, no listening study) [R M5].
- **melody.cinematic_hybrid.R3** [guide] A fragment is not a phrase: when the form cuts the theme off, say so in the ledger; a quoted tune is otherwise cut only at its phrase boundaries, upbeats included. *Source:* [R M5]; shared melody.general.R12.
- **melody.cinematic_hybrid.R4** [guide] Know which phrase carries identity and which may be varied: state the recognisable phrase first, in a clear register on an exposed instrument; develop the least recognisable one. *Source:* hand-tuned, reasoned with no listening study [R M5].
- **melody.cinematic_hybrid.R5** [guide] A syncopation or an early entry in the theme is a gift to the form: the whole ensemble can arrive on it. *Source:* the arrival a beat early [R M2].

## Rule room

**Fixed 25% / free 75%.** The shared value. A given tune fixes Melody at 100% (the shared doc's own case).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1 (`melody.range`) | span 14 semitones (R1); given tunes exempt | hand-tuned |
| melody.general.R5 (`melody.phrase_rests`) | 8 bars (default) | shared |

## Shared rules, overridden

- melody.general.R2: applies except in `sounddesign`. Reason: the line there is a pulse or one repeated note. Source: [R S4]. `melody.interval_profile` is off in that strand (checks.json `strands`).
- melody.general.R6: applies except in `sounddesign`. Reason: as above; `melody.motif_recurrence` is off in that strand (checks.json `strands`).
- melody.general.R9: applies to an original tune; a given tune is exempt. Reason: its climax is where the source puts it. `melody.climax` skips a tune the brief records as `given` (its `given_exempt` parameter).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | shared | span at most 14; warn; off for a given tune | hand-tuned | R1 |
| `melody.interval_profile`, `melody.motif_recurrence` | shared | off in `sounddesign` | [R S4] | overrides |
| `melody.climax` | shared | off for a given tune | [I] | overrides |
