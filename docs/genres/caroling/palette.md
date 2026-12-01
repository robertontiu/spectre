# Caroling: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). A **light** step: casting, right after Brief ([workflow.md](workflow.md), change 1). Background: [reference/tradition.md](reference/tradition.md) "Instruments and roles", [reference/mixing-and-layering.md](reference/mixing-and-layering.md), [reference/engine-mapping.md](reference/engine-mapping.md).

## Casting the four parts on instruments

The choir is the texture of the genre. Without voices, four instruments (or one polyphonic instrument) take soprano, alto, tenor and bass, and the tune is the lead: on its own instrument above the ensemble, or on the ensemble's soprano instrument, declared as the lead.

| Ensemble | Soprano / lead | Alto | Tenor | Bass | Source |
|---|---|---|---|---|---|
| Brass quartet or band | cornet or trumpet | 2nd cornet or horn | trombone, baritone or 2nd horn | tuba (or bass trombone, euphonium) | the four-part layout of a Salvation Army carol book [V, via search: 4barsrest.com on *New Christmas Praise*]; the Moravian trombone choir in soprano, alto, tenor and bass [R: tradition.md] |
| Strings | violin I | violin II | viola | cello (contrabass an octave below) | standard quartet and section layout [B: Adler, *The Study of Orchestration*] |
| Organ | right hand on a solo stop (reed or principal) | left hand | left hand | pedal | "soloing out" the melody: right hand a reed or solo combination for the soprano, left hand the alto and tenor, pedal balancing [V, via search: BYU Organ Tutor; organ training course, "Creative hymn playing"]. The pedal is "the only real bass" [R: tradition.md] |
| Handbells | bells in chords and melody, ringing on | | | | [R: strands-and-masters.md, strand E] |
| Parlour | piano or reed organ, all four parts | | | | [R: tradition.md "Also"] |

**Colour instruments** (never one of the four parts): handbells, glockenspiel, celesta, tubular bells, harp, sleigh bells, acoustic guitar. Bells are "the 'air' and the transient of the choir" [R: mixing-and-layering.md "Layer roles"].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R2, roles | `lead`, `soprano`, `alto`, `tenor`, `bass`, `bells`, `colour`, `organ` (polyphonic), `room`; in voice mode also `choir` | the parts of the texture [R: tradition.md]; names are a proposal |
| palette.general.R3, core roles | `lead` (not in `vocal_ready`), `alto`, `tenor`, `bass` (or one polyphonic instrument declared as covering them) | four-part harmony is the genre's core [R] |
| palette.general.R5, sub line | 120 Hz; only the bass instrument below it | "mono below 120 Hz (an organ pedal, a tuba or bass only)" [R: strands-and-masters.md, Configuration] |
| palette.general.R10, nearest wrong sounds | a bright fanfare brass tone; a synthetic choir pad standing in for the parts; sleigh bells and glockenspiel sparkle on everything; a bright pad with a beat; a drum kit; a sub bass | [R: tradition.md "Nearest wrong feelings"; "Brass ... soft and round in the street, never a fanfare"] |

## Rules

- **palette.caroling.R1** [tool] In `instrument` and `vocal_ready` mode no voice sings words: every `singer` track carries `vox: "instrument"`. A wordless synthesized voice (a choir pad, an "oo"/"ah" part on `choir` or `vox2`) is an instrument, allowed in every mode and never the lead; the research still names "a synthetic choir pad standing in for the parts" as a wrong sound, so the four parts stay on instruments unless the brief says why. *Check:* `palette.no_voice` (new). *Source:* owner decisions 2026-11-30 and 2026-12-01 (V2 2.2, section 9).
- **palette.caroling.R2** [tool] The palette has no drum kit voice and no `sub` or `808` role (a brief that asks for a rhythm section belongs to the genre [`caroling_crooner`](../caroling_crooner/README.md)). *Check:* `palette.roles_declared`, configured with forbidden roles. *Source:* "no backbeat, no drum kit"; "no sub: nothing below about 40 Hz in any strand" [R: strands-and-masters.md, Configuration and "The shared core"].
- **palette.caroling.R3** [tool] In `voice` mode a voice that sings words is `hanami` or `hanami-soft`; `hanami-dark` and the soft or dark modes are used on vowels only. *Check:* `palette.voice_for_words` (new; voice mode only). *Source:* measured on session 012: with the alto on `hanami-dark` 2 of 8 words were heard, on `hanami` 7 of 8 [R: voice-mode.md "Diagnosis"].
- **palette.caroling.R4** [judge] The four parts are cast as one ensemble: all four on one family (brass, strings, one organ, bells), or the palette states which family carries the sustained harmony and which instruments only double or colour it. Two sustaining families each carrying all four parts at once, with neither declared a doubling, fails. *Source:* "brass, organ manuals, strings sustain the harmony in the middle; one of them at a time is enough" [R: mixing-and-layering.md "Layer roles"; hand-tuned there].
- **palette.caroling.R5** [guide] Prefer the sampled instrument where the librarian ranked one first, and the own synth where it did (celesta; the handbell until a hand-chime bank is rated). Cornet, euphonium and flugelhorn have no sample: trumpet and trombone or tuba stand in. *Source:* [R: docs/v2/instrument-research.md 3, 4].
- **palette.caroling.R6** [guide] Brass in a carol is soft and round, a chorale and not a fanfare; choose the sustained, vibrato-free articulation and a moderate dynamic layer. *Source:* [R: tradition.md].
- **palette.caroling.R7** [guide] A handbell is a near-harmonic bell: fundamental plus a strong third harmonic, sweeter than a church bell. With the own `bell`, `ratio` 3.0, `decay` about 1.3 s with long notes, velocity at or under 0.6 (above it the FM model clanks), `clean` so notes ring out. *Source:* Rossing et al. [R: tradition.md]; engine quirks [R: LESSONS.md, 012].
- **palette.caroling.R8** [guide] Choose the room with the place: a doorstep is dry with short reflections, a parlour a small room, a church a long tail. One room for the whole ensemble. *Source:* [R: mixing-and-layering.md].
- **palette.caroling.R9** [guide] The default `organ` is a flute-like Hammond; raise drawbars 5-12 for a reed organ, or cast the sampled pipe organ. Low strings alone read as a synth pad. *Source:* [R: LESSONS.md, 012; engine-mapping.md].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: no worded voice outside `voice` mode, no drum kit, sub or 808, the voicebank for sung words, the four parts cast as one ensemble. Free: which family, which instruments double or colour it, every tone setting. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- palette.general.R13 (movement in the sound): not used. Reason: the life of an acoustic ensemble comes from playing and from several players per part, not from modulation. Source: [R: mixing-and-layering.md "A choir is already a stack"].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.no_voice` (new) | no worded voice (`vox: "vocal"`) unless `lead_mode` is `voice`; wordless voices (`vox: "instrument"`) pass | error | V2 9 | R1 |
| `palette.roles_declared` | adds forbidden roles: drum-kit roles, `sub`, `808` | error | reference/strands-and-masters.md | R2 |
| `palette.voice_for_words` (new, voice mode) | the voice id of every track that carries lyrics | `hanami` or `hanami-soft`; error | measured, session 012 | R3 |
| `clarity.role_empty` | core roles as configured | error | this config | palette.general.R3 |
| `clarity.low_end_owner` | sub line 120 Hz | warn | reference/strands-and-masters.md | palette.general.R5 |
| `palette.in_pool`, `clarity.stack_overlap`, `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared | shared | palette.general |

## Sources

[R] the reference files named above; docs/v2/instrument-research.md; docs/LESSONS.md (012). [V, via search results only, pages not opened] 4barsrest.com (New Christmas Praise layout); organ.byu.edu Organ Tutor "To inspire more singing"; sites.google.com/view/organtrainingcourse lesson 10. [B] S. Adler, *The Study of Orchestration*.
