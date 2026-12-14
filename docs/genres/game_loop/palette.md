# game_loop: Palette

Genre config for [docs/steps/palette.md](../../steps/palette.md). Runs **early**, right after the Brief ([workflow.md](workflow.md)): it builds the template the loop is written into and assigns every instrument to a delivery layer. It writes no notes. Source ids resolve in [README.md](README.md).

## The template

Roles (EQ map vocabulary; `engine/eqmaps.json` `game_loop`): `pluck` (harp, hammered dulcimer), `low-strings`, `strings`, `lead` (the flute), `choir`, `pad`, `kick` (the low drum), `perc` (frame drums), `hats` (the shaker), `return`.

**Core roles** (for `clarity.role_empty`): `pluck` (or `keys`), one of `low-strings`, `pad`, `strings`, and one of `perc`, `kick`. A brief whose `layers` line leaves out `drums` says so, and the third core role is then a declared absence.

## The four layers

Every track belongs to exactly one delivery layer. The layer is declared with the cast (in the palette's ledger block and, at the Mix, in `mix.marks.loop_layers`, which the loop tool reads).

| Layer | Pool roles | What it supplies | What it must not do |
|---|---|---|---|
| `pulse` | `harp`, `hammered_dulcimer` | time, key and the figure: the identity at its lightest | go silent (it is the layer the game always plays) |
| `bed` | `strings_low`, `contrabass`, `strings`, `choir_pad`, `pad` | the harmony as slow sound | carry rhythm that only makes sense with the pulse |
| `drums` | `taiko` or `bass_drum`, `frame_drum`, `shaker`, `timpani` | weight and intensity | carry anything pitched the harmony depends on |
| `melody` | `wooden_flute` or `flute`, `choir_line`, any answering line | the motif | carry the harmony's only third or the time |

## The pool as cast

`engine/genres/game_loop/pool.json`; ratings in `engine/third_party.json` [R S18, M4].

| Role | Definition | Notes for the cast |
|---|---|---|
| `harp` | `harp.vcsl` (fallback own `pluck`) | two dynamics; a glissando is fast single notes |
| `hammered_dulcimer` | `dulcimer.msgeneral` (fallback own `cimbalom`) | a General MIDI patch: one layer, no rolls. Rated positive against recorded dulcimer notes; the own synth is 15.5 dB off and rings five times too long, so it is the fallback only |
| `strings_low`, `contrabass`, `strings` | VSCO 2 CE cellos, contrabass, ensemble | sustained with vibrato; the ensemble for a soft pad |
| `wooden_flute` | own `nai` | a breath-and-pipe model, the folk pools' flute |
| `flute` | `flute.vsco` (fallback own woodwind) | a concert flute: the non-vibrato articulation is the nearer colour |
| `choir_pad`, `choir_line` | own `choir`, `vox2choir` | wordless and synthesised: instruments (no words, no singing) |
| `pad` | own `pad` | a drone or a soft floor under the low strings |
| `frame_drum` | `perc.framedrum.vcsl.damped` | **rated weak** (9.2 dB from the one reference found; damped 9.5); played because there is no own frame drum. vcsl's drum with the head modes its muted stroke rings on (392 and 458 Hz) notched out, since retro 032 G14: eighths and sixteenths pass `ring.tone`, where the undamped stroke failed in 032. It keeps its lowest mode, about 141 Hz (C#3). Stick and muted strokes; the hand strokes are one soft sample each |
| `shaker` | `perc.shaker.vcsl` (fallback own shaker kit) | down and up strokes alternate |
| `taiko` | own `taiko` | hand-tuned; soft strokes only in this genre |
| `bass_drum` | `perc.bassdrum.vcsl` | a concert bass drum: the sampled low drum |
| `timpani` | own `timpani` | soft rolls into a section line, if at all |

## The hammered dulcimer

No complete, freely licensed hammered dulcimer library exists (README "Instrument roles and the pool" has the search and the one Freesound pack that needs an account). What the role has: the GM dulcimer, measured close to a real instrument in spectrum and decay but with one layer and no rolls. Write for what it can do: single strikes and broken figures at one soft-to-medium dynamic, in the octave C4-D5 where it was measured and an octave to either side; no tremolo rolls, no forte accents. Let the harp carry dynamics and the dulcimer carry colour.

## Rules

- **palette.game_loop.R1** [judge] Every track is assigned to exactly one of the layers `pulse`, `bed`, `drums`, `melody` (the ledger lists each layer's tracks), the layers the brief's `layers` line names all have at least one track, and no instrument is split across two layers. *Source:* layers are independent synchronised files that play in several configurations [V S5]; "each layer should still have a complete musical thought" [V S7, quoting Sweet]; the four-layer set is hand-tuned (README "Adaptive music").
- **palette.game_loop.R2** [tool] Below 80 Hz only the low strings and the low drum carry energy; every other source is at least 12 dB down there. *Check:* `clarity.low_end_owner`, sub line 80 Hz, low roles `low-strings`, `kick`, `bass`, `sub`. *Source:* the music's low end is kept small and simple under effects (README "Mixing under sound effects") [I]; 80 Hz and 12 dB are hand-tuned; warn.
- **palette.game_loop.R3** [tool] No added noise layer, and noise-based sources (the shaker, the flute's breath) stay under the genre curve on the phone view. *Check:* `phone.top_end`. *Source:* the references are 21-30 dB under 1 kHz at 8-16 kHz [R M1, M2]; a noise bed restarts audibly at a seam [I].
- **palette.game_loop.R4** [judge] No instrument of the cast is a transient device: the palette holds no impact, hit, riser, whoosh, braam, crash cymbal or rimshot. *Source:* effects are the game's; a music transient can be mistaken for a game event (README "Mixing under sound effects") [I].
- **palette.game_loop.R5** [judge] Where a role plays its own-synth fallback or a library rated weak, the ledger says so and names the rating (the frame drum is rated weak; the dulcimer's own synth is the fallback only). *Source:* docs/V2.md 8.4; [R M4].
- **palette.game_loop.R6** [guide] One hall for everything, short enough that the ostinato stays articulate (decay about 1.5-2 s), the drums drier than the strings. *Source:* hand-tuned; the score genres' practice [R S20].
- **palette.game_loop.R7** [guide] Cast the two pulse instruments for contrast: the harp round and low, the dulcimer bright and above it. Two instruments on one line are one thick instrument. *Source:* README "Layer roles" [I].
- **palette.game_loop.R8** [guide] Choose the flute for the feeling, not for the label: the `nai` model is breathy and close, the concert flute smoother and further away. Audition both on the motif's register before deciding. *Source:* [R S18]; [I].
- **palette.game_loop.R9** [guide] Keep one colour back for the other cues of the family (the timpani, the choir line, the taiko at full stroke): a fight cue needs something this loop has not used up. *Source:* README "Adaptive music" [I].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the pool, the four layers, the low-end owners, no transient devices. Free: which pool instruments are cast, their articulations, the hall, the balance of the two pulse instruments.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | core roles above (`engine/eqmaps.json` `game_loop` core) | hand-tuned |
| palette.general.R5 (`clarity.low_end_owner`) | sub line 80 Hz (R2); warn | hand-tuned |
| palette.general.R10 (nearest wrong sounds) | README "Nearest wrong sounds" | hand-tuned |

## Shared rules, overridden

- palette.general.R6: applies with this reading: the lead is the flute, whose 700 Hz-4 kHz energy is its whole sound; the check stays on. Reason: no change to the rule, only to what "lead" means here (it sits behind the bed in the mix: [mix.md](mix.md) R3).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.low_end_owner` | shared | 12 dB down below 80 Hz for non-low roles; warn | hand-tuned | R2 |
| `phone.top_end` | shared | existing thresholds | docs/MANUAL.md | R3 |
| `clarity.role_empty` | shared | the core roles above; error | eqmaps.json | shared R3 |
| `palette.in_pool` | shared | the pool above; error | V2 8 | shared R1 |
