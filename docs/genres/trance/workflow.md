# Trance: workflow

Genre id `trance` (the v1 master configuration `--genre trance` in `engine/genres.json` keeps its name; `trance_radio` becomes a cut of it). Family: song-first inside a DAW ([producer-workflow.md](../../v2/producer-workflow.md) 6). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [B] cited from memory, [R] sourced or measured in this repository, [I] inference, hand-tuned.

## The verified order

`B → Song[H+M] → P → G → A → F → D → (X) → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | feeling, strand, cut (extended or radio), sub-era, lead mode; proposes tempo and key |
| 2 | song (merge: harmony + melody) | full | `harmony`, `melody` | the chord loop and the theme (or the ostinato that is the lead). Locks tempo and key |
| 3 | palette | full, heavy | `palette` | the stacks: kick, bass with its own sub, lead, pad; hats and clap |
| 4 | groove | full | `groove` | four on the floor, the offbeat or rolling bass between the kicks, hats, clap |
| 5 | parts | full | `parts` | pads, arps, plucks, gates, the breakdown's piano or strings, octave doubles |
| 6 | form | full | `form` | the break routine: intro, theme, build, first drop, breakdown, build, main drop, outro; or the radio cut |
| 7 | detail | full, heavy | `detail` | builds: rolls, risers, sweeps, gaps, impacts; the rising breakdown |
| 8 | performance | light | `performance` | how each statement of the theme differs; filter and level curves, glide, gates |
| 9 | mix | full | `mix` | the pump, the uncarved kick, the clap's level, wide tops over a mono low end |
| 10 | holistic | rare | any but `master` | |
| 11 | master | full | `master` | by strand; one master for both cuts |

**Merge:** Song = Harmony + Melody.
**Skipped:** none.
**Light:** Performance.

## Loop-backs

| From | To | Mutual | Why | Source |
|---|---|---|---|---|
| palette | song (melody) | yes | the lead sound changes the line: a pluck wants shorter notes, a stack an octave double, a new sound a new register; and a line the lead cannot speak sends Palette back for another sound | [R: V2 2.2 row; producer-workflow.md 3 (sound design + melody merge in practice)]; [V: SOS 2009, van Buuren on choosing sounds while writing: "You have to be conscious of the fact that you are making a choice"] |
| mix | parts | no | a crowded midrange is fixed by an octave, a rhythm or a mute, not by EQ | [R: producer-workflow.md 4 (Senior) [B]; reference.md B, "How Spectre's two trance tracks are built today" (eight sources within 10 dB at 400 Hz-2 kHz; the pad 70% masked)] |
| mix | palette | no | a kick or bass that misses the target at 31-80 Hz is retuned or relayered, not carved | [R: LESSONS.md sessions 013, 016; reference.md "What this changes for a trance session"] |
| form | parts | no | a section needs a bloom or a thinner texture that no existing part gives | [R: LESSONS.md session 016 (the arc appeared only once an octave-up copy bloomed)] |
| detail | form | no | a build needs a bar, a gap or a cut point | [R: producer-workflow.md 4] [I there] |
| master | mix | no | the loud section misses its band; the kick bus is not clipped for the `hard` strand | [R: reference.md J] |

## Where the bass lives

**Groove** (V2 2.1). The bass is written between the kicks (offbeat or rolling) and follows the chart's roots, so Groove reads the `harmony` layer the Song step locked [R: reference.md "Bass: offbeat and rolling"]. Its sound is a stack (sub, rolling bass, upper bass) built in Palette.

## Priority between steps (the tie-breaker, V2 7.3)

1. **song**: the theme and its chords are the track [R: reference.md "Configuration", Role of the instrumental; "Ecstasy and euphoria" ("ecstasy in trance is melodic and harmonic")] [S].
2. **form** and **detail**: the release is made by the break routine; a sound or a part gives way to it.
3. **palette** and **performance**: the lead's sound and its statements.
4. **groove**: the pulse is fixed by the genre; inside it the bass yields to the theme's register and to the kick.
5. **parts**: accompaniment yields to the lead and to the mix's room.
6. **mix**: it queues Parts or Palette before it thins the theme. It does not outrank the steps above.

The shared core's hard items (four on the floor, one tempo, a tuned uncarved kick, the bass between the kicks) are `[tool]` rules and stand outside the tie-breaker.

## Does the V2 row hold?

V2 2.2 row: `B → Song[H+M] → P → G → A → F → D → (X)`; none skipped; loop-backs P ↔ M, Mix → A.

| Point | Finding | Evidence |
|---|---|---|
| Song first | **Holds as the default**, at interview level, not only tutorial level | [V] Sound On Sound 2009 (M. Senior, interview): van Buuren "Usually we start with an eight-bar main theme, with maybe a piano melody or some strings, and drums and a bass line going". [V] Magnetic 2024: Scorch Felix "I usually start ... with a melody based off a strong chord progression". [R] producer-workflow.md 4 (the MasterClass chapter order: melody, more leads, groove and bass, percussion and arranging) |
| ...but the theme is sketched over a pulse | **A precision, no change to the row.** The eight bars already have drums and bass going. The Song step may sketch over a throw-away kick and offbeat bass; Groove writes the real one | [V] SOS 2009, the same sentence |
| Groove-first is also taught | **Noted, not adopted.** A tutorial orders the work key and BPM, beat ("We'll start with the kick first"), bass, synths, vocals, risers, arrange; a forum thread is split | [V] Native Instruments blog (A. Kody, 2023-03-30). The search summary of a TranceAddict thread is unverified. Two artists against one tutorial; and Spectre's own measurement: "peaks come from the music, not the drums" (LESSONS.md session 016) |
| P after Song, P ↔ M | **Holds.** Sounds are chosen for a theme that exists, and choosing them is part of writing | [V] SOS 2009 (above); [R] reference.md B |
| A before F | **Holds.** Sections and parts are made first, then arranged | [V] SOS 2009: "I'll then give the track four, five, six different sections", after which "that's when I start arranging". [V] Magnetic 2024: "once past that stage, I can tweak the elements before then arranging". [V] NI 2023: "compose, then arrange" |
| D heavy, (X) light | **Holds.** | [R] reference.md "Arrangement", "Radio edit" (builds); PRODUCTION.md 4c (the build-up as the tension machine: Solberg). (X) light is [I]: sequenced leads on a tight grid |
| Mix late and separate | **Partly.** SOS's narration says mixing "is typically tackled as a separate stage"; Scorch Felix says "I do like to mix as I go". The rough balance each step records in the ledger carries the integrated part | [V] both |
| Strand variants | **One flagged for later:** the hypnotic and raw strands ("heads-down arrangement structures with short or almost no breakdowns"; "the most freeform") read as loop-first. No source on their workflow was found, so the row is kept and `form.break_routine` exempts `hypnotic` | [R] reference.md E (Beatportal 2023); the loop-first reading is [I] |

**Proposed row:** unchanged. Added loop-backs: Mix → P, F → A, D → F.

**How strong is this evidence?** Better than the V2 text feared for electronic genres: the order rests on a long published interview with a leading trance producer (opened), a second artist interview (opened), and one tutorial that orders the work the other way round. The order of Palette, Groove and Parts among themselves is not separately sourced; van Buuren has all three going in his first eight bars.

## Model notes

- Song and Palette are where a stronger creative model pays: the theme, and the stacks that make it sound current.
- Detail is long and numeric (builds per seam) and follows the form's table.
- Performance is small; the default model at low effort.
- The reviewer cannot hear euphoria. Its goals ask whether a lift, a withheld hook and a further second wave are named and present.

## Manifest (for `engine/genres/trance/workflow.json`, written later)

```
steps: brief, song, palette, groove, parts, form, detail, performance, mix, holistic, master
merge: song = [harmony, melody]
light: performance
skip: []
either_order: []
loops_back: palette<->song (mutual); mix->parts; mix->palette; form->parts; detail->form; master->mix
priority: [[song], [form, detail], [palette, performance], [groove], [parts], [mix]]
bass: groove
variant cut=radio: same steps; form.md and brief.md switch to the radio values
```

## Sources

- [V] M. Senior, "Producing Trance" (Armin van Buuren), Sound On Sound, August 2009: https://www.soundonsound.com/people/armin-van-buuren (opened 2026-11-30).
- [V] Magnetic Magazine (2024-10), Scorch Felix: https://magneticmag.com/2024/10/scorch-felix-shares-his-production-workflow-tips-and-insights-on-navigating-the-modern-music-scene/ (opened 2026-11-30).
- [V] A. Kody, "Trance music" tutorial, Native Instruments blog (2023-03-30): https://www.native-instruments.com/blogs/blog/trance-music (opened 2026-11-30).
- Unverified (search summaries only): TranceAddict forum threads on what to start with; MusicRadar, Ferry Corsten's top 10 tips (workflow order); the MasterClass chapter "Arranging a track".
- [R] docs/v2/producer-workflow.md 4, 6, 7; docs/V2.md 2.1, 2.2; reference.md; docs/PRODUCTION.md 4b, 4c; docs/LESSONS.md sessions 007, 013, 016.
