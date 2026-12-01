# Psytrance: Detail

Genre config for step 9 (Detail). Read the shared doc [docs/steps/detail.md](../../steps/detail.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Heavy, and merged with Performance as one agent: it writes the `detail` and `performance` layers ([workflow.md](workflow.md)). The shared Detail doc applies whole.

## The FX vocabulary (shared by every strand)

Noise risers and filtered noise sweeps; delays whose feedback is filtered (dotted 8th, 3/16); pitch-dive zaps and lasers; reverse swells; gated pads; panned chatter; the four-beat cut before a drop [R: reference.md 2, FX vocabulary] [S]. One FX every 8 bars in the intro; crashes at 16-bar boundaries [R: reference.md 4, 3].

## Builds and the cliff

Build-ups last 8, 16 or 32 bars: risers, faster snare rolls, pitch automation and filter sweeps on kick and bass, then a short pause before the drop [V: bonedo.de Crashkurs 4]. The cliff is a cut of everything for four beats (`"exit": {"cut": {"tracks": "all", "beats": 4}}`, or `"silence"`), followed by an `impact` and a crash on the drop's first beat [R: reference.md 4]. A single bell note may ring in the gap [R: reference.md 7].

Engine: `zap` (`start`, `end`, `time`, `curve`, `fm`, `ratio`, `decay`), section `riser` and `rise` with `"fx_model": 2`, `whoosh`, a noise oscillator through an `autofilter`, `delay` returns with `lpf`, `hpf`, `pingpong`, feedback 0.4-0.5 [R: reference.md 8].

The snare roll stays within the shared limit (no noise roll faster than 16ths): the psy sources say "faster snare rolls" without a rate, so nothing overrides the owner's verdict behind detail.general.R6.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| detail.general.R4 `events.highlight_drought`, `events.drought_bars` | on: 32 and 16 bars | [R: PRODUCTION.md 4c, calibrated on session 020 v035 (59 bars without a highlight, 45 without any event)] |
| detail.general.R5 `tension.respiro_rise` | on; error at this step | [R: PRODUCTION.md 4c (a)] |

## Rules

- **detail.psytrance.R1** [tool] Every drop is preceded by its cliff: 2 to 8 beats (aim 4) in which every track is cut or a fill plays alone, approached by a rising device, with an impact or crash on the drop's first beat. *Check:* `detail.build_gap`; `events.bare_freeze`. *Source:* [R: reference.md 4] [S]; [V: bonedo.de Crashkurs 4]; a bare kick stop was flagged in session 020 v035 (PRODUCTION.md 4c).
- **detail.psytrance.R2** [tool] Freezes and stops inside the drops are quick and approached: none is bare, and none outside a cliff lasts more than 4 beats. *Check:* `events.bare_freeze`; `detail.build_gap` (`freeze_max_beats` 4: inside each drop block, a span where every written track rests, a kick missing whole beats, a section's declared `freeze` of N beats, a drop's exit cut that does not lead into another drop; a silence running into the next drop is that drop's cliff). *Source:* [R: PRODUCTION.md 4c: the owner on session 020 v035, "quick freeze moments ... could be more fast paced and with some transition"]; the 4-beat limit is hand-tuned.
- **detail.psytrance.R3** [guide] Long FX and delay tails are high-passed and ducked by the kick, so the roll stays clean under them. *Source:* [R: reference.md 3, Glue] [S, H].
- **detail.psytrance.R4** [guide] Let FX answer the leads: a zap in the lead's rest is part of the conversation; a zap on top of it is noise. *Source:* [R: reference.md 1, shared core 4].
- **detail.psytrance.R5** [guide] A device that fills a cliff (a bell, a vocal tag, a fill) is chosen once and varied; the same fill before every drop wears out by the third. *Source:* [R: docs/steps/detail.md R12; LESSONS.md session 019 v041].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: a cliff before each drop, approached stops, the shared seam and event checks. Free: the FX and where they answer. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `detail.build_gap` | per `drop`: the span before it where all tracks are cut or one fill plays; its approach; an impact or crash on beat 1. Inside the drops: every all-track rest, kick stop, declared `freeze` (beats) and exit cut, outside a cliff | 2-8 beats before a drop; freezes at most 4 beats; error | reference.md 4 [S]; limits hand-tuned | R1, R2 |
| `events.bare_freeze` | existing | none; error | PRODUCTION.md 4c, calibrated | R1, R2 |
| `scope.layer_ownership` | configured for the merged step: `detail`, `performance` | error | workflow.md | (merge) |

## Sources

- [V] bonedo.de Crashkurs 4 (as in loop.md). [R] reference.md sections 2, 3, 4, 7, 8; docs/PRODUCTION.md 4c.
