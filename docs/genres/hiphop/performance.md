# Hip hop: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). Full in `instrument` mode: v2's default puts an instrument lead where v1 left room for a rapper, and a programmed lead over a loop is where a beat goes stiff. Evidence: [reference.md](reference.md) CRAFT 1, 4, 5; C; G. Most of what follows is this config's reading of the craft brief for a lead; it is marked [I] where no source says it for an instrument.

## What is performed

- **The lead** (keys, bell, pluck, flute or reed, synth lead, a folk instrument, a chopped phrase): placement against the pocket, dynamics across the motif's repeats, articulation, slides.
- **Exposed lines:** the loop's main instrument where it stands alone (intro, breaks); a counter-melody.
- Not here: the drums' and the 808's feel (Groove); section filter rides (Detail).

## Rules

- **performance.hiphop.R1** [tool] The lead's placement follows the pocket: in swung strands (`golden`, `boombap`, `lofi`, `gfunk`) the lead's 16ths swing within 5 points of the hats' swing and its mean placement is 0 to +25 ms; in grid strands (`trap`, `rage`, `drill_*`) mean placement is within ±10 ms. *Check:* `performance.timing_feel`, with these bands. *Source:* the pocket per voice [R: reference.md CRAFT 1]; microtiming tolerance [R: steps/groove.md (Senn; Butterfield)]; the bands are hand-tuned [I].
- **performance.hiphop.R2** [tool] Repeats of the motif differ in performance: across consecutive statements, velocity shape, articulation or an ornament differs in at least one statement of every four. *Check:* `performance.repeat_variation`. *Source:* "repeats with small changes" [R: reference.md CRAFT 4]; performance.general.R14 as a measure; hand-tuned; warn.
- **performance.hiphop.R3** [tool] Glide and slide lengths lie in the idiom's range where used: 40-250 ms. *Check:* `performance.glide_range`. *Source:* 808 `glide_ms` 60 [R: reference.md "How to build it"]; G-funk's "high-pitched portamento saw wave synthesizer lead" [R: reference.md C]; the 250 ms ceiling is hand-tuned; warn.
- **performance.hiphop.R4** [judge] The lead leaves room: it does not play through every bar of a section. In each 8 felt bars it rests for at least two beats in a row, and the ledger says what is heard in those rests (the loop, the drums, a counter-line). *Source:* "Space. What you leave out is a decision" [R: reference.md CRAFT 1]; performance.general.R22 [R].
- **performance.hiphop.R5** [guide] Lay back before you decorate: a lead a few ms behind a tight snare reads as ease; ahead reads as urgency. *Source:* [R: reference.md CRAFT 1] [I for leads].
- **performance.hiphop.R6** [guide] Imperfection belongs: slight detune, a note bent into, the wow of a "sampled" instrument. "Slight detune and imperfection make it human." *Source:* [R: reference.md CRAFT 5].
- **performance.hiphop.R7** [guide] A chopped phrase is performed by its cuts: where the slice starts, how hard it is gated, a pitch step. Treat those as the articulation. *Source:* [R: reference.md G 1; "Mixing the voice", Chops] [I].

## Lead modes

- `vocal_ready`: no lead; the guide melody is exported; exposed lines still get dynamics. The shared rule performance.general.R10 applies.
- `voice`: the voice docs plug in ([docs/voice/](../../voice/)); the hook fragment, ad-libs and chops of [reference.md](reference.md) "Mixing the voice" are the vocabulary. The engine sings; it does not rap [R: reference.md G 3].

## Rule room

**Fixed 25% / free 75%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2 | bands of R1 | CRAFT 1; hand-tuned |
| performance.general.R6 | ornaments 0-15% of lead notes (slides, grace notes, bends); at most 2 in a row | hand-tuned |
| performance.general.R7 | lead loudness span at least 3 LU | hand-tuned (a dense genre) |
| performance.general.R9, R16 | not used (no improvised solos by default) | [I] |

## Shared rules, overridden

- performance.general.R4: applies only when the lead is a wind instrument or a voice (as shared). Reason: most leads here are keys, bells and synths, which do not breathe.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.timing_feel` | lead swing against the hats' swing; mean placement | within 5 points; 0 to +25 ms (swung strands) or ±10 ms (grid strands); warn | CRAFT 1; hand-tuned | R1 |
| `performance.repeat_variation` (new) | per motif statement: whether velocity shape, articulation class or ornaments differ from the previous statement | at least 1 in 4; warn | CRAFT 4; hand-tuned | R2 |
| `performance.glide_range` (new) | glide and slide durations on the lead | 40-250 ms; warn | reference.md; hand-tuned | R3 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.long_note_motion`, `performance.ornament_density`, `performance.loudness_span`, `performance.melody_intact`, `performance.breath`, `performance.vocal_ready` | as shared, values in the configured table | shared | shared | performance.general |
