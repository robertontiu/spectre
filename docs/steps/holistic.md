# Step 11: Holistic pass

The one pass with write access to every layer. It runs once, after Mix and before Master. **It is rare and small**: if it does much, the layering means nothing (V2 section 5). Its job is the handful of problems that no single step could fix because the cause sits in one layer and the symptom in another.

Conventions: [README.md](README.md).

## What the step owns

- **Writes:** any layer, but only to close a listed item. It owns no layer of its own.
- **Reads:** the whole ledger (every block, every lock, every open item), the original prompt, all check results on the current render, the scorecard's open review items.
- **Does not:** compose, re-arrange, re-sound or re-mix. It does not touch the `master` layer (the master step writes only that, afterwards). It cannot undo a lock except where a resolver ruling or the item itself is about that lock, and then it records it.

## Why it exists, and why it must stay small

Real production has this moment: the producer listens to the whole thing with the mix nearly done and makes a few connected adjustments, each trivial, that only make sense together. A bass note moved off the kick's pitch *and* the kick's tail shortened. A pad dropped an octave in one section *and* its send reduced there. A fill removed *and* the riser under it extended by a bar's worth of automation.

It must stay small for three reasons:
1. **Ownership.** Every other step was reviewed against its own doc. A large change here is a change nobody reviewed against the owning step's rules.
2. **Intent.** The steps before were each made by an agent holding one craft in mind. An agent holding everything in mind at once is v1's single producer again, with the costs v2 was built to remove (V2 section 1).
3. **Evidence from the remix pass.** When all 15 published tracks were revisited, most of the audible gain came from one global decision (the right target), and many local "improvements" measured as nothing and were taken out again [R S4]. Late rework has a poor return.

## How to work

1. **Collect the worklist; add nothing to it from taste.** The list is: (a) open items in the ledger that name more than one layer; (b) checks still failing or warning on the full render; (c) review items that stayed failed after two rounds; (d) resolver rulings not yet carried out. If the list is empty, the pass ends: append the ledger block and stop. **An empty pass is a successful pass.**
2. **Read the whole track once, top to bottom, in numbers.** Run the whole-track checks together on the current render: seams, coherence, events, loops, tension, ring, phone, clarity on the peak sections, spectrum against the target. Add to the worklist only what fails or warns.
3. **For each item, find the smallest change that closes it**, and the layer where the cause is. Order of preference: a parameter over a note; one note over a phrase; an existing part altered over a part added; a section's automation over the section's content.
4. **If the smallest change is not small, do not make it.** Leave the item open for the owner, with the measurement and the options. The pass has no enqueue privilege for rework: by this point the track's reopen budget is the queue's business (V2 7.2), and an open item in the handoff is the honest result (AGENTS.md rule 10).
5. **Change one thing, render, re-run every check that passed before.** A cross-layer fix can push the problem elsewhere: a seam fix moved the hard edge two bars earlier in one session [R S3].
6. **Record each change**: layer, what, why (the item), the number before and after. The record goes in the changed layer's `marks.changes` as `{"layer", "item", "what", "before", "after", "lock"?}`; `layer` names the file it sits in, so the reviewer's pack, which lists every record together, shows what each changed.

**What typically belongs here** (cross-layer by nature):
- kick and bass colliding where the cause is a chart root plus a kick tuning (Harmony or Groove, Palette, Mix);
- a part masking the lead in one section, fixed by an octave and a send together (Parts, Mix);
- a seam still flagged, needing a carried sound's automation and one fill note (Detail, Groove);
- the planned surprise not audible in the render: its stem's share in that bar too low (Parts or Performance, Mix) [R S17];
- a harmonic turn one part missed (Parts, against Harmony's lock) [R S3];
- a ring that appeared only in the full mix (Palette or Groove tuning, Mix).

**What does not belong here:** a better melody, a different form, a new sound, a new section, another round of general polish, anything whose reason is "it could be better".

## Rules

- **holistic.general.R1** [tool] The pass stays inside its change budget: it changes at most the limit of layers, and at most the limit share of the note events and of the parameters in any layer it touches. *Check:* `holistic.change_budget`. *Source:* [R S1]; defaults (3 layers; 5% of a layer's events; 10% of its parameters) are hand-tuned.
- **holistic.general.R2** [tool] Every change is tied to a listed item: each changed layer file carries a change record naming the open item, failing check, failed review item or ruling it closes, and every record's item exists in the ledger, the check results or the scorecard as they stood before the pass. *Check:* `holistic.change_has_cause`. *Source:* [R S1].
- **holistic.general.R3** [tool] Nothing regresses: every check that passed on the render before the pass still passes after it, across all steps' check sets. *Check:* `holistic.no_regression`. *Source:* [R S1].
- **holistic.general.R4** [tool] Locks hold: no value under "Locked" in any ledger block differs after the pass, except locks named in a resolver ruling or in the item being closed, each recorded. A given melody is never changed. *Check:* `holistic.locks_intact`. *Source:* [R S1].
- **holistic.general.R5** [tool] The dramaturgy is kept: each section's loudness relative to the track stays within the limit of its value before the pass, unless the item being closed is about that section's level. *Check:* `holistic.contour_delta`. *Source:* [R S31]; the 1 LU default is from that rule.
- **holistic.general.R6** [tool] The pass does not touch the master layer. *Check:* `scope.layer_ownership`, configured for this step as "any layer except `master`". *Source:* [R S1].
- **holistic.general.R7** [judge] No new material: the pass adds no theme, motif, section, chord progression or instrument. A doubling of an existing part at the octave, and notes changed inside an existing part to close an item, pass. *Source:* [R S1, S31].
- **holistic.general.R8** [judge] Each change is the small one: for every change record, the change is confined to what the item needs (the bars, the part, the parameter it names), and where a larger change was the only way, the item was left open instead. A record whose change reaches beyond its item fails. *Source:* [R S1].
- **holistic.general.R9** [judge] Each change record is complete and true to the diff: it names the layer, the change, the item, and a number before and after from a check or measurement, and the layer diff shows that change and no other. *Source:* [R S1].
- **holistic.general.R10** [judge] Items the pass could not close stay visible: every worklist item not closed appears under "Open items" in the pass's ledger block with its measurement, and none is dropped or marked closed without a passing check or a change record. *Source:* [R S1, S81].
  *Retro:* A check that still warns after the pass is an unclosed worklist item even where the genre config says the pass does not act on that warn: it gets its own line under "Open items" with the measurement (the render line does not count). Not acting is the genre's rule; not recording is a miss [R S6].
- **holistic.general.R11** [guide] The default is to do nothing. Most tracks should leave this pass with zero to three changes. *Source:* [R S1]; the count is hand-tuned.
- **holistic.general.R12** [guide] Fix causes, not symptoms: look for the layer where the problem starts. A notch in the mix for a problem that is a tuning choice is a symptom fix. *Source:* [R S3].
- **holistic.general.R13** [guide] Halve before removing; one change per render. *Source:* [R S4].
- **holistic.general.R14** [guide] A move that measures as nothing comes out again. *Source:* [R S4].
- **holistic.general.R15** [guide] Check that the track's planned surprise and its peak are still audible after every change; they are what the track turns on. *Source:* [R S17].
- **holistic.general.R16** [guide] Do not satisfy a meter with a device. A fix added only to clear a flag, then copied, carried its flaw through a whole track once. *Source:* [R S3].

## Rule room

**Fixed 100% / free 0%.** First value; evidence: hand-tuned.

The value is about scope, not about the fixes: what the pass may touch is fully fixed by its worklist, budget and the locks (R1-R6); what each fix is stays the agent's.

The control had no such pass. Indirectly, its MASTER agents made 1, 1, 0 and 3 corrective changes in other layers, which fits R11's zero to three. A genre config restates the value. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Becoming the producer**: rewriting because everything is writable.
- **Polish with no item behind it.**
- **A fix that moves the problem** to the next bar or the next layer, unchecked.
- **Breaking a lock quietly.**
- **Closing an item on paper**: marked done with no change and no passing check.
- **Fixing in the wrong layer** because it was nearer.

## Ledger block

- **Decisions:** one line per change: layer, change, item, before and after. Or: "no changes".
- **Locked:** everything, for the master. The render this pass ends on is the premaster.
- **Open items:** every item not closed, with its number, for the owner. A check that still warns gets a line of its own, starting with its name (`section_contour: ending +4.4 LU (1.5)`): `holistic.open_items` reads them at step-end. A review item the pass answered is named as closed with its rule id (`performance.general.R15 closed: exposed lines listed again`; the short `performance R15 closed` is read too), here or under Decisions, or is the `item` of a change record: it leaves the queue's open items when the pass's review passes.
- **Render and readout:** premaster version; the full check table, before and after.

## Views

All views of V2 6.1 are available to this pass, on demand. In practice: the instrument map with seams and events, the clarity table of the peak sections, the spectrum against the target, and the section loudness table before and after.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.change_budget` | layers changed; share of note events changed per layer; share of parameters changed per layer (from the layer diff; a device counts once: one `auto` key of one track in one section, or one `exit` kind, whatever its curve holds) | at most 3 layers; 5% of events; 10% of parameters; error | hand-tuned | R1 |
| `holistic.change_has_cause` | every changed layer has change records; each names its `layer` (the file it sits in); each record's item id resolves to a pre-pass ledger open item, check result, review item or ruling | error | [R S1] | R2 |
| `holistic.no_regression` | the union of every step's enabled checks, before against after the pass (through the result cache: the before set reuses Mix's step-end results on the same layers and render, the after set re-measures only what the pass's change reaches; docs/MANUAL.md "Checks") | no pass turns into a fail; error; a pass that turns into a warn is listed and makes the check a warn | [R S1] | R3 |
| `holistic.locks_intact` | locked values in all ledger blocks against the layers after the pass, minus recorded exceptions | error | [R S1] | R4 |
| `holistic.open_items` | every check of the earlier steps that still warns or fails after the pass has an Open items line of its own in the pass's ledger block, with a number; the line names the check by its id, or by the id without its family (`climax: tag top at 0% (25)`), and belongs to the first check it names | one line each; error | R10's reviews in 028, 029 and 036 | R10 |
| `holistic.contour_delta` | per section: loudness relative to the track, after minus before; skips, naming it, when the WAV of the newest render of the layers before the pass is gone | within 1 LU; warn | [R S31] | R5 |
| `scope.layer_ownership` | configured: any layer except `master` | error | [R S1] | R6 |

Also run here, with their existing thresholds, as the pass's reading of the whole track: `seams.unprepared_swap`, `coherence.two_songs`, `events.drought_bars`, `events.highlight_drought`, `loops.run_bars`, `tension.respiro_rise`, `ring.tone`, `phone.top_end`, `clarity.masked_share`, `spectrum.target_dev`.
