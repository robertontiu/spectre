# Caroling reference: the v1 engine mapping

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

**Superseded in part.** This is the v1 table (2026-11-24/25). Since then the engine gained `brass` (horns, trumpets, trombones, bass trombone, tuba: engine/orchestra.py) and `accordion`, and v2 adds the instrument bank ([docs/v2/instrument-research.md](../../../v2/instrument-research.md)): sampled brass, pipe organ, handbells/hand chimes, tubular bells, harp, glockenspiel and sleigh bells now have third-party candidates. The current casting is in [../palette.md](../palette.md) and the [README](../README.md). The table is kept for the v1 synth names and their known weaknesses.

Carried **verbatim** from `docs/CAROLING.md` (v1, lines 457-470) on 2026-11-30, so that nothing is lost when the v1 doc is retired. Paths such as `docs/...` and `examples/...` are repository paths. Step agents do not read this file whole: the step configs cite the section they need.

---

## Engine mapping (what exists, what is weak, what is missing)
| need | engine | status |
|---|---|---|
| carolers' choir (upper voices, words or vowels) | `singer` `"source": "svs"` (female voices, and `hanami-male` for tenor and bass; docs/voice/VOICES.md), doubles and divisi on separate tracks | exists; SATB with `hanami-male` not tried yet |
| choir pad (wordless) | `choir` (sawtooth through fixed vowel formants; crude), `vox2` (wordless, LF glottal source), `pad` | weak: the `choir` pad reads synthetic; use it under the svs voices, not alone |
| tenor and bass lines | brass (missing), `organ`, `strings`, `ebass` (bass guitar as an upright stand-in); `hanami-male` (soft, covered; docs/voice/VOICES.md "Male voices") | weak |
| handbells | `bell` (FM bell: `ratio` 3.5 by default, inharmonic, church-bell-like; `ratio` 3.0 puts the strong partial at the third harmonic like a tuned handbell, `decay` 2-3 s; `"clean": true` lets each note ring out) | **weak**: no handbell model (no handbell partial set, no LV, damping, martellato or shake) |
| brass quartet, trombone choir | none (`trembita` is a natural-harmonic alphorn, monophonic; `lead`, `organ` and `supersaw` are not brass) | **missing** |
| pipe organ | `organ` (additive sine drawbars: a Hammond-like tone, no pipe chiff, no mixtures or reeds) | **weak** for a church or parlour organ |
| sleigh bells | none (`shaker`: a 4-11 kHz noise burst; `tridksnis`: a staff of jingling plates and rings, the closest) | **missing** |
| glockenspiel, celesta | `glockenspiel`, `celesta` (engine/chamber.py, measured on reference recordings; docs/MANUAL.md); `vibraphone`; `bell` with `"clean": true` rings out without the click | exist (since 2026-11-24) |
| piano, strings, acoustic guitar | `piano`, `strings`, `strings_section`, `cello`, `viola`, `violin`, `acguitar` (nylon or steel) | exist |
| harp, vocal percussion, de-esser | none | **missing** ("Granularity", engine gaps) |
| street and room | `room` fx, reverb send; no outdoor ambience textures (snow, footsteps, a door) | partial |
