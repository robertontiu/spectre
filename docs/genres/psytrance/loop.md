# Psytrance: Loop (Palette + Groove + a one-line Harmony)

Genre config for step Loop (merge). Read the shared doc [docs/steps/loop.md](../../steps/loop.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The first musical step: the kick, the bass and the percussion. "The basic framework of every psytrance track is the combination of kick and bass" [V: bonedo.de workshop 1, via producer-workflow.md]; a progressive-psy producer: "I usually start with drums and bass (which I refine later)", "followed by groove elements like percussions, crashes, and FX" [V: Waldorf Music, interview with Piet Kämpfer (Protonica)].

Read [docs/steps/loop.md](../../steps/loop.md), [palette.md](../../steps/palette.md), [groove.md](../../steps/groove.md), then the genre configs [palette.md](palette.md) (the kick, bass and percussion parts of it), [groove.md](groove.md) and [harmony.md](harmony.md).

## What this step writes here

| Layer | Content |
|---|---|
| `palette` | the kick stack, the bass (with its own sub), hats, ride, snare and clap, percussion. **Not** the leads and FX: the Melody step adds those in a second Palette pass |
| `groove` | the kick, the rolling bass (K-B-B-B) and all percussion patterns |
| `harmony` | one line: the root and the mode. **Flagged change to the V2 row** (workflow.md): the row has Loop[P+G]; the bass needs a root to play and the key is locked here by the kick's tuning |

It locks tempo and key.

## Order inside the step

1. **Kick**, short and tuned to the root.
2. **Bass**: the three 16ths after each kick, each with a fast filter envelope, the first softer.
3. **Align them roughly, not finally.** The foundation comes first, but phase alignment need not be finished at the start: detailed tuning too early costs the idea; once the track's basic idea exists, the fine-tuning "sollte ... nachgeholt werden" (should be caught up) [V: bonedo.de Crashkurs 4]. So this step sets tuning, lengths and the no-overlap; the last trim is a planned loop-back from Melody or Form.
4. **Percussion**: closed 16ths, open offbeat, snare and clap on 2 and 4, a crash at 16-bar lines.
5. **Rough balance:** kick and bass are the loudest elements; set their summed sub against the target now (rule R2).

**The loop's hook** (loop.general.R7): in this step it is the roll itself. Name its pattern (K-B-B-B on one note; galloping across octaves; an offbeat variant) and its character (filter decay, how dark). The lead conversation is added next and is what the form withholds: say so for loop.general.R9.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| loop.general.R3 loop length | 8 bars | hand-tuned inside the genre's 16-bar passages [R: reference.md 1, shared core 5] |
| loop.general.R4 `clarity.masked_share` (bass against kick) | 35%: the two never overlap, so the share should be low | hand-tuned below the shared 45%; [R: reference.md 2, Sidechain row] |

## Rules

- **loop.psytrance.R1** [tool] The loop render is 8 bars of kick, bass and percussion at the locked tempo. *Check:* `loop.render_and_balance` (8 bars); `clarity.role_empty` (core roles: kick, bass, hats). *Source:* [R: reference.md 1, shared core 1-2]; the length is hand-tuned.
- **loop.psytrance.R2** [tool] Kick and bass together sit on the target in the sub: at 40-63 Hz the loop render is within -2 to +3 dB of `psytrance_2015` (or the strand's target). *Check:* `spectrum.target_dev` (40-63 Hz, on the loop render). *Source:* [R: reference.md 6, First engine check (a kick sub plus a bass with its own sub ran about 5 dB over the target at 40-50 Hz and the master's EQ hit its -8 dB limit); LESSONS.md "When the bass carries the sub"] [M]; the window is hand-tuned.
- **loop.psytrance.R3** [guide] Kick and bass are judged as one instrument: listen to the roll, not to either sound. *Source:* [R: reference.md, short version; docs/steps/loop.md step 4].
- **loop.psytrance.R4** [guide] Do not polish the phase now. Set tuning, kick length and the bass envelope; come back for the last trim when the leads exist. *Source:* [V: bonedo.de Crashkurs 4].

## Rule room

The merge adds no room of its own; the values of the steps it merges apply to their layers, as shared (hand-tuned for the merge): Palette **Fixed 75% / free 25%** (inferred), Groove **Fixed 50% / free 50%** (inferred), the one-line Harmony **Fixed 50% / free 50%** (hand-tuned). Fixed: the 8-bar loop, the sub against the target, the checks of the merged layers. Free: the sounds and the percussion. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `loop.render_and_balance` | an 8-bar loop render; balance entries for kick, bass, hats | 8 bars; error | hand-tuned | R1 |
| `clarity.role_empty` | core roles kick, bass, hats in the loop | error | reference.md 3 | R1 |
| `spectrum.target_dev` | existing; 40-63 Hz on the loop render against the strand's target | -2 to +3 dB; error | reference.md 6 [M]; window hand-tuned | R2 |
| `scope.layer_ownership` | configured: `palette`, `groove`, `harmony` | error | workflow.md | loop.general.R2 |

## Sources

- [V] bonedo.de, Psytrance produzieren, Workshop 1 (kick, bass, percussion): https://www.bonedo.de/artikel/psytrance-produzieren-workshop-1-kick-bass-percussion/ (verified in docs/v2/producer-workflow.md); Crashkurs 4 (vocals, arrangement, mixing): https://www.bonedo.de/?p=1930567 (opened 2026-11-30).
- [V] Waldorf Music, "Piet Kämpfer: Protonica and Deep Roots in Trance": https://waldorfmusic.com/?p=207881 (opened 2026-11-30).
- [R] reference.md sections 1-3, 6; docs/LESSONS.md "When the bass carries the sub".
