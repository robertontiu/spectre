# Techno: Harmony

Genre config for step 3 (Harmony). Read the shared doc [docs/steps/harmony.md](../../steps/harmony.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Minimal, and written inside the Loop step. The `harmony` layer is one line: a root and a mode (minor, or modal: Phrygian, Dorian, Aeolian), held for every section. Techno's hook is "a sound, not a tune", and its harmony is a root the kick is tuned to [R: reference.md "The shared core" 2, 4] [S].

Two strands carry more: `dub` (one chord, stated as a stab through delay and reverb) and `melodic` (a progression under arps and plucks). There the shared Harmony doc applies in full.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| harmony.general.R4 `harmony.rhythm` | 0 changes per bar; at most one change per 4 bars in `melodic` | hand-tuned from reference.md "Strands" [S] |
| harmony.general.R5 phrase unit | 8 bars | [R: reference.md "Configuration" Form (an 8-bar loop)] [S] |
| harmony.general.R6 `melody.chord_fit` | allowed tones: every tone of the declared mode; 70% | hand-tuned |

## Shared rules, overridden

- harmony.general.R9: off, except in strand `melodic`. Reason: a one-root chart has its home by definition; harmony.techno.R1 replaces it.
- harmony.general.R10: off, except in strand `melodic`. Reason: a loop has no cadences; phrase ends are marked by the groove (groove.general.R13).

## Rules

- **harmony.techno.R1** [tool] The chart declares one root and one mode for the whole track (a drone or `N.C.` entry per section form is enough). A progression appears only in the `melodic` strand. *Check:* `harmony.chart_complete`; `harmony.rhythm` (0 changes per bar). *Source:* [R: reference.md "The shared core" 4; "Sound design", Acid (minor), Stabs] [S].
- **harmony.techno.R2** [tool] The root is the kick's note: the chart's root pitch class equals the pitch class the kick body is tuned to, in every section. If pitched parts are transposed, the kick and the sub move with them. *Check:* `palette.kick_tuning` (run per section). *Source:* [R: reference.md "Sound design", The kick (tuned to the key); PRODUCTION.md 4b, recalibration 2026-11-27: owner on session 019 v041, "the transition at 4:16 feels forced and unnatural" (every pitched part a semitone up against a kick on A)] [S, owner verdict].
- **harmony.techno.R3** [guide] Movement comes from the sound and the bass rhythm, not from changes. If the track needs a turn, change the mode's colour note in the hook before changing the root. *Source:* [R: docs/steps/harmony.md R18; reference.md "The shared core" 3].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: one root, one mode, the kick on the root. Free: which mode; a turn of colour. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chart_complete` | shared; a drone entry per section form passes | error | V2 2.1 | R1 |
| `harmony.rhythm` | changes per bar | 0 (`melodic`: at most 1 per 4 bars); error | hand-tuned | R1 |
| `palette.kick_tuning` | see palette.md; here per section, against the section's root | error | PRODUCTION.md 4b | R2 |

## Sources

- [R] reference.md "The shared core", "Sound design"; docs/PRODUCTION.md 4b.
