# Review: Form

Derived from [../form.md](../form.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `form` layer (section list, in/out map, declared energy, seam declarations), the harmony and melody layers, the ledger block, the check results (seams, coherence, events, loops, tension, energy curve) and the energy-curve and instrument-map views. **You do not judge** whether the form is interesting, whether the peak is exciting, or whether sections are the right length. A flag the checker passed is not yours to re-open.

## Goals

- `form.general.R9` **The through-line is named and present.**
  - Evidence: the ledger's through-line; the first and last sections' themes and tracks; the `coherence` result; every section that introduces a theme not used before.
  - Fail when: no through-line is named; or the named material is absent from the first or the last section; or a section brings new melodic material that was neither stated in part earlier nor accompanied by the through-line. Name the section.

- `form.general.R10` **Every seam has a named kind, and every swap a preparation or a declared cut.**
  - Evidence: the form's seam declarations; the in/out map on both sides of each boundary; the `seams` result.
  - Fail when: a boundary has no declared kind; or a boundary declared layering or drop-out is shown by the map or the `seams` result to be a swap; or a swap names no means of preparation and is not declared `cut` with a reason.

- `form.general.R11` **One main peak, with something withheld before it.**
  - Evidence: the ledger's peak section; the declared energy levels; the in/out map of the peak and of the section or sections before it.
  - Fail when: no peak is named; the declared energy is higher elsewhere, or equal in more than one other section; or the peak's map adds nothing (no role, no theme statement, no level step) that the sections before it lacked.

- `form.general.R12` **The in/out map makes room for the lead.**
  - Evidence: sections with and without the lead (or guide melody); the accompaniment roles in each; the lead's register from the melody layer.
  - Fail when: the accompaniment in the lead's register is identical in sections with and without the lead, and the ledger gives no reason.

- `form.general.R13` **The ending is a stated decision.**
  - Evidence: the ledger's line on the ending; the last section in the form layer; the genre config on fades.
  - Fail when: the ledger does not say how the track ends; or the last section does not match what it says; or it ends by a fade the genre config does not allow.
