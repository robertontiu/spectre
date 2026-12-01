# Hip hop: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). A **light** step after Groove. The bass is not here. Evidence: [reference.md](reference.md) "Configuration" (Role), CRAFT 4, 6.

## What is written here

- A **counter-melody** in the lead's or motif's gaps (a named step in a trap tutorial [V: Native Instruments, "Create a counter melody"]).
- The **hook's added layers** as notes: a second voicing, strings or a choir pad under the loop, an octave line.
- **Verse versions** of the music: the loop thinned (fewer notes, a lower register, the pad only).
- Stabs (brass, strings) in the Atlanta strands [R: reference.md C].

## Rules

- **parts.hiphop.R1** [tool] In `vocal_ready` and `voice` modes the vocal window is open in verses: `parts.vocal_window` passes in every verse section. *Check:* `parts.vocal_window`. *Source:* "nothing busy in 300 Hz-3 kHz" [R: reference.md "Aggressive hip hop"; CRAFT 4]; shared threshold, hand-tuned.
- **parts.hiphop.R2** [tool] No part reaches below 100 Hz. *Check:* `clarity.low_end_owner`. *Source:* [R: reference.md "EQ map"; CRAFT 8].
- **parts.hiphop.R3** [judge] The verse is simpler than the hook in the music: for each verse the ledger names what the music loses against the hook (a layer, notes, a register), and the parts written for the verse have fewer sounding notes per bar than the hook's. *Source:* "the verses leave room for a rapper: a simpler beat ... the hook is the fullest version of the beat"; "Aggression in a verse comes from the drums and the bass, not from a busy lead" [R: reference.md "Configuration", Role; "Aggressive hip hop"].
- **parts.hiphop.R4** [guide] Few parts: a beat is few parts, each of two or three sources. Add a part only for a named gap. *Source:* [R: reference.md "Layer roles"; PRODUCTION.md 1].
- **parts.hiphop.R5** [guide] Melodic elements sit under the drums. Write parts that do not need to be loud. *Source:* [R: reference.md CRAFT 8].

## Rule room

**Fixed 50% / free 50%**, as shared, as bounds only. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- parts.general.R4: off. Reason: the bass is in Groove.
- parts.general.R7: applies only in `golden`, `boombap`, `lofi`, `pluggnb`; `parts.voice_motion` runs as a warning in every strand and the other strands' result is waived in review. Reason: loop chords in trap and drill are block triads or a sample-like stab; voice motion is not the idiom. Source: [I].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.vocal_window` | as shared, in verse sections; in `voice` mode too | at most 1.5; warn | hand-tuned | R1 |
| `clarity.low_end_owner` | parts stems below 100 Hz | 12 dB down; warn | reference.md | R2 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd` | as shared | shared | shared | parts.general |
