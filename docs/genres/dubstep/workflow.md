# Dubstep: workflow

Genre id `dubstep` (the v1 master configuration `--genre dubstep` in `engine/genres.json` keeps its name). Family: loop-first, sound-design-first ([producer-workflow.md](../../v2/producer-workflow.md) 6). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [B] cited from memory, [R] sourced or measured in this repository, [I] inference, hand-tuned.

## The verified order

`B → P → Loop[G+M] → (H) → (A) → F → D → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | feeling, strand (deep, riddim, tearout, melodic, colour, hybrid, or `modern`), lead mode, length; proposes tempo and key |
| 2 | palette | full, the genre's main craft | `palette` | the bass voices (design, modulation, the processing chain, resampled prints), the sub, the drum kit, atmosphere sounds. **Performance lives here**: the sound's movement on every note is the expression |
| 3 | loop (merge: groove + melody) | full | `groove`, `melody` | the drop: half-time drums, the sub, the mid-bass riff or the call and response of two bass voices, with a rough balance. Locks tempo and key |
| 4 | harmony | light | `harmony` | the root or drone of the drops; chords for intro and breakdown where the strand has them |
| 5 | parts | light | `parts` | atmosphere beds, pads, choir, arps and (melodic strand) the chord stack |
| 6 | form | full | `form` | intro, build, drop 1 in 8-bar halves, mid-section, build, drop 2 that differs, outro |
| 7 | detail | full, heavy | `detail` | builds, false drops, gaps, risers, impacts, section automation of the bass |
| 8 | mix | full, loudness-critical | `mix` | sub and mid-bass split, clipped groups, the mono low end |
| 9 | holistic | rare | any but `master` | |
| 10 | master | full | `master` | by strand; the drop's short-term loudness is the number read |

**Merge:** Loop here merges Groove and Melody only. Palette runs before it as its own step, because the bass sounds are designed (and resampled) before they are played [V: Noisia; Sound On Sound].
**Skipped:** Performance as a step. Its content is split: what a sound does on every note is Palette's; the per-note modulation rate of the riff is written with the riff in `groove`; movement across sections is Detail's. See [performance.md](performance.md).
**Light:** Harmony, Parts.

## Loop-backs

| From | To | Mutual | Why | Source |
|---|---|---|---|---|
| loop | palette | yes | resampling: a bass phrase is printed to audio, chopped, re-pitched and processed again, which makes a new palette entry; and a sound that does not sit in the drop is redesigned, not EQ'd | [R: DUBSTEP.md "Sound design", Resampling, Neuro (MusicRadar/CM: "extremely difficult - if not impossible ... without further processing and resampling"; Futureproof "serial resampling")]; [V: SOS "bounce each bass line down to audio and slice them up"; Cymatics "Resampling synth parts into audio can be a great way to lock in an idea"; Noisia "work on a loop as a whole"] |
| form | loop | no | drop 2 needs a variant of the riff, a new drum loop or a second bass voice | [R: DUBSTEP.md "Arrangement" (Cymatics: vary the second drop)] |
| detail | form | no | a false drop or a gap needs a cut point or an extra bar | [R: producer-workflow.md 4] [I there] |
| mix | palette | no | replace or re-tune the sound instead of carving it (kick sub layer against the sub) | [R: LESSONS.md session 017, "Tune before you EQ, again"] |

The resampling loop-back is the genre's normal working cycle, not a fault. To keep it inside the reopen budget (V2 7.2), the Palette step prints its resampled variants before Loop starts, and Loop requests a new print only when the riff needs one that does not exist ([palette.md](palette.md) R9).

## Where the bass lives

**Groove** (V2 2.1). In this genre that means the sub line **and the mid-bass riff**: the mid-bass is the lead instrument and the kick, snare, sub and riff are written as one unit. The `melody` layer holds melodic themes only (the intro and breakdown motif, a melodic strand's topline). The reason is in [loop.md](loop.md) "Which layer holds what".

## Priority between steps (the tie-breaker, V2 7.3)

1. **loop** (groove and the riff) and **palette**: the bass is the identity of the track [R: DUBSTEP.md "The shared core" 3].
2. **form** and **detail**: the arrival comes from subtraction at the transition, not from better sounds [R: LESSONS.md session 017, revision].
3. **mix**: loud and dense, but a mix concern does not thin the riff; it queues Palette.
4. **harmony**, **parts**: they serve the intro and breakdown and give way everywhere.

The shared core's hard items (clean mono sub, half-time backbeat) are `[tool]` rules and are outside the tie-breaker: no step may trade them away.

## Does the V2 row hold?

V2 2.2 row: `B → P → Loop[G+M] → (H) → F → D`, A minimal, X inside P, Loop ↔ P (resampling).

| Point | Finding | Evidence |
|---|---|---|
| Palette before the loop | **Holds** as the default. Producers build and file bass sounds before writing, then pull them into a loop | [V] Noisia (MusicRadar): sounds are made with synths and plug-in chains and saved "to folders that we categorise by month", then used when writing; "Work on a loop as a whole, and make all the elements sound right together". [V] SOS "Dubstep basics": "a lot of tracks are built around their dominant low-frequency elements" |
| Order inside the loop | **Not fixed**; the merge covers it. No change to the row | [V] SOS: "There is no set method to making dubstep"; one producer lays a bass line or riff first, "Otherwise I tend to start with the beats"; EDMProd's guide goes tempo and structure, drums, bass, intro hook, build-up |
| Loop ↔ P (resampling) | **Holds**, sourced | table above |
| (H) light, after the loop | **Holds for deep, riddim, tearout.** **Changed for the melodic and colour-bass strands:** Harmony is a full step and runs before Loop, because the chords are in the drop itself (colour bass: growls "made to ring as chords"; melodic dubstep: chords and a hook set up the drop) | [R: DUBSTEP.md "Strands", Colour bass, Melodic dubstep (Futureproof; Wikipedia)]; [V] SOS: one producer starts from "the melodies". The reordering itself is [I] |
| A minimal | **Changed: Parts is kept as a light step** after Harmony. The genre's atmosphere bed (pad, choir, drones, foley) and the melodic strand's supersaw stack are accompaniment parts and need an owning layer; without the step nobody may write them | [R: DUBSTEP.md "Layering", Atmosphere row; census from EDMProd's riddim walk-through: "an atmosphere bed of pad, choir and foley"] |
| X inside P | **Holds**, with one precision: per-note modulation rates are written with the riff (in `groove`), because "the rhythm of the wobble is the riff" | [R: DUBSTEP.md "Sound design", Wobble (MusicRadar, SOS, EDMProd)] |
| F → D | **Holds** | [R: DUBSTEP.md "Arrangement"; EDMProd] |

**Proposed row:** `B → P → Loop[G+M] → (H) → (A) → F → D`; strand variant for `melodic` and `colour`: `B → P → H → Loop[G+M] → (A) → F → D`. Loop-backs: Loop ↔ P (resampling); F → Loop (the second drop).

## Model notes

- Palette is the step where a stronger creative model pays most: sound design is the composition here. Loop is second.
- Harmony and Parts are small enough for the default model at low effort.
- The reviewer cannot hear a growl. Palette's review works on declared structure (layers, modulation, measured bands of the audition loop), never on whether the bass is good.

## Manifest (for `engine/genres/dubstep/workflow.json`, written later)

```
steps: brief, palette, loop, harmony, parts, form, detail, mix, holistic, master
merge: loop = [groove, melody]
light: harmony, parts
skip: performance
either_order: []
loops_back: loop<->palette (mutual; resampling); form->loop (second drop); detail->form; mix->palette
priority: [[loop, palette], [form, detail], [mix], [harmony, parts]]
bass: groove
variant melodic|colour: harmony before loop, harmony not light
```
