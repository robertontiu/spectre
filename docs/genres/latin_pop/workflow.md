# Latin pop: workflow

Genre id `latin_pop`. Family: track-and-hook over a genre-defining rhythm ([producer-workflow.md](../../v2/producer-workflow.md) 2.4, 6). Evidence labels: [README.md](README.md).

## The verified order

`B → [G+H] ⇄ M → F → [P+A] → X → D → Mix → Holistic → Master`

This is the V2 2.2 row, unchanged.

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | the feeling, the **strand** (always named), lead mode, length; proposes tempo and key |
| 2a | groove + harmony (one merged step) | full | `groove`, `harmony` | the strand's rhythm cell per instrument (percussion **and bass**), its variants per section type, and a short progression. Locks tempo and key if it runs first |
| 2b | melody | full | `melody` | the line a singer would sing, with gaps for the answer. May run before 2a |
| 3 | form | full | `form` | song form in 8-bar sections; which cell variant each section uses |
| 4 | palette + parts (one merged step) | full | `palette`, `parts` | casting the band and writing the guitars (segunda, the requinto's arpeggios and answers), piano, strings |
| 5 | performance | full | `performance` | the lead's phrasing; the mambo solo where the form has one |
| 6 | detail | light | `detail` | holes, throws, a guitar slide into a section. No risers or drops in the acoustic strands |
| 7-9 | mix, holistic, master | full | `mix`, any, `master` | |

**Merges** (any merge in the genre's row is allowed: V2 2.1): `[groove, harmony]` and `[palette, parts]`. Neither has a shared merge doc. The merged agent reads both shared step docs and both genre configs; what the merge adds is stated in [groove.md](groove.md) (R8) and [palette.md](palette.md) (R6).

**Either order:** `[G+H]` and `M`. The brief does not choose; the orchestrator starts with `[G+H]` unless the prompt hands over or describes a melody first.

**Skipped:** none. **Light:** detail.

## Evidence for the row

- **The rhythm comes first as identity.** "The most foundational element of reggaeton is the dembow" [V: Splice, "Beyond reggaeton"]. In bachata the percussion pattern itself changes with the section (derecho in verses, majao in choruses, mambo in bridges), and every instrument has a fixed pattern in each [R: [groove.md](groove.md), Ubisoft parts 1-3]. So the cell is written per instrument before any arrangement.
- **Harmony with the groove.** The bass pattern is part of the cell and needs roots ("1, (2) and 3, 4" in bachata; half, quarter, quarter in the bolero) [R: groove.md]; progressions are short (I-IV-V7 families, two- to four-chord loops) [R: [harmony.md](harmony.md)]. The merge is [I] from those two facts.
- **Either may start.** Track first: Tainy on "Hablamos Mañana", "I had this simple track with just what you'd listen to in the intro. That's where Bad Bunny started creating the hook and his verse"; on "Un Call" the beat existed and the singer "just went in and did his thing. And then after that, I just added some little details" [V: Splice, Tainy Q&A]. Melody first: two producers in the same Splice piece start "with a melody" [V]; a bachata writer "went into the studio with a lot of melodies and ideas and themes and started creating music" [V: Complex 2017, Romeo Santos].
- **Form after the track and the topline.** Tainy on "MERA": "After hearing the rough idea, I went in and started tweaking some stuff and organizing the structure" [V: Splice Q&A].
- **Palette with Parts, late.** In the acoustic strands the palette is casting a small band with fixed jobs, and arrangements "grow by adding the second guitar, bass, percussion, strings or piano" [R: reference.md "Configuration", Rate of change; hand-tuned there]. Casting and arranging are one decision [I].
- **Not verified:** the order inside a bolero or balada production. The tradition is a composed song handed to an arranger [I]; no source describing the steps was found. The row covers it through "melody may start".

## Loop-backs

| From | To | Why | Evidence |
|---|---|---|---|
| melody | groove + harmony (mutual) | either may start; the line wants another chord, or the cell wants the phrase moved | V2 2.2 [R]; sources above [V] |
| palette + parts | groove | the cast changes how bass and percussion sit (a real bongó against a stand-in; an 808 against a bass guitar). Groove ran on a provisional cast | [I]; **proposed addition to the V2 row** |
| mix | palette + parts | a masked lead is fixed by the requinto's register or the güira's level, not by EQ | [R: the former voice.md "Mastering" (in git history); producer-workflow.md 4] |
| performance | melody | a phrase leaves no gap for the answer | [R: shared docs] |

## Priority between steps (the tie-breaker, V2 7.3)

1. **melody, performance** (the sung line, or the instrument standing in for it, is the centre of the record: [R: reference.md "The shared core" 1]);
2. **groove** (the cell is the strand's identity [V: Splice]; [R: reference.md A]);
3. **harmony**;
4. **form**;
5. **parts, palette**;
6. **detail**;
7. **mix**;
8. **master**.

The order of 3-8 is [I]. A conflict the order does not settle goes to the resolver.

## Where the bass lives

**Groove** (V2 2.1). The bass pattern is one of the cell's instruments in every strand: bachata "1, (2) and 3, 4" mirroring the segunda's bass notes; bolero half, quarter, quarter; an 808 or synth bass locked to the dembow kick [R: groove.md]. Groove also owns the low-note floor (groove.latin_pop.R3).

The segunda guitar's strum is comping and belongs to Parts, but its rhythm is fixed by the cell: Groove records the strum pattern in its ledger block as a template, and Parts voices it.

## Strands and the granularity rule (V2 2.3)

A style becomes its own genre when the research shows a different workflow or different measured targets. Applied to the v1 doc's strands:

| Strand | Workflow | Measured targets | Recommendation |
|---|---|---|---|
| **urbano** (reggaetón, romantic dembow, Latin trap, Dominican dembow) | **differs**: programmed drum-machine kit and 808, the sound of kick and bass chosen with the pattern (the loop-first habits of hip hop: Palette early, Groove ↔ Palette); the track-first evidence above is all urbano [V] | **differ**: `latinpop_urbano` (262 tracks) is +5.5 to +10 dB at 31.5-50 Hz against `latinpop_ref`; the romantic dembow albums are 3.5-7 dB heavier at 31.5-63 Hz; 73% minor against 15-27%; `translate` 0.5 [R: master.md D] | **split** into its own genre (`latin_urbano`), seeded from this one and from hip hop. Both tests |
| **bachata** against **bolero, balada, acoustic pop** | **same**: a guitar or piano band, a cell per instrument, song form [R] | **differ**: tempo 128 (122-133) against 75-82; top end up to 10 dB apart (`latinpop_bright`, `latinpop_dark`); dynamic complexity 3.0-3.4 against 4.3-4.4; loudness -9.7 against -12.7 [R: reference.md C; master.md D] | qualifies on targets alone. **Keep as strands** if the check registry can key thresholds by `strand`: the jazz precedent keeps mastering variants and tempo variants inside one genre (V2 2.3), and an intimate brief may deliberately mix the two (session 014's bolero-bachata). The owner decides |
| **balada, acoustic pop** against **bolero** | same | within the data's spread except the ballad's top (≈ `latinpop_ref`) | no split |
| **música mexicana** (banda, norteño, sierreño, corridos tumbados) | **unknown**: not researched; 6/8, no drum kit, tuba or tololoche bass | **differ**, thin: `latinpop_mexicano` (75 tracks, 8% lossless; tumbados unmeasured) is 6-9 dB leaner at 31.5-50 Hz | a genre of its own **when a brief asks**: it needs its own research pass (patterns per instrument, a local measurement) and instruments the bank lacks. Not split now |
| **tropical** (salsa, cumbia, merengue) | **unknown**: not researched; clave-led percussion sections and horns | fit `latinpop_ref`; the three styles are pooled (475 tracks) and not separable | same: research first. Not split now |
| **Latin dance-pop** (1990s-2000s) | not researched | not measured | no split |

## Model notes

- **Groove before Palette.** The groove loop is rendered on the pool's first-ranked definition for each of the strand's core percussion and bass roles. The groove ledger records that cast as provisional, not locked. `[P+A]` confirms or replaces it; a replacement that changes the low end or the percussion's top queues Groove.
- **The percussion stand-ins mislead.** v1 measured `tom` as bongó as "an 808 boing" and `shaker` as a block of 4-11 kHz noise [R: LESSONS.md session 014]. Judge the bongó and güira soloed before trusting a groove render.
- **The key detector fails on this harmony** (it read D major as G♭ minor in session 014 [R]): trust the chart, not a detected key.
- **`strings_section` and several acoustic instruments barely follow velocity** [R: LESSONS.md sessions 015, 018]: dynamics are written as gains and curves in Performance and Mix.
