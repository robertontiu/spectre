# Hip hop: workflow

Genre id `hiphop` (the v1 master configurations `hiphop`, `boombap`, `hiphop_golden` and `trap` in `engine/genres.json` keep their names; they are this genre's strands). Family: loop-first, two schools ([producer-workflow.md](../../v2/producer-workflow.md) 6). Evidence labels as in [docs/steps/README.md](../../steps/README.md).

## The verified order

`B → Loop[P+H+M] ⇄ G → (A) → F → X → D → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | feeling, pocket (boom-bap or half-time), strand, lead mode, length; proposes tempo and key |
| 2 | loop (merge: palette + harmony + melody) | full | `palette`, `harmony`, `melody` | the melodic loop: the sounds (kit and 808 included), a 1-8 bar chord loop, the motif. Locks the key; locks tempo when it runs first |
| 3 | groove | full | `groove` | drums, then the 808 or bass under them. Locks tempo when it runs first |
| 4 | parts | light | `parts` | a counter-melody, the hook's added layers as notes, verse thinning of the music |
| 5 | form | full | `form` | intro, verse 16, hook 8, by muting and unmuting; room for the lead |
| 6 | performance | full where there is an instrumental lead | `performance` | the lead's placement, dynamics, slides and articulation |
| 7 | detail | full | `detail` | drop-outs, 808 stops, rolls, filter sweeps, tape stops |
| 8 | mix | full | `mix` | kick and 808 apart, drums on top, narrow |
| 9 | holistic | rare | any but `master` | |
| 10 | master | full | `master` | by strand |

**Merge:** Loop here merges Palette, Harmony and Melody (the "melodic loop" or the stand-in for a sample). Groove is a separate step.
**Light:** Parts. **Skipped:** none. In `vocal_ready` mode Performance is reduced to the export of the guide and exposed lines.

## Either order: the two schools

Both starts are real, and the brief or the producer picks one. The manifest lists the visits so they are planned, not reopenings.

| School | Visits | When | Evidence |
|---|---|---|---|
| **Loop first** (default) | Loop (sounds, chords, motif; locks tempo and key) → Groove (drums, then the 808) | sample-based and melody-led beats; most trap | [V] a Sound On Sound interview: adding drums is the final step of the duo's process; [V] a 2016 producer interview: begins with the main melody or sound and builds the loop from it; [R: producer-workflow.md 6 (Schloss, *Making Beats*: the ear for the source, then pairing it with a drum track)] |
| **Drums first** | Loop, visit 1 (the kit and the 808 sound only) → Groove, visit 1 (drums; locks tempo) → Loop, visit 2 (chords and motif; locks key) → Groove, visit 2 (the 808 line) | drum-led pockets: boom-bap, drill, jerk, club figures | [V] Native Instruments, "How to make a trap beat": drum pattern, then melodic elements, then the 808 bass, then a counter melody; [R: producer-workflow.md 6: the order is "a much-debated subject"] |

In both schools **the 808 or bass line is written after the key exists**: it is tuned to the key and plays against the drums [R: reference.md CRAFT 3]; [V: Native Instruments: the 808 after the drums and the first melodic element; "focusing on how it interacts with the drum part"].

## Loop-backs

| From | To | Mutual | Why | Source |
|---|---|---|---|---|
| groove | loop | yes | either may start (above); a kick or 808 sound that does not sit is replaced in the palette; a motif is re-cut to the drums' pocket | [R: producer-workflow.md 4 (Groove → Palette), 6]; [V: sources above] |
| form | parts | no | thinning the music in the verse for the lead | [R: producer-workflow.md 4 (DeSantis)] |
| performance | melody (loop) | no | a phrase leaves no breath or no room for a slide | [R: producer-workflow.md 4] [I there] |
| mix | loop (palette) | no | retune the kick away from the 808 instead of notching | [R: reference.md "Aggressive hip hop" (002: kick at 62 Hz); LESSONS.md session 008] |

## Where the bass lives

**Groove** (V2 2.1): the 808 "is a bass instrument, not a drum", carries rhythm and pitch, and is written against the kick [R: reference.md CRAFT 3]. A sampled-record bass line in the boom-bap strands (an electric or upright bass under the loop) is also written here, with the drums.

## Priority between steps (the tie-breaker, V2 7.3)

1. **groove**: the pocket is the first emotion; drums and the low end carry the track, and in a verse they carry it alone [R: reference.md CRAFT 1; "Aggressive hip hop"].
2. **loop** (the motif and its sound).
3. **performance** (the lead), in `instrument` mode. In `vocal_ready` and `voice` modes the room for the voice ranks here instead and beats every music part.
4. **form**, **detail**.
5. **mix**.
6. **parts**: gives way everywhere.

Kick-against-808 separation is a `[tool]` rule and outside the tie-breaker.

## Does the V2 row hold?

V2 2.2 row: `B → Loop[P+H+M] ⇄ G → F → X → D`, A minimal, G ↔ Loop (either may start).

| Point | Finding | Evidence |
|---|---|---|
| Loop[P+H+M] as one act | **Holds.** The melodic loop is found as sound, chords and motif together, as a sample would arrive | [R: producer-workflow.md 2.2, 6 (Schloss)]; [R: reference.md "Layer roles", Melody / sample] |
| ⇄ with G | **Holds**, sourced both ways this session (table above). **Precision added:** the drums-first school needs two visits of each step, because the Loop step owns the palette (the kit must be cast before the drums) and the 808 line needs the key | [V] Native Instruments; SOS; ownership in V2 section 5 |
| The 808 after the key | **Added** as a fixed point inside the ⇄ | [V] Native Instruments; [R: CRAFT 3] |
| A minimal | **Changed: Parts kept as a light step** after Groove. A counter-melody is a named step in a trap tutorial, and the hook's "fullest version" needs written layers | [V] Native Instruments ("Create a counter melody", step 4); [R: reference.md "Configuration", Role] |
| F by muting | **Holds** | [R: reference.md CRAFT 6; producer-workflow.md 2.2] |
| X before D | **Holds** in `instrument` mode. In v1 the beat left the verses to a rapper; v2's default puts an instrument lead there, so Performance has real work | V2 section 9; [README.md](README.md) "Lead mode" |

**Proposed row:** `B → Loop[P+H+M] ⇄ G → (A) → F → X → D`, with the two visit plans above for the ⇄.

## Model notes

- Groove is the step where taste shows first; give it the creative model at full effort. The Loop step's chord loop is small; its sound choice is not.
- The reviewer cannot hear a pocket. Groove's review checks declared feel against numbers.
- A `vocal_ready` beat (for a rapper) is the genre's most natural product: the workflow is the same with Performance reduced.

## Manifest (for `engine/genres/hiphop/workflow.json`, written later)

```
steps: brief, loop, groove, parts, form, performance, detail, mix, holistic, master
merge: loop = [palette, harmony, melody]
light: parts
skip: []
either_order: [[loop, groove]]
visits (drums first): loop(palette: kit, 808) -> groove(drums; tempo lock) -> loop(harmony, melody; key lock) -> groove(808)
visits (loop first): loop(all; tempo and key lock) -> groove(drums, 808)
loops_back: groove<->loop (mutual); form->parts; performance->loop; mix->loop
priority: [[groove], [loop], [performance], [form, detail], [mix], [parts]]
bass: groove
```
