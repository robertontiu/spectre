# Romanian folk for trap: workflow

Genre id `romanian`. Family: **oral tradition feeding a loop-first beat** ([producer-workflow.md](../../v2/producer-workflow.md) 6): the folk material is found or given first, as in an oral tradition, and a trap beat is then built around it, as in a loop-first genre. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned.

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
| groove | melody | yes | the folk cell against the trap grid: the tune's accents and the beat are fitted to each other, and the tempo Melody locked may have to move inside 130-160 | [V] MC Bean: "Ai 10 mii de forme și doar 3 se potrivesc, și le cauți, ca să nu strici" (of ten thousand forms only three fit, and you look for them so as not to spoil it): the fit between the collected material and the beat is searched in both directions. [R] LESSONS.md session 004: the 7/16 cell was folded into the trap grid as a limp in hats, cobza and drum. |
| groove | palette | no | a sound that does not sit is replaced or re-tuned, not carved: the kick against the 808's fundamental | [R: LESSONS.md session 002 (a kick at 52 Hz fought the 808 and moved to 62 Hz); docs/steps/groove.md, ledger "Open items"] |
| mix | parts | no | a low-mid crowd is an arrangement problem: an octave, a voicing or a part changes before any EQ | [R: LESSONS.md session 006 and remix pass ("leave a folk band's 150-400 Hz crowd to the arrangement")]; mix.general.R14 |
| performance | melody | no | ornaments reshape the line: ornament is "an integral part of melodic development", and the tune is a "latent archetype" re-made by each performer; when a performed variant should become the theme, Performance queues Melody instead of rewriting it | [R: reference.md "The shared core" (RTM, after Brăiloiu)]; the same loop-back as the joc țigănesc row of V2 2.2 |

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

V2 2.2 row (shared by Romanian, Latvian and Ukrainian): `B → M → P → (H) → G → F → A → X → D`, nothing skipped, G ↔ M. The research behind it marks the row as inferred and its sourcing as the weakest in the report. What this pass found for `romanian`:

| Point | Finding | Evidence |
|---|---|---|
| Melody first: the folk material before sound and beat | **Holds; verified for this scene** | [V] MC Bean of Subcarpați (interview, Zile și Nopți, 2022-12-07) describes the work as "cercetare, cules și îmbinare într-un final" (research, collecting, and in the end combining), says of sampling the country's folklore that it is the last thing a kid thinks of, that he was struck by "cât de bine se potrivește o linie de țambal pe beat-ul de rap" (how well a cimbalom line fits a rap beat), that he makes the instrumentals himself, and that one piece can take a day or ten years of collecting. [V] Balkan Taksim (Q&A, Last Day Deaf): their tunes are partly "old tunes, still played traditionally in their places of origin", built on cobza and saz with electronics. [R] reference.md "The reference: Subcarpați": the folk material is the foundation, never decoration. |
| The trap side would put drums first | **Noted; no change.** In plain trap the usual tutorial order is drums, then melodic elements, then the 808, then a counter-melody; here the melody is found material, so it comes first, and the G ↔ M loop-back carries the trap habit | [V] Native Instruments; [V] RouteNote; [R] producer-workflow.md (the trap order is called debated by its own sources) |
| Palette after Melody, before the beat | **Holds, on repo evidence only** | [R] LESSONS.md "Folk-fusion genres need three things": the signature instruments are built and checked before the session, because generic synths cannot fake them; no outside source states this position: [I] |
| (H) light | **Holds for folk-trap; changed for lăutar and urban material:** there the harmony is real (Western chords joined to maqam-like modes) and Harmony is a full step. [R: reference.md "Regions", Muntenia] | |
| G before F, then A, then X | **Not verified.** No source for this scene states the order after the material is chosen. It follows the loop-first family (a loop, then the form) and the trap tutorial order (a counter-melody after the 808) | [I]; [V] Native Instruments (the counter-melody step); [R] producer-workflow.md 2.2 |
| G ↔ M | **Holds** | see "Loop-backs" |
| D, "none skipped" | **Holds, with Detail marked light**: the sessions moved by cuts and subtraction, and risers read as hype | [R] LESSONS.md sessions 002, 003, 005 |
| Bass in Parts (V2 2.1) | **Changed to Groove for the 808**; acoustic bass voices stay in Parts | see "Where the bass lives" |
| Performance is the heavy step | **Holds** | [R] reference.md (ornament, free forms, textures); V2 2.1 |

**Proposed row for `romanian`:** `B → M → P → (H) → G → F → A → X → (D)`; loop-backs G ↔ M, X → M, G → P, Mix → A; bass (808) in Groove.

**Is this still one shared workflow?** The step order is the same in the three folk-for-trap genres, and after Melody it is inferred in all three. They differ in one loop-back each and in how light Harmony is; none of that is a different workflow in the sense of V2 2.3. The case for three genres rests on their measured targets and their idioms ([README.md](README.md) "Granularity basis").

## Strand variants

A brief in the lăutar or urban strands runs Harmony as a full step. The acoustic scene strands of [master.md](master.md) (taraf and so on) have no trap kit: their workflow is the oral-tradition dance-band one of the joc țigănesc genre (`B → M → H → [G+A] → F → X`), **not verified here**; see README "Open issues". The brass fanfare is no longer one of them: it is the genre `fanfare`, whose workflow is verified in [../fanfare/workflow.md](../fanfare/workflow.md). Nor is the Transylvanian string band: it is the genre `transylvania_strings`, with its own verified order (`B → (P) → M → F → (H) → [G+A] → X`: [../transylvania_strings/workflow.md](../transylvania_strings/workflow.md)).

## Lead modes and the workflow (V2 section 9)

- `instrument` (default): as above.
- `vocal_ready`: the same order; Palette casts no lead, Melody writes the guide melody, Parts keeps 300 Hz-3 kHz open, Performance performs the exposed folk lines only and exports the guide as MIDI.
- `voice` (only if the prompt asks): the same order; the vocal docs plug into Performance, inside the limits in [performance.md](performance.md) "Lead modes".

## Model notes

- No v2 run of this genre exists; sessions 004-006 were v1 single-agent runs, and the control runs 024-027 are jazz. Nothing below is measured.
- Performance is the step where a stronger creative model should pay most: the idiom's life is in ornament and time, and the reviewer cannot hear it (it checks marks, bounds and lists, never whether the playing is good).
- Melody carries the cultural risk (a generic "folk-like" tune, a mode from the wrong region): its two `[judge]` goals are the ones to watch in the scorecard.
- Harmony, Detail and Holistic are small enough for the default model at low effort.

## Manifest (for `engine/genres/romanian/workflow.json`, written later)

```
steps: brief, melody, palette, harmony, groove, form, parts, performance, detail, mix, holistic, master
merge: none
light: harmony, detail
skip: none
either_order: none
loops_back: groove<->melody; groove->palette; mix->parts; performance->melody
priority: [[melody, performance], [groove], [form, parts], [palette, harmony, detail], [mix]]
bass: groove (the 808); acoustic bass voices are parts
first musical step (locks tempo and key): melody
```

## Sources

- [V] "Interviu cu MC Bean", Zile și Nopți, 2022-12-07: https://zilesinopti.ro/2022/12/07/interviu-cu-mc-bean/ (read through a page-extraction tool; quotations as it returned them).
- [V] "9+1 Q&A with Balkan Taksim", Last Day Deaf: https://lastdaydeaf.com/91-qa-with-balkan-taksim/
- [V] Wikipedia, "Subcarpați": https://en.wikipedia.org/wiki/Subcarpa%C8%9Bi (the style only; it says nothing on process).
- Not found: an account by a Romanian folk-fusion producer of the order of work after the folk material is chosen.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (the steps in its order: a drum pattern at 140 bpm, melodic elements, an 808 bass, a counter-melody; "tempos ranging from 130 to 200 BPM"; "Keeping the bass line simple and focusing on how it interacts with the drum part helps keep it propulsive").
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (drums in part 1, then "it's time to add melody"; "Trap melodies typically focus on simple, repetitive structures"; minor scales).
- [R] docs/v2/producer-workflow.md 2.2, 2.5, 5, 6 ("Romanian, Latvian, Ukrainian (folk for trap)"), 7, 9; its trap sources call the order debated.
- [R] docs/LESSONS.md "Across genres" and sessions 002-006; docs/CRAFT.md 1-3, 6.
