# Techno: Brief

Genre config for step 1 (Brief). Read the shared doc [docs/steps/brief.md](../../steps/brief.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

## What techno asks of a brief

Techno is a machine for a dancefloor, made of a kick and its low end, percussion, and one or two repeating sounds that change slowly. Its arc is a long rise in density and pressure, not a story of drops [R: reference.md, opening paragraph and "The shared core"]. The brief's job is to choose the **strand** (it sets tempo, kick, sub source, groove, form and master) and to say what the track's one hook sound is, in words.

**The shared core** (holds in every strand; lose it and the track stops being techno) [R: reference.md "The shared core", S]:
1. Four on the floor at 120-160 bpm, made for a continuous DJ set: long, mixable ends, a steady tempo.
2. The kick is the centre of the record: tuned, mono, with the low end built around it (a rumble or an offbeat bass, never both fighting the kick).
3. Repetition with slow change: one loop of 1-8 bars, changed by filters, decay, density and layers, an element every 8-16 bars; few full stops.
4. Rhythm and timbre over melody: the hook is a sound (an acid line, a stab, a distorted riff, a loop), not a tune.
5. Machine sounds (808 / 909 / 303 lineage, synthesis, processed samples), voices as fragments.

## Strands (the `strand` field)

The key is the engine's `master_by_strand` key in `engine/genres.json`. Tempo ranges are [M] Mixgraph and catalogue, or [S], as cited in reference.md "Strands of the modern era" and "Configuration".

| `strand` | What it is | Tempo (default) | Breakdown | Feeling it carries [H, v1 brief] |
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

Two schools have no master key of their own and are named in `strand_detail`: **acid** (a 303 line as the hook inside any host strand, 130-150 [H]) and **hard groove** (looped, swung hand percussion at 130-140; master as `default`, or `hard` when it is fast). Scenes (Berlin, Detroit, Belgium and the Netherlands, the UK, Tbilisi, Italy and Spain) are schools of craft, not strands: reference.md "Strands of the modern era".

A brief that names no strand aims at the modern era, and the Brief step picks the strand inside it that fits the feeling [R: PRODUCTION.md section 5 item 10; ORCHESTRATION.md standing rule 20].

## Lead mode (V2 section 9)

- `instrument` (default): techno has no lead instrument in the song sense. The "lead" is the **hook sound**; the kick and its low end are the centre [R: reference.md "Configuration", Role of the instrumental, S: MusicRadar 2023, Futureproof]. The brief names the hook in words (acid line, stab, riff, chord stab, loop, arp) or leaves it to the Loop step.
- `vocal_ready`: unusual for the genre. If the prompt asks for it, there is no hook sound in the 200 Hz-4 kHz band where a voice fragment would sit, and the brief says so.
- `voice` (experimental, only when the prompt asks): **changed from v1.** The v1 brief allowed short voice loops by default under standing rule 15; V2 section 9 makes any voice opt-in. When it is on, the genre's use is fragments: a shouted or spoken loop, a chopped phrase, a pitched-down command, never a sung song [R: reference.md "Layer roles", Voice row].

## A worked example

reference.md "The strand for this brief: 'Fast & Furious'" is one complete v1 brief (hard techno at 150): how a feeling was mapped to a strand, its arc, its nearest wrong feelings and wrong sounds. Read it as an example of the reasoning, not as a default.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| brief.general.R4 `length` | 5:30-7:00, aim 6:00-6:30; one long DJ version (the original / extended mix). No radio edit unless the prompt asks (then a `deviation`) | [R: reference.md "Configuration" and "Catalogue measurements": tag `techno` median 5:59 in 2015-21, middle half 4:44-7:02; 5:29 in 2019-21; versions: one long version] [M] |
| brief.general.R4 `tempo_proposed` | the strand's range in the table above; 120-160 overall | [R: reference.md "Configuration" Tempo] [M: Mixgraph 45,456 tracks, median 133, 9 in 10 at 126-146; hard techno median 146]; defaults are choices inside the ranges [H] |

## Rules

- **brief.techno.R1** [tool] The brief's `strand` is one of `default`, `newest`, `hard`, `industrial`, `hypnotic`, `dub`, `minimal`, `melodic`, `minimal_era`, `roots`, or `null` (read as `default`); `strand_detail` (a top-level brief key, workflow.json `brief_keys`; a word or a list) may add `acid`, `hard_groove` or `schranz`, each in its host strand and at its own tempo. *Check:* `brief.fields` (strand list from this config); `brief.strand_detail`. *Source:* [R: engine/genres.json `techno.master_by_strand`; reference.md "Strands of the modern era"].
- **brief.techno.R2** [tool] `tempo_proposed` lies inside the strand's range, and never above 160 bpm (above that the sources place hardstyle, hardcore and hardtekk); a `strand_detail` tempo outside the host strand's range (acid up to 150) is a `deviation` entry for `tempo_proposed`. *Check:* `brief.in_genre_range` (the strand's range from its block in checks.json). *Source:* [R: reference.md "Configuration" Tempo; "Bleeding edge" row 11] [M, S].
- **brief.techno.R3** [judge] The brief frames a techno track, not a song: `ensemble` puts the kick and its low end at the centre and names at most two hook sounds; it asks for no verse and chorus, no song-like lead melody and no radio-length cut, unless the prompt asks for one, in which case the conflict is named (brief.general.R9). *Source:* [R: reference.md "The shared core" 2-4; "Configuration"] [S].
- **brief.techno.R4** [judge] In `voice` mode the brief limits the voice to fragments (a shouted or spoken loop, a chopped phrase, a pitched-down command), unless the prompt asks for a sung line, in which case the conflict with the genre is named. *Source:* [R: reference.md "Layer roles", Voice row; V2 section 9]. Changed from v1: voices were allowed by default there.
- **brief.techno.R5** [guide] Choose the strand from the feeling: speed and fury point to `hard`; drive without speed to `default`; dread to `industrial`; depth and restraint to `hypnotic`, `dub`, `minimal`; cinematic sadness to `melodic`. Say why not the neighbouring strand. *Source:* [R: reference.md "The strand for this brief", "Why not the other strands"] [H].
- **brief.techno.R6** [guide] Speed is the tempo first, then rate: 16th hats, 16th-note acid, a rumble that pumps on every beat. Tempo stays constant; the feeling of acceleration comes from subdivision and density. *Source:* [R: reference.md "The strand for this brief", Speed] [H].
- **brief.techno.R7** [guide] Above about 145 bpm the body cannot take every beat as a step: ask for syncopated, swung percussion over the steady pulse, or the track reads as fist-pumping, not dancing. *Source:* [R: reference.md "The strand for this brief", Drive: Witek et al. 2014 (inverted U of syncopation); Etani et al. 2018 (optimal tempo for groove 100-120 bpm); Attack 2023] [S].
- **brief.techno.R8** [guide] Propose the key from where the kick tunes well: a fundamental of 45-60 Hz is F#1 (46.2 Hz) to A#1 (58.3 Hz); A and C are common in hard techno. *Source:* [R: reference.md "Sound design", The kick; "Configuration" Low end] [S]; the note names are arithmetic [I].
- **brief.techno.R9** [guide] Write wrong feelings as neighbours: a car-chase score, festival big-room EDM, aggression without groove, hard-trance euphoria, gabber. Each has a concrete separation in the worked example. *Source:* [R: reference.md "Nearest wrong feelings"] [H].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: strand, tempo range, length range, the not-a-song frame. Free: the feeling, the hook sound, the key, everything inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand in the list above | error | engine/genres.json | R1 |
| `brief.strand_detail` | each detail in the list, in its host strand (acid any; hard_groove default or hard; schranz hard), the tempo in the detail's range (acid 130-150, hard_groove 130-140, schranz 150-156) | error | this file's strand table [M, S; acid H] | R1 |
| `brief.in_genre_range` | tempo against the strand's range (hard cap 160); length 5:30-7:00 | error | reference.md "Configuration" [M] | R2 |

## Sources

- [R] reference.md "Configuration", "The shared core", "Strands of the modern era", "The strand for this brief"; engine/genres.json `techno`; docs/V2.md section 9.
