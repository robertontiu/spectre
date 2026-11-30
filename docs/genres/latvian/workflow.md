# Latvian folk for trap: workflow

Genre id `latvian`. Family: **oral tradition feeding a loop-first beat** ([producer-workflow.md](../../v2/producer-workflow.md) 6): the folk material is found or given first, as in an oral tradition, and a trap beat is then built around it, as in a loop-first genre. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned.

## The order

`B → M → P → (H) → G → F → A → X → (D) → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | the feeling, the folk material's place (region and subdivision), the strand, the folk drift to avoid, the lead mode; proposes tempo and key |
| 2 | melody | full; the first musical step | `melody` | the folk material: a given tune or a theme in a named idiom, its mode, its rhythm cell or text metre. **Locks tempo and key** |
| 3 | palette | full | `palette` | casts the folk instruments (lead and foundation roles) and the trap kit; declares stand-ins |
| 4 | harmony | light | `harmony` | a drone or a chart of at most four chords inside the tune's mode |
| 5 | groove | full | `groove` | trap drums in half time **and the 808**, with the folk cell folded in |
| 6 | form | full | `form` | a beat's song form (hooks of 8, verses of 16) with the folk theme in every hook; tempo ramps; where the kit leaves |
| 7 | parts | full | `parts` | the folk accompaniment roles and the second lines of the documented textures |
| 8 | performance | full, **the heavy step** | `performance` | the folk lead: ornaments, slides, time, free-rhythm sections; then the exposed folk lines |
| 9 | detail | light | `detail` | cuts, the instruments' own signals, kit ear candy |
| 10 | mix | full | `mix` | a narrow trap mix with a folk band inside it |
| 11 | holistic | rare | any but `master` | |
| 12 | master | full | `master` | by strand |

**Merged:** none. **Skipped:** none. **Light:** Harmony, Detail. Each step's config: the file of its name in this folder.

## Loop-backs

| From | To | Mutual | Why | Evidence |
|---|---|---|---|---|
| groove | melody | yes | the folk cell against the trap grid: the tune's accents and the beat are fitted to each other, and the tempo Melody locked may have to move inside 130-160 | [R] LESSONS.md session 006: a jig in the first loop and a marching kick were caught and changed; the triplet sway was found against the call. No producer account of this loop was found for the Latvian scene: [I]. |
| groove | palette | no | a sound that does not sit is replaced or re-tuned, not carved: the kick against the 808's fundamental | [R: LESSONS.md session 002 (a kick at 52 Hz fought the 808 and moved to 62 Hz); docs/steps/groove.md, ledger "Open items"] |
| mix | parts | no | a low-mid crowd is an arrangement problem: an octave, a voicing or a part changes before any EQ | [R: LESSONS.md session 006 and remix pass ("leave a folk band's 150-400 Hz crowd to the arrangement")]; mix.general.R14 |
| parts | harmony | no | the texture (drone type, repeat, half part, thirds) is named in Harmony before the beat exists; if the written second lines need another drone pitch or type, Parts queues Harmony | [V: latvia.eu (the vocal harmonies are built before the arrangement)]; the loop-back itself is [I] |

## Where the bass lives

**Groove**, for the 808: it is a tuned bass instrument added to the drum pattern, its line built on how it meets the drums [V: Native Instruments], and it commonly follows the kick [R: producer-workflow.md 5; CRAFT.md 3]. Sessions 004-006 all had an 808 as the bass [R: LESSONS.md].

V2 2.1 lists "the folk-for-trap accompaniment" under Parts. That holds for an **acoustic bass voice** of the folk band (a double bass, a three-string basolia, the low strings of a plucked instrument, a drone): where the palette casts one, it is a part. It does not hold for the 808. The manifest line is `bass: groove`, with acoustic bass voices as ordinary parts. This is a precision of the V2 row, flagged below.

## Priority between steps (the tie-breaker, V2 7.3)

1. **melody** and **performance**: the folk material and how it is played are the identity of the track; "the folk material is treated as the foundation, never as decoration" [R: reference.md].
2. **groove**: the beat serves the folk cell; where they conflict the cell wins, inside the trap bounds that are `[tool]` rules.
3. **form** and **parts**.
4. **palette**, **harmony**, **detail**: they give way; a sound or a chord that fights the tune is changed, not the tune.
5. **mix**: a mix concern does not thin the folk lead or re-voice it; it queues Parts or Palette.

The order is this research's reading of that one sourced principle and of sessions 004-006; no source ranks the steps: [I]. Hard items (`[tool]` rules: the half-time backbeat, the mono low end, a given tune kept intact, the licence limits of a voice) are outside the tie-breaker.

## Does the V2 row hold?

V2 2.2 row (shared by Romanian, Latvian and Ukrainian): `B → M → P → (H) → G → F → A → X → D`, nothing skipped, G ↔ M. The research behind it marks the row as inferred and its sourcing as the weakest in the report. What this pass found for `latvian`:

| Point | Finding | Evidence |
|---|---|---|
| Melody first: the folk material before sound and beat | **Holds; verified for this scene** | [V] latvia.eu, "Tautumeitas: Latvia's Modern Folk Icons" (2025): "Each song always begins with a Latvian folk song, which becomes the spark for their creative journey." Asnate Rancāne there: "We find a fitting folk song, then imagine what style it could take musically. From there, we build the vocals, often using traditional folk harmonies that shape the song's atmosphere." Only then do they build the arrangement, "usually modern", "though we'll often include folk instruments to keep the sound grounded in our roots". [R] LESSONS.md 006: the Suiti call, repeat and drone was the hook as it is. |
| The trap side would put drums first | **Noted; no change.** In plain trap the usual tutorial order is drums, then melodic elements, then the 808, then a counter-melody; here the melody is found material, so it comes first, and the G ↔ M loop-back carries the trap habit | [V] Native Instruments; [V] RouteNote; [R] producer-workflow.md (the trap order is called debated by its own sources) |
| Palette after Melody, before the beat | **Holds, on repo evidence only** | [R] LESSONS.md "Folk-fusion genres need three things": the signature instruments are built and checked before the session, because generic synths cannot fake them; no outside source states this position: [I] |
| (H) light | **Holds, with a precision:** the step is light in chords (a drone, at most four chords) but it also names the multipart texture, because the scene builds the vocal harmonies before the arrangement. [V: latvia.eu]; [R: reference.md "Per region"] | |
| G before F, then A, then X | **Not verified.** No source for this scene states the order after the material is chosen. It follows the loop-first family (a loop, then the form) and the trap tutorial order (a counter-melody after the 808) | [I]; [V] Native Instruments (the counter-melody step); [R] producer-workflow.md 2.2 |
| G ↔ M | **Holds** | see "Loop-backs" |
| D, "none skipped" | **Holds, with Detail marked light**: the sessions moved by cuts and subtraction, and risers read as hype | [R] LESSONS.md sessions 002, 003, 005 |
| Bass in Parts (V2 2.1) | **Changed to Groove for the 808**; acoustic bass voices stay in Parts | see "Where the bass lives" |
| Performance is the heavy step | **Holds** | [R] reference.md (ornament, free forms, textures); V2 2.1 |

**Proposed row for `latvian`:** `B → M → P → (H) → G → F → A → X → (D)`; loop-backs G ↔ M, A → H, G → P, Mix → A; bass (808) in Groove.

**Is this still one shared workflow?** The step order is the same in the three folk-for-trap genres, and after Melody it is inferred in all three. They differ in one loop-back each and in how light Harmony is; none of that is a different workflow in the sense of V2 2.3. The case for three genres rests on their measured targets and their idioms ([README.md](README.md) "Granularity basis").

## Strand variants

The `folkpop_band` strand of [master.md](master.md) has no 808; its workflow is **not verified here** (README "Open issues").

## Lead modes and the workflow (V2 section 9)

- `instrument` (default): as above.
- `vocal_ready`: the same order; Palette casts no lead, Melody writes the guide melody, Parts keeps 300 Hz-3 kHz open, Performance performs the exposed folk lines only and exports the guide as MIDI.
- `voice` (only if the prompt asks): the same order; the vocal docs plug into Performance, inside the limits in [performance.md](performance.md) "Lead modes".

## Model notes

- No v2 run of this genre exists; sessions 004-006 were v1 single-agent runs, and the control runs 024-027 are jazz. Nothing below is measured.
- Performance is the step where a stronger creative model should pay most: the idiom's life is in ornament and time, and the reviewer cannot hear it (it checks marks, bounds and lists, never whether the playing is good).
- Melody carries the cultural risk (a generic "folk-like" tune, a mode from the wrong region): its two `[judge]` goals are the ones to watch in the scorecard.
- Harmony, Detail and Holistic are small enough for the default model at low effort.

## Manifest (for `engine/genres/latvian/workflow.json`, written later)

```
steps: brief, melody, palette, harmony, groove, form, parts, performance, detail, mix, holistic, master
merge: none
light: harmony, detail
skip: none
either_order: none
loops_back: groove<->melody; groove->palette; mix->parts; parts->harmony
priority: [[melody, performance], [groove], [form, parts], [palette, harmony, detail], [mix]]
bass: groove (the 808); acoustic bass voices are parts
first musical step (locks tempo and key): melody
```

## Sources

- [V] latvia.eu, "Tautumeitas: Latvia's Modern Folk Icons" (undated; 2025 by its content): https://www.latvia.eu/?p=23636
- [V] Wikipedia, "Bur man laimi": https://en.wikipedia.org/wiki/Bur_man_laimi (writers and producers; nothing on process).
- Opened without a usable statement on process: Eurovoix, "Latvia: Tautumeitas 'Under the Solar Spell'" (2025-05-02).
- Not found: an account by the scene's producers (Reinis Sējāns, Elvis Lintiņš) of how the beat is built.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (the steps in its order: a drum pattern at 140 bpm, melodic elements, an 808 bass, a counter-melody; "tempos ranging from 130 to 200 BPM"; "Keeping the bass line simple and focusing on how it interacts with the drum part helps keep it propulsive").
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (drums in part 1, then "it's time to add melody"; "Trap melodies typically focus on simple, repetitive structures"; minor scales).
- [R] docs/v2/producer-workflow.md 2.2, 2.5, 5, 6 ("Romanian, Latvian, Ukrainian (folk for trap)"), 7, 9; its trap sources call the order debated.
- [R] docs/LESSONS.md "Across genres" and sessions 002-006; docs/CRAFT.md 1-3, 6.
