# Techno: Brief

Genre config for step 1 (Brief). Read the shared doc [docs/steps/brief.md](../../steps/brief.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## What techno asks of a brief

Techno is a machine for a dancefloor, made of a kick and its low end, percussion, and one or two repeating sounds that change slowly. Its arc is a long rise in density and pressure, not a story of drops [R S3, S5]. The brief's job is to choose the **strand** (it sets tempo, kick, sub source, groove, form and master) and to say what the track's one hook sound is, in words.

**The shared core** (holds in every strand; lose it and the track stops being techno) [R S3, S5]:
1. Four on the floor at 120-160 bpm, made for a continuous DJ set: long, mixable ends, a steady tempo.
2. The kick is the centre of the record: tuned, mono, with the low end built around it (a rumble or an offbeat bass, never both fighting the kick).
3. Repetition with slow change: one loop of 1-8 bars, changed by filters, decay, density and layers, an element every 8-16 bars; few full stops.
4. Rhythm and timbre over melody: the hook is a sound (an acid line, a stab, a distorted riff, a loop), not a tune.
5. Machine sounds (808 / 909 / 303 lineage, synthesis, processed samples), voices as fragments.

## Strands (the `strand` field)

The key is the engine's `master_by_strand` key in `engine/genres.json`. Tempo ranges are measured or from practitioner sources [R S1, S2, S3, S5]; the feelings are an editorial reading (hand-tuned).

| `strand` | What it is | Tempo (default) | Breakdown | Feeling it carries |
|---|---|---|---|---|
| `default` (or `null`) | modern peak-time / driving, 2009-2026 | 130-138 (132) | one clear breakdown, 16-32 bars | drive |
| `newest` | the same aimed at 2019-2026 | 138-140 (138) | as default | drive, faster |
| `hard` | hard techno; also schranz (150+) and fast hard groove | 145-155 (150); schranz 150-156 | 16-32 bars without the kick | speed and fury |
| `industrial` | industrial / EBM-adjacent | 130-140 (135) | long, functional, few events | dread and pressure |
| `hypnotic` | hypnotic, raw, deep | 125-135 (130) | 0-8 bars; the change is the filter | trance, depth |
| `dub` | dub techno | 125-128 (125) | almost none | depth, distance |
| `minimal` | minimal (2000s lineage) | 125-130 (127) | 0-8 bars; reduction | restraint |
| `melodic` | melodic techno and the progressive crossover | 124-126 (125) | long builds, festival breakdowns | cinematic sadness |
| `minimal_era` | a brief aimed at 2000-2008 | 127-138 (catalogue: 136-138 to 2004, then 127-130) | as minimal | |
| `roots` | a brief aimed at the 1990s | 125-140 (catalogue middle half) | | |

Two schools have no master key of their own and are named in `strand_detail`: **acid** (a 303 line as the hook inside any host strand, 130-150 (hand-tuned)) and **hard groove** (looped, swung hand percussion at 130-140; master as `default`, or `hard` when it is fast). Scenes (Berlin: heavy, dry, functional, mid-130s; Detroit: soul, swing, chords, the 909; Belgium and the Netherlands: the peak-time and hard schools; the UK: Birmingham loops, industrial techno, hard groove; Tbilisi: fast and hard; Italy and Spain: the hard-groove and schranz revivals) are schools of craft, not strands, and never tracks to copy [R S3, S4].

A brief that names no strand aims at the modern era, and the Brief step picks the strand inside it that fits the feeling.

## Lead mode (V2 section 9)

- `instrument` (default): techno has no lead instrument in the song sense. The "lead" is the **hook sound**; the kick and its low end are the centre [R S5]. The brief names the hook in words (acid line, stab, riff, chord stab, loop, arp) or leaves it to the Loop step.
- `vocal_ready`: unusual for the genre. If the prompt asks for it, there is no hook sound in the 200 Hz-4 kHz band where a voice fragment would sit, and the brief says so.
- No `voice` mode: Spectre makes instrumentals only. A wordless `vox2` fragment (a pitched-down, gated or delayed vowel) is an instrument, used in 8-bar calls at most [R S5].

## A worked example: speed, drive and fury

One brief asked for speed, drive and fury. Read the reasoning, not the values, as the model; it is not a default [R S11]; hand-tuned.
- **Frame:** hard techno at 150 bpm (the centre of peak-time hard techno, 150-155; inside the measured middle half 136-155, 10 bpm over the genre's 2025 median of 140) [R S1, S5]. Above 155-160 the sources place hardstyle, hardcore and hardtekk [R S4, S5].
- **Speed** is the tempo first, then rate: 16th hats from the first minutes, 16th-note acid, 16th-triplet rolls at section ends, a rumble that pumps on every beat. The tempo stays constant (a DJ tool); acceleration is felt through subdivision and density.
- **Drive** is the kick and rumble that never leave for long, plus groove. Wanting to move peaks at medium syncopation, and the optimal tempo for groove is about 100-120 bpm, so at 150 the drive comes from a steady pulse with syncopated, swung percussion on top (swing about 0.52-0.54 on the percussion only) [R S9]: the motor of hard techno and the hips of hard groove [R S4].
- **Fury** is distortion, resonance and pressure that rise and are held: a distorted kick and rumble, an acid line whose cutoff, resonance and drive climb over 16-32 bars, noise hits, denser layers. Faster tempo raises arousal, and roughness (amplitude modulation at 30-150 Hz) is the acoustic niche of alarm: a resonant acid near self-oscillation and a distorted rumble supply it [R S9]. Fury needs the groove that stays, so the distortion has something to push against.
- **Why not the neighbours:** peak-time at 132-138 carries drive but not speed; industrial is dread, darker than fury; schranz is fury without a hook; hypnotic, dub, minimal and melodic are the wrong energy; acid alone is a colour, used inside the hard frame.
- **Arc** (224 bars, about 6:00 at 150): intro 16 (kick and rumble, DJ-mixable), a main section 32 that adds hats, clap, ride, a swung percussion loop and the acid nearly shut, a drive section 32 where the acid opens and a one- or two-note lead-bass answers it, a breakdown 16 that is pressure, not rest (kick out, rumble and acid on, filtered and more resonant, no silence, no pad lift), a peak 48 (everything back at once, a stab as a weapon in 8-bar calls, a polymetric tom loop), an overdrive 32 (the densest), an outro 48 where elements leave every 8 bars down to kick, rumble and hats.

**Nearest wrong feelings for that brief**, each with what separates it [R S11]; hand-tuned:
| Wrong feeling | What separates the brief |
|---|---|
| a car-chase film score (string ostinati, brass stabs, taiko, a heroic theme, tempo following a scene) | four on the floor at one tempo for six minutes, repetition as the drive, no orchestra, no stingers, no theme |
| festival big-room EDM (snare-roll build to silence, a "tok" kick drop with a one-note lead) | builds by filter and layers, one short breakdown that keeps the rumble, the climax a groove held for 48-80 bars |
| aggression without groove (everything distorted all the time, no swing, no change or change for its own sake) | swung percussion and ghost notes against the straight kick, a rumble that breathes, distortion placed layer by layer, a change every 8-16 bars |
| a racing-game soundtrack (major-key synth leads, engine revs, nitro whooshes, countdown beeps) | no sound effects that illustrate the subject, no major-key hero lead; minor or modal one- and two-note riffs |
| hard-trance euphoria (a supersaw breakdown lifting into major, an anthem melody) | the breakdown is pressure, not release; stabs short and modal; the record stays angry |
| gabber or hardcore (170-200 bpm, a donk or hardstyle kick) | 150, a short tuned kick plus a separate rumble; fury with a groove |

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| brief.general.R4 `length` | 5:30-7:00, aim 6:00-6:30; one long DJ version (the original / extended mix). No radio edit unless the prompt asks (then a `deviation`) | [R S1, S5, S2] |
| brief.general.R4 `tempo_proposed` | the strand's range in the table above; 120-160 overall | [R S1] [R S1]; defaults are choices inside the ranges (hand-tuned) |

## Rules

- **brief.techno.R1** [tool] The brief's `strand` is one of `default`, `newest`, `hard`, `industrial`, `hypnotic`, `dub`, `minimal`, `melodic`, `minimal_era`, `roots`, or `null` (read as `default`); `strand_detail` (a top-level brief key, workflow.json `brief_keys`; a word or a list) may add `acid`, `hard_groove` or `schranz`, each in its host strand and at its own tempo. *Check:* `brief.fields` (strand list from this config); `brief.strand_detail`. *Source:* [R S2, S3; engine/genres.json `techno.master_by_strand`].
- **brief.techno.R2** [tool] `tempo_proposed` lies inside the strand's range, and never above 160 bpm (above that the sources place hardstyle, hardcore and hardtekk); a `strand_detail` tempo outside the host strand's range (acid up to 150) is a `deviation` entry for `tempo_proposed`. *Check:* `brief.in_genre_range` (the strand's range from its block in checks.json). *Source:* [R S1, S4].
- **brief.techno.R3** [judge] The brief frames a techno track, not a song: `ensemble` puts the kick and its low end at the centre and names at most two hook sounds; it asks for no verse and chorus, no song-like lead melody and no radio-length cut, unless the prompt asks for one, in which case the conflict is named (brief.general.R9). *Source:* [R S3, S5].
- **brief.techno.R4** [judge] (retired 2026-12-01: voice work dropped, Spectre makes instrumentals only) Was: In `voice` mode the brief limits the voice to fragments (a shouted or spoken loop, a chopped phrase, a pitched-down command), unless the prompt asks for a sung line, in which case the conflict with the genre is named.
- **brief.techno.R5** [guide] Choose the strand from the feeling: speed and fury point to `hard`; drive without speed to `default`; dread to `industrial`; depth and restraint to `hypnotic`, `dub`, `minimal`; cinematic sadness to `melodic`. Say why not the neighbouring strand. *Source:* [R S11, S3]; hand-tuned.
- **brief.techno.R6** [guide] Speed is the tempo first, then rate: 16th hats, 16th-note acid, a rumble that pumps on every beat. Tempo stays constant; the feeling of acceleration comes from subdivision and density. *Source:* [R S11]; hand-tuned.
- **brief.techno.R7** [guide] Above about 145 bpm the body cannot take every beat as a step: ask for syncopated, swung percussion over the steady pulse, or the track reads as fist-pumping, not dancing. *Source:* [R S11, S9, S4].
- **brief.techno.R8** [guide] Propose the key from where the kick tunes well: a fundamental of 45-60 Hz is F#1 (46.2 Hz) to A#1 (58.3 Hz); A and C are common in hard techno. *Source:* [R S5, S6]; the note names are arithmetic [I].
- **brief.techno.R9** [guide] Write wrong feelings as neighbours: a car-chase score, festival big-room EDM, aggression without groove, hard-trance euphoria, gabber. Each needs a concrete separation (the worked example above). *Source:* [R S11]; hand-tuned.

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: strand, tempo range, length range, the not-a-song frame. Free: the feeling, the hook sound, the key, everything inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand in the list above | error | engine/genres.json | R1 |
| `brief.strand_detail` | each detail in the list, in its host strand (acid any; hard_groove default or hard; schranz hard), the tempo in the detail's range (acid 130-150, hard_groove 130-140, schranz 150-156) | error | this file's strand table [R S1, S3, S7]; acid hand-tuned | R1 |
| `brief.in_genre_range` | tempo against the strand's range (hard cap 160); length 5:30-7:00 | error | [R S1, S2] | R2 |
