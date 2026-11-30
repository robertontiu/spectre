# Review: Performance

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `performance` layer, the melody, harmony, groove and parts layers, the ledger block, the check results (including `warn` results), and the performed piano roll, timing-deviation and dynamics-curve views. **You do not judge** whether the playing is expressive, moving, tasteful or alive. You cannot hear it, and the floor below is all you enforce: the producer is free above it. Do not ask for more expression, more ornaments or more variation than a goal states.

## Goals

- `performance.general.R11` **Phrasing follows the structure.**
  - Evidence: the lead's phrases (melody layer); the goal notes the ledger names, or else each phrase's highest, longest or most harmonically distant note; the dynamics curve per phrase.
  - Fail when: in most phrases the loudest note is neither the goal note nor next to it; or phrase-final notes are regularly the loudest of their phrase with no reason in the ledger; or the dynamics rise and fall with no relation to phrase boundaries. Name three phrases as examples.

- `performance.general.R12` **The cues point the way the brief does.**
  - Evidence: the lead's character as the ledger states it (placement, level, articulation, attack and tone); the layer's numbers (timing offsets, velocity range, length ratios, attack and tone settings); the brief's `feeling` and `wrong_feelings`.
  - Fail when: no character is stated in those terms; the words contradict the numbers ("legato, late, soft" over short, early, loud notes); or the stated character describes one of the brief's wrong feelings.

- `performance.general.R13` **Ornaments mark notes that matter, in the idiom.**
  - Evidence: every ornament and inflection in the lead; the note it sits on (phrase goal, long note, cadence note, repeat, or none of these); the genre config's ornament list.
  - Fail when: fewer than half of the ornaments sit on such notes; or ornaments fall at even intervals regardless of the phrase; or an ornament kind is used that the genre config does not list. If the lead has no ornaments and the genre config does not require any, this goal passes.

- `performance.general.R14` **Repeats are not copies.**
  - Evidence: each return of a phrase or theme statement in the lead; its timing offsets, velocities, lengths, ornaments and tone settings against the earlier statement.
  - Fail when: a returning statement is identical in every performance dimension to an earlier one and the ledger does not name the exact repeat as intended. Name the bars.

- `performance.general.R15` **Every exposed line is performed, the lead most of all.**
  - Evidence: the ledger's list of exposed lines; each line's dynamics and articulation data; the amount of expressive data on the lead against the others.
  - Fail when: no exposed lines are listed; a listed line has flat velocities and uniform lengths; or an accompaniment line carries clearly more expressive detail than the lead.

- `performance.general.R16` **A solo has a shape and stays on the song.**
  - Evidence: the solo's notes per bar (density), its register over time, repeated or varied figures in it, the ledger's statement of its relation to the tune or the changes, the `melody.chord_fit` result on the solo.
  - Fail when: the solo's first quarter is as dense as its densest part; no single peak in density or register can be pointed to; no figure is repeated or varied; or the ledger states no relation to the tune or changes, or the notes do not show the one it states. If there is no improvised solo, this goal passes.
