# Repository map

Moved from AGENTS.md (section 2). Back to the router: [AGENTS.md](../../AGENTS.md); the agent handbook files are in `docs/agents/`.

```
engine/
  instruments.py  synthesized instruments: drums, 808/bass/lead (mono, glide), keys, pads, strings, choir, bells,
                  plucks, organ, folk instruments, textures (vinyl, tape, rain), transition fx (riser, impact, reverse cymbal,
                  pitch riser); trance (clubkick, supersaw, trancebass); pop rock (acoustic kit, eguitar, cleanguitar,
                  ebass, vox: a wordless formant voice); handclap (several hands out of time; replaces the old clap);
                  lăutar band (acguitar: dry acoustic guitar with a modal body; toba: bass drum with a cymbal on top)
  chamber.py      chamber-score instruments modelled on measured recordings: `celesta`, `glockenspiel`, `vibraphone`,
                  `cello`, `viola` (the violin's waveguide with measured bodies), `strings_section` (several bowed players
                  per line), `bell` `"clean"` (docs/MANUAL.md "Chamber score instruments", examples/chamberscore/)
  violin.py       the bowed violin (`violin`): a waveguide string bowed through a friction curve (numba), a modal violin
                  body, articulations written after the note length (grace, mordent, trill, slides, double stops...)
  singer.py       voices: `singer` (sings words; parses the lyrics and hands the line to svs.py, its only source) and
                  `vox2` (improved wordless voice: LF glottal source, consonant onsets for chops); see docs/MANUAL.md "Voices"
  svs.py          `singer`'s singing voice synthesizer (`"source": "svs"`, the default): DiffSinger voicebanks, ONNX, CPU;
                  OpenUtau's code path, seeded and phrase-cached, deterministic; banks in ~/.cache/spectre/svs (never in git);
                  the male voices (`sing_up`): Hanami sung an octave up and moved down inside the synthesizer
  lang_es.py      Spanish letters to DiffSinger phonemes for svs voices with `"lang": "es"` (Hanami; docs/voice/languages/es.md)
  voices.json     the svs voice catalogue: ids, banks, licences and credit lines, tags (docs/voice/VOICES.md)
  third_party.json  every third-party resource (voicebanks, vocoder, Whisper models, reference recordings, the
                  instrument bank's sampled libraries and its players sfizz and FluidSynth): licence, official link or
                  manual steps, size, sha256, install location, search hint (tools/engine_assets.py)
  bank_files/     one file per bank library: its pinned sample files (path, size, sha256, link), named by the
                  library's entry in third_party.json
  manifest.py     reads and writes third_party.json with the bank_files lists inline (a lock and atomic writes)
  bank.py         the instrument bank (docs/V2.md section 8; docs/MANUAL.md "Bank instruments"): track types `bank` and
                  `bankkit`, definitions and genre pools resolved, licence checks and validation, MIDI messages
                  (articulations, keyswitches, pedal, legato), the sfizz and FluidSynth players (each render in a child
                  process), on-demand install, credits
  bank.json       the bank's allowed licences and its instrument definitions (sampled and own-synth fallbacks)
  hand.py         the hand: step/note/chord notation parser, swing, humanization, voicing, rolls, arps
  studio.py       project loader, arrangement scheduler (`performed`: the performed note events, also read by
                  tools/export_midi.py), track rendering, fx, sends, sidechain, section automation and transitions,
                  quick master, CLI (render / listen / master)
  ear.py          the ears: arrangement lanes, mel spectrogram, band energy, loudness, per-section stats,
                  warnings; zoom view with onset grid and timing roll
  clarity.py      ears for stems (`listen --clarity`): a section re-rendered in memory, layer census, masked and own
                  share per stem, occupancy, low-mid build-up, crest, flags against the genre's EQ map, stack view
  seams.py        ears for form (`listen --seams`, `listen --coherence`; analysis only): the step and the preparation
                  at every section boundary, flags for forced seams; section x section motif, pitch, palette and timbre
                  similarity, flags for a track split into two songs (docs/PRODUCTION.md 4b)
  tension.py      ears for the ride (`listen --tension --events --loops --ring`; analysis only): a per-bar tension
                  curve and the rise of every respiro into its drop; events the loop did not predict (freezes, kick
                  stops, fills, hits) and their approach; runs of near-identical bars; persistent ringing tones named
                  by stem (docs/PRODUCTION.md 4c)
  oversample.py   every waveshaper's oversampling (8x, 16x for the hottest stages; a cascade of 2x Kaiser FIRs) and
                  antiderivative antialiasing (ADAA1); `shape`, `tanh_norm`, `tanh_gain`, `knee_clip`, `oversampling(k)`
                  (docs/MANUAL.md "Oversampled distortion"; tools/test_oversample.py)
  mixbus.py       production (opt-in): stacks (`layers`), role EQ presets from eqmaps.json, group buses, named returns
                  (several reverbs/delays, filtered, ducked), fx ott / dyneq / clip / mseq, correlated humanizing
  synth.py        production sounds: `supersaw` model 2 (Szabo), `polysynth` (LFOs, envelopes, drift), `sub`, kick
                  layers (`kicksub`, `kickpunch`, `kickclick`), `metalhat` (tonal hats), `air`
  acid.py         `acid`: a 303-style monophonic line (accent coupled to filter envelope and level, slide, resonant
                  18/24 dB zero-delay ladder, drive); numba
  tr909.py        `snare909`, `clap909`, `ride909`: TR-909-style drums fitted to a recorded TR-909
                  (examples/production/modern/measure909.py)
  spacefx.py      `shimmer` (pitch-shifted feedback reverb), `granular` (grain cloud / freeze / stretch) as fx and return
                  types, `suppress` (dynamic resonance suppressor); numba; section automation curves come from studio.py
  bass.py         bass-music voices: `fmgrowl` (2-4 op FM), `wavetable` (position morph, built-in tables), `sampler`
                  (plays audio rendered from another track: resampling); tempo-synced per-note modulation (`mod`, note
                  values, `/r=` tokens); the formant (vowel) filter; numba
  bassfx.py       bass-music fx: multiband container, fold, asym, hardclip, comb, flanger, resonator, vocoder,
                  autofilter, autopan, vowel; gated reverb for returns
  dubstep2.py     bass music fitted to recorded references (2026-11-26): track `"preset"`s (data in bass_presets.json,
                  fitted by examples/production/dubstep-v2/fit.py), fx `curve`, `transient`, `widen`; the stereo
                  transitions of `"fx_model": 2`
  psy.py          psytrance: `sleighbells`, `zap` (pitch-dive); docs/MANUAL.md "Psytrance"
  techno.py       techno fitted to recordings (2026-11-26): `kick909`, `hat909`, `openhat909`, `tom909`, `rim909` (fitted
                  to a recorded TR-909), `conga`, `bongo` (strokes open, slap, mute, bass), the `rumble` return type (kick
                  -> reverb -> distortion -> low-pass, ducked on the kick's hits) and a track's `"rumble"` helper,
                  free-running patterns (`"free": true`); presets `hardkick`, `hoover` in techno_presets.json (fitted by
                  examples/production/techno/)
  jazz.py         the jazz rhythm section fitted to Iowa MIS recordings (2026-11-28): `upright` (pizzicato), `jazzride`,
                  `jazzhat` (foot, stick), `jazzsnare` (stick, rimshot, cross-stick), `brushes` (sweep, tap, slap),
                  `jazzkick`, `jazztom`, `archtop`, `jazzpiano`; data in jazz_data.json (fitted by examples/production/jazz/fit.py) and jazzpiano_data.json (piano_fit.py);
                  docs/MANUAL.md "Jazz, fitted"
  sax.py          `sax`, the solo jazz saxophone (tenor, alto; 2026-11-29): an additive line, one oscillator bank per
                  phrase (slurs without re-attack, scoops, falls, doits, grace notes, late vibrato, breath, subtone,
                  growl); data in sax_data.json (fitted by examples/production/jazz/sax_fit.py); registered in
                  instruments.py as a MONO voice; docs/MANUAL.md "Jazz, fitted"
  orchestra.py    the cinematic orchestra and trailer sounds: `brass` and `woodwind` (measured additive model, data in
                  orchestra_winds.json from examples/production/cinematic/fit_winds.py), `timpani`, `bassdrum`, `taiko`,
                  `suscymbal` (fitted by fit_drums.py), `braam`, `impact`, `whoosh`, `shepard`, `vox2choir`, `accordion`;
                  the double-bass section is in chamber.py, the `hall` return in spacefx.py
  eqmaps.json     the genre EQ maps as data (per role: high-pass, cut and owned regions; core roles), from the genre docs
  master.py       the release mastering stage (see docs/MASTERING.md)
  genres.json     genre configurations (target curve, loudness and mastering settings, length, form, tempo, sources);
                  `studio.py master --genre <name>`, no default genre
  targets.json    the era target curves with provenance (written by tools/refcurve.py; docs/MASTERING.md "Era targets")
  v2/             the v2 workflow (docs/V2.md): steps.json (the step library: 12 steps, their layers, the Song and
                  Loop merges, bass homes, models, the ledger cap), library.py, workflow.py (genre workflow schema,
                  loader, validation), layers.py (the layered project: ownership map, merge, split, validate; studio.py
                  renders a session folder through it), ledger.py, scorecard.py, session.py (init, snapshots, the
                  ownership diff, step-begin / step-end), queue.py (requests, the reopen graph and its caps, smart
                  invalidation, review rounds, `next`), resolver.py (genre tie-breaker, rulings, the rulings log
                  docs/v2/rulings.jsonl), checkrun.py (a unit's mechanical checks through engine/checks, for
                  invalidation), packs.py (the step, reviewer, resolver and holistic input packs), leadmode.py
                  (instrument | vocal_ready | voice; guide MIDI, reference stem, vocal window, fills between
                  phrases), remix.py (reopen a finished track as a new pass: remaster, remix, new version); CLI
                  tools/v2.py
  checks/         the check registry (docs/MANUAL.md "Checks"; engine/checks/README.md): base.json (ids, steps,
                  severities, thresholds and their sources), config.py (genre checks.json resolution), ctx.py,
                  music.py / audio.py / master_checks.py / holistic.py / genre.py (the checks), views.py (per-step
                  views: JSON + PNG); run by session.py step-end and tools/v2.py check | view; a genre group adds
                  its own checks in genre_<group>.py (auto-imported) with their base entries in base.d/<group>.json
                  (merged into base.json, may only add ids)
  genres/<genre>/checks.json  a genre's check settings: extends base.json, per-check and per-step overrides with
                  reasons, views
  genres/<genre>/pool.json  a genre's instrument pool: the bank definitions it uses, by role, with overrides and
                  own-synth fallbacks (docs/MANUAL.md "Bank instruments"; validated by `engine_assets.py bank check`)
  genres/<genre>/workflow.json  a genre's v2 workflow: units in order, merges, skips, loops back, priority, bass
                  home, models per step (jazz_swing_combo)
  gallery.py      dev tool: spectrogram gallery of every instrument (sanity-check sound design)
  solos.sh        diagnostic: per-track RMS and band levels via solo renders (written by the producer in session 002)
docs/
  V2.md           the v2 specification (owner-approved): steps, review, ledger, layers, checks, queue, instruments,
                  lead modes, models
  steps/          the v2 shared step library: one knowledge doc per step (rule ids tagged [tool] / [judge] / [guide]),
                  README.md (rule ids, rule room, how genre configs override, how reviewer docs derive); review/<step>.md
                  the reviewer docs ([judge] goals only)
  genres/<genre>/ a v2 genre: README.md (research, sources, pool and lead modes), <step>.md genre configs,
                  review/<step>.md genre reviewer goals, workflow.md; machine side in engine/genres/<genre>/
  review-goals.lock.json  hashes of every [judge] rule's text, for tools/docs_lint.py's drift check
  v2/             v2 research: producer-workflow.md (the step library's basis), instrument-research.md and .json (the
                  librarian's per-instrument findings), control-run1-analysis.md (rule room from 024-027); rulings.jsonl
                  (the resolver's rulings log, written by tools/v2.py resolve apply)
  agents/         the agent handbook AGENTS.md routes to (project, repo map, engine rules and setup, session workflow,
                  track storage, git, known limits)
  MANUAL.md       the studio manual the producer agent reads (project format, commands, how to read the ears)
  CRAFT.md        beat craft brief: groove, drums, 808, harmony, timbre, arrangement, transitions, mix
  MASTERING.md    mastering research brief and how master.py implements it
  LESSONS.md      what each session taught us; read before changing the agent prompt or engine
  voice/          voice research: VOICES.md (the svs voice catalogue, licences, what is missing), MIXING.md (mixing a
                  voice), GENERAL.md (speech and singing science, timing, intelligibility), languages/<code>.md
prompts/
  producer.md     the v1 producer agent prompt template (persona, brief, studio, stages, loop, finish)
  remix.md        the remix brief template (a published track brought to the production principles; v1)
  control/        control-test briefs given word for word to several runs (fixed-point.md) and their results (README.md)
  v2/             v2 session templates: step.md (a step agent), reviewer.md (Sonnet, [judge] goals and the output
                  only), resolver.md (Opus or Fable, the ruling JSON), holistic.md (the pass before master),
                  remix.md (the brief of a remix pass of a v2 track, docs/V2.md 7.4)
site/             the website (Next.js; Vercel, spectre.robertontiu.com); data/tracks.json is the canonical track list
                  (the showcase: one line per published track, with its fixed uuid); data/credits.json the bank libraries
                  the genre pools use (generated by `engine_assets.py bank credits --site`), shown with every track's
                  credits on /credits
tools/
  setup.sh        engine setup for a new environment: requirements, third-party resources, status (fails if one is missing)
  engine_assets.py  status / install / import of engine/third_party.json; push / pull of an optional private mirror;
                  `bank ...` (tools/bank_assets.py)
  bank_assets.py  the instrument bank's storage (`engine_assets.py bank`): status, check, activate the genres whose
                  pools setup installs, install, trim, the 20 GB budget (LRU outside the active pools), players (sfizz
                  built from source, FluidSynth), credits (site/data/credits.json), push to the mirror, librarian flags
  librarian.py    the bank librarian's tools: stage candidates, write their catalogue entry, measure spectrum and
                  envelope against reference recordings (analysis only), blind A/B pairs, the rating in the catalogue
  test_bank.py    the bank's tests: licences and validation, messages, both players, a CC0 instrument end to end,
                  trim and re-download, LRU budget, checksum failure, dead link to mirror or flag
  upload_track.py publishes a track: its uuid in tracks.json, its session files to the S3 bucket under that uuid,
                  verified; --check compares the bucket with tracks.json, --fetch restores a session folder
                  (docs/agents/track-storage.md)
  pestana_ltas.py derives the measured mastering curves from Pestana et al. (2013), Fig. 5 (see docs/MASTERING.md)
  refcurve.py     era target curves: from the open catalogue (MusicBrainz + AcousticBrainz, no audio) or from local
                  reference masters (analysis only); n, spread, provenance (docs/MASTERING.md "Era targets")
  catalogue_stats.py  the genre docs' catalogue numbers (album lengths, tempos, keys, est. loudness; trance radio
                  edits; era rows; the ReplayGain-to-LUFS calibration) and the commands that rebuild engine/targets.json
  export_midi.py  a project -> Standard MIDI File (format 1, one MIDI track per track, GM programs, drums on
                  channel 10, tempo map), from the events the render performs (`studio.performed`); what MIDI leaves
                  out in its docstring
  v2.py           the v2 session CLI: init, status, workflow show|validate, step-begin, own-check, step-end, ledger
                  add|show|check, scorecard add|show, merge, validate, split, render / listen / master passthroughs;
                  the queue: next, request, queue, unit-checks, step-pack, review-pack, review, resolve pack|apply|log,
                  holistic-pack, rulings; lead modes: lead-check, export-guide
  test_v2_flow.py the v2 flow tests: merges, bass split, queue, cycles, per-edge cap, budget, hard cap, ruling locks,
                  lost enqueue rights, packs (resolver only involved docs, reviewer no reasoning), vocal_ready export
  test_checks.py  the check registry tests on synthetic fixtures: config forms and resolution, statuses, base and
                  genre configs against the registry, views, step-end wiring, docs_lint; test_checks_<group>.py: a
                  genre group's checks on their own fixtures
  agent_usage.py  tokens, minutes and list-price cost of one sub-agent run from its transcript; --fill writes them into
                  a v2 scorecard entry (V2 7.5, 10)
  docs_lint.py    lints docs/steps and docs/genres against the registry and reviewer goals (rule ids and tags, goals,
                  drift against docs/review-goals.lock.json, [tool] checks, overrides, workflows, pools); CI
                  .github/workflows/checks.yml
  backup_sessions.py  copies running session folders (without WAVs) to the private mirror bucket and back
  remix/          remix and job tools: waitfree.sh (waits for a memory slot before a render, master or Whisper), stage
                  scripts, event check, Bark comparison, A/B delivery (tools/remix/README.md)
  v2_smoke.py     the v2 smoke test: v1 renders unchanged, layered = single-file renders, ownership diff, locks, ledger cap
  docsec.py       reads docs by section (toc, read, tail of a journal), so a stage agent loads only what its
                  stage needs (prompts/producer.md "READING MAP")
  humanref.py     measures how human singers time English syllables in the GTSinger corpus (the evidence in
                  docs/voice/GENERAL.md "Timing"; data cached in ~/.cache/spectre/refs, never committed)
  vocal_ref.py    a Romanian reference take (sung or spoken) -> phoneme timing per note for a voice part's `phon_ref`, and a
                  consonant/vowel report against our voice (Romanian wav2vec2 CTC, `w2v2-ro`; map / report / text / selftest)
data/
  catalogue_references.json  the reference lists behind the catalogue numbers and the era targets (MusicBrainz
                  release ids per genre and strand, tags and years; identifiers only, no audio; data/README.md)
sessions/
  NNN-name/       one folder per session: project.json, journal.md, mastered mp3, ear and master images,
                  README.md with the result. A local working area: published sessions live in the S3 bucket
                  under their track's uuid (docs/agents/track-storage.md); out of git since 2026-11-25
                  (.gitignore); `upload_track.py --fetch <id>` restores one
examples/
  anthem/         the verified melody of Romania's anthem: a piano check render, the CC BY-SA score it was read
                  from, the check scripts (transcription in docs/ROMANIAN.md, "Verified melody")
  chamberscore/   chamber-score instruments A/B (old stand-ins vs celesta, glockenspiel, vibraphone, cello, viola,
                  strings_section) and spectrograms against reference recordings (build.py)
  production/     the production upgrade A/B: First Light and Half of Me excerpts as published vs rebuilt with stacks
                  (mp3, clarity numbers, spectrograms; build.py); techno/: the techno drums, rumble, presets and the loud
                  master test fitted to recorded references (fit909.py, fithand.py, fitrumble.py, fitpresets.py, build.py,
                  mastertest.py, README with the numbers); dubstep/: the bass-music tools as A/Bs and a drop (build.py), the master test (mastertest.py); modern/: the modern-strand tools (shimmer, granular,
                  acid, 909, slide and accent, automated sounds, suppress) as short A/Bs (build.py) and the 909 fit
                  (measure909.py)
  production/jazz/  the jazz fit (fit.py: band tables, partials, upright decays) and check (check.py: synth against the
                  references, the piano for comping, spectrograms with --plots); piano_fit.py / piano_check.py
                  (`jazzpiano`); sax_fit.py / sax_check.py (`sax`: fit to refs-sax, distances against the clarinet
                  and trumpet stand-ins)
  joc/            lăutar band A/B (old fiddle vs violin, the violin's articulations, acguitar, toba, a tempo ramp; build.py)
  vocals/         svs/: the singer's voices (auditions in voices/, voices.py; male.py for the male ones), the DiffSinger trial (dsinger.py, build.py),
                  the mix study (blend.py), choir and vibrato tests (vibrato.py), Spanish and Romanian checks; the
                  wordless vox and vox2 on a trance hook and session 009's hook (mp3 only)
  engine-test.json  a small project that exercises most engine features (render it to smoke-test changes)
  trance-test.json, poprock-test.json  small projects that exercise the trance and pop rock sounds
  dubstep-test.json  a small project that exercises the bass-music tools (fmgrowl, wavetable, sampler, synced mods,
                  vowel, multiband, fold, hardclip, flanger, resonator, autofilter, a gated reverb return)
  techno-test.json  a small project that exercises the techno sounds (hardkick and its rumble, the 909 kick, hats, toms,
                  rim, congas and bongos with strokes, free-running 3- and 5-step loops, acid, the hoover preset)
  jazz-test.json  eight bars of medium swing at 120 bpm: ride, hat foot, brushes and stick snare, bop kick, walking
                  upright, archtop and piano comping, per-track `swing8`
  bank-test.json  bank instruments: a sampled CC0 ocarina by role and by def with keyswitched articulations, an
                  own-synth role and an own-synth kit (pool in bank-test/genres/banktest/; SPECTRE_GENRES_DIR)
  trance-modern-test.json  a small project that exercises acid, the 909 drums, shimmer and granular returns, suppress,
                  polysynth slide and accent, and section automation of instrument, fx and return parameters
```
