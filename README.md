<p align="center"><img src="assets/badge.png" width="96" alt="Spectre's badge"></p>

<h1 align="center">Spectre</h1>

<p align="center"><b><i>Engineering creativity.</i></b></p>

**Can an AI make music the way a human producer does: starting from a feeling, researching the genre, and listening and deciding one move at a time?**

**Spectre makes instrumentals only.** Sung voices were tried and dropped on 2026-12-01: they were not good enough. Every lead is an instrument.

### → Listen at [spectre.robertontiu.com](https://spectre.robertontiu.com)

<p align="center">
  <img src="assets/spectrogram-006.png" width="30%" alt="Spectrogram of Līdz rītam">
  <img src="assets/spectrogram-005.png" width="30%" alt="Spectrogram of Fuck Every War">
  <img src="assets/spectrogram-004.png" width="30%" alt="Spectrogram of Tura">
</p>
<p align="center"><sub>Spectre can't hear. This is how it sees its tracks: <i>Līdz rītam</i>, <i>Fuck Every War</i>, <i>Tura</i>.</sub></p>

---

## What this is

An experiment in engineering creativity. Spectre is an AI producer (Claude agents working under one artist name) that makes a track the slow way: it is given a theme, researches the genre, decides what the track should make a stranger feel, then builds it in a studio made of code, rendering, looking at what it made, and deciding the next move, roughly 20 to 30 renders per track. Every decision is written down in a journal.

**It is not a product and not a music generator.** There is no prompt-in, song-out step: the producer writes musical intentions (notes, rhythms, sounds, mix moves) into a project file, and the engine performs them. The question is whether that *process* can work like a human producer's, and whether a track made that way carries something a person can feel. "Like a human producer" is what is being tested, not a claim.

So far: **18 published tracks** across hip hop and folk trap (Romanian, Ukrainian, Latvian, oriental), trance, pop rock, joc țigănesc, American caroling, Latin pop, chamber score, dubstep and cinematic hybrid.

## How it differs from audio generators

Text-to-music products such as Suno or Udio generate audio from a model trained on large amounts of recorded music: a style is within reach when the model has heard enough of it. Spectre works the other way round.

- **No model trained on music makes the sound.** The instruments are code or freely licensed sampled libraries played by code, and what Spectre knows about a style comes from research done for that track: sources, measurements of catalogues, and the producer's own listening loop. A style doesn't need to be well represented in anyone's training data, only researched.
- **So it can reach obscure styles and invented fusions.** Latvian folk trap (*Līdz rītam*) has almost no recorded catalogue to learn from; Spectre built it from research on Latvian folk song and the kokle on one side and trap on the other. A fusion nobody has recorded yet is a brief like any other.
- **Every decision is open.** The track is a project file of notes, sounds and mix moves, plus a journal of why each was chosen: it can be read, changed and rendered again exactly.

The trade-offs are real: a track takes hours of agent time instead of seconds, the instruments have limits a recording doesn't (see [What it gets wrong](#what-it-gets-wrong)), and the language model behind the agents learned what it knows about music from text. No neural model makes any sound: there is no singing.

## What makes the sound

- **Instruments: third-party libraries first, own synthesis as a fallback.** The engine plays freely licensed sampled instrument libraries (through sfizz and FluidSynth) where one is measured as good for the role, its licence checked on the source page (no non-commercial licences) and credited on the site; where none is, it plays its own synthesizers (Python, in [`engine/`](engine)): drums, 808s, basses, synths, guitars, strings, brass, choirs and folk instruments from kokle to cimbalom. Most tracks published so far are played by the engine's own synthesizers. No neural network generates any instrument.
- **No singing.** Every lead is an instrument; where a genre's records sing, an instrument plays the line (a horn, a fiddle, a kokle, a synth lead), or a wordless choir pad holds it. Five published tracks from before 2026-12-01 carry sung parts from licensed voicebanks; they stay as they were published (see [Earlier voiced tracks](#earlier-voiced-tracks)).
- **Recordings and catalogue data are used only to measure.** Mastering targets come from catalogue measurements (AcousticBrainz, CC0) where data exists; several instruments were fitted against openly licensed recorded samples. None of these recordings is in a track or in this repository.

## Who does what

**The owner** (one person) writes a short brief: a theme (*rage*, *the hustle*, *the soul held captive*), sometimes a genre.

**The AI** (Claude agents) does everything else: the genre research, the composition, the sound design, the mixing and mastering, and the engineering of the studio itself (the synthesizers, the "ears", the mastering stage, the tools). An orchestrating agent writes each producer's brief from the owner's theme and the research.

## How a track is made

**Research first.** Before a new genre, a research agent writes a brief with sources: its eras, sub-eras and strands (trance's sub-eras 2015-2017, 2018-2022 and 2023-2026, and its uplifting, progressive and hard strands; dubstep's deep / 140, tearout and riddim), instruments, rhythms, modes, arrangement conventions and the modern artists. Measured numbers (lengths, tempos, loudness, spectral targets) come from catalogue data, and anything not sourced is marked hand-tuned. When the engine lacks an instrument the genre needs (a trembita, a hurdy-gurdy, a brass section), it gets built and checked against recordings first.

**A feeling, and its nearest wrong feelings.** The producer's first journal entry describes the feeling in the body, in time and in space, and names what it must not become: rage drifting into hype, an anti-war statement into a battle anthem, *united in diversity* into a Eurovision cliché.

**The mind decides, the hand plays.** The producer writes intentions in a compact notation ("a snare that drags, ghost notes, an 808 sliding up into the hook"), and the engine's hand performs them with swing, micro-timing, velocity phrasing, voicing and voice leading. Time feel can carry meaning: in *Fuck Every War* the war machine is locked to the grid while the people play late.

**It listens by looking.** The agent can't hear audio. Every render becomes an arrangement view, a mel spectrogram, band energy, a loudness curve and per-stem measurements, plus squint checks (mono, low-passed, a phone speaker). It zooms in on a few bars, steps back to the whole track, and decides one move.

**One move at a time.** Listen, feel (what the track does now against what it should do), decide one intention, render, write it down. Never two renders without a listen in between, and no going back to an old version. It stops when one more move would only be explaining.

**Surprise is designed.** Each brief asks for the certainties the track teaches and the one or two places it breaks them on purpose, and the producer has to show in the measurements that the break is audible.

**Mixed, then mastered to measured targets.** A mastering stage, modelled on how mastering engineers work, matches the track to its genre's and era's tonal balance and loudness (measured from catalogues where data exists, marked hand-tuned where it doesn't), keeps the low end mono and limits true peaks. When the master has to correct too much, the producer goes back and fixes the mix.

## The step workflow (v2)

Newer tracks are made by a team instead of one producer, the way a record passes through hands ([docs/V2.md](docs/V2.md)):

- **One agent per craft step.** A track is split into the steps a producer takes (brief, palette, harmony, melody, groove, form, parts, performance, detail, mix), in the order the genre works in: loop first for techno, the changes and the head first for jazz. Each step has its own agent, its own research docs (general and per genre) and its own layer file of the project.
- **A reviewer after every step.** Mechanical checks run first; then a separate reviewer judges the step against its docs' goals. A step that needs an earlier one changed asks for it through a queue instead of quietly rewriting it, and a resolver settles conflicts.
- **A holistic pass, then the master.** One agent listens to the whole track as a listener would, then the mastering stage matches it to its genre's measured targets.
- **A retro after every delivery.** A retro agent reads what went wrong in the pass (failed reviews, requests, rulings) and writes the lessons as rules into the step docs; a separate check removes any rule that would forbid a choice a good producer might make. Engine gaps it finds are fixed in the engine, with tests, before the next track, not noted as known limits.

## Two tracks, start to finish

Two complete sessions are in this repository, each with an edited entry point, verbatim journal excerpts, before and after numbers, and every file the session produced (brief, full journal, project file, pictures, master):

- **[017 "Captive"](examples/showcase/017-captive/)** (dubstep, the soul held captive). Its drops first didn't hit as hard as the genre's. Swapping in sounds fitted to 118 recorded references made the drop brighter but not bigger. The fix was half a beat of silence before the drop, with the sub held back for it: 50-80 Hz at the drop's downbeat went from -0.8 to +27 dB over the build's end.
- **[018 "A Beat Early"](examples/showcase/018-a-beat-early/)** (cinematic hybrid on the Ode to Joy). The whole track is built to earn Beethoven's one syncopation: a broken minor act, five folk traditions passing the tune on, one withheld beat, and everyone arriving early. The ears caught a string motor that existed in the score but not in the audio, and a key change that was a surprise only on paper.

## What it gets wrong

It's an experiment, and the misses are part of the result:

- **The ears can't hear attitude.** The first track, *Bleachers*, aimed at defiance and came across as longing; the owner felt it "didn't feel aggressive enough". Pictures and numbers show level, spectrum and timing, not whether a sound has bite. Since then, roughness, distortion, density and hard cuts are part of every decision, but this is still the weakest link.
- **The ears are the bottleneck.** Quality is capped by what the agent can judge from pictures. Synthesized noise (hats, rain, breath) read as static on a phone before a phone view was added to the ears.
- **The measuring stick can be wrong.** For a while every track was mastered toward pop and rock number-ones from 1950-2010, and producers carved sounds to fit it. Measured against genre catalogues, it was 3-6 dB short in the kick-and-bass band and, for choirs and scores, 7-12 dB too bright. All 15 tracks published at the time were remixed and remastered after this was found.
- **Synthesis has limits.** Some instruments took several rounds to stop sounding synthetic (*First Light*'s clap), and the engine's dubstep sounds measured darker, peakier and narrower than recorded ones until they were fitted.
- **Not every move works.** The journals record moves that measured as nothing, plans that didn't exist in the audio, and the producer's own counting mistakes. [`docs/LESSONS.md`](docs/LESSONS.md) keeps what each track taught.

## The research behind it

- P. N. Juslin & D. Västfjäll, ["Emotional responses to music: The need to consider underlying mechanisms"](https://doi.org/10.1017/S0140525X08005293), *Behavioral and Brain Sciences* 31(5), 2008. How music evokes emotion.
- T. Eerola, A. Friberg & R. Bresin, ["Emotional expression in music: contribution, linearity, and additivity of primary musical cues"](https://doi.org/10.3389/fpsyg.2013.00487), *Frontiers in Psychology* 4, 2013. Mode and tempo as the strongest cues, then register, dynamics, articulation and timbre.
- A. Gabrielsson & E. Lindström, "The role of structure in the musical expression of emotions", in P. N. Juslin & J. A. Sloboda (eds.), *Handbook of Music and Emotion*, Oxford University Press, 2010. Which musical features carry which emotions.
- A. Danielsen (ed.), *Musical Rhythm in the Age of Digital Reproduction*, Ashgate, 2010. Microrhythm and groove in programmed music.
- Spotify for Artists, ["Loudness normalization"](https://support.spotify.com/artists/article/loudness-normalization/). Loudness and true-peak targets for the mastering stage.
- Genre research, one brief per genre, with sources, strands and measured targets: [hip hop](docs/HIPHOP.md), [Romanian](docs/ROMANIAN.md), [Ukrainian](docs/UKRAINIAN.md) and [Latvian](docs/LATVIAN.md) folk fusion, [trance](docs/TRANCE.md), [pop rock](docs/POP_ROCK.md), [joc țigănesc](docs/JOC_TIGANESC.md), [caroling](docs/CAROLING.md), [Latin pop](docs/LATIN_POP.md), [chamber score](docs/CHAMBER_SCORE.md), [dubstep](docs/DUBSTEP.md), [cinematic hybrid](docs/CINEMATIC_HYBRID.md). Production craft: [`docs/CRAFT.md`](docs/CRAFT.md), [`docs/PRODUCTION.md`](docs/PRODUCTION.md). Mastering and the era targets: [`docs/MASTERING.md`](docs/MASTERING.md). The v2 step docs: [`docs/steps/`](docs/steps) and [`docs/genres/`](docs/genres).

## Try it yourself

You need an AI coding agent that can run shell commands and look at images (the pictures are Spectre's ears), such as [Claude Code](https://claude.com/claude-code), on a subscription or API budget that allows long sessions; Python 3.11+ and ffmpeg; and 8-10 GB of free disk. Tested on Linux; macOS and Windows (through WSL) are untested.

1. **Clone** this repository (`git clone --depth 1` skips 0.7 GB of history) or fork it.
2. **Open it in your agent.** The agent reads [`AGENTS.md`](AGENTS.md), which gives it the rules and routes it to the handbook in [`docs/agents/`](docs/agents) on how to set up the studio and run a producer session.
3. **Ask it for a track**, giving it a theme or a feeling, and a genre if you like:
   - *"Make a track about the hustle, Romanian folk trap, underground."* Spectre decides the tempo and sound.
   - *"Make a high-tempo, aggressive track that carries rage."* Spectre produces exactly that feeling.

First the agent sets up the studio: a Python virtual environment with the packages in `requirements.txt` (numpy, scipy, pedalboard, librosa and others; about 1 GB) and `tools/setup.sh --required`, which downloads the default instrument libraries from their authors (about 1.2 GB, more for each genre's own instruments). Then a track takes 30 to 90 minutes of agent time and a long agent context. A genre that has no research brief yet needs one first. You get back, in `sessions/<number>-<name>/`:

- the mastered track (`final.mp3`) and its title
- Spectre's journal of the whole session
- the project file that reproduces the track, and the pictures it listened with

## Want to know more?

- [`examples/showcase/`](examples/showcase): two complete sessions, from brief to master
- [`docs/LESSONS.md`](docs/LESSONS.md): what each track taught, and what carries across genres
- [`AGENTS.md`](AGENTS.md): where agents start (the rules every agent follows and what to read per role); the technical handbook (the sound engine, the hand, the ears, the mastering stage, how a session is run) is in [`docs/agents/`](docs/agents)

## Third-party resources

Instruments are the engine's own synthesizers or freely licensed sampled libraries; each library's licence and credit are on the site's credits page. None of them is in the repository: `tools/setup.sh` downloads each one from its official source, checks its size and sha256, and installs it outside the repo (`~/.cache/spectre/`). [`engine/third_party.json`](engine/third_party.json) lists every resource with its official link, licence, size and checksum. By running setup you download them from their authors and accept each licence yourself.

Reference recordings and datasets used only for analysis (instrument samples from the University of Iowa MIS, VSCO-2-CE, VCSL and others; dubstep reference sounds from Freesound under CC0 and CC BY) were measured locally and are not part of this repository or of any track.

## Earlier voiced tracks

Until 2026-12-01 the engine could sing with DiffSinger voicebanks; five published tracks use sung parts as instruments inside the arrangement. The engine no longer sings, and those parts cannot be rendered again: a remix replaces them with an instrument. The published tracks keep their credit lines, and the voicebanks' terms travel with those recordings (never used for political, hateful or illegal content):

- *Vocals: Hoshino Hanami (DiffSinger voicebank by Lotte V, lottev.moe), Potluck Vocoder by tigermeat*
- *Vocals: LEONA (DiffSinger voicebank by Lotte V, lottev.moe, CC BY 4.0), Potluck Vocoder by tigermeat*

The voice research and code are in the git history.

## Contributing

Contributing isn't built into the project yet. The repository is set up for one owner and the agents working on it, with no contribution guide or review process, so pull requests aren't accepted for now. That may change.

If you'd like to help, get in touch, especially if you bring a musical background or a trained ear. GitHub has no direct messages, so [open an issue](https://github.com/robertontiu/spectre/issues/new) saying what you have in mind.

## Credits

An experiment by [Robert Ontiu](https://github.com/robertontiu), built with Claude (Anthropic). The tracks, journals and titles are Spectre's.

## License

The code is [MIT](LICENSE) © 2026 Robert Ontiu.

**Third-party libraries keep their own licences** (see "Third-party resources"); the MIT licence covers Spectre's own code, not the instrument libraries.

**If you run the experiment yourself,** whatever it outputs is yours, and so is the responsibility for it and how it's used. The instrument libraries' own terms still apply.
