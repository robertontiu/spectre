# Psytrance: Palette

Genre config for step 2 (Palette). Read the shared doc [docs/steps/palette.md](../../steps/palette.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The `palette` layer is written in **two passes by two steps**: the Loop step writes the kick, bass and percussion; the Melody step adds the leads, acid, FX and atmospheres. The second pass may not change what the first locked (the kick's note and length, the bass and its envelope).

All sound-design roles are Spectre's own synthesis ([README.md](README.md) "Instrument roles").

## Layer roles and EQ map

| Role | Sources | Supplies | High-pass | Cut / control | Owns | Source / cross-check |
|---|---|---|---|---|---|---|
| kick | `kicksub` + `kickpunch` + `kickclick` stack, `length` 0.18-0.22 s at 140-148 bpm | the beat's sub (45-70 Hz) for one 8th at most, the click | 20-30 | 200-600 Hz just after the transient | 45-80, 2-5 k | bonedo.de 1 (length, dip); the trance map (cut 200-500) |
| bass | `trancebass` played as notes (KBBB, a 16th each), **its own sub on** (`sub` 0.8-0.9) | the sub and body between the kicks, the "rolling" grit at 0.7-2 kHz | 18-30 (a phase trim, not a cut) | 250-400 | 40-120, 0.7-2 k | bonedo.de 1 (a saw through a fast low-pass; 18 Hz low cut to align with the kick's tail); trance's 90-150 Hz high-pass does **not** apply: in psy there is no separate sub [S] |
| lead, acid | `acid`, `fmgrowl` (FM), `polysynth`, `supersaw` model 2 in breakdowns | mid bite, the conversation | 150-250 | 250-400 | 1-4 k | bonedo.de 4: remove unnecessary low end from every sound beside kick and bass; trance map |
| fx | `zap`, section `riser` and `rise`, `whoosh`, filtered noise (`polysynth` noise osc with an `autofilter`), delay throws | movement and stereo | 150-300 | | 2-12 k | [H] from the workshop's rule |
| pad, atmosphere | `supersaw` model 2, `polysynth`, gated | width, the breakdown's air | as trance (about 210) | 316 | | trance map |
| hats, ride, perc | `metalhat` closed 16ths, open offbeat; `ride909`; snare and clap on 2 and 4 (909 snare + clap + a stereo snare) | the top, the swing of the 16ths | 300-500 | | 6-16 k | bonedo.de 1 (snare layering, open hat between the kicks, crashes at 16-bar boundaries) |

[R: reference.md 3] [S where a source is named, else H]. In psy there is **no separate sub**: the bass carries it between the kicks, so the bass is not high-passed at 90-150 Hz as a trance rolling bass is [R: LESSONS.md "When the bass carries the sub"].

## By strand

| Strand | Kick | Bass | Leads |
|---|---|---|---|
| `default` | short, tuned to the root, hard click | rolling K-B-B-B, one note per beat | acid squelch, FM sweeps, gated and filtered stabs, a supersaw theme in the breakdown |
| `fullon` | the same | "plays on various notes across a few octaves", galloping | as default |
| `progressive` | softer click, rounder | K-B-B-B on one or two notes, darker filter, longer releases; an offbeat bass is a variant | fewer: plucks, filtered stabs, evolving loops |
| `night` | harder | fast, darker, more distorted | twisted FX, lasers, synthetic chatter |
| `hitech` | very short and clicky | 1/16 or 1/32 rolls, octave jumps | fast arpeggios and FX |

[R: reference.md 2] [S].

## Engine instruments by role (the pool: `engine/genres/psytrance/pool.json`)

kick: `kicksub` (`note` = the root, `length` 0.18-0.22, `tail` 0.03-0.04, `punch` 14-16) + `kickpunch` + `kickclick` · bass: `trancebass` played as notes, `fdecay` 0.04-0.05, `decay` 0.08-0.1, `sustain_level` 0, `release` 0.015, `sub` 0.8-0.9 (recipe: examples/psytrance-test.json) · leads: `acid`, `fmgrowl`, `polysynth`, `supersaw` model 2 in breakdowns · FX: `zap`, section `riser` and `rise`, `whoosh`, filtered noise, delay throws · hats, percussion: `metalhat`, `ride909`, a 909 snare with clap and a stereo snare · seasoning: `sleighbells`, `celesta`, `glockenspiel`, `bell`. Modern psy filters are 6 and 12 dB; `trancebass` is 2-pole [R: reference.md 8, 9] [S: Gearspace]. Deferred in v1 and still open: a dedicated psy kick model, a 1/32 roll bass for hi-tech.

## Characteristic imperfection, and what is wrong

**Characteristic imperfection vs wrong** [S, H]: grid-tight timing is right (no swing, `humanize_ms` 0 on kick and bass, 1 on hats); detuned and drifting synths are right. Wrong: a kick that rings into the bass (a boomy low end that pumps), a bass that sustains (it turns into trance's offbeat or a techno rumble), a swung groove (house), an EDM-style supersaw drop with no rolling bass.

## Nearest wrong sounds (for palette.general.R10)

A long 909 kick with a rumble (techno); a 138 offbeat bass with sidechained supersaws (uplifting trance); a big-room build with a snare roll to a one-note drop (EDM festival); Indian scales and a 1990s 909 (Goa revival); horror samples and a 150+ bpm grind (dark or forest); a bass that sustains; a swung groove; an EDM-style supersaw drop with no rolling bass [R: reference.md 3] [S, H].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| palette.general.R2 role vocabulary | `kick`, `bass`, `lead` (acid, FM, stab), `fx`, `pad` (atmosphere), `hats`, `perc`, `clap` / `snare`, `vocal`, `return` | [R: reference.md 3 (engine/eqmaps.json `psytrance`)] |
| palette.general.R3 core roles | after the Loop step: `kick`, `bass`, `hats`; after the Melody step also `lead` | [R: reference.md 1, shared core 2, 4]; the list is hand-tuned |
| palette.general.R5 sub line | 150 Hz; low-end roles are `kick` and `bass` (there is no `sub` role); leads are high-passed 150-250 Hz, FX 150-300 Hz | [R: reference.md 3 (bonedo.de 4: remove unnecessary low end from every sound beside kick and bass)] [S] |

## Rules

- **palette.psytrance.R1** [tool] The kick is tuned to the root with its fundamental at 45-60 Hz, and it is no longer than an 8th note: its low band has fallen 20 dB before the next 8th. *Check:* `palette.kick_tuning`; `palette.kick_length` (new). *Source:* [R: reference.md 1, shared core 3 (bonedo.de 1: "no longer than an eighth note"); 3 (`length` 0.18-0.22 s at 140-148 bpm)] [S]; the 20 dB criterion is hand-tuned.
- **palette.psytrance.R2** [tool] The bass carries its own sub and nothing else does: no track has the role `sub`, the bass is not high-passed above 30 Hz, and every other non-kick layer is at least 12 dB down below 150 Hz. *Check:* `palette.sub_sources` (0 `sub` tracks; the `bass` owns 40-120 Hz); `clarity.low_end_owner`. *Source:* [R: reference.md 3, bass row ("an 18 Hz low cut ... trance's 90-150 Hz high-pass does not apply"); LESSONS.md "When the bass carries the sub"] [S].
- **palette.psytrance.R3** [tool] The bass does not sustain: each note is a 16th whose level has fallen at least 20 dB by the next kick's onset. *Check:* `palette.bass_decay` (new). *Source:* [R: reference.md 2, Bass envelope (filter open at the onset and closed within milliseconds); 3, "wrong: a bass that sustains (it turns into trance's offbeat or a techno rumble)"] [S]; 20 dB is hand-tuned.
- **palette.psytrance.R4** [tool] The top end is hats, acid and FX, not boosted noise: the phone check passes against the strand's target. *Check:* `phone.top_end`. *Source:* [R: reference.md 3, Low end and top end facts].
- **palette.psytrance.R5** [judge] Kick, bass and leads match the brief's strand in the table "By strand", or the ledger names the departure and its reason. *Source:* [R: reference.md 2] [S].
- **palette.psytrance.R6** [guide] Dip the kick at 200-600 Hz just after the transient; give the bass a low cut near 18 Hz to align it with the kick's tail. *Source:* [R: reference.md 1, shared core 3; 3 (bonedo.de 1)] [S].
- **palette.psytrance.R7** [guide] Detuned and drifting synths are right; the grid is tight. Put the life in the sounds. *Source:* [R: reference.md 3, Characteristic imperfection].
- **palette.psytrance.R8** [guide] Give synths room by shortening their decay tails before reaching for EQ; each element takes a fixed role. *Source:* [V: bonedo.de Crashkurs 4 ("jedes Element eine feste Rolle übernimmt")].
- **palette.psytrance.R9** [guide] Seasoning sounds (sleigh bells, celesta, glockenspiel, a bell) read as percussion or sparkle first: high-passed, low in level, in two or three places. *Source:* [R: reference.md 7, Sounds] [H].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the short tuned kick, the gated bass with its own sub, the low end reserved for the two. Free: the leads, the FX, all modulation. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Locked by the Loop step: the kick's note and length; the bass sound and its envelope. The Melody step's second pass adds its own locks (the lead voices) and may not alter those.

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `palette.kick_tuning` | kick body fundamental in Hz and as a pitch class against the root | 45-60 Hz; the root; error | reference.md 3 [S] | R1; harmony.psytrance.R2 |
| `palette.kick_length` | time for the kick stem's band under 150 Hz to fall 20 dB, against an 8th note at the locked tempo | at most one 8th; error | reference.md 1 [S]; 20 dB hand-tuned | R1 |
| `palette.sub_sources` | tracks with role `sub`; high-pass of the `bass` | 0; at most 30 Hz; error | reference.md 3 [S] | R2 |
| `clarity.low_end_owner` | shared; sub line 150 Hz; low-end roles `kick`, `bass` | 12 dB down; warn | reference.md 3 [S]; 12 dB hand-tuned | R2 |
| `palette.bass_decay` | bass stem level at each kick onset against the bass's own peak in the preceding beat | at least 20 dB down; error | reference.md 2, 3 [S]; value hand-tuned | R3 |
| `phone.top_end` | existing; against the strand's target | existing thresholds | MANUAL.md | R4 |

## Sources

- [V] bonedo.de Crashkurs 4 (as in loop.md). [R] reference.md sections 2, 3, 7, 8, 9; docs/LESSONS.md "When the bass carries the sub"; docs/v2/instrument-research.md section 3 (psytrance).
