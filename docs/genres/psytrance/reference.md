# Psytrance: reference (the v1 research, carried whole)

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

This file is the body of the v1 genre brief `docs/PSYTRANCE.md` (researched 2026-11-26 for the first psytrance session), **copied unchanged** on 2026-11-30 so that nothing sourced or measured is lost in the move to v2. The step configs in this folder distil it into rules and cite its sections by title ("reference.md, 'Catalogue measurements'"). A step agent reads its step config; it opens the sections of this file that the config names. Nobody has to read it whole.

Two edits were made to the copy, and no others: the owner's first name is replaced by "the owner" where it occurred (AGENTS.md rule 4), and relative links are re-pointed from this folder.

Superseded by v2 (marked in the step configs, not edited here):
- "Read with docs/TRANCE.md (the parent genre ...)": there is no parent in v2. What was shared is copied at the end of this file ("Seeded from trance").
- Section 5, "Voice": a voice as an instrument was open to every track; under V2 section 9 it is used only when the prompt asks ([README.md](README.md) "Lead mode").
- Section 7, "Seasoning a club track with Christmas cues", is the worked example of one v1 brief (session 020); it is not a default.
- Section 8, "Engine mapping", describes the v1 engine. The v2 instrument pool is in [README.md](README.md).
- `engine/eqmaps.json` "psytrance" inherits the trance map: the JSON pass must make it a full copy (flat genres).

Labels inside this file are v1's: **[M]** measured, **[S]** a named source, **[H]** hand-tuned (and **[P]** the producer's map, where used). Paths such as `docs/PRODUCTION.md` are relative to the repository root. Mentions of other v1 genre briefs are provenance of a number, not inheritance: this genre is a flat peer (V2 2.3).

---

Researched 2026-11-26 for the first psytrance session. Read with docs/TRANCE.md (the parent genre: its "Modern trance production" sections A-J hold the layering, glue and mastering practice psy shares) and docs/PRODUCTION.md section 5 (the checklist this brief follows). Labels: **[M]** measured (by Spectre or a cited measurement), **[S]** sourced (producer, engineer or reference text), **[H]** hand-tuned or derived here, to be checked by ear.

**The short version for a producer.** Psytrance is a kick and a bass. Every other sound is a voice in a conversation above them. The kick is short (no longer than an 8th) and tuned; the bass plays the three 16ths after it (K-B-B-B), each note a 16th with a fast filter envelope, the first one softer so the line rolls. The two never overlap, so the kick needs no sidechain to make room for the bass. The track is 7-9 minutes of 16-bar blocks with two or three drops and one big breakdown about two-thirds of the way in. Each drop comes after a build and a four-beat silence: that silence is the "cliff". There is no singer: a sampled line, or a wordless voice gated in rhythm, is enough.

## 1. Dimensions and where the boundaries are

Psytrance varies along **strand** (the axis the scene itself names: Beatport's Psy-Trance sub-genres Full-On, Progressive Psy, Psychedelic, Dark & Forest and Goa Trance) and along **time**. Region (Goa, Israel, the UK, Germany and Hamburg, Scandinavia, Finland, Brazil, Russia) mostly shows up as strands (Nitzhonot from Israel, Suomi from Finland, offbeat from Hamburg, forest from Scandinavia), so it is folded into them.

**Time, as history.** The boundaries below follow changes the sources name, not round dates.
- **Goa trance, about 1990-1997** [S]: psychedelic, Indian-flavoured melodies over a 4/4 kick; parties spread abroad from 1993, a commercial scene from 1994; "1994-1997 the golden age" (Wikipedia, flagged there as needing attribution). Tempo 135-150, oriental and mythological themes (Astral Projection, Hallucinogen, Man With No Name; psytranceguide.com). History only: a modern brief does not aim here.
- **The 2000s, full-on's golden age (about 2004-2009)** [S: psytranceguide.com]: positive, melodic, playful full-on at 140-148 with basslines that move across octaves (Astrix, Electro Sun, System Nipel); dark psy took shape after 2003 in Germany and Russia (Wikipedia); progressive psy took shape in Europe in the mid-2000s, slower and minimal (psytranceguide.com). Also history for this brief, though full-on is still made.
- **The modern era, 2015-2026** [M, S]: Mixgraph measured 13,035 psytrance tracks: median **142 bpm**, middle half 138-145, 10th-90th percentile 135-148. The yearly median is "remarkably stable", from 138 (2008) to 144 (2024). The festival psy of the main stages (Vini Vici, Astrix, Ace Ventura) sits at 138-145 and blends progressive and full-on, which psytranceguide.com calls "Psytrance (Classic/140)". The open catalogue's tonal data stops in 2021. No measurement shows a tonal change inside the modern era, so the era is one target here (`psytrance_2015`; 2022-2026 extrapolated).

**Shared core** (every modern strand; stop if a choice breaks one of these):
1. 4/4, a kick on every beat, straight 16ths, no swing (machine-tight is the style) [S: bonedo.de 1].
2. Kick and bass interlock: the bass fills the 16ths the kick leaves (rolling KBBB, or offbeat, or triplet in tribal psy) [S: bonedo.de 1; psytranceguide.com].
3. A short kick: "no longer than an eighth note", a sine with a fast pitch drop, with its 200-600 Hz dipped just after the transient [S: bonedo.de 1].
4. Leads, acid lines and FX are sound design that answer each other. Psy has no verse and chorus; the theme lives in the breakdown [S: bonedo.de 2-4].
5. 16- or 32-bar passages; something enters or leaves every 4-8 bars [S: bonedo.de; Wikipedia: "new layers every four to eight bars"].
6. Samples, not singers: "sampled quotes with a clear message", pitched or modulated, and long atmospheric voices behind a rhythmic gate [S: bonedo.de 4].
7. Long DJ tracks: 7-9 minutes [S: bonedo.de 4]; Wikipedia gives 6-10.

## 2. The modern strands

Each element is marked **shared** or **varies**. Tempi are from psytranceguide.com and Wikipedia [S] unless marked [M].

| | **Festival psy and full-on** (default) | **Progressive psy** | **Night full-on / twilight** | **Hi-tech** (on request) |
|---|---|---|---|---|
| Tempo | 138-145 festival [M: Mixgraph middle half 138-145]; full-on 140-148 | 134-140 (guide 130-140); groove over speed | 145-150 | 170-200 |
| Kick | short, tuned to the root, hard click; ends before the bass's first 16th **(shared)** | the same, softer click, rounder | the same, harder | very short and clicky (the speed leaves no room) |
| Bass | rolling KBBB, one note per beat in festival psy; full-on "plays on various notes across a few octaves", galloping | rolling KBBB on one or two notes, darker filter, longer releases; offbeat bass (a single note between kicks, Hamburg school) is a variant | fast, KBBB, darker and more distorted | 1/16 or 1/32 rolls, octave jumps |
| Bass envelope | a 16th per note, filter open at the onset and closed within milliseconds, first note after the kick quieter (NI forum: velocity 80 against 100) **(shared)** [S: bonedo.de 1] | | | |
| Sidechain | none needed for the bass when the notes do not overlap the kick; a light, fast duck on the sub only if they do (Computer Music; Gearspace) [S]; pads and long FX are ducked | same | same | same |
| Leads | acid squelch (303 lines with accents and slides), FM "psychedelic" sweeps, gated and filtered stabs, a big supersaw theme in the breakdown of festival tracks | fewer leads: plucks, filtered stabs, evolving loops; the groove is the hook | twisted FX, lasers, synthetic chatter, less melody | fast arpeggios and FX, "upbeat, sometimes silly" |
| FX vocabulary **(shared)** | noise risers and filtered noise sweeps; delays whose feedback is filtered (dotted 8th, 3/16); pitch-dive zaps and lasers; reverse swells; gated pads; panned chatter; the four-beat cut before a drop | | | |
| Form | DJ intro, 2-3 drops, the big breakdown about two-thirds in (up to 64 bars) with a theme, builds of 8/16/32 bars, a 4-beat cliff before each drop [S: bonedo.de 4] | longer evolutions, smaller breaks, the drop as a return of the bass more than an explosion | short breaks (forest: "few breakdowns") | short sections |
| Length | 7-9 min [S] | 7-9 min, often longer intros | 7-9 min | 6-8 min [H] |
| Voice | film-style spoken lines; gated wordless voices; tribal chants in tribal psy | a few spoken words, processed | robotic, alien | silly samples |
| Master | `--strand fullon` or default | `--strand progressive` | `--strand night` | `--strand hitech` (not measured) |

**Neighbours that are not this brief** (the nearest wrong strands): dark psy (140-155; cold, spooky FX, horror-film samples: Wikipedia, psytranceguide.com) and forest (150-160, nature ambience and swarming FX, few breakdowns); psy-techno (125-137); psychill (90-120); Goa (the 1990s sound: Indian scales, a 909, long acid lines).

## 3. Layer roles and EQ map

From the producer sources where they exist [S]; the trance map (docs/TRANCE.md B) holds for the shared upper roles. `engine/eqmaps.json` "psytrance" inherits it and overrides the bass, the lead and fx. Leave `"eq"` on the stems unset or `"auto"` (as trance does).

| Role | Sources | Supplies | High-pass | Cut / control | Owns | Source / cross-check |
|---|---|---|---|---|---|---|
| kick | `kicksub` + `kickpunch` + `kickclick` stack, `length` 0.18-0.22 s at 140-148 bpm | the beat's sub (45-70 Hz) for one 8th at most, the click | 20-30 | 200-600 Hz just after the transient | 45-80, 2-5 k | bonedo.de 1 (length, dip); the trance map (cut 200-500) |
| bass | `trancebass` played as notes (KBBB, a 16th each), **its own sub on** (`sub` 0.8-0.9) | the sub and body between the kicks, the "rolling" grit at 0.7-2 kHz | 18-30 (a phase trim, not a cut) | 250-400 | 40-120, 0.7-2 k | bonedo.de 1 (a saw through a fast low-pass; 18 Hz low cut to align with the kick's tail); trance's 90-150 Hz high-pass does **not** apply: in psy there is no separate sub [S] |
| lead, acid | `acid`, `fmgrowl` (FM), `polysynth`, `supersaw` model 2 in breakdowns | mid bite, the conversation | 150-250 | 250-400 | 1-4 k | bonedo.de 4: remove unnecessary low end from every sound beside kick and bass; trance map |
| fx | `zap`, section `riser` and `rise`, `whoosh`, filtered noise (`polysynth` noise osc with an `autofilter`), delay throws | movement and stereo | 150-300 | | 2-12 k | [H] from the workshop's rule |
| pad, atmosphere | `supersaw` model 2, `polysynth`, gated | width, the breakdown's air | as trance (about 210) | 316 | | trance map |
| hats, ride, perc | `metalhat` closed 16ths, open offbeat; `ride909`; snare and clap on 2 and 4 (909 snare + clap + a stereo snare) | the top, the swing of the 16ths | 300-500 | | 6-16 k | bonedo.de 1 (snare layering, open hat between the kicks, crashes at 16-bar boundaries) |

**Glue** [S, H]: drums on a bus with a clipper (as trance); kick and bass are the loudest elements and stay mono below about 120 Hz; check the mix in mono now and then and with a correlation meter, and lower the side of a sound where the trouble comes from (bonedo.de 4). Long sends (reverb, delay) are high-passed and ducked by the kick.

**Low end and top end facts** [M, S]: kick fundamental 45-60 Hz tuned to the root (F#1 46.2, G1 49.0, A1 55.0 Hz; psy keys commonly sit there [H]); the bass's fundamental is the same root an octave or two above, its sub between the kicks. The catalogue measures psytrance with **+3.5 to +5 dB more at 40-125 Hz than trance** (both 2015-2021) and the same top (section 6); the top is hats, acid and FX, not boosted noise.

**Characteristic imperfection vs wrong** [S, H]: grid-tight timing is right (no swing, `humanize_ms` 0 on kick and bass, 1 on hats); detuned and drifting synths are right. Wrong: a kick that rings into the bass (a boomy low end that pumps), a bass that sustains (it turns into trance's offbeat or a techno rumble), a swung groove (house), an EDM-style supersaw drop with no rolling bass.

**Nearest wrong sounds:** a long 909 kick with a rumble (techno); a 138 offbeat bass with sidechained supersaws (uplifting trance); a big-room build with a snare roll to a one-note drop (EDM festival); Indian scales and a 1990s 909 (Goa revival); horror samples, a 150+ bpm grind (dark/forest).

## 4. Arrangement: the build and the cliff

From bonedo.de workshop 4 [S] and the 28-track arrangement study reported on r/psytranceproduction ("at a macro level, 8-32 bar sections, not a lot of variation") [S]; the bar counts per section are [H] within those sources' ranges.

A festival or full-on extended mix at 143-145 bpm (16 bars ≈ 26.5 s):

| Section | Bars | What happens |
|---|---|---|
| DJ intro | 32 | kick alone 16, then kick + bass; hats join; one FX every 8 bars |
| Drive 1 | 32-48 | the acid or lead conversation enters in 8-bar answers; a filter opens across the section |
| Break 1 | 8-16 | kick and bass rest (bonedo: simple breaks of at most 16 bars); an atmosphere, a spoken line |
| Build 1 | 8-16 | snare or noise rise, filter up, then **4 beats of silence or a fill** |
| Drop 1 | 32-48 | in 16-bar blocks; a 4-beat gap between blocks re-arms the energy |
| The big breakdown | 32-64 (about two-thirds in) | the theme, pads, the most melody of the track; no kick |
| Build 2 | 16-32 | the longest build: riser, pitched `rise`, snare roll, the theme's last bars filtered up; **the cliff: 4 beats of silence** |
| Main drop | 32-64 | everything; the lead answers the theme; a second 4-beat gap halfway |
| DJ outro | 32 | elements leave until kick and bass remain (bonedo: "only kick and bass") |

Total about 7:30-8:30. Two or three drops [S]. The cliff is a cut of everything (`"exit": {"cut": {"tracks": "all", "beats": 4}}`, or `"silence"`), followed by an `impact` and a crash on the drop's first beat.

## 5. Voice

*Voice work was dropped on 2026-12-01: this section is research history, not an instruction (instrumentals only).*

Psy uses samples, not singers [S: bonedo.de 4; docs/TRANCE.md "Vocals"]. Spectre does not sample films or other recordings, and sung words come only from the owner-approved svs voices (MANUAL `singer`). So a psy track here uses the voice as an instrument: a short spoken-style phrase (few syllables, low in the register, monotone) by an svs voice, pitched down or through `vocoder`, `comb` or a gate; or `vox2` and wordless svs vowels behind a rhythmic gate (`"gate"` fx) in the breakdown. Write original words; one line, repeated, works ("all hands", "go"). Do not imitate a film quote.

## 6. Mastering by strand

**What was measured** [M] (2026-11-26, `tools/refcurve.py catalogue`, MusicBrainz + AcousticBrainz, method as docs/TRANCE.md C and J; identifiers in data/catalogue_references.json):
- **`psytrance_2015`**: tags psytrance, psychedelic trance, psy-trance, full on, progressive psytrance; first release 2015-2021; **458 tracks**, 57% lossless; fit residual mean 0.17 dB. Whole-track loudness (from ReplayGain) **-11.6 LUFS** (middle half -12.8 to -10.2).
- **`psytrance_prog`**: by artist (Neelix, Ticon, Liquid Soul, Interactive Noise, Ace Ventura, Zen Mechanics, Captain Hook), 165 tracks 2000-2021, 60% lossless: **-12.1** (-12.9 to -11.1); against `psytrance_2015` +1 to +2 dB at 63-250 Hz and +1 to +1.5 dB at 6-12.5 kHz.
- *Full-on set, not kept as a target*: by artist (Bliss, Infected Mushroom, Ajja, Astrix, Tristan, Sonic Species, Electro Sun, Vini Vici...), 219 tracks 1996-2021, 39% lossless, about 3% unrelated matches from an ambiguous name: -11.9 (-13.4 to -10.8); its curve reads within **1.5 dB (mean 0.3)** of `psytrance_2015`, so full-on uses that target.
- Against `trance_2015`: psytrance is +3.5 to +5 dB at 40-125 Hz, +1 dB at 160-250 Hz, and within 1 dB from 400 Hz up.
- *The loud section*: Mixgraph's store previews (120 s, BS.1770, measured 2026-08-11): **Psy-Trance -7.9 LUFS** (-8.6 to -7.2; LRA 4.9) [M: docs/TRANCE.md J]. Whole tracks sit 4 dB lower than the previews because of long intros and outros and quiet breakdowns; both numbers are true of what they measure.
- No psy-specific true-peak, width or PLR data exist; the club practice of docs/TRANCE.md J applies (clipper before the limiter, mono under about 120 Hz, DJ playback with nothing normalised).

| Strand | `--strand` | Target | `lufs` (integrated) | Aim for the loudest 2 min | Why |
|---|---|---|---|---|---|
| Festival psy and full-on | (default) or `fullon` | `psytrance_2015` | **-8.5** [H] | about -8 (Psy-Trance previews -7.9) | measured target; level a choice near the previews |
| Progressive psy | `progressive` | `psytrance_prog` | **-9.5** [H] | -9 to -8.5 | quieter whole tracks (-12.1); no preview figure; Progressive House previews -10.1 is the nearest |
| Night full-on / twilight | `night` | `psytrance_2015` | -8.5 [H] | about -8 | no separate data |
| Hi-tech | `hitech` | `psytrance_2015` | -8.5 [H] | about -8 | not measured |

True peak -1 dBTP everywhere (streaming-safe; club masters often go over 0, docs/TRANCE.md J). `max_low_boost_db` 2: let the mix bring the low end, not the master's EQ.

**First engine check** (examples/psytrance-test.json, 33 s, 145 bpm, `master --genre psytrance`): -8.6 LUFS, TP -1.03 dBTP, PLR 7.6, LRA 5.1, short-term max -7.1. The master's EQ hit its limit cutting 40-50 Hz (-8 dB): the test's kick sub (F#1, drive 0.25) plus a bass with its own sub ran about 5 dB over the target there. **In a track, set the kick and bass sub levels against the target with `listen --clarity` before mastering**, not by the master's EQ.

## 7. Seasoning a club track with Christmas cues (no kitsch)

For a track whose feeling is drive and determination with a hint of the season (an end-of-year celebration). The season is a seasoning: if a listener's first word is "Christmas", it has gone too far; the right reaction is "is that... sleigh bells?" in the breakdown.

**Sounds** (engine):
- **Sleigh bells**: `sleighbells` (new, engine/psy.py; section 8): short damped shakes on the offbeat 8ths or on 16ths at -12 to -16 dB under the hats, high-passed at about 3 kHz, panned off centre. They sit in the hats' region (the CAROLING map: high-pass 1-2 kHz, own 5-8 kHz) and read there as percussion first. Use them in the breakdown and the build; in a drop, give them at most one 16-bar block.
- **Celesta and glockenspiel**: `celesta` and `glockenspiel` (measured, engine/chamber.py): bell colour for a theme, an octave or two above the lead, with long reverb and a dotted-8th delay. The celesta is softer; the glockenspiel cuts through a full mix.
- **Bells**: `bell` with `"clean": true`, a tubular or handbell tone for one struck note on a downbeat after the cliff.

**A carol quote** (public domain only; docs/genres/caroling/melody.md "The public-domain list"). Quote 4-8 notes, never a whole verse; recast the rhythm to the 16th grid; harmonise it yourself (later arrangements are not public domain).
- **The First Nowell** (traditional, printed by Sandys 1833): **verified** in docs/genres/caroling/melody.md (two independent scores plus a machine-readable check; `examples/caroling/check/melodies.py`). Its falling-then-rising opening ("The first No-well") is a clean 6-8 note motif.
- **It Came Upon the Midnight Clear** (CAROL, R. S. Willis 1850): **verified** there too; a 6/8 tune, so needs re-barring to 4/4.
- Candidates **not yet verified** (the CAROLING rule: two independent scores and an engine check before quoting): *God Rest Ye Merry, Gentlemen* (traditional, Sandys 1833; its minor key suits psy best), *Jingle Bells* (Pierpont 1857; the familiar chorus is a later variant, recorded by 1898, still before 1929), *Carol of the Bells* (Leontovych's melody, before 1916; its four-note ostinato is close to a psy riff, but Wilhousky's English words of 1936 are protected, so melody only, and verify the edition). Do **not** use *We Wish You a Merry Christmas* (its familiar tune is first documented in a 1935 arrangement) or anything from the 1930s on.

**Where it sits in a psy arrangement:**
1. **The big breakdown**: the place for the quote. The glockenspiel or celesta states 4-8 notes of the carol slowly over a pad. Then the lead (acid or a supersaw) takes the same notes as the build's riff, an octave down and in the track's minor key, so the carol becomes the drive.
2. **The intro**: a sleigh-bell shake on the downbeat of bar 17 or 33 as the bass enters; one, not a loop.
3. **The main drop**: the hook doubled an octave up by the glockenspiel for one 16-bar block, at -10 to -14 dB. It should be felt as sparkle, not heard as a tune.
4. **The cliff**: a single `bell` or `glockenspiel` note in the four-beat silence, ringing into the drop's impact.

**Nearest wrong feelings:** a novelty Christmas remix (a famous carol over a beat, sleigh bells on every 16th, "ho ho ho"); office-party cheese (major-key bounce, jingles as the hook); generic festival EDM (a big-room snare build to a one-note drop with a carol topline); dark forest psy (the season turned eerie: detuned music boxes and horror bells). Keep the key minor (or modal: Dorian, Phrygian), keep the bass rolling, and let the season appear in two or three places.

## 8. Engine mapping

Everything a modern psy track needs exists. New in this research: `sleighbells` and `zap` (engine/psy.py; docs/MANUAL.md "Psytrance").

| Need | Engine | Status |
|---|---|---|
| psy kick: short, tight, tuned | `kicksub` (`note` = the root, `length` 0.18-0.22, `tail` 0.03-0.04, `punch` 14-16) + `kickpunch` + `kickclick` as a stack | exists (MANUAL "Production") |
| rolling bass, per-16th envelope, gated by the notes | `trancebass` played as **notes** (`"1:F#1:1:0.78 2:F#1:1 3:F#1:1:0.95 ..."`: a 16th each, the first softer), `fdecay` 0.04-0.05, `decay` 0.08-0.1, `sustain_level` 0, `release` 0.015, `sub` 0.8-0.9; no sidechain needed (the notes never touch the kick) | exists; recipe in examples/psytrance-test.json |
| full-on galloping bass across octaves | the same, notes on different octaves per 16th | exists |
| acid / squelch | `acid` (303: accent `!`, slide `~`, `cutoff` and `env_mod` automated per section) | exists |
| FM psychedelic sweeps and squelch | `fmgrowl` (FM; `mod` on `index` at note rates), `polysynth` with LFOs, `autofilter`, `comb`, `flanger` | exists (MANUAL "Bass music") |
| gated and filtered stabs | `polysynth` stabs; `gate` fx; section `lpf` and `inst.cutoff` ramps | exists |
| filtered noise sweeps, risers | section `exit` `riser`, `rise` (with `"fx_model": 2`), `whoosh`; a `polysynth` noise osc with `autofilter` | exists |
| delays with filtered feedback | `mix.returns` `delay` with `lpf` and `hpf`, `pingpong`, `feedback` 0.4-0.5 | exists |
| pitch-dive zaps, lasers | **`zap`** (new): `start`, `end`, `time`, `curve`, `fm`, `ratio`, `decay` | **built 2026-11-26** |
| sleigh bells | **`sleighbells`** (new): modal, fitted to VSCO-2 CE | **built 2026-11-26** |
| celesta, glockenspiel, bell | `celesta`, `glockenspiel`, `bell` | exist |
| voice as an instrument | `singer` (svs), `vox2`, `vocoder`, `gate` | exist |

**Measured** (`examples/production/psytrance/measure_sleighbells.py`, `sleighbells.json`): against the 11 single hits of the VSCO-2 CE sleigh bells (two straps; CC0; measured only), at the engine's defaults (8 seeds), 1/3-octave power over 300 ms within **2.7 dB on average from 2 to 12.5 kHz** (the three mode peaks at 2.5, 6.3 and 10 kHz within 2.1 dB), time to fall 20 dB 0.30 s against 0.27 s, spectral centroid 6.6 kHz against 7.4 kHz (slightly duller; `tone` 1 brightens it). Demo: examples/production/psytrance/sleighbells-zap-demo.mp3 (five shakes, a 16th jingle at 145 bpm, five zaps).

**Deferred** (not needed for a first track): a dedicated psy kick model (the stack does it); a 1/32 roll bass for hi-tech; a reference census of a published psy multitrack (no open breakdown was found); local reference masters for 2022-2026 (the open data ends in 2021); per-strand true peak, width and PLR.

## 9. Current practice (bleeding edge, 2023-2026)

- Tempo: the yearly median peaked at 144 in 2024 [M: Mixgraph]; festival psy at 140-145.
- Psy's crossovers: raw trance (130-160, 303 and 909, "'90s-inspired") and hypnotic psy (140-150) are the newer labels [S: psytranceguide.com; docs/TRANCE.md for raw trance]; psy-style rolling basses under techno and hard trance (docs/TRANCE.md I).
- Modern psy filters: "older psy relied on 24 dB filters for punchy basses; modern psytrance often uses 6 and 12 dB" [S: Gearspace]. The engine's `trancebass` filter is 2-pole (12 dB), which suits the modern sound.
- The engine can do all of it; no tonal measurement covers 2022-2026.

## Sources
- Mixgraph, psytrance BPM (13,035 tracks; year medians): https://www.mixgraph.io/bpm-for/psytrance ; LUFS by Beatport genre (Psy-Trance previews): https://www.mixgraph.io/tools/lufs-meter (via docs/TRANCE.md J)
- bonedo.de, Psytrance produzieren: Workshop 1, kick, bass, percussion: https://www.bonedo.de/artikel/psytrance-produzieren-workshop-1-kick-bass-percussion/ ; beats, arrangement, sound design: https://www.bonedo.de/artikel/psytrance-produzieren-beats-arrangement-sounddesign/ ; Crashkurs 4, vocals, arrangement, mixing: https://www.bonedo.de/?p=1930567
- psytranceguide.com (strands, tempi, eras, artists): https://psytranceguide.com
- Wikipedia, Psychedelic trance: https://en.wikipedia.org/wiki/Psychedelic_trance
- Native Instruments community, psytrance-style kick and bass (first bass 16th at velocity 80): https://community.native-instruments.com/discussion/28700/psytrance-style-kick-and-bass/p2
- Gearspace, psytrance bass compression (envelopes vs sidechain; 24 vs 6/12 dB filters): https://gearspace.com/threads/psytrance-bass-compression.973695/ ; Computer Music via MusicRadar, sidechaining the sub only: https://musicradar.com/how-to/sidechain-bass-and-drums
- r/psytranceproduction, arrangement map of 28 tracks: https://www.reddit.com/r/psytranceproduction/comments/1bkp0o0/track_structurearrangement/
- Insomniac, 10 trance subgenres: https://insomniac.com/magazine/10-trance-subgenres-you-need-to-know ; doubleblindmag, progressive psytrance: https://doubleblindmag.com/what-is-progressive-psytrance/
- Catalogue: MusicBrainz (https://musicbrainz.org/doc/MusicBrainz_API) and AcousticBrainz (CC0, https://acousticbrainz.org/), via tools/refcurve.py
- Sleigh bells reference: VSCO-2 CE (Versilian Studios, CC0), https://github.com/sgossner/VSCO-2-CE (commit 4403009), measured only
- Carols: docs/genres/caroling/melody.md "The public-domain list" and "The verified tunes" (Hutchins 1916; Mutopia; hymnary.org; Wikipedia list of Christmas carols, Jingle Bells, We Wish You a Merry Christmas, Carol of the Bells)

---

## Seeded from trance (copied 2026-11-30)

The v1 psytrance brief opened with "Read with docs/TRANCE.md (the parent genre: its 'Modern trance production' sections A-J hold the layering, glue and mastering practice psy shares)". Under V2 2.3 no genre has a parent, so the three parts of the v1 trance brief that psytrance relies on are copied below, unchanged, as they stood on 2026-11-30. From here on they belong to this genre and may diverge. They speak of trance; read them for the method (stacks and roles, glue, club mastering practice, the Mixgraph and catalogue measurements that include the Psy-Trance rows), not for trance's own roles: psytrance's bass, lead and FX roles are in section 3 above and override the map here.

### B. Layering: one sound made of several
**What the sources say.**
- "It's all about layers, especially with trance music"; a sine under the bass line; "Only use the sounds in the frequency ranges you want them to be active in" (Armin van Buuren, Sound On Sound 2009). In his MasterClass he speaks of "a ridiculous amount of tracks": duplicate the lead and change the copy (slight detune, longer release) for width, add a different instrument such as a piano, and for attack add a short bright copy with everything below 1 kHz removed.
- "You pretty much have to layer everything to get a 'full', professional sound": kicks, percussion, sweeps, pads, leads; bass = a clean sub, 2-4 EQ'd mid-bass layers, layered acids (Cold Rush, EDMProd).
- Layering is "one of the mainstays of trance" (MusicRadar 2007).
- A layer recipe with numbers (Attack Magazine, three layers): a sine **sub** peaking near 60 Hz, rolled off above 190 Hz; a **mid bass** two octaves up, low-cut to about 130 Hz and rolled off above 3 kHz, soft-clipped and tape-saturated, compressed 2-3 dB; a **chord** layer of three saws plus noise, low-cut at 250 Hz, widened only above 2 kHz; then the three **grouped and bus-compressed** (2:1, about 4 dB) "to make them feel like one synth".
- How layers differ (Native Instruments): "successful layering is all about contrast"; the primary lead in mono in the centre, supporting layers wide (or hard left and right with different envelopes); supporting layers with slower attacks and longer releases so they bloom as the lead decays; only one layer carries the transient; EQ the layers together, not in solo; an analogue-style layer for warmth with a digital one for brightness; a quiet acoustic layer (a guitar pluck) under a synth.
- A wet hardware sound against a very dry soft synth keeps two layers apart even in the same range (SOS 2004).
- Glue: group the layers; "subtle buss compression, saturation, reverb and/or sidechaining can all help merge the layers"; "less is more" (MusicRadar, rolling bassline).
- **The counter-voice.** Ferry Corsten (MusicRadar 2017): keep arrangements open, "one large synth lead, filled with reverb and delay, rather than stacking layers". A 2026 A State of Trance single was made with one Nexus preset lead ("just EQ and sidechain") and one bass patch (Magnetic 2026); such presets are themselves multi-layer patches. MusicRadar warns against stacking synth on synth "just for a fat sound": a clogged midrange is the usual result. So the aim is not a layer count; it is that every role in the table below is filled by something, and nothing fills a role twice.

**Layer blueprint for a trance track** (roles from the producer's EQ map [P], checked against the sources above; ranges are his unless marked):
| Part | Layers and their jobs | Count |
|---|---|---|
| **Kick** | **sub/body** 45-80 Hz (one tuned sine or the kick's own tail), **punch** 100-200 Hz kept short, **click/top** 2-5 kHz (a second, short top kick or a noise tick); mono; 200-500 Hz cut. Engine today: one `clubkick`, plus a `sine` thump in 013 | 2-3 |
| **Bass** | **sub** 40-90 Hz, a sine, low-passed at 80-120 Hz, the only thing down there besides the kick; **rolling bass** high-passed 90-150 Hz with body at 150-250 Hz and bite at 700 Hz-2 kHz; **upper bass** high-passed 180-250 Hz, speaking at 800 Hz-3 kHz (often an octave up, an acid or a saw pluck). Engine today: one `trancebass` (two saws and a sine in one sound, EQ'd as one) | 3 (Cold Rush: up to 5-7) |
| **Lead** | **main supersaw** high-passed 120-200 Hz, the body at 1-4 kHz, centre; **supporting saws** high-passed 200-350 Hz, 2-6 kHz, wide, slower attack, often an octave up or down; **air layer** high-passed 500-1,000 Hz, 8-14 kHz (bright thin saw, noise or a breathy sample); optionally a **transient** (pluck or piano above 1 kHz, van Buuren) and a **mono centre** (square or sine at pitch) [S]. Engine today: one `supersaw`, in 007's second wave an octave double | 3-5 |
| **Pad** | a warm body layer and a bright or airy layer, each high-passed 150-300 Hz, cut at 200-500 Hz, emphasised 1-3 kHz and 8-12 kHz; strings (2-4 kHz) and choir are the classic second and third colours. Engine today: one `supersaw` pad (plus choir in 007) | 2-3 |
| **Pluck / arp** | pluck 2-5 kHz, arp 2-8 kHz, high-passed 150-400 Hz; a pluck is often itself the transient layer of the lead | 1-2 |
| **Clap / snare** | a snappy snare, a short mono clap, a wider clap (this brief, "Claps in trance"); high-pass 120-200 Hz, cut 400-800 Hz, 2-8 kHz | 2-3 |
| **Hats** | high-pass 500-2,000 Hz, tame 5-8 kHz, 8-14 kHz | 1-3 |
| **FX and returns** | risers high-passed 150-400 Hz; reverb returns high-passed 200-500 Hz, cut 300-600 Hz, low-passed 6-12 kHz | |

**How Spectre's two trance tracks are built today** [M] (read from the session projects; stems rendered in memory from `project.json` and analysed in 1/3-octave bands, 8 bars of each drop, 2026-11-25; method in PRODUCTION.md "A clarity analysis"):
- **One layer per role.** First Light's second wave: 12 sounding stems, of which the lead is one supersaw plus an octave double, the pad one supersaw, the bass one sound, the kick one sound. Half of Me's main drop: one lead, one bass, one kick with a sine thump under it.
- **The drops are thin, not muddy.** Mean number of stems within 6 dB of the loudest in a time-frequency cell: 1.0-1.2 below 400 Hz and 2.0-2.5 above in First Light's second wave; 1.0-1.5 everywhere in Half of Me, where **one stem (the lead) is alone at 2-6 kHz** and owns 92% of its own cells. Nothing competes because almost nothing is there.
- **Where it is crowded, it is the midrange of First Light's second wave:** eight sources within 10 dB of each other at 400 Hz-2 kHz (reverb return, lead, choir, kick, gated saws, bass, octave lead, pad); the pad is 70% masked, the bass 61%, the clap 62%.
- **The kick is the loudest stem at 150-400 Hz** in both tracks (the map says cut the kick at 200-500 Hz), a side effect of the +5 dB at 105 Hz and the saturation that were needed to satisfy the target curve (see C).
- **No sub layer:** the 20-60 Hz region is 14-17 dB under the mix total and comes from the kick alone (First Light) or kick and bass together (Half of Me).

**The producer's EQ map, checked** [P]. His table, with what the other sources say and what Spectre's two trance projects do today. Ranges are starting points; "there are no specific frequencies that will always work" (Mike Senior, Sound On Sound 2008) and the settings depend on the sounds chosen.
| Instrument | High-pass | Cut / control | Emphasise | Cross-check | Spectre today (007 / 013) |
|---|---|---|---|---|---|
| Kick | 20-30 Hz | 200-500 Hz | 45-80 Hz, 2-5 kHz | **agrees:** boxiness 200-500 Hz, punch 60-80 Hz, attack 1-5 kHz (iZotope EQ cheat sheet); 60-70 Hz plus a click (SOS 2009); 50-55 Hz, click 2-4 kHz (Producer School). **Differs by era:** "around 100 Hz" for clubs (SOS 2004) | hpf 30-40 Hz; **cuts at 55-66 Hz (-5 to -11 dB) and +5 dB at 105 Hz**, the opposite of the map; no 200-500 Hz cut; click 0.2-0.3 |
| Sub bass | 20-30 Hz | low-pass at 80-120 Hz | 40-90 Hz | agrees: sub at 40-60 Hz, rolled off above 190 Hz (Attack); only the clean sub below about 150 Hz (Cold Rush) | no sub track (013: a sine thump under the kick, low-passed at 60 Hz) |
| Rolling bass | 90-150 Hz | 200-350 Hz | 150-250 Hz, 700 Hz-2 kHz | agrees: mid bass cut up to about 130 Hz (Attack). **Differs by era:** low-pass the bass so it stays out of the kick's mids (MusicRadar 2007; this brief used to say "about 500 Hz") | hpf 24-45 Hz, cut at 68 Hz, +3 dB at 140 Hz; filter cutoff 300-320 Hz, so little at 700 Hz-2 kHz |
| Upper bass | 180-250 Hz | 300-500 Hz | 800 Hz-3 kHz | acids and mid layers above the sub (Cold Rush) | none |
| Main supersaw | 120-200 Hz | 250-400 Hz, harsh resonances | 1-4 kHz | agrees: chords high-passed at about 200-250 Hz (BeatKey, Attack) | hpf 300 Hz (higher than the map: thinner body); -2 to -2.5 dB at 2.6 kHz, **against** the map's 1-4 kHz emphasis |
| Supporting saws | 200-350 Hz | 300-600 Hz | 2-6 kHz | agrees: supporting layers wide, centre removed (NI) | gated saws hpf 250-260 Hz; 013 cuts them at 2.5 kHz |
| Air lead layer | 500-1,000 Hz | harshness at 3-5 kHz | 8-14 kHz | agrees: a short bright copy with everything below 1 kHz removed (van Buuren) | 007's octave lead: hpf 900 Hz but a -4 dB shelf from 8 kHz (no air); 013: none |
| Plucks | 150-300 Hz | 250-500 Hz | 2-5 kHz | | hpf 250 Hz; cutoff 800 Hz opening by 5 kHz |
| Arpeggios | 200-400 Hz | 300-600 Hz | 2-8 kHz | | hpf 300 Hz |
| Pads | 150-300 Hz | 200-500 Hz | 1-3 kHz, 8-12 kHz | **differs by era:** "boost between 200 Hz and 1 kHz" (MusicRadar 2007) | hpf 200 Hz, cutoff 1.5-2.2 kHz: nothing at 8-12 kHz, weight at 300-900 Hz |
| Piano | 100-200 Hz | 200-400 Hz | 2-5 kHz | mud 200-500 Hz agrees; iZotope lists 2-4 kHz as possible *harshness* on a solo piano: in a dense trance mix it is where the piano is heard | not used |
| Strings | 150-250 Hz | 300-600 Hz | 2-4 kHz | mud 200-500 Hz agrees (iZotope: high-pass under 100 Hz, air above 10 kHz; 1-4 kHz as possible harshness for orchestral strings) | choir hpf 250 Hz |
| Vocals | 80-120 Hz | 200-400 Hz, 5-9 kHz sibilance | 2-5 kHz, 10-15 kHz | agrees: harshness 5-8 kHz, air from 10 kHz, high-pass 100-250 Hz by singer (iZotope); consonants 2-4 kHz (SOS 2022). This brief's "Mixing the voice" high-passes higher (180-250 Hz) because svs voices carry little below | hpf 180-250 Hz, -2.5 dB at 800 Hz, +3 dB at 3.2 kHz, +2-3 dB shelf at 8 kHz |
| Clap / snare | 120-200 Hz | 400-800 Hz | 2-8 kHz | agrees: boxiness and ring 300-700 Hz, attack 2-3.5 kHz, air from 8 kHz (iZotope) | hpf 250 Hz (clap), 150 Hz (snare) |
| Hi-hats | 500-2,000 Hz | 5-8 kHz harshness | 8-14 kHz | agrees: "innocent hi-hat samples... can contain unwanted low frequencies" (Bjorn Akesson, EDMProd); harshness 3-7 kHz (iZotope) | **conflict:** low-passed at 9-12 kHz and shelved down from 7-9 kHz, because the synthesized noise hats read as static on phones (docs/MASTERING.md "Top end"). The map needs hats with tonal metal in the top octave, not more of today's noise |
| Risers / FX | 150-400 Hz | competing resonances | by purpose | | fx bus: no filter |
| Reverb returns | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | agrees: filter after the effect and duck the return (SOS 2022) | hpf 250 Hz and low-pass 8 kHz built into the engine's reverb return; no 300-600 Hz cut, no ducking |

Where the map and the sources disagree it is by era (kick weight at 100 Hz then, 45-80 Hz now; bass low-passed then, given a mid-range voice now; pad warmth at 200 Hz-1 kHz then, cut now), and the catalogue measurement in C goes the same way: less 100-300 Hz in each later period. Two cautions from the research: listeners in Wakefield and Dewey's test (AES 138, 2015) preferred the tools that panned competing tracks apart to those that used EQ alone, so width is part of carving (supporting layers wide, main layer centred); and high-pass filters shift phase, so layers of one sound should be filtered and then checked together, not in solo (SOS 2022; NI).

**Glue** ([S] unless marked): route a stack's layers to one bus; compress it gently (2:1, about 2-4 dB: Attack); saturate the bus lightly; one shared reverb and delay send from the bus, not per layer; sidechain the bus, not the layers one by one; OTT on the bus at partial amount for the modern density (MusicRadar); check the stack in mono. The engine has no buses today, so none of this can be done except by repeating the same fx on every layer [M: MANUAL].

**How to build it in Spectre** (engine since 2026-11-25: stacks, buses, returns, role EQ presets, `supersaw` model 2, `polysynth`, `sub`, the kick layers, `metalhat`, `air`, `ott`, `clip`; parameters and the full recipes in docs/MANUAL.md "Production"; set `"genre": "trance"`): one track per part, its layers in `"layers"`, each with the role from the blueprint above so it gets this map's row as its EQ preset, glued on the stack's bus.
- *Kick*: `kicksub` tuned to the key (48-55 Hz), `kickpunch` (high-passed 80-90 Hz, short), `kickclick` (2-5 kHz, high-passed 1.5 kHz); the bus soft-clips (`clip`, 1-2 dB). Its fundamental is not carved.
- *Bass*: `sub` (role `sub`, low-passed near 100 Hz by the preset), the rolling `trancebass` with `"sub": 0` (role `bass`, high-passed 90-115 Hz, body at 150-250 Hz), an upper bass an octave up (`polysynth` saw/pulse pluck, role `upper-bass`); sidechain and a 2:1 `comp` on the bus. When the bass line sits on the kick's own note (Half of Me: both on F#1), keep the bass's sub 4-5 dB lower: the two subs share 45-50 Hz.
- *Lead*: main `supersaw` with `"model": 2` (role `lead`, `drift` 0.3-0.5, a delayed `vibrato` of about 10 cents), support `supersaw` model 2 an octave up (role `support`, slower attack, longer release, `width` 0.5, 6-8 dB down), `air` (role `air`), optionally a mono centre (`polysynth` square, `"eq": "none"`, low-passed, 10-12 dB down); the bus runs `ott` (depth 0.3), `comp` 2:1, the sidechain and the sends.
- *Pad*: a `polysynth` body with a slow cutoff LFO and drift (role `pad`), a bright layer an octave up (role `support` or `air`), strings or choir as the third colour; `ott` 0.2 and a deeper sidechain on the bus.
- *Hats*: `metalhat` (tonal, so the brighter `trance_2015` top comes from metal partials, not hiss: flatness 0.31 against 0.57 for the noise `hat`, MANUAL), role `hats`, `"eq": "auto"`.
- *Spaces*: `mix.returns` with a short `room` and a long `hall` (high-passed 250-500 Hz, cut at 300-600 Hz, low-passed 6-12 kHz, ducked by the lead), and a `pingpong` delay with a few ms of `offset_ms`.
- Check every stack with the stack view of `listen --clarity --genre trance` (each layer's share per region): a layer that supplies nowhere more than a few percent comes out again, as in the earlier rule. **Measured on the A/B** (examples/production/, kick, bass and lead rebuilt this way, same notes, level-matched): First Light's second wave moved from -6.7 to +1.2 dB at 50-80 Hz against `trance_2015` and from -8.2 to -1.6 dB at 8-12.5 kHz, with 100-250 Hz 2.7 dB under the target (the published mix was on it, through the kick's +5 dB at 105 Hz); Half of Me's main drop from -5.2 to +0.1 dB at 50-80 Hz, +2.8 to +0.4 dB at 100-250 Hz and -4.3 to +1.0 dB at 8-12.5 kHz. Whether it sounds current is for the owner's and the producer's ears.

### J. Mastering by sub-era and strand
Researched 2026-11-25 (PRODUCTION.md section 5, item 10): loudness, peaks, dynamics, method, width, top end and playback per subdivision, not only the tonal curve. **The short answer: inside 2015-2026 the strand changes the master more than the year does.** Whole-track loudness and dynamics measure the same in 2015-17 and 2018-21; the strands differ by about 2.5 dB in loudness, by dynamics and by brightness. What changes with the sub-era is the tonal curve (C, continued) and nothing measurable after 2021.

**What was measured** (open data; method as in C):
- *Whole tracks, catalogue:* estimated integrated loudness from AcousticBrainz ReplayGain (LUFS ≈ -23.7 - RG, ±1-2 dB), Essentia's **dynamic complexity** (the average deviation in dB of the loudness from its overall level: higher = more loudness movement through the track; an Essentia measure, not LRA, comparable only between sets) and **spectral centroid** (a brightness proxy), per MusicBrainz tag; recordings first released 2015-2021 (scratch script, not kept: the cached MusicBrainz searches of `refcurve.py`, joined to AcousticBrainz low-level data).
- *The loud section of released records:* Mixgraph's 120-s store previews by Beatport genre (BS.1770; LRA over those 2 minutes, which understates a whole track's), measured 2026-08-11 ([Mixgraph LUFS meter](https://www.mixgraph.io/tools/lufs-meter)); release years not stated, so they describe current catalogues, not a sub-era.
- *Spectre's own masters at `--lufs -9`:* First Light (007, extended, 7:28) integrated -9.1, loudest 120 s **-8.3**; Half of Me (013, radio edit, 3:36) -9.1, loudest 120 s **-8.8** (sliding 2-minute window over the published MP3s, pyloudnorm). So with this engine a whole-track integrated level sits about **0.8 dB (extended) to 0.3 dB (radio edit) under its loudest 2 minutes**, the figure comparable with Mixgraph's previews.

| Subdivision | Whole track, est. LUFS (middle half) | Dynamic complexity (middle half) | Centroid | Loud section (Mixgraph previews; LRA over 2 min) | Tonal (Bark medians against all trance 2015-21 in the same analysis, 441 tracks) | n |
|---|---|---|---|---|---|---|
| 2010-2014 | -11.1 (-12.3 to -9.8) | 3.00 (2.34-3.63) | 1.53 kHz | | | 777 |
| **2015-2017** | -10.6 (-12.0 to -9.6) | 3.03 (2.42-3.80) | 1.53 kHz | | `trance_2015` | 342 |
| **2018-2021** | -10.7 (-11.7 to -9.5) | 3.26 (2.69-4.06) | 1.48 kHz | | `trance_2018`: +1 to +1.5 dB at 32-183 Hz | 99 |
| **2023-2026** | not measured | not measured | | Trance (Main Floor) **-7.5** (-8.1 to -6.7; LRA 4.8) | not measured | 42 previews |
| Uplifting | -10.4 (-11.0 to -9.3) | **2.72** (2.51-3.26): the flattest | **1.59 kHz**: the brightest | Main Floor -7.5 | 0.4-1 dB brighter at 2-10 kHz | 22 |
| Vocal | -10.9 (-12.1 to -9.3) | 3.57 (2.53-4.34) | 1.31 kHz | Main Floor -7.5 | 0.3-1 dB darker from 2 kHz | 49 |
| Progressive trance | -11.3 (-12.4 to -10.1) | 3.54 (2.88-4.14) | 1.34 kHz | Main Floor -7.5 (Beatport files it there); Progressive House -10.1 (LRA 5.4) | +2 dB at 32-97 Hz, +1.5 at 97-140 Hz, 0.2-0.6 dB darker from 2 kHz | 350 |
| Tech trance | -10.3 (-11.3 to -9.2) | 3.26 (2.71-3.85) | 1.31 kHz | Main Floor -7.5 | +3.5 dB at 32-97 Hz, +4 at 97-140 Hz; 0.5-1.5 dB brighter at 6-12 kHz | 22 |
| Psy-adjacent | **-12.3** (-13.5 to -11.3) | 3.57 (2.97-4.07) | 1.16 kHz | Psy-Trance **-7.9** (-8.6 to -7.2; LRA 4.9) | +5.6 dB at 32-97 Hz, +4.2 at 97-140 Hz | 124 |
| Hard trance (2015-21) / hard revival | **-9.7** (-11.0 to -8.0): the loudest | 3.54 (2.80-3.78) | 1.53 kHz | Hard Techno **-7.3** (-8.2 to -6.2; LRA 4.5) | +2.4 dB at 32-97 Hz; 0.5-1.4 dB brighter from 2 kHz | 24 |
| Melodic techno and melodic house (the crossover) | -11.4 (-11.7 to -10.7) | 3.17-3.46 | **1.04-1.14 kHz**: the darkest | Melodic House & Techno **-10.5** (-11.5 to -9.2; LRA 5.4) | +3.3 dB at 32-97 Hz; 0.6-2.8 dB darker from 2 kHz | 46 + 35 |
| Progressive house (the neighbour) | -11.0 (-12.1 to -9.9) | **3.67** (3.03-4.40): the most movement | 1.17 kHz | Progressive House -10.1 (-10.5 to -9.2) | +3 dB at 32-97 Hz; 0.7-1.3 dB darker from 2 kHz | 559 |
| Deep and hypnotic trance | not measured (no tagged recordings with data) | | | Raw / Deep / Hypnotic trance: too few previews; Techno (Raw / Deep / Hypnotic) -8.7 (LRA 3.2) as the nearest | | |
| Pop-trance | streaming pop: hits -8.3 ±1 LUFS, LRA mostly 3.7-6.8 (iZotope 2024) | | | | | |
Strand sets with 22-24 tracks (uplifting, tech, hard) are thin: read their medians to about ±1 dB. Psytrance's whole-track figure is 4.4 dB under its previews: long tracks with long, quiet intros and outros, and album rips, against store excerpts of the drive; both are true of their own measure.

**Elements, shared or varying:**
| Element | Shared across modern trance | Varies by strand or sub-era | Source |
|---|---|---|---|
| Integrated loudness | | **by strand** (about 2.5 dB between the loudest and quietest whole-track medians; 3.2 dB between loud sections): hard and tech loudest, uplifting next, progressive and melodic quieter, melodic techno quietest; **not** by sub-era (2015-17 and 2018-21 within 0.1 dB) | [M] above |
| Loud-section loudness | the club strands -7.3 to -7.9 | the melodic and progressive house neighbours -10.1 to -10.5 | [M] Mixgraph |
| True peak | commercial club masters often above 0 dBTP (100 top-label Beatport tracks: +0.01 to +5.5 dBTP; [Dance Music NW 2018](https://www.dancemusicnw.com/electronic-music-mastering-lufs-and-true-peak-explained/)); Spotify asks for -1 dBTP, -2 dBTP above -14 LUFS | no strand or sub-era measurement exists (true peak does not survive the lossy previews Mixgraph measured) | [M], [S] |
| Dynamics | loud sections LRA 4.5-5.4 LU over 2 minutes | **by strand**: uplifting flattest (2.7), progressive, vocal, psy and hard 3.5-3.6, progressive house 3.7; sub-eras the same (3.0, 3.3) | [M] |
| How loudness is reached | a clipper before the limiter, clipping spread over stages of 1-2 dB, transient shaping and dynamic EQ rather than heavy compression ([Nihil Young, NI](https://blog.native-instruments.com/mastering-with-nihil-young/)); hard clipping is louder without a limiter's softening ([iZotope 2024](https://www.izotope.com/en/learn/clipping-in-mixing)) | the hard strand by saturation chains in the mix ("matter more than the synth itself", Producer School 2026) and clipping; melodic techno by "subtle midrange detail" (Nihil Young) | [S] |
| Low-end mono point and width | mono below about 120 Hz: club subs are summed to mono (Nihil Young; this brief's "Mastering"); no trance width figure exists; 2024 hits -8.5 LU side minus mid | not measured per strand | [S], [M] |
| Top end | supplied by tonal content (A, "Top end"): the master boosts it by at most 2 dB | **by strand**: uplifting and hard brightest, progressive and vocal 0.5-1 dB darker, the melodic crossover 0.6-2.8 dB darker | [M] |
| Playback | club strands: DJ systems, where "nothing normalises anything and the level you master is the level that plays" (Mixgraph); the same master serves streaming, turned down to -14 (Spotify) | pop-trance: streaming first; radio edits use the extended mix's master (measured, "Radio edit") | [M], [S] |
| Separate club and streaming masters | one master per release is the norm in the data (radio edits as loud as their extended versions, 0.0 dB median over 70 pairs) | no source shows a separate streaming master per strand; DJ-promo versus store versions: **not sourced** | [M] |

**Opinion against measurement.** A working mastering engineer aims melodic techno at "around -7 LUFS" (Nihil Young, NI); 39 released Melodic House & Techno records measure -10.5 in their loud section (Mixgraph). The measurement decides: masters in that crossover are released about 3 dB quieter than that advice.

**What the engine's trance chain reaches** [M] (2026-11-25; First Light's second-wave drop, 13.9 s, rendered from the session's current project with the stacked kick and its bus clipper, mastered with `trance_2018`, `--tp -1`; the excerpt's integrated level is the loud-section figure):
| `--lufs` (drop) | out LUFS | true peak | PLR | short-term max | limiter GR max | master clip drive | width (side - mid) | low-end correlation |
|---|---|---|---|---|---|---|---|---|
| -10 | -10.1 | -1.07 | 9.1 | -10.0 | 0.7 dB | -1.7 dB | -8.6 LU | 1.00 |
| -9 | -9.0 | -1.06 | 8.0 | -8.9 | 0.8 | -0.5 | -8.6 | 1.00 |
| -8.5 | -8.6 | -1.07 | 7.5 | -8.4 | 0.8 | +0.1 | -8.6 | 1.00 |
| -8 | -8.1 | -1.05 | 7.0 | -7.9 | 0.9 | +0.7 | -8.6 | 1.00 |
| **-7.5** | **-7.6** | -1.04 | **6.6** | -7.4 | 0.9 | +1.3 | -8.6 | 1.00 |
| -7 | -7.1 | -1.03 | 6.1 | -7.0 | 1.0 | +1.9 | -8.5 | 1.00 |
With the kick built as a stack and soft-clipped in the mix (B), the master reaches the Main Floor loud-section median (-7.5) with under 1 dB of limiting and 1.3 dB into the clipper; the old single `clubkick` cost 8-9 dB of clipping for the same move ("Mastering"; docs/proposals/mastering-trance-poprock.md). Width and the mono low end do not change with loudness. So the engine is no longer the limit at -8.5; PLR under about 7 dB (drops louder than -8) is where the kick starts to lose its bite to the clipper (the transient argument of iZotope 2024 and Nihil Young) [H: the threshold].

**Settings by kind of brief** (all `--tp -1`, mono below 120 Hz; the loudest-2-minutes figure is what to check in the master, as `listen` or a 2-minute window):
| Brief | `--target` | `--lufs` (whole track) | Loudest 2 min, aim | Why |
|---|---|---|---|---|
| No strand named, or 2015-2017 | `trance_2015` | -9 | about -8.3 | unchanged default; between Main Floor (-7.5) and the progressive neighbours (-10.1) |
| **Progressive / melodic, any sub-era; the bleeding-edge progressive brief** (queue item 10) | `trance_2018` (2018-2026) | **-9** | -8.5 to -8 | progressive trance is 0.6 dB quieter and more dynamic than trance overall (whole tracks), its neighbours' loud sections -10.1 to -10.5, Main Floor's -7.5: -9 lands between them; its tonal offset from `trance_2018` (about +1 dB at 32-97 Hz, 0.5 dB darker on top) is inside the curve's uncertainty, so no strand curve |
| Uplifting, vocal, tech (Main Floor) | `trance_2018` (2018-2026) or `trance_2015` | **-8.5** | about -7.7 | Main Floor loud sections -7.5; uplifting and tech the loudest and flattest trance whole tracks; reached by the engine with PLR about 7.5 (table) |
| Hard revival | `trance_2018` (extrapolated) | **-8** (only with the kick bus clipped in the mix) | about -7.3 | Hard Techno loud sections -7.3, hard trance the loudest whole tracks (-9.7); PLR about 7 at that level |
| Melodic-techno crossover, deep | `trance_2018` with `--eq 0.5`, the mix itself darker | **-11** | about -10.3 | Melodic House & Techno -10.5, the darkest and among the quietest whole tracks; the -7 of engineer advice is not what is released |
| Pop-trance | per the pop genre's configuration | | | a song form for streaming: not a `trance` master |
| Radio edit | as its extended mix | as its extended mix | | radio edits measure as loud as their long versions ("Radio edit") |

Changed by this research: nothing in the default `trance` master; the strand settings above are new (recorded in engine/genres.json `master_by_strand`). **Not sourced:** a true-peak or width figure per strand or sub-era; DJ-promo against store masters; a separate streaming master in trance; anything tonal or whole-track after 2021; deep and hypnotic trance (no tagged recordings with data, too few previews); the `--eq 0.5` for the melodic crossover is hand-tuned.

## Mastering (industry practice)
Researched 2026-11-24 under standing rule 8. The proposed configuration, the engine tests and every source are in [docs/proposals/mastering-trance-poprock.md](../../proposals/mastering-trance-poprock.md). **Measured** means a published measurement; **opinion** means engineer or platform guidance. No trance-only loudness or spectrum survey was found: the measured numbers are for dance/electronic charts and hits in general.

**Measured**
- **Loudness:** the 10 top Hot Dance/Electronic songs (2025) averaged -8.3 LUFS integrated (range -11.3 to -6.2), with short-term max averaging -6.1 (up to -4.5) and LRA 3.5-13.8 LU (average 6.6). True peaks reached up to +1.5 dBTP; "Beautiful People" has a PLR of 7.5 dB ([iZotope 2025](https://www.izotope.com/en/learn/dance-electronic-analysis)). Global top-10 hits (H1 2024) averaged -8.3 ±1 LUFS, short-term max -6 ±1, with 80% peaking at or above 0 dBTP ([iZotope 2024](https://www.izotope.com/en/learn/mastering-trends)). In 100 Beatport tracks from top labels, true peaks ran from +0.01 to +5.5 dBTP ([Dance Music NW 2018](https://www.dancemusicnw.com/electronic-music-mastering-lufs-and-true-peak-explained/), the author's own measurement). Hits since 2010 average a PLR of 9.3 dB ([Țînț & Drăgulin 2025](https://webbut.unitbv.ro/index.php/Series_VIII/article/view/11335)).
- **Normalization:** Spotify turns everything down to -14 LUFS. It raises quieter tracks only as far as 1 dB of true-peak headroom allows. In "Loud" mode (-11) it applies its own limiter ([Spotify](https://support.spotify.com/artists/article/loudness-normalization/)). An iZotope author estimates that about 85% of casual listeners have normalization on. So mastering at -9 instead of -8.3 costs **nothing** on normalized streaming: both are turned down. It matters only where nothing normalizes (DJ decks, SoundCloud, downloads), and there it is a 0.7 dB difference.
- **Tonal balance:** "electronic" has an "unmistakeable" extended low end and is among the brightest genres (Pestana et al. 2013). Spectra over the decades got flatter, with more extended lows and a lower bass resonance. Mixgraph rates trance "brightness" as high (34 tracks, unitless). More percussion means relatively more bass and treble (Elowsson & Friberg 2017). No numeric modern trance spectrum is published (iZotope's targets exist only as plugin presets).
- **Width:** 2024 hits averaged -8.5 LU side minus mid (middle half -10.9 to -6). Pop is widest. There is no trance figure.

**Opinion (engineers, platforms)**
- Club masters run about -7 to -6 LUFS short-term at the drop (Dance Music NW, Toolroom and Dirtybird references). For melodic techno, about -7 LUFS integrated. Spread clipping over stages of at most 1-2 dB each, with transparent limiting in breakdowns and harder limiting in drops. Keep kick, sub and bass in phase and mono-compatible, focus the low end at 50-120 Hz, and check in mono because club subs are mono ([Nihil Young, NI](https://blog.native-instruments.com/mastering-with-nihil-young/)).
- True peak: keep under -1 dBTP, or -2 dBTP for masters louder than -14 LUFS (Spotify). Robjohns sees an argument for -3 dBTP with lossy codecs ([Sound On Sound 2019](https://www.soundonsound.com/sound-advice/q-how-loud-should-master-tracks-intended-streaming)). Loud masters show true peaks of +1 to +2 dBTP and clip in encoders ([Ian Shepherd](https://productionadvice.co.uk/spotify-upload-true-peak/)).
- Genre habits: the kick-and-offbeat-bass carve and the sidechain pump leave low-end room and are preserved by mastering, not added there. Buzzy supersaws mask some distortion, so trance tolerates limiting better than sparse music (iZotope 2025, on "Forever Young"). Center the bass and widen the top ([Sound On Sound 2001](https://www.soundonsound.com/techniques/increasing-loudness-dance-music-production)).

**For Spectre (proposal; genres.json not yet changed)**
- `--lufs -9` (lands about -9.3). Use -8.5 only when the mix controls the kick's peaks. Keep `--tp -1`, mono below 120 Hz, and aim width at -9 to -6 LU. Tested on `examples/trance-test.json`: the engine's true-peak guard is not the limit, the soft clipper is. Today's -10 already shaves 6.8 dB off clubkick peaks, -9 shaves 8.0 dB, and -8.5 shaves 8.7 dB (PLR 7.7). A 320 kbps MP3 stays under -0.5 dBTP. **Producers:** clip or saturate the kick or drum bus in the mix so the master doesn't have to.
- Proposed curve `trance_modern` = the measured `trance` with era offsets: +2 dB at 31.5-50 Hz, +1.5 at 63 Hz, +1 at 10 kHz, +2 at 12.5 kHz, +3.5 at 16 kHz. These are estimates (±2-4 dB), pending measurement of owned reference tracks.
