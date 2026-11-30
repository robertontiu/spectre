# Cinematic hybrid: workflow

Genre id `cinematic_hybrid`. Family: the score model with an electronic front end ([producer-workflow.md](../../v2/producer-workflow.md) 2.3, 6). Evidence labels: [README.md](README.md).

## The verified order

`B → P → Song[H+M] → F → [A+G] → X → D → Mix → Holistic → Master`

This is the V2 2.2 row, unchanged.

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | the story in acts; the strand; what starts small and ends large; proposes tempo and key |
| 2 | palette | full, early | `palette` | the template: orchestra sections, the hybrid layer (sub, pulses, braams, hits), the choir, the soloists, the hall. What is held back for the climax |
| 3 | song (merge: harmony + melody) | full, short | `harmony`, `melody` | the theme (singable, complete on one instrument) and the chord plan per act. Locks tempo and key |
| 4 | form | full | `form` | three acts (a fourth or a coda allowed), hard boundaries, the sparse lead-in, the ending |
| 5 | parts + groove (one merged step) | full, the main craft | `parts`, `groove` | orchestration and layering: ostinati, theme doublings, brass, choir, **the bass**; the percussion written as sections of the orchestra |
| 6 | performance | full | `performance` | the mockup craft: dynamics curves, articulations, ensemble scatter |
| 7 | detail | full | `detail` | braams, hits, sub drops, risers, whooshes, stops and silences at the edit points |
| 8-10 | mix, holistic, master | full | `mix`, any, `master` | |

**Merges:** `song` = `[harmony, melody]` (named: [docs/steps/song.md](../../steps/song.md)); `[parts, groove]` (allowed as a merge in the genre's row: V2 2.1; no shared merge doc, see [parts.md](parts.md) R9).

**Skipped:** none. **Light:** none.

## Evidence for the row

- **Acts first in the mind, as form.** A trailer cue has "a set beginning, middle and end. Just like any good story": a soft intro, an act that "establishes the main themes while building on to those themes", and a third where "the climax and all the big stuff happens"; "start off soft or subtle. Then slowly build to a short break, then come in with your main groove"; the picture edit "will actually be done to the audio" [V: Envato, Derek Palmer]. Editors reassemble sections, which is why the boundaries are hard [R: reference.md "Configuration", Form: Sound On Sound, library music part 7; Rare Form; UJAM].
- **Palette early.** The field is "sound-design driven and hybrid orchestral" [R: reference.md, Wikipedia]; its turning points are sounds found before notes (the braam as sound design before it was music; a recorded watch that became a score's pulse; invented instruments) [R: reference.md "The tradition and the timeline"]. That the signature sound and template come before the theme is [I] from those and from the earlier research. **Not re-verified:** the composer interview that research cited (Native Instruments, Jacob Yoffee) has moved and could not be opened in this session.
- **Song short.** "Melody remains the trailer composer's main tool, with rhythm setting the pace" [R: reference.md "Configuration", Role: Trailaurality 2017]; the harmony is simple (modal loops, one or two chords under an ostinato) [R: [harmony.md](harmony.md)].
- **Parts with Groove.** The percussion is drum ensembles "recorded or sampled as rooms full of drums", written on a slower grid than the ostinati, with roles like an orchestral section's [R: [parts.md](parts.md)]. It is orchestration, so the same agent writes it with the parts [I].
- **Performance after Parts.** In a sample mockup, controller (dynamics) programming is the biggest single factor in whether it sounds real [R: producer-workflow.md 2.3; tutorial-level source there].
- **Detail last, with a way back to Form.** Hits, risers and silences realise the edit points; a stop may need a bar [R: producer-workflow.md 4, inferred there].

## Loop-backs

| From | To | Why | Evidence |
|---|---|---|---|
| parts + groove | form | orchestration shows an act needs more or fewer bars to grow | V2 2.2 [R] |
| detail | form | stops, cut points, a bar of silence | V2 2.2 [R] |
| mix | parts + groove | a crowded 150-400 Hz in the tutti, a motor that is not in the audio: fixed by orchestration and register, not EQ | [R: LESSONS.md session 018 (9 sources within 10 dB at 150-400 Hz; the ostinato never reached -45 dB in Act II)]; the shared Mix to Parts loop-back |
| parts + groove | harmony | a harmonic turn must be taken by every part on its beat; a part that cannot turn asks for the chart to change | [R: LESSONS.md "A harmonic surprise lands only if every part turns on that beat (018)"]; [I] as a loop-back |

## Priority between steps (the tie-breaker, V2 7.3)

1. **melody** (the theme "is the lead and must be singable": [R: reference.md "Configuration", Role]);
2. **form** (the arc in acts is the first item of the shared core [R: reference.md]);
3. **parts, groove** (scale comes from orchestration and layers);
4. **performance**;
5. **detail**;
6. **harmony**;
7. **palette**;
8. **mix**;
9. **master**.

The order after 2 is [I]. One standing exception from session 018: where the strand's integrated loudness and the climax level conflict, the brief decides which is the measure, and the master records it ([master.md](master.md) R3).

## Where the bass lives

**Parts** (V2 2.1). The bass is a voice of the orchestra: contrabasses and celli, low brass, and in the hybrid strand a synth bass doubling them; under them a sub that follows hits and braams, not every bass note [R: palette.md "Layer roles"]. Parts states who owns the band below 60 Hz at each moment ([parts.md](parts.md) R8).

## Strands and what changes

| `strand` | What changes in the workflow |
|---|---|
| `default` (hybrid, 2012-2026), `newest`, `anthem` | the row as written |
| `choir` (the 2000s template) | Palette is lighter (few synths); the choir is a core role |
| `score` (hybrid film score, pulse score) | the same order; quieter and dynamic; the master takes the `keep` path |
| `sounddesign` | **Song is minimal** (a pedal note, a repeated note or a pulse; no theme), Parts is light, Palette and Detail carry the cue; many short sections. The melody rules that need a theme are switched off ([melody.md](melody.md)) |
| `pop` (cinematic pop and rock anthem) | song form compressed into a build; a backbeat kit; the only strand with a `vocal_ready` use |

## Model notes

- **Measure per-stem levels after the first full render.** In session 018 the spiccato ostinato designed as the motor was not in the audio, the soloists were the loudest things in the climax, and sustained notes on a section ran 10-15 dB over its spiccato [R: LESSONS.md]. Velocity barely moves the level of `strings_section`: balance with gains and section automation.
- **A given tune is parsed, never retyped** (shared melody.general.R7). A verified example with its phrase table is in [case-ode-relay.md](case-ode-relay.md).
- **The hall return's default high-pass is 80 Hz**; the EQ map asks for 200-300 Hz ([mix.md](mix.md)).
- **Render cost:** every section player is its own waveguide string; long tutti renders are heavy. Wait for a slot (AGENTS.md rule 7).
