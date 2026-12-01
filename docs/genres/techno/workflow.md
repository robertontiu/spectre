# Techno: workflow

Genre id `techno` (the v1 master configuration `--genre techno` in `engine/genres.json` keeps its name). Family: loop-first ([producer-workflow.md](../../v2/producer-workflow.md) 2.2, 6). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [B] cited from memory, [R] sourced or measured in this repository, [I] inference, hand-tuned.

## The verified order

`B → Loop[P+G+(H)+hook] → (A) → F → [D+X] → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | feeling, strand, hook sound in words, length; proposes tempo and key |
| 2 | loop (merge: palette + groove, with a one-line harmony and the hook's notes) | full, the genre's main craft | `palette`, `groove`, `harmony`, `melody` | the 8-bar loop: kick, its one sub source, hats, clap, percussion, the hook sound and its pattern, a rough balance. Locks tempo and key |
| 3 | parts | light | `parts` | atmosphere beds, a second hook colour, dub stabs, a wordless `vox2` fragment if wanted |
| 4 | form | full | `form` | the DJ form by subtraction and return; an element in or out about every 16 bars |
| 5 | detail + performance (merged) | full | `detail`, `performance` | the rides (the track's expression) and the few transition devices |
| 6 | mix | full | `mix` | the kick leads; the low end and the drive are made here |
| 7 | holistic | rare | any but `master` | |
| 8 | master | full | `master` | by strand; the loudest two minutes are the number read |

**Merges:** Loop = Palette + Groove, plus the one-line `harmony` layer and the hook's notes in `melody`. Detail + Performance run as one agent (V2 2.2 row; [docs/steps/performance.md](../../steps/performance.md): "techno merges this step with Detail").
**Skipped as separate steps:** Melody (the hook is written inside Loop). **As built:** a merge holds at most three steps (V2 2.1, `engine/v2/steps.json`), so the one-line `harmony` layer (root and mode, tied to the kick's tuning, harmony.techno.R2) runs as a light unit right after Loop; Loop still locks tempo and key.
**Light:** Parts.

## Loop-backs

| From | To | Mutual | Why | Source |
|---|---|---|---|---|
| form | loop (palette) | no | arranging shows that a sound cannot carry 64 bars, or that the breakdown needs a variant of the hook or a second percussion loop | [R: producer-workflow.md 4 (Form to Parts, subtractive method; Groove to Palette, Noisia)]; applying it to techno's Form is [I] |
| mix | loop (palette) | no | replace or re-tune the sound instead of carving it: a kick whose fundamental misses the target, a rumble that masks | [R: producer-workflow.md 4 (Senior) [B]; reference.md "Tonal balance" reading 1 (the mix must supply the low end); LESSONS.md session 008 (a tuning clash cannot be notched out)] |
| detail + performance | form | no | a stop or a ride needs a bar added or a cut point | [R: producer-workflow.md 4] [I there] |
| master | mix | no | the loud section misses its band, or the master's low EQ sits at its +2 dB cap | [R: reference.md "Settings per kind of brief"; docs/steps/master.md] |

## Where the bass lives

**Groove** (V2 2.1), inside the Loop step. In techno "the bass" is one of three things, written with the kick as one unit: the rumble (the kick's own processed tail, a palette object whose rhythm is the kick's), an offbeat sub, or a rolling bass [R: reference.md "Sound design", The bass] [S]. Exactly one of them carries the sub (palette.techno.R2).

## Priority between steps (the tie-breaker, V2 7.3)

1. **loop**: the kick and its low end are the lead; the groove is the record [R: reference.md "Configuration", Role of the instrumental; "The shared core" 2] [S].
2. **form**: DJ function (mixable ends, one tempo, the kick's presence) is not traded for a detail or a sound.
3. **detail + performance**: the rides serve the form's curve.
4. **mix**: a mix concern does not thin the kick or the sub source; it queues the Loop step. It outranks Parts.
5. **parts**: atmosphere gives way everywhere.

The shared core's hard items (four on the floor, one tempo, a tuned mono kick, one sub source) are `[tool]` rules and stand outside the tie-breaker: no step may trade them away.

## Does the V2 row hold?

V2 2.2 row: `B → Loop[P+G+(H)] → F → [D+X]`; M and A minimal; loop-backs F → P, Mix → P.

| Point | Finding | Evidence |
|---|---|---|
| Loop first, kick first | **Holds.** | [V] MusicRadar 2023: "it's best to start production with the kick drum and build the rest of your track around the kick"; "Once you've created a strong eight-bar loop, you can turn it into a full track by sculpting the different parts". [R] reference.md "Configuration", Form ("build from a strong eight-bar loop") |
| Order inside the loop | **Not fixed**; the merge covers it. | [V] Ableton 2013: Ambivalent's "Hexen" began with "one idea played on a keyboard, just a simple pentatonic riff", layers added after. A riff-first start is as real as a kick-first one |
| (H) inside Loop | **Holds.** One root and mode, tied to the kick's tuning. | [R] reference.md "The shared core" 4; "Sound design", The kick. Owner verdict on session 019 v041 (a semitone turn against the kick's note felt forced): PRODUCTION.md 4b |
| M minimal | **Changed: the hook's notes are written in Loop, in the `melody` layer.** The V2 row gives them no owner. The hook is part of the loop by definition (V2 2.1: "Loop = Palette + Groove + the hook"), and the shared merge doc already allows a Loop step to own `melody` | [R] docs/steps/loop.md "What the merged step owns"; reference.md "Sound design", Acid, Stabs. Alternative considered: the hook's pattern in `groove`; rejected because Form references themes in `melody` (form.general.R2) and the coherence check counts its cells |
| A minimal | **Changed: Parts is kept as a light step between Loop and Form.** Atmosphere beds, a second stab colour and dub chords are accompaniment parts and need an owning layer; and the parts exist before the arrangement | [V] MusicRadar 2023: "Once all of the main parts of your track have been created, begin arranging". [R] reference.md "Layer roles", Atmosphere row; "Census of a reference arrangement" (6-9 sources at the peak, one of them a texture); producer-workflow.md 2.2 (DeSantis: fill the timeline, then remove) |
| F after the loop, by subtraction | **Holds.** | [V] MusicRadar 2023: "Generally in techno something new is introduced into the track every 16 bars, or an element is removed". [R] producer-workflow.md 6 (Butler: the form is often performed) |
| [D+X] merged | **Holds.** The expression is the ride, and producers record it as a pass | [V] Ableton 2013, Ambivalent: "I recorded live takes opening the decay and filter on the hi-hat voice". [V] MusicRadar 2023: "use automation to create movement and change in the track elements". [R] reference.md "Configuration", Rate of change |
| Mix as a late, separate step | **Holds with a caveat.** The tutorial puts mixing last ("Finish the track by mixing and mastering it" [V: MusicRadar 2023]); the workflow research found mixing is partly integrated in electronic music (producer-workflow.md 2.2). The Loop's rough balance in the ledger carries the integrated part | [V], [R] |

**Proposed row:** `B → Loop[P+G+(H)+hook] → (A) → F → [D+X]`; loop-backs F → Loop, Mix → Loop, [D+X] → F.

**How strong is this evidence?** The V2 text says the electronic orders rest partly on tutorials. For techno that is confirmed: the order rests on one long tutorial (MusicRadar 2023, opened), one artist's own deconstruction of one track (Ableton 2013, opened), and Butler's scholarship as summarised in the workflow research. Three artist interviews found by search and not opened (a Computer Music interview on clip jamming, an Ableton piece on Galcher Lustwerk, a MusicTech piece on recording improvisations) describe the same sketch-then-arrange habit; they are listed as unverified. One page that would have added a full loop-to-arrangement walk-through returned an error (Isotonik Studios, 403). No source contradicts the row.

## Model notes

- Loop is where a stronger creative model pays most: four layers, sound design and groove judged together.
- Parts is small enough for the default model at low effort.
- The merged Detail + Performance step is long-form and numeric (rides per section); it needs the form's energy table more than taste.
- The reviewer cannot hear a kick. Loop's review works on declared structure and the measured loop (tuning, sub sources, roles), never on whether the groove is good.

## Manifest (as built in `engine/genres/techno/workflow.json`)

```
steps: brief, loop, harmony, parts, form, dx, mix, holistic, master
merge: loop = [palette, groove, melody (the hook)]; dx = [detail, performance]
light: parts
skip: (none as layers; melody has no step of its own: the hook is written inside loop)
either_order: []
loops_back: form->loop; mix->loop; detail->form; master->mix
priority: [[loop], [form], [detail], [mix], [parts]]
bass: groove
```

## Sources

- [V] MusicRadar (2023), The definitive guide to producing techno in 2023: https://musicradar.com/news/techno-guide-2023 (opened 2026-11-30).
- [V] Ableton blog (2013-12-11), Ambivalent deconstructs "Hexen": https://www.ableton.com/en/blog/ambivalent-deconstructs-hexen-free-live-set-and-interview/ (opened 2026-11-30).
- Unverified (found by search, not opened): Computer Music interview on Session-view jamming (pressreader.com/australia/computer-music/20180321/282368335168009); Ableton blog, Input/Output: Galcher Lustwerk; MusicTech, EREZ interview. Not reachable: isotonikstudios.com "From loops to arrangement" (HTTP 403).
- Opened, no workflow content (not used): Red Bull Music Academy Daily, Blawan (2016); Ableton blog, Surgeon (2014, on DJing).
- [R] docs/v2/producer-workflow.md 2.2, 4, 6, 7; docs/V2.md 2.1, 2.2; reference.md; docs/PRODUCTION.md 4b, 4c.
