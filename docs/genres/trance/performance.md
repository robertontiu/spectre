# Trance: Performance

Genre config for step 8 (Performance). Read the shared doc [docs/steps/performance.md](../../steps/performance.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

A light step in trance: the lead is sequenced and the grid is tight, so the performance is in the sound's movement and in how each statement of the theme differs from the last. The shared doc applies; the parts of it about timing against the grid do not.

What the step writes here:
- the lead's level and filter curves per statement (the breakdown statement plain and slow, the drops open);
- glide between notes where the lead is monophonic; a delayed vibrato of about 10 cents on long notes; drift 0.3-0.5 [R: reference.md B, "How to build it in Spectre", Lead];
- the trance gate's pattern where the lead or the pad is gated, and its release (longer is smoother) [R: reference.md "Leads, chords, plucks, gates, pads"];
- accents on an ostinato (the accent pattern can be the melody: 3+3+2 against a five-note cycle) [R: LESSONS.md session 016].

There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only); reference.md "Vocals" stays as research, and a wordless `vox2` chop is an instrument.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| performance.general.R5 `performance.long_note_motion` | notes over 600 ms: 60% with motion (shared); vibrato depth about 10 cents, delayed | [R: reference.md B, Lead recipe] |
| performance.general.R6 `performance.ornament_density` | 0-10% (glides and slides only) | hand-tuned |
| performance.general.R7 `performance.loudness_span` | at least 4 LU between the lead's quietest statement (the breakdown) and its loudest (the main drop) | hand-tuned |

## Shared rules, overridden

- performance.general.R2: off. Reason: a grid-tight genre (swing 0.5, `humanize_ms` 0-1); the shared doc says grid-tight genres switch it off. performance.trance.R1 keeps the grid instead.
- performance.general.R13: off. Reason: the idiom has no ornaments beyond glide; R6 bounds them.
- performance.general.R16: off. Reason: there is no improvised solo.

## Rules

- **performance.trance.R1** [tool] The grid is kept: no timing offsets beyond 1 ms on `kick`, `bass`, `clap`, `hats`, and none beyond 5 ms on the lead. *Check:* `performance.grid_locked`. *Source:* [R: reference.md "Tempo and groove" (straight 16ths, `humanize_ms` 0-1)]; the lead's 5 ms is hand-tuned.
- **performance.trance.R2** [tool] The statements of the theme differ: between the breakdown statement and the main-drop statement at least two of octave, filter cutoff (half an octave or more), level (3 dB or more), layer count and gate differ. *Check:* `performance.statement_contrast` (new). *Source:* [R: reference.md "Ecstasy and euphoria" (the lead an octave up); "Arrangement" (the theme stated slowly, then full lead and chords)] [S, H]; thresholds hand-tuned.
- **performance.trance.R3** [guide] State the theme plainly once before decorating it; the breakdown is where the listener learns it. *Source:* [R: reference.md "Arrangement and the radio edit"].
- **performance.trance.R4** [guide] Let supporting layers bloom as the lead decays: slower attacks, longer releases. *Source:* [R: reference.md B (Native Instruments)] [S].
- **performance.trance.R5** [guide] Perform the sound: a filter that opens through a statement, a pad swell on an 8-bar attack, a 4-bar sweep. *Source:* [R: reference.md F, Change (Mixgraph guides)] [S].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the grid, a real difference between statements. Free: all curves, gates and movement. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `performance.grid_locked` | timing offsets per voice in the performance layer | at most 1 ms on kick, bass, clap, hats; 5 ms on the lead; error | reference.md "Tempo and groove" | R1 |
| `performance.statement_contrast` | per pair of theme statements (breakdown, main drop): octave, cutoff, level, sounding layers, gate | at least 2 differ; warn | hand-tuned | R2 |
| `performance.timing_feel` | off | off | docs/steps/performance.md (grid-tight genres) | performance.general.R2 |

## Sources

- [R] reference.md "Tempo and groove", "Leads, chords, plucks, gates, pads", "Vocals", B, F; docs/LESSONS.md session 016.
