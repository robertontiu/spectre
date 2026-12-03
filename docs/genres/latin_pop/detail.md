# Latin pop: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). A light step here. In the acoustic strands transitions are played: a bongó roll on beat 4, a requinto run, a section that thins. Those belong to Groove, Parts and Performance. Detail adds what is left: a designed hole, a delay throw on the last note of a phrase, a slide into a section, a room change. In `urbano` it is a full step (sidechain lifts into a chorus, risers, a beat switch). Source ids resolve in the genre's README.

## Rules

- **detail.latin_pop.R1** [tool] In `bachata`, `bolero`, `ballad` and `acoustic` the detail layer holds no riser, impact, sub drop or build roll. *Check:* `detail.device_kinds` (new: the device kinds in the layer against the strand's allowed list). *Source:* the club-banger neighbour (a drop; [brief.md](brief.md)); fewer devices in acoustic genres (shared detail.general.R19); the list is hand-tuned; warn.
- **detail.latin_pop.R2** [judge] A hole is designed: where the accompaniment stops for the lead (a stop, a crossed-out phrase, a bar of rest), the ledger names what rings under it (a bass note, a tail, the room), and the layers show it. *Source:* a crossed-out phrase only read once the accompaniment stopped with it and a bass note rang under the hole; pure digital silence read as a dropout [R M5]; shared detail.general.R15 is the guide form.
- **detail.latin_pop.R3** [guide] A delay throw belongs on the last note or word of a phrase only. *Source:* quarter- and 8th-note delay throws on single words, a quarter-note delay on phrase ends, in the mix of a reggaetón-pop hit [R S39].
- **detail.latin_pop.R4** [guide] In `urbano`, side-chaining can lift the chorus; keep risers under the genre curve on the phone view. *Source:* [R S14]; shared detail.general.R7.

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| detail.general.R4 (`events.highlight_drought`, `events.drought_bars`) | 32 and 16 bars (defaults); warn in the acoustic strands, where the events are played, not added | hand-tuned |
| detail.general.R5 (`tension.respiro_rise`) | off | not a DJ genre |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `detail.device_kinds` (new) | kinds of devices in the detail layer against a per-strand allowed list | none of riser, impact, sub drop, build roll in the four acoustic strands; warn | hand-tuned | R1 |
