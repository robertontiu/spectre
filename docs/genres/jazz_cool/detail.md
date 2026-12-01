# Cool jazz: Detail (skipped)

**This step does not run in the `jazz_cool` workflow** ([workflow.md](workflow.md)). This file exists so that the lint and a reader find the decision. It has no rules and no checks.

Why: fills and set-ups are the drummer's playing, transitions are the arrangement, and the idiom has no risers, sweeps or effect fills [I: producer-workflow.md 3 and 6, "in jazz, folk and chamber it is not separate"].

Where the content a Detail step would own lives here:

| Content | Owner |
|---|---|
| drum fills, set-ups before written figures | Groove ([groove.md](groove.md) R6) |
| the intro, interludes, the written ending, breaks and stop-time | Form ([form.md](form.md)) and Parts |
| ensemble kicks | Parts |
| a cymbal swell or roll under the final chord | Groove (pattern) and Performance (its dynamic) |
| the ritardando into the last chord | Form (the section's tempo ramp) |
| automation rides (a horn brought up for its solo) | Mix ([mix.md](mix.md)) |

The checks Detail would run (`seams.unprepared_swap`, `events.*`) run at Form.

## Rule room

Not applicable: the step does not run.
