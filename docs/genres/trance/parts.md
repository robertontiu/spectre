# Trance: Parts

Genre config for step 7 (Parts). Read the shared doc [docs/steps/parts.md](../../steps/parts.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The accompaniment that makes the theme a record: pads, arps, plucks, gated chords, the piano or strings of the breakdown, the supporting lines of the lead stack where they play different notes (an octave double, a counter-line). Van Buuren's order is theme, then "four, five, six different sections", and only then arranging [V: Sound On Sound 2009]: the parts exist before the form.

## The parts of the genre

- **Pads:** the chart in long notes; a warm body layer and a bright or airy one. Strings, choirs and voices are the classic wash [R: reference.md "Leads, chords, plucks, gates, pads"; B, blueprint (Pad)].
- **Arps:** 16ths through each chord for 2-4 bars. Do not overuse delay on cycling arps [R: same; "Mixing and loudness"].
- **Trance gate:** sustained pads or chords chopped into a rhythmic 16th pattern; a longer release makes a smoother gate; delay and reverb suit gated parts [R: same] [S].
- **Plucks:** often themselves the transient layer of the lead.
- **Piano riffs**, with delay and reverb, are classic breakdown material.
- **The octave double and the bloom:** an octave-up copy of the ostinato fading in over 12 bars, about 2-4 dB under the main arp, made one track's arc appear [R: LESSONS.md session 016].

Everything written here stays out from under about 150 Hz; chords and supersaws are high-passed around 200 Hz [R: reference.md "What this changes for a trance session"; "Mixing and loudness"] [S].

**What crowding measured like** [R: reference.md B, "How Spectre's two trance tracks are built today"] [M]: eight sources within 10 dB of each other at 400 Hz-2 kHz in one second wave; the pad 70% masked, the bass 61%, the clap 62%. The usual fault was the opposite, though: one stem alone at 2-6 kHz, nothing below it.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| parts.general.R6 `clarity.lowmid_crowd` | 4 sources within 10 dB at 150-400 Hz (shared) | [R: PRODUCTION.md section 6] |
| parts.general.R7 `parts.voice_motion` | 2.5 semitones for pads (shared); arps and gated chords exempt | hand-tuned |

## Rules

- **parts.trance.R1** [tool] No part written here carries energy below the sub line: each is at least 12 dB down below 150 Hz. *Check:* `clarity.low_end_owner`. *Source:* [R: reference.md "What this changes for a trance session"; B (van Buuren: "Only use the sounds in the frequency ranges you want them to be active in")] [S].
- **parts.trance.R2** [tool] With the kick and bass out, the breakdown still states the chart: its pads, piano or arps pass chart fidelity on their own. *Check:* `parts.chart_fidelity` (run on the breakdown sections without `kick`, `sub`, `bass`). *Source:* [R: reference.md "Arrangement" (breakdown: pads, piano or the lead, the theme stated slowly)] [H].
- **parts.trance.R3** [guide] Keep the arrangement open: one large part can do the work of three thin ones. *Source:* [R: reference.md B, the counter-voice (Corsten)] [S].
- **parts.trance.R4** [guide] Give each added layer the one thing the first lacks: an octave, an attack, width, air. *Source:* [R: reference.md B (Native Instruments: "successful layering is all about contrast")] [S].
- **parts.trance.R5** [guide] Write the bloom: a part that fades in over 8-16 bars is a section change the drums cannot make. *Source:* [R: LESSONS.md session 016; reference.md F, Change] [S].
- **parts.trance.R6** [guide] A wet sound against a dry one keeps two layers apart even in the same range. *Source:* [R: reference.md B (Sound On Sound 2004)] [S].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: nothing under 150 Hz, a breakdown that carries the chart. Free: which parts, how many. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.low_end_owner` | shared; sub line 150 Hz; the parts written here | 12 dB down; warn | reference.md [S] | R1 |
| `parts.chart_fidelity` | shared; also run on breakdown sections alone | 95% of chord spans; error | docs/steps/parts.md | R2 |

## Sources

- [V] Sound On Sound 2009 (as in song.md). [R] reference.md "Leads, chords, plucks, gates, pads", "Mixing and loudness", B, F; docs/LESSONS.md session 016.
