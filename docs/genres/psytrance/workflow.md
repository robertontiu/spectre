# Psytrance: workflow

Genre id `psytrance` (the v1 master configuration `--genre psytrance` in `engine/genres.json` keeps its name). Family: loop-first, foundation-first ([producer-workflow.md](../../v2/producer-workflow.md) 6). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [B] cited from memory, [R] sourced or measured in this repository, [I] inference, hand-tuned.

## The verified order

`B → Loop[P+G+(H)] → [P+M] → (A) → F → [D+X] → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | feeling, strand, the voices of the conversation, length; proposes tempo and key |
| 2 | loop (merge: palette + groove, with a one-line harmony) | full, the genre's foundation | `palette` (kick, bass, percussion), `groove`, `harmony` | the short tuned kick, the rolling bass, the percussion, a rough balance with the sub on the target. Locks tempo and key |
| 3 | melody (merged with a second palette pass) | full | `melody`, `palette` (additions: leads, acid, FX, atmospheres) | the conversation of motifs, and the breakdown's theme, grown from them |
| 4 | parts | light | `parts` | pads, atmospheres, gated pads, a doubling; a wordless `vox2` texture if wanted |
| 5 | form | full | `form` | DJ intro, drives, breaks, builds, two or three drops, the big breakdown about two-thirds in, a cliff before each drop |
| 6 | detail + performance (merged) | full, heavy | `detail`, `performance` | FX, builds and cliffs; the modulation of the leads (the track's expression) |
| 7 | mix | full | `mix` | kick and bass lead; mono low end; no pump on the bass |
| 8 | holistic | rare | any but `master` | |
| 9 | master | full | `master` | by strand; the loudest two minutes are the number read |

**Merges:** Loop = Palette + Groove + a one-line Harmony. Melody runs with a second Palette pass. Detail + Performance run as one agent ("X inside D", V2 2.2 row).
**Skipped as a separate step:** Harmony (one line, written in Loop).
**Light:** Parts.
**Palette is written by two steps.** The ownership diff for step 3 must allow additions to `palette` and reject changes to the entries step 2 locked (the kick, the bass).

## Loop-backs

| From | To | Mutual | Why | Source |
|---|---|---|---|---|
| groove | palette | yes (inside Loop) | kick and bass tuning: a kick that rings into the bass, a bass envelope that does not close. Inside the merged step this costs nothing | [R: V2 2.2 row; reference.md 3 ("a kick that rings into the bass" is wrong)] |
| melody | loop | no | the planned last trim of kick and bass (phase, lengths) once the track's idea exists | [V: bonedo.de Crashkurs 4: early on only a rough match; then the fine-tuning "sollte ... nachgeholt werden"]; [V: Waldorf, Protonica: "drums and bass (which I refine later)"] |
| melody | loop (harmony) | no | the breakdown's theme wants a chord the one-line chart does not have | [R: producer-workflow.md 4 (Melody to Harmony)] |
| form | melody | no | a pre-echo of the theme is needed earlier, or act 2 needs material grown from act 1 | [R: PRODUCTION.md 4b, 4c (owner verdicts on session 020)] |
| detail + performance | form | no | a cliff or a build needs a bar or a cut point | [R: producer-workflow.md 4] [I there] |
| mix | loop | no | the kick-and-bass sub misses the target: set their levels and tuning, do not carve | [R: reference.md 6, First engine check; LESSONS.md "When the bass carries the sub"] |
| master | mix | no | the master's low EQ sits at a limit, or the loud section misses its band | [R: reference.md 6] |

## Where the bass lives

**Groove** (V2 2.1), inside the Loop step. The bass and the kick are one interlocking pattern (K-B-B-B), and the bass carries the sub: there is no separate sub track in this genre [R: reference.md 3; LESSONS.md "When the bass carries the sub"].

## Priority between steps (the tie-breaker, V2 7.3)

1. **loop**: "Psytrance is a kick and a bass" [R: reference.md, the short version]. Nothing may thicken, lengthen or mask the two.
2. **melody** (the conversation and the theme) and **form**: one piece, not two acts; the form's shape and the material that holds it together are decided together.
3. **detail + performance**: builds, cliffs and movement serve the form.
4. **mix**: it queues Loop or Melody before it thins the conversation; it outranks Parts.
5. **parts**: atmosphere gives way everywhere.

The shared core's hard items (four on the floor, no swing, the interlock, a short tuned kick, a bass that does not sustain) are `[tool]` rules and stand outside the tie-breaker.

## Does the V2 row hold?

V2 2.2 row: `B → Loop[P+G] → [P+M] → F → D`; H nearly skipped, A minimal, X inside D; loop-back G ↔ P.

| Point | Finding | Evidence |
|---|---|---|
| Kick and bass first | **Holds**, now at interview level too | [V] bonedo.de workshop 1 ("the basic framework of every psytrance track is the combination of kick and bass", verified in producer-workflow.md); [V] bonedo.de Crashkurs 4 (opened 2026-11-30): "Das Fundament aus Kick und Bass". [V] Waldorf Music interview, Piet Kämpfer (Protonica): "I usually start with drums and bass (which I refine later)" |
| Percussion inside the Loop | **Holds.** | [V] Protonica: "followed by groove elements like percussions, crashes, and FX" |
| [P+M]: leads after the foundation, sound and line together | **Holds.** | [V] Protonica: then "I move on to leads and sequences". That sound design and line are one act is the workflow research's inference [I], supported by reference.md 1, shared core 4 ("leads, acid lines and FX are sound design that answer each other") |
| H nearly skipped | **Changed in placement only: the one-line `harmony` layer is written by the Loop step** (root and mode), as in techno. The bass needs a root, and the key is locked by the kick's tuning | [R] reference.md 3; docs/steps/loop.md ("in kick-and-bass genres the key is in effect set by the kick and bass tuning") |
| A minimal | **Changed: Parts is kept as a light step after Melody.** | [V] Protonica: he finishes with "pads, atmospheres, and voices". [R] reference.md 3 (pad, atmosphere row) |
| F after the material exists | **Holds.** | [V] bonedo.de Crashkurs 4 (the arrangement chapter follows sound design); [R] producer-workflow.md 2.2 |
| D heavy, X inside D | **Holds.** | [V] bonedo.de Crashkurs 4: automation is used mainly in build-ups (pitch and filter moves, also on kick and bass). [R] reference.md 2, 4 |
| G ↔ P | **Holds**, and a second, later return to the Loop is sourced (the fine-tuning) | table above |
| Mix | **Partly integrated.** "Much of the mixing is done during production"; final checks after the arrangement | [V] bonedo.de Crashkurs 4 |

**Proposed row:** `B → Loop[P+G+(H)] → [P+M] → (A) → F → [D+X]`; loop-backs G ↔ P, M → Loop, F → M.

**How strong is this evidence?** The V2 text says this order rests on tutorials and interviews that call it debated. After this pass: one workshop series (two parts opened across the two research sessions) and one artist interview (opened) agree on every step they cover, and nothing found disputes kick-and-bass-first. What no source covers is how the arrangement is made in practice (the interview does not describe it), and the [P+M] merge itself stays an inference. A magazine walk-through that lists its steps (Beat, "Hands-on: Psytrance, from idea to finished track") could not be loaded.

## Model notes

- Loop is narrow and exact (tuning, lengths, envelopes, the sub against a curve): a careful model more than an inventive one.
- Melody is where a stronger creative model pays: sound design and line together, and the decision that keeps the track one piece.
- Detail + Performance is long and numeric.
- The reviewer cannot hear a squelch. Its goals ask whether a conversation, an origin for the theme and a direction for each ride are named and present.

## Manifest (as built in `engine/genres/psytrance/workflow.json`)

```
steps: brief, loop, melody_palette, parts, form, dx, mix, holistic, master
merge: loop = [palette, groove, harmony]; melody_palette = [melody, palette (additions only)]; dx = [detail, performance]
(unit ids: a merge id may not be a library step id, so the docs' Melody and [D+X] run as `melody_palette` and `dx`)
light: parts
skip: (none as layers; harmony has no step of its own)
either_order: []
loops_back: melody->loop; form->melody; detail->form; mix->loop; master->mix
priority: [[loop], [melody, form], [detail], [mix], [parts]]
bass: groove
```

## Sources

- [V] bonedo.de, Crashkurs Psytrance produzieren 4 (vocals, arrangement, mixing): https://www.bonedo.de/?p=1930567 (opened 2026-11-30); Workshop 1: https://www.bonedo.de/artikel/psytrance-produzieren-workshop-1-kick-bass-percussion/ (verified in docs/v2/producer-workflow.md).
- [V] Waldorf Music, "Piet Kämpfer: Protonica and Deep Roots in Trance": https://waldorfmusic.com/?p=207881 (opened 2026-11-30).
- Not reachable: Beat magazine via Everand, "Hands-on: Psytrance, from idea to finished track" (the page did not load).
- [R] docs/v2/producer-workflow.md 2.2, 3, 4, 6, 7; docs/V2.md 2.1, 2.2; reference.md; docs/PRODUCTION.md 4b, 4c; docs/LESSONS.md.
