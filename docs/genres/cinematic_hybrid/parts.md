# Cinematic hybrid: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). Runs merged with Groove ([workflow.md](workflow.md)): this is the genre's main craft, orchestration and layering, with the percussion written as sections of the orchestra. **The bass lives here.** Layer roles and what each must not do: [palette.md](palette.md). Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Ostinato | strings in 16th-note spiccato or marcato figures on one or two pitches, doubled in octaves; low strings and piano doubling the lowest note; a pulse synth on the same grid in the hybrid strand; a tick or pulse instead in the 2017- variant | [R S5, S6, S10]; "Ostinati" below |
| Theme doublings | horns first (4-8 in unison or octaves), then strings in octaves, then choir and trumpets on top | [R S5, S21]; palette.md "Layer roles" |
| Brass ranges (sounding) | horn about B1-F5; trumpet in B♭ about E3-B♭5; tenor trombone E2-F5; bass trombone to B♭1; tuba about D1-F4. Timpani: write F♯2-G3. Braam: C2-G2 | [R S17]; docs/MANUAL.md |
| Percussion grid | big drums on a slower grid (half notes, dotted figures) than the 8th and 16th ostinati; hits on the downbeats of act changes | [R S8]; hand-tuned |
| Stacked hits | one layer moved 10-25 ms so they read as an ensemble | [R S5] |
| Low mids in the tutti | a past tutti measured 9 sources within 10 dB at 150-400 Hz and it stayed crowded | [R M2] |

## Rules

- **parts.cinematic_hybrid.R1** [tool] Every brass, timpani and braam note lies inside the ranges above (the pool carries them). *Check:* `parts.range`. *Source:* [R S17]; docs/MANUAL.md "Orchestra and trailer".
- **parts.cinematic_hybrid.R2** [tool] The ostinato stays out of the theme's octave: in sections where both sound, the pitch range of a part with the function `ostinato` and the range of the theme's top line overlap by at most 3 semitones. Declared doublings of the theme are exempt. *Check:* `parts.register_overlap` (new). *Source:* palette.md "Layer roles" (hand-tuned there); 3 semitones is hand-tuned; warn.
- **parts.cinematic_hybrid.R3** [tool] A stack of percussion layers struck together is scattered: where two or more drum or impact tracks hit the same beat, at least one layer is offset by 10-25 ms, unless the instrument is itself an ensemble model (`taiko`). *Check:* `groove.stack_scatter` (new). *Source:* [R S5]; warn.
- **parts.cinematic_hybrid.R4** [tool] In the climax no more than 6 sources lie within 10 dB of each other at 150-400 Hz, no stem is more than 90% masked, and no core role is empty. *Checks:* `clarity.lowmid_crowd` (6), `clarity.masked_share`, `clarity.role_empty`. *Source:* the shared limit of 4 is hand-tuned for band genres; a tutti is denser; a past tutti's 9 was heard as crowded [R M2]; 6 is hand-tuned between them; warn.
- **parts.cinematic_hybrid.R5** [tool] The bass voice (the lowest sustained part: contrabasses, low brass or the synth bass) plays the chart's root or stated bass note on chord onsets in at least 80% of cases. *Check:* `bass.follows_chart`. *Source:* shared parts.general.R4.
- **parts.cinematic_hybrid.R6** [tool] Percussion feel: drum ensembles declare scatter (several players, or a structured humanizing), not one quantised sample; no track declares swing. *Check:* `groove.feel_declared`. *Source:* hand-tuned (performance.md "Characteristic imperfection"); [R S5, S11]; ranges hand-tuned (player scatter 8-25 ms).
- **parts.cinematic_hybrid.R7** [judge] A motor runs through the build and the climax: the ledger names the part that carries the momentum in each of those acts (a string ostinato, a pulse, a percussion pattern), and that part does not stop inside the act except at a declared boundary or stop. *Source:* the shared core 3 [R S4, S8]; the ostinato never stops during a relay [R M5].
- **parts.cinematic_hybrid.R8** [judge] The low end has one owner at a time: for each act the ledger says which source owns the band below 60 Hz (the sub, the big drums and impacts, or the basses and tuba), and where two of them sound together it says which is high-passed or ducked. *Source:* palette.md "Layer roles" (hand-tuned there) [R S5].
- **parts.cinematic_hybrid.R9** [tool] The merged step `[parts, groove]` changes only the `parts` and `groove` layers, and both pass their own checks. *Check:* `scope.layer_ownership`, configured with both layers. *Source:* V2 2.1 [R].
- **parts.cinematic_hybrid.R10** [guide] Add weight statement by statement: each restatement of the theme keeps the tune and adds counterpoint and players. Keep trumpets and timpani for the full statement. *Source:* a symphonic theme's own relay [R S21, M5].
- **parts.cinematic_hybrid.R11** [guide] One continuous countermelody through the hand-offs can become the descant of the climax; soloists return at the climax and double or decorate, they do not vanish. *Source:* [R M5]. A past descant sat 5-8 dB under the orchestra, felt more than heard [R M2]: decide its level on purpose.
- **parts.cinematic_hybrid.R12** [guide] The choir chants or sustains without words over a full orchestra; in the hybrid strand it is a texture and a hit. *Source:* [R S4, S8, S10].
- **parts.cinematic_hybrid.R13** [guide] A military snare ostinato or a march meter in the triumph reads as a war film. *Source:* hand-tuned [R M5].
- **parts.cinematic_hybrid.R14** [guide] When the chart turns, every part turns on that beat: ostinato, basses, sub and pad with the brass and choir. *Source:* [R M2]; shared parts.general.R13 is the floor.

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R2 (`parts.low_interval_limit`) | default; octaves and fifths low is the orchestral habit | shared |
| parts.general.R5 (`parts.lead_clearance`) | default; R2 adds the ostinato | |
| parts.general.R6 (`clarity.lowmid_crowd`) | 6 in the climax (R4) | hand-tuned |
| parts.general.R7 (`parts.voice_motion`) | ostinato and theme-doubling parts exempt (parallel octaves are the sound) | [R S5, S8] |
| parts.general.R9 (`parts.parallels`) | off | parallel octaves are idiomatic |
| groove.general.R5 (`groove.syncopation_index`) | off: no kit pattern (on in `pop`) | [I] |
| groove.general.R10 (`loops.run_bars`) | 8; an ostinato that repeats while layers enter is caught by the events check, not this one, where the form declares `"loop": "long"` for the motor | rule of room 3 |

## Ostinati, percussion, brass, choir

**Ostinati** [R S5, S6]: strings in 16th-note spiccato or marcato figures on one or two pitches, doubled in octaves; low strings and piano doubling the lowest note; a synth arpeggio or pulse locked to the same grid in the hybrid strand; the short, marcato strings pushed forward with saturation so they stick above the percussion; a transient designer on spiccato and staccato strings. The 2017-2026 variant replaces the string ostinato with a tick or pulse [R S10].

**Percussion** [R S11, S5]: drum ensembles recorded or sampled as rooms full of drums; trailer drums bombastic across blockbuster previews; stacked hits with one layer moved 10-25 ms so they read as an ensemble, not a sample. Roles (hand-tuned, from the instrumentation): taiko and large drums (the body, 50-150 Hz, room), toms (the patterns), timpani (pitched, rolls and the tonic-dominant hits of the climax), snare ensembles (military colour, a war-film risk: R13), cymbal swells (suspended cymbal rolls into downbeats), electronic impacts and sub booms (the transient and the floor), risers, reverse swells and whooshes (the transitions).

**Brass** [R S5, S17]: horns carry the theme, usually 4-8 in unison or octaves (heroic), stopped or *cuivré* for menace; trombones and tuba as low chords, swells and the braam's acoustic layer; trumpets for fanfares and the top of the climax (a symphonic relay adds trumpets and timpani only for the full statement of the theme [R S21]). Brass competes with the heaviest percussion and hybrid layers, so it is given slight saturation and separated by EQ and level. Ranges (sounding): horn about B1-F5, trumpet in B♭ about E3-B♭5, tenor trombone E2-F5 (pedals lower), bass trombone to B♭1, tuba about D1-F4.

**Choir** [R S4, S8, S10]: the 2000s sound is a large choir chanting on Latin or invented syllables; in the hybrid strand the choir is a texture and a hit ("ah" stabs on downbeats); in 2017-2026 solo and processed voices. Here the choir is the engine's own wordless `vox2choir` and `choir`, an instrument role, not a voice.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.range` | shared | pool ranges (brass, timpani, braam as above); error | [R S17] | R1 |
| `parts.register_overlap` (new) | overlap in semitones between the pitch range of `ostinato` parts and the theme's top line, per section | at most 3; warn | hand-tuned | R2 |
| `groove.stack_scatter` (new) | for drum and impact tracks hitting the same beat: the largest onset offset between layers | 10-25 ms on at least one layer; warn | [R S5] | R3 |
| `clarity.lowmid_crowd` | shared | more than 6 in the climax; warn | hand-tuned | R4 |
| `clarity.masked_share`, `clarity.role_empty` | shared | 90%; core roles of palette.md | shared; eqmaps.json | R4 |
| `bass.follows_chart` | shared | 80%; warn | hand-tuned | R5 |
| `groove.feel_declared` | shared | straight; ensemble scatter 8-25 ms or structured humanizing; error | hand-tuned | R6 |
| `scope.layer_ownership` | configured: `parts` and `groove` | error | V2 2.1 | R9 |
