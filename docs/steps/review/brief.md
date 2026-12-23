# Review: Brief

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the user's original prompt, the `brief` layer, the step's ledger block, the check results. **You do not judge** whether the feeling is a good reading of the prompt's mood, or whether the brief is well written.

## Goals

- `brief.general.R3` **The lead mode follows the prompt.**
  - Evidence: the prompt; `lead_mode`.
  - Fail when: `lead_mode` is `vocal_ready` and the prompt does not ask for a track a voice will be added to; or `instrument` although the prompt asks for one.

- `brief.general.R6` **No explicit constraint of the prompt is lost or invented.**
  - Evidence: list the prompt's explicit asks (genre, length, tempo, instruments, era, region, "no X", "with Y"). Find each in `constraints` or its own field.
  - Fail when: an ask is missing or changed in meaning; or `constraints` holds an ask the prompt does not make. Name the ask.
  - Also fail when (retro 041-deck-the-halls, P1): `constraints` holds an ask added by the orchestrator or a sister session that neither the prompt nor the owner makes. A line the genre config requires there does not fail, nor does an ask recorded elsewhere as a proposal with its source.

- `brief.general.R7` **The feeling is a feeling, and the wrong feelings are its neighbours.**
  - Evidence: `feeling`, `wrong_feelings`.
  - Fail when: `feeling` is only a genre label, only a list of adjectives, or more than one sentence; or a wrong feeling is a generic opposite (for a sad track: "happy") instead of a state this track could drift into.

- `brief.general.R8` **References are descriptions, not targets.**
  - Evidence: `references`, `given`, and the rest of the brief.
  - Fail when: a named artist, recording or tune is set as something to match or sound like; or material is taken from one. A tune the user supplied, recorded as `given`, passes.

- `brief.general.R9` **Conflicts between the prompt and the genre's research are named.**
  - Evidence: the prompt's numbers and asks against the genre config's ranges; `deviation`; the ledger's open items.
  - Fail when: a conflict exists and the brief neither names it nor says which side it follows and why.

- `brief.general.R10` **No personal details.**
  - Evidence: the whole brief layer and ledger block.
  - Fail when: a name, relationship, place, date or life event of the owner or of a person the owner mentioned appears.
