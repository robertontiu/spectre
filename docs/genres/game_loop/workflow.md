# game_loop: workflow

The order of work for a looping in-game background track. Machine form: `engine/genres/game_loop/workflow.json`. Evidence labels as in [docs/steps/README.md](../../steps/README.md); source ids resolve in [README.md](README.md).

## The row

Codes: B Brief, P Palette, H Harmony, M Melody, F Form, G Groove, A Parts, X Performance, D Detail.

| | |
|---|---|
| **Order** | B → P → Song[H+M] → F → [A+G] → X → Mix → Holistic → Master |
| **Merged** | Song = Harmony + Melody; Parts + Groove (the drums are a section of the ensemble) |
| **Skipped** | Detail ([detail.md](detail.md): its moves have owners elsewhere) |
| **Loop-backs** | F → Song; [A+G] → F; X → [A+G]; Mix → [A+G]; Master → Mix |
| **Bass** | Parts (the low strings are a voice of the ensemble) |
| **First musical step** | Song: it locks tempo and key |
| **Family** | the score model (V2 2.2, the `cinematic_hybrid` row) with a loop for a form |

## Evidence for each position

| Position | Why it is here | Evidence |
|---|---|---|
| B first | what the game needs (a loop, background, a family of cues) frames every later choice | [R docs/v2/producer-workflow.md 4]; the brief's three needs |
| P second, full | the template comes first in score work, and here it also decides the delivery layers: which instrument belongs to which stem | the score model [R S20]; layers are "little ensembles" that each stand alone [V S13, excerpt], so the cast is made per layer |
| Song short | one motif and a modal chart that circles. "The most effective scores that use vertical remixing start by being an excellent piece of music" | [V S7, quoting Sweet] |
| F before A | a loop's form is its seam, its sections and its layer plan; orchestration fills a plan that already closes on itself. A seam found after the parts are written costs a rewrite | [B S2]; [V S4]; the order itself is inference [I] |
| [A+G] merged | taiko, frame drums and shaker are orchestrated like any other section and belong to one delivery layer; there is no kit and no backbeat | [R S20: the cinematic row merges them for the same reason] |
| X after A | the flute is performed over the finished bed; played dynamics replace level automation | the score model [R S20] |
| D skipped | no risers, impacts or drops: a device at a boundary would be mistaken for a game event, and one at the seam would mark the restart | [I, from README "Mixing under sound effects"] |
| Mix | under effects it will never hear: the 2-5 kHz window, the mono check, the layer sums | README "Mixing under sound effects" |
| Master | one cycle that loops, its stems, a consistent level | README "Loudness and delivery" |

## Loop-backs

| From | To | When |
|---|---|---|
| Form | Song | the turn needs a chord that leads into bar 1, or the motif's first entrance sits on the seam |
| Parts + Groove | Form | a layer cannot stand alone in a section as planned, or the ostinato's cycle needs a section lengthened or shortened by a phrase |
| Performance | Parts + Groove | a flute phrase cannot be breathed as written, or the accompaniment plays through the flute's rests |
| Mix | Parts + Groove | a crowded 150-400 Hz or 2-5 kHz, or a layer that does not sum, is an orchestration fault, not an EQ job |
| Master | Mix | the limiter has to take one peak, or the low end sits over the target |

## Priority between steps (the tie-breaker, V2 7.3)

Highest first: **Form** (the loop must close: the seam and the layer plan outrank everything), **Melody** (the motif is the family's shared material), **Parts and Groove**, **Harmony**, **Performance**, **Palette**, **Mix**, **Master**. Form first is this file's inference [I]: in every other genre a broken form is a weaker track, here it is a broken asset.

## Strands that would change the order

`ambient` would skip Groove's content and may drop the `drums` layer; `electronic` and `retro` would start from a loop (Palette + Groove + the hook) as the club genres do. None is configured; each needs its own row when researched.

## Model notes

Models as in ORCHESTRATION.md standing rule 18 (the track's creative model for the steps; the reviewer and resolver as set there). The steps that carry the genre's risk are Form (the seam cannot be heard by a reviewer) and Parts (each layer alone).
