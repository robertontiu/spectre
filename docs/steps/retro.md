# The retro: lessons after delivery

After every delivered pass (the queue says the track is complete, or the hard cap stopped it), one agent walks back through the track's logs and asks of every re-run, failed round and open item: **could a sentence in a doc have prevented it?** Where yes, and only where the sentence does not narrow what the genre may do, it becomes a rule for every future track: a general one in `docs/steps/<step>.md` when the mistake is a craft or hand-off mistake of any genre, a genre one in `docs/genres/<genre>/<step>.md` when it belongs to the genre. It is the v2 form of [LESSONS.md](../LESSONS.md), written as rules the next step agent reads, and checked so that it never becomes taste ([V2.md](../V2.md) 7.5).

Conventions: [README.md](README.md). This doc holds no rules of its own: the retro writes into the step docs.

## What it owns

- **Writes:** proposals only (a JSON report: `tools/v2.py retro-end`). The tool `retro-apply` writes the kept ones into the step docs, the reviewer docs (a [judge] rule's goal) and the log [docs/v2/retros.md](../v2/retros.md).
- **Reads:** the retro pack (`tools/v2.py retro-pack`): every incident of the pass from the scorecard and the queue (review fails with their items, requests with their reasons, rulings, failed, handed-off and aborted steps, check failures at step-end, open items), runs per unit, the ledger, the prompt, and the docs of every step an incident touches; the log of earlier retros.
- **Does not:** touch the track, the layers, the queue, `checks.json` thresholds or engine code. It does not judge the music.

## How to work

1. **List the incidents and their cost.** One line each: what happened, which unit, what it cost (a re-run, a review round, an open item left for the owner). Merge incidents that share one cause.
2. **Find each cause, then classify it:**
   - `missed_rule`: a rule already said it and the agent did not do it. Ask why: if the rule is clear and the agent simply missed it, that is `one_off`. If the wording let a careful agent miss it (buried, ambiguous, in another step's doc, no example), propose an **amend**: a sharper sentence attached to that rule.
   - `missing_rule`: nothing said it, and a careful agent of that step could have known it from what it reads. Propose an **add**.
   - `engine_gap`: a tool could not do it, a check measured the wrong thing, a pack lacked a field, a threshold is uncalibrated. **Not a rule.** List it under `engine_gaps`, one line with the evidence: it is **fixed in the engine before delivery** (with a test), not written up as a known limit (owner, 2026-12-01: "The gaps should be addressed in retro not noted as known limitations"). A rule that tells agents to work around a bug hides the bug.
   - `taste`: the reviewer or the owner preferred something else, and both were defensible. **No rule.**
   - `one_off`: an ordinary slip with a clear rule. **No rule:** rules added for single slips are clutter, and clutter is how rules get missed.
3. **Place each proposal at the right scope.** General if the mistake could happen in any genre (a hand-off omission, a ledger habit, a check run too late, an order of work). Genre if it depends on the genre's sound, ensemble or conventions. A general rule must read true in a jazz combo, a techno track and a carol alike; if it does not, it is a genre rule.
4. **Place it in the step that could have prevented it,** not the step that suffered it. The mix that re-ran because the master's EQ hit its limit was caused by a mix that never compared its low end with the target: the rule goes to mix.
5. **Write the rule as the step docs do:** one sentence of what to do, a reason, the tag. [guide] when it is method (how to work, what to check before handing on); [judge] when a reviewer can verify it from the output, and then a goal (title, evidence, fail when). Never [tool]: a rule that needs a new check is an engine gap. Prefer [guide]: a step may carry only 8-10 [judge] rules (shared + genre; `tools/docs_lint.py` judge.count), and a reviewer goal costs every future review.
6. **Check it against the creativity test below yourself**, before proposing. Drop what fails.
7. **An empty report is a good report.** A track whose steps all passed first time, or whose incidents were all one-offs, taste or engine gaps, adds no rule; the log still records it.

## The creativity test

A proposal survives only if it **prevents a measurable mistake or an omission in the hand-off** and could not stop a good producer of the genre from making a choice on purpose. Ask of each: *would this rule forbid or steer a choice a good producer of this genre might make deliberately?* If yes, drop it.

- **Keepable:** "Before handing on, re-run the seam check on the full render if this step changed a section's level or content" (an order of work). "When a master hand-off names an EQ band at its limit, fix the cause in the mix's EQ, not with a shelf on the bus" (where a fix belongs). "Write the soloist's section in the form layer's `soloist` key when the lead changes for a solo; the checks read it" (a hand-off field).
- **Not keepable:** "Keep the out-head 3 dB softer than the first head" (a musical choice). "Use a darker ride" (a sound). "Avoid walking bass in the valley" (an arrangement). "Raise the masked-share limit to 45%" (a threshold: calibration belongs to measurement, AGENTS.md rule 9).
- **Never a threshold move.** A number in `checks.json` changes only with a measurement or a source behind it; a retro that thinks a threshold is wrong lists it as an engine gap with the evidence.
- **Respect the genre's rule room.** Each step doc's "Rule room" says what the genre leaves free; a rule that reaches into that space is dropped even if it would have prevented this track's incident.

The creativity check is a second agent (Sonnet) that sees only the proposals, their incidents and the rule room, and applies this test; its drop wins.

## Ledger

The retro writes no ledger block (the track is done). Its record is `sessions/<session>/retro.json` and its entry in [docs/v2/retros.md](../v2/retros.md); the scorecard gets a `retro` entry for each part (tokens and cost included).

## After apply

`tools/docs_lint.py` must pass. A new [judge] rule's goal is written by the tool from the proposal, and an amend of an existing [judge] rule adds its sentence to that rule's goal as an "Also fail when" line (whatever the proposal's tag: the rule's text changed, so the reviewer's goal must follow); read the goal once against the rule, then `tools/docs_lint.py --update-lock`. Commit the changed docs and the log by path (AGENTS.md rule 3). [LESSONS.md](../LESSONS.md) gets a line only for a lesson that changes how sessions are run, not for each rule.

## Sources

- V2 7.5; the pilot (session 028), whose re-runs and review rounds this procedure was first written against.
- [LESSONS.md](../LESSONS.md) "Remix pass": many late local "improvements" measured as nothing; rules are cheap to add and expensive to read, so only rules that prevent a measured cost are kept [R].
