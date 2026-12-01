# Review: Performance (joc țigănesc)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/performance.md](../../../steps/review/performance.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 9 goals.

`performance.joc_tiganesc.R6` is the genre's version of the shared goal `performance.general.R13`: judge them as one and report one verdict under the genre ID. The shared goal `performance.general.R16` applies only to sections the form marks `prelude` or `paraphrase`. **You do not judge** whether the violin sounds authentic or moving.

## Goals

- `performance.joc_tiganesc.R5` **The ornament level rises with the rounds.**
  - Evidence: the level the ledger gives per round; the count of ornamented lead notes per round (from `performance.ornament_density`, per section).
  - Fail when: no level is stated per round; or a later round has fewer ornamented notes than the first statement of the same strain; or the round with the most is not the last and the ledger does not name it as the peak.

- `performance.joc_tiganesc.R6` **Each ornament kind sits where it belongs.**
  - Evidence: the lead's articulation marks against note lengths and positions: trills and false trills, mordents, slides and falls, graces.
  - Fail when: trills sit mostly on notes shorter than an eighth; or slides are on most notes; or one ornament kind makes up more than about two thirds of all ornaments; or ornaments of a kind the genre config does not list are used.

- `performance.joc_tiganesc.R7` **Pickups and downbeats are bowed differently.**
  - Evidence: velocities and articulation marks of the three-sixteenth pickups and of the downbeats they lead to; the marks on fast runs.
  - Fail when: pickups are as loud as or louder than their downbeats in most phrases; or pickups and downbeats carry the same articulation throughout; or all fast runs have one uniform articulation with no slurred groups and no gaps.

