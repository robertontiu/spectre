# Cinematic hybrid: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). Source ids resolve in the genre's README. **Merged into Parts** ([workflow.md](workflow.md)): the agent that orchestrates writes the `groove` layer too. The genre's percussion knowledge and the rules that govern this layer are in [parts.md](parts.md) (R3, R6 and its "Percussion" paragraph), because the drums are sections of the orchestra here. The bass is **not** in this layer (it is in Parts).

No rule is added in this file.

What the `groove` layer holds here: the patterns of taiko and large drums, toms, timpani, snare ensemble, electronic impacts used as drums, and their declared scatter. Cymbal swells into downbeats are orchestral percussion and are written here; trailer effects (braams, sub drops, risers, whooshes) are Detail.

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, overridden

- groove.general.R5: off (on in `pop`). Reason: the syncopation index is defined on a kick-snare-hat pattern; there is no kit. Source: [R S8, S11]. `groove.syncopation_index` is `"off"`.
- groove.general.R8, R9: off. Reason: the bass is in Parts (V2 2.1); parts.cinematic_hybrid.R5 and R8 cover it.
- groove.general.R12: applies with this reading: the voice that states the beat is the big drums or the ostinato, and the answer is the hits and timpani on act downbeats. Reason: no backbeat outside `pop`.
