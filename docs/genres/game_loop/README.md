# game_loop

Looping in-game background music: the music under a match, a map or exploration. Not trailers and not boss fights. Researched 2026-12-11 for the genre's first track, a loop under a turn-based fantasy strategy match. One strand is researched in depth and configured (`folk_orchestral`); three more are outlined ("Strands"). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] the page was opened in this session and says this, [B] a book cited from prior knowledge and not re-opened, [R] measured or sourced in this repository, [I] inference, hand-tuned. "[V, excerpt]" means the passage was read as a search-result excerpt and the page itself was not opened. **Source ids (S, M) in every file of this folder resolve in "Sources" below.**

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the order of work and why; machine form `engine/genres/game_loop/workflow.json` |
| [brief.md](brief.md) | ranges, the strand, what the game needs from the track |
| [palette.md](palette.md) | the pool as cast, the four layers, the hammered dulcimer |
| [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md) | the merged Song step: a modal chart that circles, a short motif |
| [form.md](form.md) | the loop: typed sections, the turn, the layer plan, the seam |
| [parts.md](parts.md), [groove.md](groove.md) | the merged orchestration step: layers that stand alone and sum |
| [performance.md](performance.md) | the flute and the played dynamics |
| [detail.md](detail.md) | skipped; who owns each transition move |
| [mix.md](mix.md) | mixing under sound effects; the EQ map; glue |
| [holistic.md](holistic.md) | the pass's extra duty: the seam and the layers |
| [master.md](master.md) | the asset's level, the target, how the loop and stems are rendered |
| [review/](review/) | the reviewer docs, one per step |

Machine files: `engine/genres/game_loop/` (`workflow.json`, `checks.json`, `pool.json`), `engine/genres.json` `game_loop`, `engine/eqmaps.json` `game_loop`, `engine/targets.json` `gameloop_ref` and `gameloop_open`, `data/catalogue_references.json` `albums.game_loop`.

## Why this is its own genre (V2 2.3)

The nearest genres are `cinematic_hybrid` (its "game scoring" strand) and `chamber_score`. Both are built as an arc with a climax and an ending. A game loop is defined by what it must not have: an ending, a climax, a forward lead, a start that announces itself. Its form is a circle, its deliverable is several files that must line up to the sample, and it is mixed to sit under sounds it will never hear. Those change Form, Mix and Master completely and every other step in part, so it has its own configs.

## The shared core (every strand)

1. **It loops and the listener must not notice where** [B S1, S2; V S4]. "The composer is trying to prevent the listener from identifying where the music starts and ends" [V S4].
2. **It is heard many times.** "You can play a game for hundreds of hours ... so there's going to be repetition happening"; "you don't want to give away the magic trick that's going on underneath" [V S6]. Everything memorable is rationed: a tune that is delightful once is an irritant on the fifth pass.
3. **It is background.** Other sounds carry the information (hits, abilities, the interface); the music carries the place and the mood and leaves them room ("Mixing under sound effects").
4. **It is one member of a family.** Other cues (a fight, a victory, a menu) share its tempo, key and material, so the game can move between them on a bar line, and its own layers can be switched on and off ("Adaptive music").
5. **No voice, no words.** A wordless choir pad is an instrument (ORCHESTRATION.md standing rule 15).

## Strands (granularity)

The genre varies by setting and platform more than by date; the evidence for a timeline split is thin (the 2001-2020 soundtracks measured here differ less by year than by game). One boundary is real: memory. Until about the mid-1990s loops were short because storage was ("one or two minutes" and less [V S4; B S1]); streamed audio removed the limit, and length became a choice.

| Strand | What it is | Status |
|---|---|---|
| `folk_orchestral` (default) | fantasy strategy and role-playing games: a small folk ensemble (plucked and hammered strings, a wooden flute, frame drums) over low strings, sometimes a wordless choir. Heroes of Might and Magic, Age of Empires II, Northgard, Battle for Wesnoth, 0 A.D., The Witcher 3's folk scoring | **researched and configured** |
| `ambient` | sparse map music of 4X and city builders: pads, long tones, little pulse, very low event rate | outlined: no ranges, no target. Expect a longer cycle, a lower level and no percussion layer [I] |
| `electronic` | synth and pulse music of science-fiction tactics and arena games | outlined. One composer's account: he first assumed strategy music should stay quiet and unobtrusive and dropped the assumption when the quiet tracks did not work [V S15, excerpt]: this strand may sit more forward than `folk_orchestral` |
| `retro` | chip and 16-bit loops: 0:30-1:30, a strong tune, hard loop points | outlined. Short loops are a technical inheritance [V S4; B S1], now a style |

Shared across strands: the core above, the loop form with a turn, the layer delivery, true peak -1 dBTP. Varies: tempo, length, instruments, how forward the tune is, the tonal target. A brief for an outlined strand needs its research first; `brief.fields` accepts only `folk_orchestral` (or `null`, which reads as it).

**Current practice (2024-2026), `folk_orchestral`**, with the step that realises it:
- A loop long enough to be heard at most three to five times in a session, or several cues in rotation (Brief, Form) [V S4].
- Vertical layers delivered as files of equal length that each stand alone (Palette, Parts, Master) [B S3; V S5, S7].
- A shared tempo, key and motif across the game's cues; stingers written to fit the key and land on strong beats (Brief, Song) [V S7].
- Live-sounding folk soloists over a restrained orchestral bed, close and dry enough to stay clear under effects (Palette, Mix) [R M2 reference list; I].
- The game's mix measured as a whole to -24 LKFS (home) or -18 (portable), true peak -1 dBTP, so the music asset is delivered clean with headroom and levelled in the engine (Master) [V S8, excerpt].
- The engine can do all of these except the items under "Engine gaps".

## Loop craft

**Length.** No source gives one number; they give a rule and its reasons.
- "To avoid excessive musical repetition, the length of the music should be greater or equal to the Gameplay Time"; a track heard twice in a session "is tolerable and does not bother most gamers"; "if the music starts to repeat 3-5 times, it can become too repetitive, repelling the player"; more than five times is "the worst case" [V S4].
- "The smaller the loop, the more difficult it is to create this contrast and the more likely the listener will grow bored" [V S4]. The longer the loop, the easier its repeats are to hide [B S2].
- Measured: the in-game tracks of strategy soundtracks run 3:34-4:07 at the median (Civilization VI, Age of Empires II Definitive Edition) and play in rotation, so no single one repeats soon; open-licensed in-play tracks run 3:38 (Wesnoth) and 2:48 (0 A.D.), also in rotation [R M2, M3].
- **For one loop alone** (this genre's case: one file under a whole match), the consequence is a cycle longer than a rotation track: **4:00-6:00, aim 4:40-5:20**. A 20-minute match then hears it about four times. The tendency is sourced; the bounds are hand-tuned. Vertical layers lower the count that matters: a second pass with a different layer set is not the same music [B S3; V S5].

**Hiding the restart** [B S2; V S4, S6; I where marked]:
- **No ending inside the loop.** No final cadence, no ritardando, no held last chord, no fade. The last bars are a turn: the harmony sits on a chord that wants the first chord (in a modal chart, the VII or IV before the i), and the ostinato plays through the bar line.
- **No beginning inside the loop either.** Bar 1 sounds like bar 33: the bed is already moving. An introduction, where one is wanted, is a separate one-shot section before the loop point.
- **The seam is the least interesting boundary.** The layer set before and after it is the same or differs by one layer; internal boundaries change more [I].
- **The tune's first entrance is away from the seam.** The most recognisable event marks time; if it follows the seam at once, it announces every restart [I, from S4, S6].
- **Tails wrap.** The reverb and release tails of the last bar sound over bar 1 ("Seamless-loop rendering").

**Variation density.** Phillips's techniques for linear loops are perpetual development, compositional dynamics, a succession of variations, repeating figures and slow textures [B S2]. For a background loop the useful ones are the repeating figure that is never quite the same (one cell of the ostinato changes at least every 8 bars; hand-tuned) and compositional dynamics by layers (one layer enters, leaves or changes every 8-16 bars; hand-tuned). A returning statement of the motif is varied, never copied [V S6: "restructure a theme to be an underlying pattern, with other original material on top"].

**The tune.** "Mute the tracks that play the melody" is one published remedy for loop fatigue [V S4]; recurring motifs work best "very subtle, very low-keyed, almost subliminal" [V S6]. So the melody is short, sparse (at most half of the bars; hand-tuned), sits behind the bed in the mix, and is its own layer, so the game can drop it.

## Adaptive music

Terms: **horizontal re-sequencing** moves between pieces of music; **vertical layering** (vertical remixing, re-orchestration) changes the arrangement of one piece by adding and removing synchronised layers [V S5, S7; B S2, S3].

- **Vertical layers.** "Vertical layering involves the playing of multiple independent audio files simultaneously within the game's audio engine", stacked "in perfect synchronization", able to "play in multiple configurations" [V S5]. "Each layer should still have a complete musical thought containing dynamics and emotional levels"; "the most effective scores that use vertical remixing start by being an excellent piece of music" [V S7, quoting Sweet]. In the additive model "Layer 1 is generally playing all the time" and each new game state adds a layer [V S7, quoting Sweet and Thomas]. Layers are "little ensembles", each able to "stand alone and feel like a song" [V S13, excerpt]. Published examples use three to six layers [V S5; S12, excerpt: a laning cue shipped as three numbered layer files].
- **Horizontal moves and stingers.** A stinger is "a short burst of music created to match a specific game event"; the risk is one that falls "out of time with the rest of the music or create[s] dissonance against the present harmony"; the remedy is to place it on strong beats and in the key [V S7]. Transitions are scheduled by the audio engine at the next beat, bar or marked cue [V S14, excerpt; B S3].
- **What portability asks of this track** [I, from the above]: a fixed tempo with no ramps; one tonic for the whole loop (a fight cue can darken the mode over the same tonic); the motif short enough to quote in a stinger; sections on an 8-bar grid so any 8-bar line is a usable exit; every bar line known in samples.

**The layer set of `folk_orchestral`** (hand-tuned; four layers, inside the published three to six):

| Layer | Holds | Alone it is | The game uses it for |
|---|---|---|---|
| `pulse` | harp and hammered dulcimer ostinato | the track's identity at its lightest: time, key and figure | always on (the additive model's layer 1) |
| `bed` | low strings, wordless choir pad, any drone | a slow harmonic ambience | calm turns with `pulse`; alone under menus or waiting |
| `drums` | taiko or bass drum, frame drums, shaker | a drum ensemble pattern | raised when a fight starts, dropped for calm |
| `melody` | the wooden flute and any answering line | a sparse tune | dropped on later passes or under dense effects |

Each layer has the loop's exact length and its own share of the reverb; the four sum to the master mix (the loop tool reports the sum against the loop).

## Mixing under sound effects

Published guidance is general, and no source gives a frequency recipe; what follows combines it with hearing research and is marked.
- **Level.** A tutorial's starting values put background music at -30 to -20 dB and effects at -10 to -5 dB on the engine's faders [V S10, excerpt]: the music runs roughly 15-20 dB under the effects. The asset's own level matters less than that it is consistent and never needs a boost.
- **The midrange is the contested band.** Dynamic mixing in games is mostly about "getting the mid-range sound effects, and to a lesser extent music, out of the way" of what must be understood [V S11, excerpt]. The ear is most sensitive at 2-5 kHz [B S17], which is where hits, clicks and interface sounds are designed to read. **So no instrument of this genre owns 2-5 kHz, and the premaster is held at or under its target there** (hand-tuned: at most +1 dB, [mix.md](mix.md) R2).
- **Transients.** Effects are transients. The music's own are soft: felt or hand strokes on drums, plucked and hammered strings as a texture, no rimshots, no cymbal crashes, nothing that could be mistaken for a game event [I].
- **Low end.** Impacts and abilities own the sub. The music's low end is the low strings and a soft low drum from about 60 Hz up; below 50 Hz it carries nothing by intent, and the master never boosts the lows toward the target [I; R M1: the open-licensed set is 15-26 dB under 1 kHz at 31.5-50 Hz].
- **Density and dynamics.** A small span between sections (2-6 LU; hand-tuned) so the music neither vanishes under a busy turn nor jumps out of a quiet one; at most four roles near the top level at once (hand-tuned).
- **Width.** The measured references are moderately wide (side minus mid -4.1 LU, middle half -6.1 to -1.7 [R M1]). Effects are positioned by the game, often centrally; music may sit wider than them, but it is checked in mono because phones and many televisions fold it [I].

## Loudness and delivery

- **The standard is for the game, not the asset.** Sony's ASWG-R001 sets the average loudness of a title at -24 LKFS (±2) on home systems and -18 (±2) on portable ones, measured over at least 30 minutes of representative play, true peak at most -1 dBTP [V S8, excerpt: an ITU report states "-24±2 LKFS for game consoles and -18±2 LKFS for portable game devices"]. A games-industry group's guidance uses -24 for consoles and -16 for mobile [V S8, excerpt]. Music is one bus of that mix and is set by the game's mixer.
- **What assets measure.** 80 in-play tracks of two open-licensed strategy games, as shipped: integrated -14.8 LUFS (middle half -17.1 to -13.5), PLR 14.6 dB, LRA 10.5 LU, short-term maximum -10.4 LUFS, true peak 0.0 dBTP (lossy files, overs included) [R M1]. Their battle tracks are about 2 dB louder (-12.7 against -14.7) [R M3]. Soundtrack albums: estimated -15.4 LUFS (middle half -17.1 to -13.8) [R M2].
- **This genre's master** ([master.md](master.md)): -16 LUFS integrated, true peak -1 dBTP, the dynamic path (`dynamics` keep), mono below 100 Hz, no low-end boost. -16 lies inside the measured range and at the top of the portable window, so a game always turns the asset down and never up (hand-tuned inside measured bounds).
- **Stems** share the loop's length and phase, carry no limiter or compressor of their own, and sum to the loop under the same true-peak ceiling [R S9: engine/gameloop.py].

## Seamless-loop rendering

Practice: render the cycle twice and keep the second pass, because "the perfect loop is only established when the locator region plays the second time or more"; "bounce twice the amount of what you want to loop and just take the second half" [V S9, excerpts]. The second pass begins with the first pass's tails ringing, as the game will hear it at every wrap. The loop length is a whole number of bars; the file is delivered with the loop length in samples and every bar line [R S9]. `tools/game_loop.py` does this (two cycles mastered whole, cycle 2 cut on its bar lines, layer stems of the same length); it is the engineering side's tool and is described in docs/MANUAL.md "Game loops".

**What a seam check must test** (items 1-3, 5 and 6 are measured by `master.loop_seam`, on at Master; item 4 is the reviewer's, form.md R4):
1. *No click*: the waveform and its slope are continuous from the last sample to the first, against the same measure at every other bar line.
2. *No level step*: the short-window loudness just after the wrap against just before it is within the range of the loop's other bar lines.
3. *No cut tails*: the spectral flux across the wrap does not fall more than at other bar lines (something ringing was cut) and the loop's first bar contains the previous bar's reverb.
4. *No felt restart*: the layer set and the role census of the last and the first bar differ by at most one layer; the chord of the last bar is not the tonic and the first bar's is; the melody sounds in neither bar.
5. *Exact length*: the loop is a whole number of bars in samples; every stem has the same number of samples; the stems' sum equals the loop within a small tolerance.
6. *Codec*: the delivered Ogg decodes to the same number of samples (AAC and MP3 add priming and padding and are not loop-safe without metadata).

Items 1-3, 5 and 6 belong to the Master step (they read the rendered loop); item 4 is written music and belongs to Form (today a `[judge]` goal: [form.md](form.md) R4).

## Catalogue measurements

**Open-licensed in-game music, measured locally** [R M1, M3] (2026-12-11; `tools/refcurve.py measure` with the master's analyser, and ffmpeg's EBU R128 meter for per-set lengths; Ogg Vorbis at about 150-170 kbit/s from the projects' repositories, kept in `~/.cache/spectre/refs/game_loop/`, never in the repo; tracks under 90 s and those titled as battle, siege, victory or defeat music left out):

| Set | Tracks | Length, median (middle half) | Integrated LUFS | LRA, LU | Excluded battle tracks |
|---|---|---|---|---|---|
| Battle for Wesnoth (GPL / CC BY-SA) | 26 | 3:38 (3:32 to 4:06) | -14.6 (-17.2 to -13.3) | 12.2 (8.0 to 14.9) | 9 tracks, -12.7 LUFS |
| 0 A.D. (CC BY-SA 3.0) | 54 | 2:48 (2:10 to 3:39) | -14.8 (-16.9 to -13.6) | 9.4 (7.8 to 12.3) | 5 tracks, -12.7 LUFS |
| both (`gameloop_open`) | 80 | | -14.8 (-17.1 to -13.5) | 10.5 (8.2 to 14.8) | |

Both sets, the engine's analyser: PLR 14.6 dB (13.4 to 16.9); short-term maximum -10.4 LUFS (-11.8 to -9.0); width, side minus mid, -4.1 LU (-6.1 to -1.7); low-end left-right correlation 0.6 (0.4 to 0.8: these records are not mono below 100 Hz); crest by region 12.1 dB (mid) to 19.2 dB (air). The two games differ from each other: 0 A.D. is narrower (-5.3 LU against Wesnoth's -1.5), 2.5-3.5 dB darker from 1.6 kHz up and has almost nothing under 63 Hz (-30 dB at 31.5 Hz against -10.5); between 250 Hz and 8 kHz their curves stay within 3.5 dB. The pooled curve is therefore a cross-check and not a target of its own.

**Released soundtracks** [R M2] (MusicBrainz and AcousticBrainz, no audio; `python3 tools/catalogue_stats.py albums game_loop`; tempo folded into 60-130; tracks of at least 60 s for the curve):

| Strand of the list | Releases | Tracks (with data) | Length, median (middle half) | Tempo, median (middle half) | Est. LUFS | Minor keys |
|---|---|---|---|---|---|---|
| strategy (Heroes of Might and Magic III and V, Age of Empires II, Civilization VI, Stronghold, Warcraft III; Northgard listed, no data) | 13 | 455 (282) | 2:33 (1:32 to 3:40) | **92** (78 to 112) | -15.4 (-17.1 to -14.0) | 185 of 282 (66%) |
| fantasy role-playing with folk scoring (The Witcher 3, The Banner Saga, Baldur's Gate I-II, Pillars of Eternity) | 5 | 152 (151) | 1:59 (1:23 to 2:34) | 90 (76 to 110) | -14.9 (-16.9 to -13.4) | 109 of 151 (72%) |

Album tracks include short stingers and themes, which is why the median length is under the in-game tracks' (Age of Empires II Definitive Edition 4:07, Civilization VI 3:34-3:46 per album).

**The target** (dB re 1 kHz per third octave; `engine/targets.json`):

| Hz | `gameloop_ref` (365 soundtrack tracks) | `gameloop_open` (80 local) | Hz | `gameloop_ref` | `gameloop_open` |
|---|---|---|---|---|---|
| 31.5 | -7 | -26 | 800 | +1.5 | +2 |
| 40 | -4.5 | -21.5 | 1000 | 0 | 0 |
| 50 | -2 | -15.5 | 1250 | -2 | -1 |
| 63 | 0 | -5.5 | 1600 | -4 | -3.5 |
| 80 | +1.5 | -0.5 | 2000 | -5.5 | -6 |
| 100 | +2 | 0 | 2500 | -7.5 | -7.5 |
| 125 | +2 | -1.5 | 3150 | -9.5 | -9.5 |
| 160 | +2 | 0 | 4000 | -12.5 | -12.5 |
| 200 | +1.5 | 0 | 5000 | -15.5 | -15 |
| 250 | +2.5 | +0.5 | 6300 | -18.5 | -18 |
| 315 | +3.5 | +3 | 8000 | -21 | -20 |
| 400 | +4 | +4 | 10000 | -23.5 | -21.5 |
| 500 | +3.5 | +3 | 12500 | -26.5 | -23.5 |
| 630 | +2 | +3 | 16000 | -30.5 | -29.5 |

Reading it: two independent sets and two methods agree within 1.5 dB from 250 Hz to 8 kHz. Both are far darker than a pop curve (-12.5 dB at 4 kHz) and close to `chamberscore_ref` (within 1.5 dB from 250 Hz to 6.3 kHz). They differ below 100 Hz: commercial soundtracks carry orchestral bass drums and a concert-hall low end; the open-licensed sets are small acoustic ensembles. `gameloop_ref` is the default (commercial records, the larger set); the low end is then held back by the mix rules and the master's zero low-boost cap, because the music leaves the sub to the effects. Caveats: soundtrack albums are the listening cut, sometimes remastered, not the game's files; AcousticBrainz ends in 2022 and 41% of these files are lossy; 31.5-40 Hz rest on one Bark band (about ±3 dB); the local set is lossy and two games.

## Reference games, and what each shows

No melodic, harmonic or arrangement material is taken from any of them (ORCHESTRATION.md standing rule 13); they are measured and described.

| Game | What it shows |
|---|---|
| Heroes of Might and Magic III and V | one theme per terrain and town, played as a loop under map play: short cycles (album tracks 1:14-2:13 at the median), a classical-orchestral idiom with harp and woodwind solos; 89-94 bpm [R M2] |
| Age of Empires II | map music as a rotation of long tracks (3:07, Definitive Edition 4:07) built on ostinati and hand percussion with few tunes; about 90-100 bpm [R M2] |
| Civilization VI | each theme in several sizes for the eras; in-game tracks 3:34-3:46, 95 bpm, 62% minor [R M2] |
| Northgard | Nordic folk colours over strings; in MusicBrainz but without AcousticBrainz data, so not measured [R M2] |
| Dota 2 | the arena-game case: soundscape tracks with stingers on game events, the laning cue shipped as numbered layer files, battle cues in parts with an end piece [V S12, excerpt]. The model for "lighter for calm, fuller for a fight" |
| Battle for Wesnoth, 0 A.D. | open-licensed and measurable as shipped: rotation tracks of 2:48-3:38, in-play music about 2 dB quieter than battle music [R M1, M3] |
| The Witcher 3 | folk instruments and modes as the setting's voice inside an orchestral score; 90 bpm, 77% minor [R M2] |
| Total War | named in the brief's reference list; not measured (no release list was built) |

## Instrument roles and the pool

Bank first ([docs/v2/instrument-research.md](../../v2/instrument-research.md); `tools/librarian.py`). The pool and its measured outcomes are in [palette.md](palette.md) and `engine/genres/game_loop/pool.json`.

| Role | Plays | Rating |
|---|---|---|
| harp | `harp.vcsl` (VCSL, CC0); fallback own `pluck` | positive (2026-12-01) |
| hammered_dulcimer | `dulcimer.msgeneral` (MuseScore General, MIT, the General MIDI dulcimer); fallback own `cimbalom` | positive by measurement, 2026-12-11 [R M4]; a GM patch all the same |
| strings_low, contrabass, strings | VSCO 2 CE cellos, solo contrabass, ensemble (CC0); fallbacks own strings | positive (2026-12-01) |
| wooden_flute | own `nai` (breath-and-pipe model) | VCSL recorders rated weak to negative for folk flutes (2026-12-01) |
| flute | `flute.vsco` (CC0); fallback own woodwind | positive; a concert flute |
| choir_pad, choir_line | own `choir`, `vox2choir` (wordless, synthesised) | own; the GM choir is rated weak |
| frame_drum | `perc.framedrum.vcsl.damped` (CC0; vcsl's drum with its ringing head modes notched, retro 032 G14) | **weak**, measured 2026-12-11 [R M4]; played because no own frame drum exists |
| shaker | `perc.shaker.vcsl`; fallback own shaker kit | positive |
| taiko, timpani | own synths | own (hand-tuned; no taiko samples under an allowed licence) |
| bass_drum | `perc.bassdrum.vcsl` | positive |

**Hammered dulcimer: the search** [V S19; R M4]. No freely licensed, complete hammered dulcimer library exists. Checked: VCSL (psaltery and dan tranh only), VSCO 2 CE, FreePats, Karoryfer, the sfzinstruments index, Pianobook (its own EULA), Spitfire LABS and Splice (their own terms). One real candidate: the Freesound pack "Multi-sampled Hammered Dulcimer" (pack 19445, CC BY 4.0): 11 single notes C4-D5, one dynamic, 0.9-2.9 s with cut tails, plus four scale and glissando takes. freesound.org is reachable, but original files need a logged-in account, so it was not staged; its public previews served as analysis references. Against them the General MIDI dulcimer measures 2.81 dB in third-octave distance and a decay of -24.8 dB/s (references -27.0), the own `cimbalom` 15.51 dB and -5.4 dB/s: the own synth rings five times too long and is far off in spectrum. The GM patch is therefore the role's instrument and the own synth its fallback.

## Layer roles (checklist item 1)

No producer source lays out the layers of this strand's ensemble; derived from the instrumentation and the neighbouring score genres [I; R S20].

| Part | Sources, and what each supplies | Must not |
|---|---|---|
| Low end | cellos and a contrabass (body 60-200 Hz), sustained or slowly pulsing | reach under 50 Hz; move in the ostinato's rhythm (it would thicken into a bass line that fights impacts) |
| Pulse | harp (the fundamental and the pluck, 100 Hz-2 kHz) and hammered dulcimer (the bright strike and shimmer, 600 Hz-6 kHz), in octaves or interlocking | both play every note (two instruments on one line is one thick instrument); own 2-5 kHz |
| Harmony | low strings, a wordless choir pad or a soft string pad (300 Hz-1.2 kHz) | supply consonants, words or a vibrato that draws the ear |
| Lead | one wooden flute (700 Hz-2 kHz), sometimes answered by the harp or a choir line | play through; sit in front of the bed |
| Drums | a low drum (taiko or concert bass drum, 60-120 Hz, soft strokes), frame drums (150-400 Hz body), a shaker (6-10 kHz, quiet) | play accents that sound like game events; a backbeat; a crash |
| Space | one hall for everything, pre-delay 15-25 ms, the return filtered | be long enough to smear the ostinato (about 2 s is the upper edge; hand-tuned) |

The EQ map is in [mix.md](mix.md); how the layers are glued in "Glue" there. **Low end and top end**: the low drum's fundamental 60-100 Hz and the cellos' body carry the low end; nothing by intent under 50 Hz; the top octave is supplied by the dulcimer's strike, the harp's pluck, the shaker and the flute's breath, 21-30 dB under 1 kHz at 8-16 kHz in the references, so no air layer and no shelf [R M1, M2].

## Imperfection that belongs, and what is simply wrong

- Belongs: breath on the flute's attacks; uneven hammer strokes; frame-drum strokes that vary in tone; a harp's slight roll on a chord; timing loose by a few milliseconds, a little behind on the drums [I].
- Wrong: a tempo that breathes (rubato or a ritardando breaks the game's bar lines); a pitch drift across the loop (the wrap would step); noise beds (hiss or room tone that restarts at the seam); a long reverb on the drums.

## Nearest wrong sounds

Hand-tuned [I]: a trailer (braams, risers, a climax: `cinematic_hybrid`); a Celtic pub band (a fiddle reel, a backbeat bodhrán, a tune that never stops); a film cue (an arc and an ending); a new-age relaxation track (no pulse at all); a General MIDI fantasy tune with the melody in front (1990s role-playing nostalgia, the `retro` strand); a taiko ensemble at full power (a battle cue).

## Census of a reference arrangement

No published multitrack breakdown of an in-game strategy loop was found (checklist item 8): none is given. The four-role cap in [form.md](form.md) is hand-tuned.

## Remix table

No earlier Spectre track is a game loop; none is affected (checklist item 9).

## Engine gaps

| Gap | Rank | Without it |
|---|---|---|
| **A hammered dulcimer of the engine's own, or a full sampled one.** The own `cimbalom` measures 15.5 dB from a real dulcimer and decays five times too slowly [R M4] | important: it is the strand's signature colour | the General MIDI dulcimer (one layer, no rolls, no damping) |
| **A frame drum rated positive.** The sampled one is weak against the one reference found; there is no own model | important | the weak library, stick and muted strokes; or the concert bass drum and shaker |
| **A wooden flute or whistle.** Recorders rated weak to negative; the own `nai` is a pan-flute model | nice to have | `nai`, or the concert flute without vibrato |
| **A loop seam check** in the registry (above) | built: `master.loop_seam`, on at Master | the written-music side stays with the reviewer, form.md R4 |
| **A listening cut for the site**: a loop asset has no ending, so a track page needs two cycles and a fade, or the one-pass render with its natural tail | open | the one-pass master (`tools/v2.py master`), which ends on the turn's ring-out |
| **A layer mark the checks read**: which track belongs to which delivery layer is declared in `mix.marks.loop_layers` (the loop tool reads it); no check verifies that a layer never falls silent | nice to have | the reviewer's goals in parts.md R1 and palette.md R1 |

## Open issues

1. Every threshold is hand-tuned and uncalibrated: no game loop has been made or judged by ear yet.
2. ASWG-R001 itself was not opened; its numbers are read through an ITU report excerpt and a summary [V S8, excerpt].
3. The three book sources were cited from prior knowledge [B]; the passages on loop length should be checked before the ranges are narrowed.
4. The dulcimer and frame-drum ratings rest on lossy previews of one instrument each.
5. Whether -16 LUFS suits the owner's game is the game's mixer's question; it is a starting level.

## Sources

**Books** [B, not re-opened]
- S1. K. Collins (2008), *Game Sound: An Introduction to the History, Theory, and Practice of Video Game Music and Sound Design*, MIT Press: loops as a consequence of memory limits; listener fatigue; variability in game music.
- S2. W. Phillips (2014), *A Composer's Guide to Game Music*, MIT Press: linear loops and their techniques (perpetual development, compositional dynamics, succession of variations, repeating figures, slow textures); repetition fatigue; vertical layering (additive, interchange); horizontal re-sequencing; stingers.
- S3. M. Sweet (2014), *Writing Interactive Music for Video Games: A Composer's Guide*, Addison-Wesley: vertical remixing, horizontal resequencing, how many layers, harmonic and tempo considerations.
- S17. ISO 226:2003, Normal equal-loudness-level contours: the ear's greatest sensitivity at about 2-5 kHz.

**Opened in this session** [V] (2026-12-11)
- S4. M. Martins (2012), "Rethinking the audio loop in games", Game Developer: https://gamedeveloper.com/audio/rethinking-the-audio-loop-in-games
- S5. W. Phillips (2021), "Pure vertical layering for game music composers (From Spyder to Sackboy: GDC 2021)", Game Developer: https://www.gamedeveloper.com/game-platforms/pure-vertical-layering-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-
- S6. W. Phillips (2021), "Game Developers Conference: ask me anything about being a video game music composer", Game Developer: https://www.gamedeveloper.com/disciplines/game-developers-conference-ask-me-anything-about-being-a-video-game-music-composer
- S7. "Introduction to Contemporary Dynamic Music Techniques", chapter 3 of a University of Leeds doctoral thesis (White Rose eTheses 27365), quoting Sweet (2015 printing, pp. 159, 163), C. Thomas (2016), *Composing Music for Games*, pp. 98, 109, 116, and Stevens and Raybould (2016), *Game Audio Implementation*, pp. 391-395: https://etheses.whiterose.ac.uk/27365/1/Chapters/Chapter%203/Chapter%203.html
- S16. The repositories of Battle for Wesnoth (https://github.com/wesnoth/wesnoth, `data/core/music`, commit 9b3950b; the project is GPL 2 or later, its newer music also CC BY-SA) and 0 A.D. (https://github.com/0ad/0ad, `binaries/data/mods/public/audio`, commit 61a3b95; its LICENSE.txt: CC BY-SA 3.0, Wildfire Games).
- S19. Freesound: "Multi-sampled Hammered Dulcimer" by iternetcone (pack 19445; sound pages state Attribution 4.0): https://freesound.org/people/iternetcone/sounds/342925/ ; frame drum one-shots by cabled_mess (pack 19602; sound pages state CC0): https://freesound.org/people/cabled_mess/sounds/345635/ ; Versilian Community Sample Library, instrument list and licence: https://versilian-studios.com/vcsl/

**Read as search-result excerpts only** [V, excerpt]
- S8. Sony Interactive Entertainment, Audio Standards Working Group, ASWG-R001 (loudness of game titles), through Report ITU-R BS.2054-4 (https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2054-4-2014-PDF-E.pdf) and a 2026 summary of game loudness guidance (https://voxbooster.com/blog/game-loudness-lufs-compliance-statistics-2026/), which also cites the Game Audio Network Guild's IESD recommendation (-24 LUFS consoles, -16 mobile).
- S9. "Render second pass when bouncing", Steinberg forum (https://forums.steinberg.net/t/render-second-pass-when-bouncing/661814); "Making a track loop" and "Looping a sound with reverb causes a pop at loop", gamedev.net. [R] `engine/gameloop.py` and `tools/game_loop.py` (the engineering pass of 2026-12-11).
- S10. Unity Learn, "Audio mixing" (https://learn.unity.com/tutorial/audio-mixing-1).
- S11. R. Bridgett, "Notes from the mix: Prototype 2", Game Developer (https://gamedeveloper.com/audio/notes-from-the-mix-i-prototype-2-i-).
- S12. The Dota 2 wiki's "Music" page (its text reached only as an excerpt; the page answered 402) and a 2015 music-pack changelog on the Steam Workshop listing `laning_01_layer_01` to `_03` files.
- S13. "Game composer Winifred Phillips", Mix (https://www.mixonline.com/recording/game-composer-winifred-phillips-429243).
- S14. Audiokinetic community Q&A on Wwise music segments (entry and exit cues, pre-entry and post-exit, exit at next bar or cue): https://www.audiokinetic.com/qa/6608/music-playlist-doesnt-loop-well
- S15. "How I made Into the Breach's soundtrack", PC Gamer (https://www.pcgamer.com/how-i-made-into-the-breachs-soundtrack/).

**In this repository** [R]
- S18. docs/v2/instrument-research.md; `engine/third_party.json` `bank.ratings`; `engine/bank.json`.
- S20. docs/genres/cinematic_hybrid/ and docs/genres/chamber_score/ (the orchestral EQ rows, the game-scoring strand, `chamberscore_ref`).

**Measurements made for this genre** [R] (2026-12-11)
- M1. `gameloop_open`: `tools/refcurve.py measure` on 80 tracks (Wesnoth 26, 0 A.D. 54; the selection rule is in "Catalogue measurements"); `engine/targets.json`.
- M2. `gameloop_ref` and the album table: `tools/refcurve.py catalogue` on the 18 releases of `data/catalogue_references.json` `albums.game_loop` with `--min-length 60` (365 tracks; `catalogue_stats.py targets` prints the command with `--min-length 30`, which gives 382 tracks and a curve within 1 dB); `tools/catalogue_stats.py albums game_loop`.
- M3. Per-set lengths, loudness and range with ffmpeg's `ebur128` filter on the same files, in-play against battle tracks.
- M4. `tools/librarian.py measure`, `ab`, `rate` for `dulcimer.msgeneral` (role hammered_dulcimer) and `perc.framedrum.vcsl` (role frame_drum); results in `engine/third_party.json`. The reference recordings of M1 and M4 are recorded there as `refs-gameloop-wesnoth`, `refs-gameloop-0ad`, `refs-gameloop-dulcimer` and `refs-gameloop-framedrum` (links, sizes, sha256; about 340 MB, optional, analysis only).
- M5. Bar lengths in samples: a 4/4 bar is 10,584,000 / bpm samples at 44.1 kHz and 11,520,000 / bpm at 48 kHz; both are whole numbers at 80, 90, 96 and 100 bpm (and at 72, 75, 120), not at 92.
