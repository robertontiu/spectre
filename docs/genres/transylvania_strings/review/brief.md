# Review: Brief (Transylvanian string band)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 8 goals.

**You do not judge** whether the chosen dances suit the prompt's mood.

## Goals

- `brief.transylvania_strings.R1` **The brief names the cycle.**
  - Evidence: the brief layer's cycle (the list of dances in order), each dance's kontra rhythm, the line saying whose cycle it is; the table of dances and rhythms in ../brief.md.
  - Fail when: a dance has no local name or no kontra rhythm; a dance's rhythm differs from the table and no reason is given; the brief does not say whether the cycle is Romanian, Hungarian or mixed; or the brief gives only "a Transylvanian dance" or a tempo.

- `brief.transylvania_strings.R2` **What the genre does not hold is recorded, not absorbed.**
  - Evidence: the prompt; the brief's `constraints` and `wrong_feelings`.
  - Fail when: the prompt asks for a drum, a gardon, a zongoră, a horn violin, a saxophone or accordion lead, a cobza or guitar afterbeat or a trap beat, and the brief neither lists the request with the genre or region it belongs to nor says which reading it takes. If the prompt asks for none of these, this goal passes.

