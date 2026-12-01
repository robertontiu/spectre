# Contemporary jazz: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). The bass and the drums are **not** in this layer (Groove). Parts writes everything pitched above and around the cell: the piano's two hands, doublings and unisons, comping figures, pads and second lines.

## What is written here

1. **The piano's left hand against the bass.** It doubles the ostinato (in unison or an octave above), answers it in its gaps, or leaves it alone and holds a voicing. "Ostinati written for piano and bass" [R: producer-workflow.md 8, from Orco]; one pianist plays an ostinato in five with the left hand under a free right hand [V: Orco, on Vardan Ovsepian].
2. **Unisons.** The theme doubled by two instruments, or a written figure for the whole band at a section line. The unison is this idiom's ensemble sound in the way the harmonised horn line is cool jazz's [I, from the reference lists].
3. **Comping in a straight feel.** Figures made from the grouping (a chord on each group start, or on every group start but the first), or sustained voicings that leave the rhythm to the cell. Voicings: quartal stacks, clusters with a second inside, open fifths, shells and rootless voicings in swing passages [B: Levine 1995; not re-opened].
4. **A second line**: a counter-melody for a horn or the guitar, in the theme's gaps (parts.general.R11).
5. **Pads and colours** (the `groove` strand): an electric piano or a synth pad holding the mode; kept out of the piano's register.
6. **Accompaniment under a solo**: it grows with the solo's declared trajectory ([form.md](form.md) R2).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R2, low interval limits | as shared; they apply to the piano's left hand **together with the bass** (the bass is read from the groove layer) | shared, hand-tuned; the two share a register here [I] |
| parts.general.R3, chart fidelity | 90% of chord spans (shared 95%); in sections declared modal, "the chord" is the mode and no third is required over a pedal or an open fifth | sus, open-fifth and modal harmony [harmony.md]; the share is hand-tuned |
| parts.general.R4 | not applied: the bass is in Groove | V2 2.1; [workflow.md](workflow.md) |
| parts.general.R5, lead clearance | 10% as shared; declared unisons and octave doublings of the theme are exempt | shared |
| parts.general.R6 | as shared; more than 4 sources within 10 dB at 150-400 Hz is likely when the left hand doubles the bass: `warn`, and the fix is a register change (Mix → Parts) | [R: producer-workflow.md 4] |
| parts.general.R7, voice motion | at most 3 semitones per voice (shared 2.5): parallel quartal voicings move as blocks | [B: Levine 1995]; hand-tuned |
| parts.general.R9, parallels | off | parallel voicings are idiomatic [B] |

## Rules

- **parts.jazz_contemporary.R1** [tool] A part declared a doubling of the ostinato or of the theme (`doubles`) has the same pitch classes and the same onsets as its source in at least 95% of its notes, at the declared interval (unison or octaves). *Check:* `parts.doubling_exact`. *Source:* a unison that is not together reads as an error [I]; the share is hand-tuned.
- **parts.jazz_contemporary.R2** [tool] No part other than a declared doubling plays below C3 while the bass plays, except notes marked `pedal` or `answer` that fall in rests of the bass line. *Check:* `parts.low_register_clear`. *Source:* the bass and the piano's left hand share a register; "arrangement before EQ" [R: parts.general.R14; PRODUCTION.md 2]; C3 is the shared low-interval limit for intervals under a fifth; hand-tuned as a register line.
- **parts.jazz_contemporary.R3** [judge] For each comping or accompanying part the ledger states its relation to the cell (states the grouping, crosses it, or sustains), and in every section where the drums play across the meter or in broken time at least one pitched part or the bass states the grouping. *Source:* strong cues let a listener re-synchronise [V: Orco]; groove.jazz_contemporary.R5.
- **parts.jazz_contemporary.R4** [judge] Under a solo section the accompaniment changes at least once in density, register or voicing in the direction of the solo's declared trajectory, at a cycle or phrase line. A solo accompanied by one unchanged figure from its first bar to its last fails, unless the form declares the section flat. *Source:* form.jazz_contemporary.R2; parts.general.R12.
- **parts.jazz_contemporary.R5** [guide] When the left hand doubles the bass, voice the right hand high and thin; when the left hand holds a voicing, keep it above the bass's top note. *Source:* parts.general.R16; [I].
- **parts.jazz_contemporary.R6** [guide] A unison figure of one or two bars at a section line does the work a drum fill does in other genres. *Source:* [I]; detail.md.
- **parts.jazz_contemporary.R7** [guide] Lay out. A piano trio is often a duo: bass and drums under a right-hand line, or piano alone over the cell. *Source:* form.general.R14; parts.general.R15.
- **parts.jazz_contemporary.R8** [guide] In the `groove` strand a pad may hold one voicing for a whole section; give it a slow movement (a filter, a swell) and keep it mono-compatible. *Source:* palette.general.R13; mix.general.R5.

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed as bounds: a declared doubling that matches its source, nothing below C3 against the bass outside declared doublings, pedals and answers, a stated relation of each accompanying part to the cell, an accompaniment that follows the solo's trajectory. Free: every note and voicing, which parts exist, where they double. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.doubling_exact` (new) | for parts with `doubles`: share of notes whose pitch class and onset equal the source's | at least 95%; error | hand-tuned | R1 |
| `parts.low_register_clear` (new) | notes below C3 in parts that are not declared doublings, sounding while the bass sounds, not marked `pedal` or `answer` | none; warn | hand-tuned | R2 |
| `parts.low_interval_limit` | as shared, with the groove layer's bass included | warn | shared | parts.general.R2 |
| `parts.chart_fidelity` | as configured above | 90% of spans; error | hand-tuned | parts.general.R3 |
| `parts.voice_motion` | sustained harmony parts | at most 3 semitones; warn | hand-tuned | parts.general.R7 |
| `parts.range`, `parts.lead_clearance`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`, `parts.vocal_window` | as shared | shared | shared | parts.general |
| `bass.follows_chart`, `parts.parallels` | | not applied here; off | config above | parts.general.R4, R9 |

## Sources

[V] Orco 2025 (URL in [workflow.md](workflow.md)). [B] Levine, *The Jazz Theory Book* (1995). [R] docs/v2/producer-workflow.md 4, 8; docs/PRODUCTION.md 2; docs/steps/parts.md.
