# Dubstep: Performance (not run as a step)

The workflow skips Performance ([workflow.md](workflow.md)): V2 2.2 puts it "inside P" for this genre. No `performance` layer is written, and no `performance.dubstep` rule exists. This file exists so the docs lint finds the step and so a reader knows where its content went.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

| What Performance owns elsewhere | Where it is here | Rules |
|---|---|---|
| the tone moving inside a note | Palette: modulation, envelopes, the chain | palette.dubstep.R3, R4 |
| what changes from note to note (the rate of each wub, glides, dives) | Groove, with the riff | groove.dubstep.R4, R9, R10 |
| dynamics and tone across sections | Detail: section automation | detail.dubstep.R4 |
| timing feel of the lead | Groove: the riff is on the grid in heavy strands | groove.dubstep.R2 |

## Shared rules, overridden

- performance.general.R1 to R24: off. Reason: the step does not run; grid-tight machine genre whose expression is the sound's movement (performance.general.R23 states the principle and is carried by the rules above). Source: [R S12]; [palette.md](palette.md) R14 (the characteristic imperfection).
- All `performance.*` checks are `"off"` in `checks.json`, except `performance.vocal_ready` in `vocal_ready` mode (run at Mix) .

If a brief adds a played instrument lead over the drops or a voice (opt-in), the orchestrator adds the Performance step for that track and the shared doc applies unchanged ([README.md](README.md) "Lead mode").
