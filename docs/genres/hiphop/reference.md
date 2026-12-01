# Hip hop: reference (the v1 research, carried whole)

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

Two v1 documents, **copied unchanged** on 2026-11-30 so that nothing sourced or measured is lost in the move to v2:
- **Part 1:** the body of `docs/HIPHOP.md` (researched 2026-11-24 and 2026-11-25): configuration, the `hiphop` decision, aggressive hip hop, mixing the voice, layering and EQ carving, the era assessment of the master target, and "Granularity" A-I (waves, scenes, drill's cities, mastering per subdivision, bleeding edge, engine mapping, which brief uses which settings).
- **Part 2:** `docs/CRAFT.md`, the beat-craft brief (groove, drum vocabulary, the 808, harmony and melody, sound, arrangement, transitions, mix).

The step configs in this folder distil both into rules and cite sections by title ("reference.md, 'C. The waves'", "reference.md, CRAFT 3"). A step agent reads its step config and opens the sections it names.

Superseded by v2, marked in the step configs and not edited here:
- "A Spectre beat leaves the verses to a rapper who isn't there; its own voices are instruments": under V2 section 9 the default is an **instrument lead**; a beat for a rapper is `vocal_ready` mode; any voice (hook fragment, ad-lib, chop, choir pad) is opt-in ([README.md](README.md) "Lead mode").
- The folk-fusion strands (`folkfusion`, `ua_ethno`, `lv_folkpop`, `ro_fusion`) belong to the Romanian, Latvian and Ukrainian genres in v2; their rows stay here as evidence.
- "The engine has no buses yet" (Glue) predates the engine's buses (see "How to build it in Spectre" just below it, and MANUAL.md "Production").

Labels inside are v1's: **[M]** measured, **[S]** a named source, **[P]** from a professional trance producer's EQ map, **[H]** hand-tuned. Paths such as `docs/PRODUCTION.md` are relative to the repository root.

---

# Part 1: docs/HIPHOP.md

For sessions that make hip hop beats: boom-bap, hardcore and aggressive rap, and the trap-leaning end of the family. A vocabulary, not a rulebook. The craft itself (groove, drums, 808, harmony, transitions) is in docs/CRAFT.md; this file holds the researched configuration and what changes when the brief is *aggressive* hip hop rather than trap. Spectre has made six beats in this family (001-006): one boom-bap hybrid at 90 bpm (001) and five half-time trap tracks at 136-160 bpm (002-006).

## Configuration (researched 2026-11-24; engine: `--genre hiphop` in engine/genres.json)
| Setting | Value | Source |
|---|---|---|
| Length | **2:30-3:30** (no change) | Hip-hop hits in the Billboard Hot 100 top 10 averaged 2:48 in 2019 ([Billboard](https://www.billboard.com/?p=8514407); not re-verified, the page was unreachable); Spotify charting songs averaged about 3:00 in 2024, and hip-hop got 29 s shorter from 2018 to 2024, the largest drop of any genre (with Latin) ([Chartmetric](https://hmc.chartmetric.com/shorter-songs-trend-streaming-history/)); the shortest of the 2020 Billboard year-end top 30, a rap single, ran 2:35 ([Țînț & Drăgulin 2025](https://webbut.unitbv.ro/index.php/Series_VIII/article/view/11335)) |
| Form | intro 4, verse 16, hook 8, verse 16, hook 8, (bridge 8), outro 4; pre-chorus 4 optional; verses twice the hook's length; a traditional rap song is about **60-72 bars** | [eMastered, "Rap song structure"](https://emastered.com/blog/rap-song-structure). Bars are counted in the felt (half-time) bar for trap-leaning beats: Spectre's 136-160 bpm tracks ran 92-112 written bars |
| Tempo, boom-bap / hardcore pocket | **85-100 bpm**, swung 16ths; old-school East Coast 100-120, early West Coast 90-100 then 90-120 | Hip-hop catalog (1,185 tracks): median 105, middle half 92-130, 10th-90th percentile 82-147, editorial range 80-100; the median rose from 93 (2003) to 110 (2026) ([Mixgraph, hip-hop](https://www.mixgraph.io/bpm-for/hip-hop)); regional ranges from Prince Charles Alexander ([Berklee Today, 2022](https://college.berklee.edu/node/2512271)). The 85-100 window for a hard boom-bap pocket is craft (docs/CRAFT.md), inside those measured ranges |
| Tempo, trap-leaning | **130-150 bpm written, felt in half time (~70)**; median 144, middle half 140-150 | 178 trap (hip-hop) tracks ([Mixgraph, trap](https://www.mixgraph.io/bpm-for/trap-hip-hop)); Southern hip hop's double-time feel reads as 80 or 160 ([Berklee Today](https://college.berklee.edu/node/2512271)) |
| Meter and groove | 4/4; kick lands firmly on the 1 of a one- or two-bar phrase and moves around it; snare, rim or clap on the backbeat (2 and 4; on 3 in half-time trap); hats in 8ths or 16ths with a slight loose swing | [Berklee Today](https://college.berklee.edu/node/2512271); trap's half-time pocket from [Mixgraph](https://www.mixgraph.io/bpm-for/trap-hip-hop) |
| Rate of change | something changes every 4-8 bars; a section every 8 or 16 | **unsourced craft** (docs/CRAFT.md §6); the section lengths above are sourced |
| Role | the verses leave room for a rapper: a simpler beat, the 300 Hz-3 kHz zone clear; the hook is the fullest version of the beat; rap vocals sit dry and up front | section roles from [eMastered](https://emastered.com/blog/rap-song-structure); dry rap vocals ([Splice, Raman 2018](https://splice.com/blog/?p=4806)); the vocal zone is craft (docs/CRAFT.md §4) |
| Loudness of releases | hip-hop and pop masters run **-11 to -7 LUFS** integrated; 54 Billboard Global 200 top-10 songs (H1 2024) averaged -8.3 LUFS (sd 1 LU), max short-term -6; only 11 of 54 stayed under 0 dBTP, half sat between 0.00 and +0.75 dBTP; streaming normalizes to -14 (Spotify, Tidal), -16 (Apple), -13 (YouTube) | Ike Iloegbu ([Soundfly](https://flypaper.soundfly.com/produce/an-introduction-to-mastering-hip-hop-and-pop-music/)); [iZotope 2024](https://www.izotope.com/en/learn/mastering-trends); normalization targets from [Splice](https://splice.com/blog/?p=4806). No hip-hop-only loudness survey with numbers was reachable (iZotope publishes its per-genre values only in chart images) |
| Dynamics | PLR about 9.3 dB for chart hits since 2010; LRA of the 2024 top-10 set mostly 3.7-6.8 LU; keep limiter gain reduction around 3.5 dB on average | [Țînț & Drăgulin 2025](https://webbut.unitbv.ro/index.php/Series_VIII/article/view/11335); [iZotope 2024](https://www.izotope.com/en/learn/mastering-trends); [Splice](https://splice.com/blog/?p=4806) |
| Tonal balance | the measured hip-hop spectrum: an extended low end (the only region where genres separate clearly), about -4.8 dB/octave from 100 Hz to 4 kHz; masters lift lows and a gentle air shelf from about 9 kHz; a gentle high-pass around 30 Hz keeps 808 rumble from eating headroom | Pestana et al. 2013 (docs/MASTERING.md); [Splice](https://splice.com/blog/?p=4806) |
| Low end and width | kick and bass in the centre, the low end mono, highs can spread; hip-hop/rap is the **narrowest** genre in the 2024 top-10 set (the average across genres: -8.5 LU side minus mid) | [Soundfly](https://flypaper.soundfly.com/produce/an-introduction-to-mastering-hip-hop-and-pop-music/); [iZotope 2024](https://www.izotope.com/en/learn/mastering-trends) |
| Master | `studio.py master vNNN --genre hiphop` (= `--target hiphop --lufs -10.5 --tp -1 --eq 0.7 --translate 0.5`, mono below 120 Hz) | see "The decision" |

## The decision: `hiphop`, unchanged
- **`hiphop`, not `trap`.** Both configurations share every setting except the tonal target. `hiphop` uses the curve measured from hip-hop #1 singles (Pestana et al. 2013); `trap` uses the hand-tuned `beat` curve, which asked for 3-5 dB too much at 12.5-16 kHz and made the first releases sound hissy on phones (docs/MASTERING.md, "Top end"). `trap` stays only to reproduce sessions 001-006's first releases.
- **No new entry for aggressive hip hop.** Nothing found sets aggressive or hardcore rap apart in mastering: the only published hip-hop spectrum is the one `hiphop` already uses, and the loudness and width sources describe hip hop as a whole. Aggression lives in the mix and the arrangement (distortion, density, hard transients, cuts; docs/CRAFT.md §4-5), not in a different master. The tempo choice (boom-bap pocket or half-time trap) doesn't change the master either. (Revised 2026-11-25: it does when the pocket brings its era or strand; "Granularity" C, E, I.)
- **The entry's metadata now covers both pockets.** `tempo` in genres.json said only 130-160 half-time; it now lists both pockets, points to this file and adds `change_rate`. Only the descriptive fields changed; the `master` block, which is the only part the engine reads, is unchanged, so masters of 001-006 and running renders are unaffected.
- **Where Spectre stays off the industry, and why.** Charts sit near -8.3 LUFS with true peaks over 0 dBTP; Spectre masters hip hop at -10.5 LUFS and -1 dBTP. The ceiling is deliberate: MP3 encoding adds about 0.5 dB of true peak (docs/MANUAL.md), and streaming plays everything at -13 to -16 anyway. The loudness is kept so 001-006 and queue item 1's re-renders stay comparable; it was set when the true-peak guard stopped gaining past about -9.5 (genres.json `trap`), and later tests on trance and rock reached -9 and -8.5 (docs/MASTERING.md). **Open item:** test a louder `hiphop` master (about -9 LUFS) on one track before changing the entry. `eq` 0.7 and `translate` 0.5 stay **hand-tuned**. The hip-hop curve pools 1950-2010 records and probably has less 31-50 Hz than 2010s-2020s 808 records (docs/MASTERING.md, caveats).

## Aggressive hip hop: what changes
- **Two pockets of aggression.** Hardcore boom-bap hits with weight and a swung, head-nodding pocket: a punchy kick, a cracking snare on 2 and 4, dusty and compressed samples. The anger is controlled and close. Trap-leaning aggression (rage, drill) is faster and colder: half-time snare on 3, rolling hats, a distorted, sliding 808. Spectre's 002 "Lid Off" is the rage-trap extreme (160 bpm). Decide which anger the track is before you choose the pocket.
- **Anger in the research cues:** fast, loud, rough timbre, dissonance (docs/CRAFT.md §4). In a beat: saturation and drive on the 808 and drums, hard cuts (silence, then a slam), Phrygian or b5 colour, dense low mids, a dry and close sound (reverb = distance; anger is in your face).
- **Room for the rapper even when it's angry.** The verse beat stays simpler than the hook: the drums and the bass carry it, the melody sits low or drops out, nothing busy in 300 Hz-3 kHz. Aggression in a verse comes from the drums and the bass, not from a busy lead.
- **Distortion and the top end.** Driving snares, claps and hats adds noise at 4-12 kHz, the part that sounds like static on a phone (in 002, about 95% of the 4-12 kHz energy was the snare hits). Drive the body, then shelve or low-pass the top; run `listen --phone --genre hiphop` before mastering.
- **The low end against the measured curve.** The remasters of 001-005 still sat 7-10 dB over the hip-hop curve at 40 Hz and the master cut there at its limit (docs/MASTERING.md). Get the 808's weight from saturation and its second harmonic (`tone`), tune the kick away from the 808 (002: kick at 62 Hz, 808 notched), and vary the 808's notes so the low end is even (005).

## Mixing the voice (researched 2026-11-24)

*Voice work was dropped on 2026-12-01: this section is research history, not an instruction (instrumentals only).*
A Spectre beat leaves the verses to a rapper who isn't there; its own voices are instruments: a sung or chanted hook fragment, ad-libs and shouts, chops, a choir pad. The principles for every genre, the choir research and the check procedure are in docs/voice/MIXING.md (removed 2026-12-01, in git history). Values marked *(hand-tuned)* are Spectre's starting points. Reminder: the svs voices may not be used on a political subject (session 011); use the wordless `vox`/`vox2` or no voice there.

**What the research says**
- **Up front and dry-ish, the measured way:** rap leads sit 3.2 dB over the accompaniment on average, second only to country ([Gerdes & Siedenburg 2023](https://www.geidai.ac.jp/~marui/course_enshu_2024/gerdes_siedenburg_202304.pdf)). The vocal must not sit so low that the kick drowns it nor so high that the 808s lose their impact ([Evan LaRay, Sound On Sound](https://www.soundonsound.com/techniques/inside-track-cardi-b-bodak-yellow)).
- **A documented hook chain** ("Bodak Yellow"): high-pass around 100 Hz, -3 dB at 300 Hz for mud, -3 dB at 4 kHz for a piercing frequency, a fast FET compressor on peaks, a de-esser at 4.27 kHz; on the vocal bus a second de-esser, another compressor, a multiband lifting the highs and holding the lows, saturation and a limiter; a parallel bus compressed heavily with a 5 kHz boost and an exciter. The main delay is a quarter note, 9 dB down; the reverb is set "tight"; the long effect (a hall of 7 s behind 15 ms) lives on separate effect tracks with an 8th-note ping-pong delay, not on the lead (LaRay, above).
- **Hook against verse, doubles, ad-libs** (the same session): only the hook gets the stereo delay, to separate it from the verse; doubles are compressed, lose their highs and everything under 200 Hz, and get a delay that puts them in another space than the lead; ad-libs get distortion, auto-panning and reverb.
- **A lead chain a decade earlier** (Jay-Z, mixed by Young Guru): tube compression twice, a Lexicon 480 reverb and a quarter-note delay, the ad-libs treated like the lead; he leaves the stereo bus to mastering ([Sound On Sound](https://www.soundonsound.com/techniques/secrets-mix-engineers-young-guru)).
- **Voices as percussion and crowd:** a repeated "Hey" used "almost as percussion" got a high-pass and about 3 kHz of boost; a vocal swirl got delay only; crowd responses were grouped, high-passed around 100 Hz and given 8 kHz (Young Guru, above). That is how a beat treats a voice that is not the rapper.
- **Mastering:** the loudest of Spectre's vocal contexts after trance: chart hip hop sits around -8 LUFS with about 3.5 dB of limiter gain reduction (Configuration). The limiter works on every kick and 808 note, so a voice sitting on those beats is ducked by the master and its reverb comes up between them: keep sends small and check words on the master. Hip hop is the narrowest genre measured (Configuration): the hook voice lives in the centre, and width comes from doubles and ad-libs.

**Starting chains** (*hand-tuned* from the documented chains; the engine has no de-esser, parallel bus or multiband):
```json
"mix": {"reverb": {"size": 0.5, "damping": 0.6, "return_db": -8, "lpf": 6000},
        "delay":  {"beats": 1, "feedback": 0.25, "return_db": -9, "lpf": 3500}},

"hook":  {"inst": {"type": "singer", "source": "svs", "voice": "hanami", "double": 0.2, "double_pan": 0.7,
                   "inhale": 0.2, "svs_fade_in_ms": 15, "svs_fade_out_ms": 100},
          "send_reverb": 0.08, "reverb_predelay_ms": 40, "send_delay": 0.06,
          "fx": [{"type": "hpf", "hz": 100}, {"type": "eq", "hz": 300, "gain_db": -3, "q": 0.9},
                 {"type": "eq", "hz": 800, "gain_db": -2, "q": 0.9}, {"type": "comp", "threshold_db": -24, "ratio": 4},
                 {"type": "sat", "amount": 0.15}, {"type": "highshelf", "hz": 8000, "gain_db": 3},
                 {"type": "gain", "db": 8}]},

"adlib": {"inst": {"...": "hanami-power or leona-power; one word or a shout"},
          "pan": 0.5, "send_reverb": 0.25, "send_delay": 0.3,
          "fx": [{"type": "hpf", "hz": 200}, {"type": "lpf", "hz": 6000}, {"type": "drive", "db": 6},
                 {"type": "comp", "threshold_db": -24, "ratio": 5}]},

"chop":  {"inst": {"...": "any voice; short syllables, pitch or formant moved"},
          "fx": [{"type": "hpf", "hz": 200}, {"type": "eq", "hz": 3000, "gain_db": 3, "q": 0.8},
                 {"type": "comp", "threshold_db": -24, "ratio": 5}], "send_delay": 0.15}
```
- **The hook fragment:** dry and close (reverb is distance; `size` 0.5 is 1.15 s, sends under 0.1), a quarter-note delay well under the voice, 4:1 with a little saturation, the 300 Hz cut from the documented chain. Level 1-3 LU over the beat's music without the 808 and kick, and never over the kick's peaks *(hand-tuned from the measured 3.2 dB)*. If a rapper is meant to use the beat, the hook fragment is a guide: keep 300 Hz-3 kHz free in the verses (Configuration, "Role") and put the voice only where a hook would be.
- **Ad-libs and shouts:** off-centre, darker and dirtier than the hook, with the long effects; 4-8 LU under the hook.
- **Doubles:** `double` 0.2-0.3 on the hook; a separate double track gets `hpf` 200 and a high cut.
- **Chops:** percussion made of voice: high-pass, a 3 kHz bell, heavy compression, a delay for bounce; no reverb needed. Soul-sample-style pitched chops: `{"type": "pitch", "semitones": 3}` to 5 on a short phrase, low-passed.
- **Choir pads** (the dark-trap or drill choir): MIXING.md "Choir and ensemble voices": vowels only, `svs_vibrato` 0.3-0.5, `hanami-dark` and the soft voices, `hpf` 250, 8-10 LU under the 808, sidechained to the kick.
- **808 and voice:** an 808's harmonics and saturation reach into 200-600 Hz, the voice's body. Cut the voice there (the 300 Hz move), not the 808.

**How to check:** MIXING.md "Checking a voice": Whisper on the hook line in the mix and on the master, the vocal-versus-band loudness from a render with the voice tracks muted, and `listen --phone --genre hiphop` (a phone has no 808: the voice-to-beat balance changes most there, so the hook must not become shouting on a phone).

**Unsourced here:** the levels of ad-libs, chops and pads; everything about a choir in a beat; the sends.

## Layering and EQ carving (researched 2026-11-25)
The cross-genre method is in PRODUCTION.md (removed 2026-12-01, in git history); the trance tables in docs/TRANCE.md are the worked example. Labels: **[M]** measured, **[S]** a named source, **[P]** carried over from a professional trance producer's EQ map (2026) for instruments both genres share, **[H]** hand-tuned.

**Layer roles.** A beat is few parts, each made of two or three sources:
| Part | Layers and their jobs | Label |
|---|---|---|
| **Kick and 808** | one low-end instrument made of two: the **kick** is the hit (a short body at 50-70 Hz and a click), the **808** is the sustained note under it. Keep them apart in time (shorten the kick's decay so only its punch is left), in frequency (a dynamic notch on the 808 at the kick's fundamental, 62 Hz in iZotope's example) and in level (the 808 ducked by the kick) | [S] iZotope, "How to mix 808s" |
| **808** | itself a stack: a sine for the fundamental; an octave above or added 2nd and 3rd harmonics (a little square in the oscillator, tube saturation) so it "rings out in many more types of speakers" | [S] iZotope |
| **Snare / clap** | a snare for body (150-250 Hz) and crack (2-3.5 kHz) plus a clap for width and top, the clap a few ms early (docs/CRAFT.md); in drill and trap often a rim or snap as a third colour | [S] iZotope EQ cheat sheet; CRAFT |
| **Hats** | closed hats, an open hat, sometimes a shaker or ride: different decay and tone, panned a little apart | [H] |
| **Melody / sample** | the main instrument (keys, a folk lead, a chopped phrase) plus what it lacks: an octave double, a pad or strings underneath for body, a bell or pluck on top for the attack, a texture (vinyl, tape) as the "air" | [S] the layering rules in PRODUCTION.md; choices [H] |
| **Voice** | lead, doubles, ad-libs in different spaces (this brief, "Mixing the voice") | [S] |

**EQ map** (starting ranges; "there are no specific frequencies that will always work", Mike Senior, Sound On Sound 2008; confirm on the actual sounds with the clarity analysis proposed in PRODUCTION.md):
| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Kick | 25-30 Hz | 200-500 Hz (boxiness); keep the tail short under an 808 | 50-80 Hz punch, 100-200 Hz knock, 1-5 kHz attack | iZotope cheat sheet; [P] |
| 808 | 20-25 Hz [H] | a dynamic notch at the kick's fundamental; 200-400 Hz if it clouds the melody | 30-60 Hz fundamental; harmonics at 100-300 Hz and 700 Hz-1.5 kHz from saturation, not from EQ | iZotope 808; ranges [H] |
| Snare | 80-120 Hz | 300-500 Hz boxiness, 400-700 Hz ring, 900 Hz-1.5 kHz papery | 150-250 Hz body, 2-3.5 kHz attack, 8 kHz up air | iZotope cheat sheet |
| Clap | 120-250 Hz | 400-800 Hz | 1-2 kHz snap, 2-8 kHz | [P]; Sound On Sound (TRANCE.md "Claps") |
| Hats, shakers | 500-2,000 Hz | 3-7 kHz harshness | 8-12 kHz | iZotope; [P] |
| Keys, piano, sample | 100-200 Hz (they must leave the 808 alone: CRAFT.md) | 200-500 Hz mud | 2-5 kHz | iZotope; [P] |
| Pads, strings, choir | 150-250 Hz | 200-500 Hz | 1-3 kHz; air above 8 kHz | [P]; iZotope |
| Lead (flute, reed, synth, fiddle) | 200-300 Hz [H] | 300-600 Hz; harsh resonances | 1-4 kHz | [P] (lead layers) |
| Plucked folk instruments (oud, cobza, kokle, cimbalom) | 100-150 Hz [H] | 200-400 Hz | 1.5-2.5 kHz presence, 8-12 kHz air | iZotope (acoustic guitar), applied [H] |
| Voice | 80-120 Hz (svs voices: 150-220 Hz, this brief) | 200-400 Hz; 5-8 kHz sibilance | 2-5 kHz; air from 10 kHz | [P]; iZotope |
| Textures (vinyl, rain, tape) | 300-500 Hz [H] | everything above about 4-6 kHz unless it is the only "air" (docs/MASTERING.md "Top end") | | [M] this repo |
| Reverb and delay returns | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | [P]; Houghton, Sound On Sound 2022 |

**Glue** [S]: drums on one bus with light compression and saturation; the melody stack on one bus; hip-hop masters are dense (about 3.5 dB of limiter gain reduction, this brief's Configuration), so the low end must be settled in the mix. The engine has no buses yet (PRODUCTION.md, proposals).

**Where Spectre stands** [M] (stems of session 011's last hook, rendered in memory, 2026-11-25): the snare alone supplies everything above 2 kHz (no hat, melody or texture within 10 dB of it there); the 808 is 59% masked by the kick (the kick is the loudest stem at 60-400 Hz; no notch or ducking separates them); one or two sources per band everywhere. Sessions 001-006 use one `808`, one `kick` and one melody instrument per role in the same way (their project files). Thin, as in trance, and with the kick and 808 in each other's way.

**How to build it in Spectre** (engine since 2026-11-25; parameters in docs/MANUAL.md "Production"; levels are starting points, set them by ear and by the stack view of `listen --clarity --genre hiphop`). Set `"genre": "hiphop"` so layers get the map's presets (`"eq": "auto"`).
- *Kick*: a `kick`, or a stack of `kicksub` (tuned to the key's root, 50-60 Hz, `tail` 0.06-0.09 so it stops before the 808 speaks) and `kickclick` (`tone` 2500-4000, role `kick`, `"eq": {"hp": 1500, "cut_db": 0, "own_db": 0}`); a `drums` bus with `clip` (1-2 dB).
- *808 as a stack*: `{"role": "808", "layers": [{"name": "body", "inst": {"type": "808", "decay": 1.2, "tone": 0, "glide_ms": 60}, "role": "808"}, {"name": "harm", "inst": {"type": "sub", "shape": "triangle", "harmonics": 1.0, "drive": 0.6, "glide_ms": 60}, "octave": 1, "role": "808", "eq": {"hp": 110, "cut_db": 0, "own_db": 0}, "fx": [{"type": "lpf", "hz": 1500, "slope": 12}], "gain_db": -4}], "fx": [{"type": "dyneq", "hz": <the kick's tune>, "q": 1.5, "depth_db": -8, "key": "kick", "release_ms": 90}, {"type": "mseq", "side_hpf": 120}]}`: the sine owns 30-60 Hz, the octave layer puts its harmonics where phones hear them (iZotope), the keyed notch clears the kick's fundamental only when the kick hits.
- *Snare and clap*: one stack, the clap a few ms early (CRAFT.md): `{"layers": [{"name": "snare", "inst": {"type": "snare"}, "role": "snare"}, {"name": "clap", "inst": {"type": "handclap"}, "role": "clap", "offset_ms": -6, "gain_db": -3, "width": 0.4}]}`.
- *Hats*: `metalhat` (tonal, so a brighter era target is met without hiss), role `hats` with `"eq": "auto"`, and `"humanize": {"ms": 3, "beta": 1.0, "vel": 0.05}` instead of `humanize_ms` (correlated drift; docs/PRODUCTION.md section 4).
- *Melody or sample*: the main instrument plus what it lacks, as layers of one stack: an octave double (`"octave": 1`, role `support`, 6-10 dB down), a pad body (`polysynth`, role `pad`, `"notes": "all"`), keeping everything above 100-200 Hz with the role presets so the 808 owns the low end; a `music` bus with light kick sidechain (depth 0.2-0.3).
- *Spaces*: `mix.returns` with a short `room` for drums and a `hall` for the melody and voice, the hall ducked by the voice (`"duck": {"key": "<voice track>", "depth_db": 6}`) and cut at 300-600 Hz.

## Era assessment of the master target (2026-11-25)
**What the current curves are.** `hiphop`: Pestana et al. (2013), Fig. 5 "hip-hop": UK and US number-one singles tagged hip-hop, in practice about 1990-2010, magnitude-averaged (docs/MASTERING.md). `trap` / `beat`: hand-tuned for sessions 001-006.

**Measured against the catalogue** [M] (method, validation and limits in docs/TRANCE.md, section C: MusicBrainz recordings tagged `hip hop`, up to 100 per year, with AcousticBrainz Bark-band data; 2,158 tracks 1995-2021; dB relative to each track's 510 Hz-2 kHz level; medians):
| Band (Hz, as analysed) | 1995-99 | 2000-04 | 2005-09 | 2010-14 | 2015-21 | `hiphop` curve | `beat` curve | Spectre masters 001-006, 011 (range) |
|---|---|---|---|---|---|---|---|---|
| tracks | 497 | 428 | 419 | 461 | 353 | | | |
| under 32 (reads about 1-4 dB high for curves and masters) | +2.5 | +2.4 | +3.0 | +4.8 | **+6.2** | -1.0 | +8.2 | -2.3 to +5.2 |
| 32-97 (kick and 808) | +16.2 | +15.1 | +14.5 | +14.2 | **+15.8** | **+10.8** | +14.0 | **+9.5 to +13.6** |
| 97-140 | +11.0 | +8.8 | +8.3 | +7.4 | +7.8 | +11.1 | +8.3 | +8.7 to +11.0 |
| 140-183 | +7.2 | +5.5 | +5.0 | +4.7 | **+4.4** | **+7.9** | +5.5 | +6.6 to +8.2 |
| 183-291 | +7.8 | +7.3 | +6.7 | +7.0 | +5.8 | +7.6 | +6.7 | +7.5 to +9.0 |
| 6400-7700 | -4.9 | -6.5 | -5.3 | -5.3 | -5.1 | -6.8 | -7.1 | -8.7 to -6.7 |
| 7700-9500 | -5.8 | -7.4 | -6.1 | -6.0 | -5.3 | -7.3 | -7.7 | -9.4 to -6.9 |
| 9500-12000 | -8.3 | -9.1 | -8.0 | -7.6 | -6.5 | -8.8 | -9.0 | -10.3 to -8.1 |
| 12000-15500 | -11.8 | -12.5 | -11.5 | -11.0 | -10.6 | -13.0 | -11.1 | -14.1 to -11.8 |
| est. LUFS, median (middle half) | -12.5 (-15.8 to -10.8) | -12.2 (-15.8 to -9.7) | -11.3 (-14.1 to -9.6) | -11.0 (-12.8 to -9.6) | -10.6 (-12.2 to -9.3) | | | 001-006: -11.1 to -10.1 (measured) |

- **What changed in hip hop** [M]: the band under about 32 Hz rose by nearly 4 dB between the late 1990s and 2015-21 (the 808 era; the lossless-only subset shows the same step, +2.6 to +5.5); 97-183 Hz fell by about 3 dB; the top rose 1-2 dB; estimated loudness rose about 2 dB.
- **Where the targets stand** [M]: the measured `hiphop` curve asks for 5 dB less in the kick-and-808 band than 2015-21 hip hop has, 3.5 dB more at 97-183 Hz and about 2 dB less from 6.4 kHz up. The hand-tuned `beat` curve is the closer one below 300 Hz (-1.8 dB in the kick-and-808 band, within about 1 dB from 97 to 300 Hz) and about as dark up to 12 kHz. So the 2026-11-24 remasters of 001-006 with `hiphop` corrected the top end, as intended, and moved the low end away from current hip hop: this brief's "Decision" section should be revisited with these numbers.
- **Spectre's masters** [M]: 2-6 dB short in the kick-and-808 band (001 least, 011 most), 1-4 dB heavy at 97-183 Hz, 1-4 dB dark from 6.4 kHz up.
- **A current target.** *Interim* [M, fitted as in TRANCE.md C; adopted 2026-11-25 as `hiphop_2015`, below]: 31.5 Hz +1, 40 +4.5, 50 +7, 63 +8.5, 80 +7, 100 +6, 125 +3, 160 +1.5, 200 +1, 250 +1, 315 +0.5, 400 +1.5, 500 +2, 630 +1.5, 800 0, 1k 0, 1.25k -1.5, 1.6k -2, 2k -2.5, 2.5k -3, 3.15k -4, 4k -5.5, 5k -7, 6.3k -6, 8k -6.5, 10k -7.5, 12.5k -11, 16k -18 (dB re 1 kHz; 31.5-40 Hz ±3 dB). The `hip hop` tag mixes boom-bap revival with trap; a `trap`-only curve needs its own measurement. (Measured 2026-11-25: within 1-1.5 dB of `hiphop_2015`; "Granularity" C.) *Definitive:* 20-30 current reference masters per pocket (boom-bap, trap), measured locally with `master.py`'s analyser, numbers only in the repo (PRODUCTION.md "Era-appropriate targets").
- **The top end has the same condition as in trance:** more top must come from tonal content, not from the noise sources that read as static on phones.
- **Adopted (2026-11-25): `hiphop_2015`**, the default target of `--genre hiphop` (347 tracks tagged hip hop, 2015-2021): against the old `hiphop` curve +6 to +12 dB at 31.5-63 Hz, -2 to -5 dB at 100-250 Hz, +1 to +3 dB from 6.3 kHz; within about 1.5 dB of the hand-tuned `beat` curve below 6 kHz, so the 2026-11-24 remasters of 001-006 with `hiphop` moved their low end away from current hip hop and a remaster with `hiphop_2015` would bring it back (the owner's call, track by track). `--genre trap` (the first-release configuration) is unchanged. It is the same measurement refit by `tools/refcurve.py` (which reproduces the medians above within 0.4 dB; curve, n, spread and validation in docs/MASTERING.md "Era targets", provenance in engine/genres.json); the released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

Sources for these two sections: iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, How to achieve better separation in your mixes, Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, Q. What should I EQ to improve my muddy mixes?, Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes ; a professional trance producer's EQ map (2026; docs/TRANCE.md); MusicBrainz search API and AcousticBrainz low-level data (CC0; https://acousticbrainz.org/), measured 2026-11-25; everything else in docs/PRODUCTION.md "Sources". Also: iZotope, How to mix 808s for a powerful low end: https://www.izotope.com/en/learn/how-to-mix-808s

## Granularity: eras, scenes and strands (researched 2026-11-25)
PRODUCTION.md section 5, item 10, applied to the whole family this brief and docs/CRAFT.md cover: boom-bap, trap, drill, rage and the other 2020s waves, aggressive rap and the trap side of Spectre's folk-fusion tracks (003-006; their cultures belong to the culture briefs). Labels as above: **[M]** measured here (MusicBrainz tags with AcousticBrainz data, `tools/refcurve.py` and `tools/catalogue_stats.py`, 2026-11-25; curve files in the orchestrator's proposal, method as in "Era assessment"), **[S]** a named source, **[H]** hand-tuned or Spectre's reading. Artists and producers are named as schools of craft, never as tracks to copy (standing rule 13).

### A. The dimensions, and where the boundaries are
Hip hop varies along four dimensions. Only the first two have hard evidence for their boundaries; the other two are named because the sources sort records by them.
1. **Timeline (waves).** The splits follow changes in the machines and in measured sound, not decades:
   - **Sampling era, about 1987-1999.** The E-mu SP-1200 (1987; 12-bit, 26.04 kHz, about 10 s of sampling) and the Akai MPC60 (1988) made the sampled-break, chopped-record beat; owners sampled 33 rpm records at 45 and tuned them down, which is part of the dusty sound [S: Wikipedia "E-mu SP-1200"; Rossum; LANDR]. The MusicBrainz tag "boom bap" is densest for records first released 1995-2004 (626 recordings, against 119 before 1995 and 217 in 2005-14) [M]. Its end is also a loudness boundary: boom-bap records first released in 1988-93 measure about -16.7 LUFS, 1994-99 -13.3, 2000-05 -10.7, and stay near -10 afterwards [M].
   - **The 808 turn, about 2000-2009.** "Hip-hop began to abandon sampling and return to 808 sounds", first in Texas and Georgia [S: Roland, "The Future Is Still 808"]; Atlanta trap's first producers (DJ Toomp, Shawty Redd, Zaytoven, Drumma Boy) built synth, orchestral and 808 beats [S: Wikipedia "Trap music"]. The "trap" tag grows from 41 recordings (1995-2004) to 766 (2005-14) and 2,496 (2015-21) [M]. Measured: the band under 32 Hz rises from +3.0 dB (2005-09) to +4.8 (2010-14) and +6.2 (2015-21), and 97-183 Hz falls ("Era assessment") [M].
   - **The Luger and 808 Mafia years, about 2010-2014.** Lex Luger (more than 200 songs in 2010-11) set the template: heavy 808s, crisp snares, hats at "32nd-note triplets or 16th-note triplets", brass, string and woodwind stabs [S: Wikipedia "Trap music"; Luger in PBS "How trap music took over"]. Chicago drill appears in 2012 (Young Chop) [S].
   - **Streaming trap, about 2015-2022.** Triplet flow becomes "one of the most aurally salient features of contemporary hip hop" (Duinker 2019, *Popular Music* 38/3); 808s get "more distorted, edited and compressed" as producers trade kits [S: Splice, "The Sound: ATL Trap"]; drill crosses the Atlantic and back (D). Songs shorten: hip hop lost 29 s from 2018 to 2024, the most of any genre [M: Chartmetric]. The open tonal data ends in 2021.
   - **The 2020s underground waves, 2020-2026.** Rage (Playboi Carti's *Whole Lotta Red*, December 2020; "Miss the Rage", 2021), pluggnb (2017-2020, then the fastest-growing genre on Splice in 2024), jerk (from about 2020-21; Splice searches up 16.1x in the 2026 report), dark and terror plugg (2022, 2024-25), the UK plugg-jerk underground (2024-25) [S: Wikipedia "Rage", "Plugg", "Jerk"; MIDiA/Splice 2025; Splice/Chartmetric 2026; Dazed 2025]. In the mainstream, sampled soul and West Coast bounce return (2024) [S: Complex; Wikipedia "Brooklyn drill"]. **No tonal measurement exists for these years.**
2. **City and scene.** Real for the 1990s and 2000s: East Coast, West Coast (G-funk) and Southern records measure differently (D) [M], and the styles are named by region in every history [S]. After about 2010 regional identity stops organising rap: Duinker's study of North American flow (McGill PhD, 2020) calls the later period "post-regionalism", where region is "less central" to an MC's style [S]. The exception is **drill**, whose branches (Chicago, London, Brooklyn, the Bronx, New Jersey) differ in production and are named by city; even there the difference travels with producers, not borders (UK producers made the Brooklyn sound) [S: Wikipedia "UK drill", "Brooklyn drill"]. So: city is a dimension for 1988-2009 and for drill; after that use the wave or scene.
3. **Source of the sound: sampled or synthesised.** Cuts across the timeline: boom-bap, the drumless revival (Griselda, The Alchemist, 2010s-2020s), Bronx sample drill (2021-) and phonk are built on samples; trap, rage, plugg and UK drill on synths and 808s [S: Tidal "Griselda primer"; Wikipedia "Brooklyn drill"]. Spectre makes no recordings, so a sampled strand is always an imitation (G).
4. **Mainstream or underground** (2020s). Rage became "the sound of underground rap" (Complex 2025) and from 2024 "more extreme and experimental" (Wikipedia "Rage"), while mainstream trap is described as stagnating [S: Wikipedia "Trap music"]. The two differ most in distortion, voice treatment and how hard the master is pushed (E, F).

### B. The shared core (holds in every subdivision)
| Element | Shared core | Source |
|---|---|---|
| Meter and backbeat | 4/4; kick and snare alternate, the snare or clap on the backbeat (2 and 4, or 3 in a half-time bar) | Berklee Today; Cambridge University Press chapter "Rhythm in contemporary rap music" (kick and snare "thought to alternate") |
| The voice leads | the beat leaves room for a rapper: verses simpler than hooks, 300 Hz-3 kHz kept clear; rap vocals sit about 3.2 dB over the accompaniment | Configuration; Gerdes & Siedenburg 2023 |
| Loops | 1-, 2-, 4- or 8-bar loops that rarely resolve; mostly minor (hip hop 69% minor keys, trap 57%) | CRAFT §4; [M] Mixgraph keys |
| Low end | kick and bass (or 808) are the loudest band; the low end is mono and centred; hip-hop/rap is the narrowest genre in the 2024 top 10 | iZotope 2024; Soundfly |
| Form | verse 16, hook 8, built from 4-bar units; 2:00-3:30 | Configuration |
| Master | loud and dense (PLR about 9 dB for chart hits since 2010), the 808 the largest peak the limiter sees | Țînț & Drăgulin 2025; Sage Audio |

If a choice breaks two of these at once, the track is leaving the genre.

### C. The waves, element by element
The measured sets (2026-11-25; [M]; dB relative to each track's 510 Hz-2 kHz level, medians; "under 32" reads high, see "Era assessment"): **boom-bap 1988-99** (tag `boom bap`, 257 tracks), **trap 2009-14** and **trap 2015-21** (tags `trap` AND `hip hop`, 296 and 463 tracks; the plain `trap` tag is not usable: a large share of it is EDM trap, such as Krewella, San Holo and Marshmello, and Latin trap), **boom-bap revival 2010-21** (tag `boom bap`, 193 tracks), and the `hip hop` tag of "Era assessment".

| Band (Hz, as analysed) | boom-bap 1988-99 | trap 2009-14 | trap 2015-21 | boom-bap 2010-21 | `hip hop` 2015-21 |
|---|---|---|---|---|---|
| under 32 | +5.3 | +5.8 | **+7.1** | **+2.1** | +6.2 |
| 32-97 (kick and 808) | +16.2 | +15.2 | +15.6 | +14.6 | +15.8 |
| 97-140 | **+10.8** | +6.2 | +6.8 | +9.1 | +7.8 |
| 140-183 | **+6.6** | +3.2 | +3.3 | +5.9 | +4.4 |
| 183-291 | +7.6 | +4.6 | +4.7 | +7.2 | +5.8 |
| 6385-7698 | **-7.2** | -4.2 | -3.9 | -6.1 | -5.1 |
| 7698-9485 | **-8.6** | -4.4 | -4.3 | -6.5 | -5.3 |
| 9485-11983 | **-11.6** | -4.8 | -5.7 | -8.9 | -6.5 |
| 11983-15493 | -13.7 | -7.6 | -9.2 | -12.7 | -10.6 |
| est. LUFS, median (middle half) | **-14.5 (-17.8 to -12.0)** | -10.3 (-11.9 to -8.9) | -10.4 (-12.3 to -9.3) | -10.3 (-11.7 to -9.5) | -10.6 (-12.2 to -9.3) |
| share of lossless files | 20% | 30% | 47% | 30% | |

Reading it: **trap is one sound from 2009 to 2021** (every band within about 1.5 dB; only the sub under 32 Hz rises, +1.3 dB); trap sits close to the `hip hop` tag (within 1-1.5 dB), lighter at 97-291 Hz and a little brighter above 5 kHz. **Golden-age boom-bap is a different record**: 3-4.5 dB more at 97-183 Hz (the sampled kick's knock and the bass of the record under it), 3-6 dB darker from 6.4 kHz up and about 4 dB quieter. Its 51 lossless files alone are 1.5-3 dB brighter at 6.4-12 kHz than the whole set (low-bitrate copies cut the top), so its top is uncertain by that much; it is darker than trap in both readings. The SP-1200 samples at 26.04 kHz, so nothing it plays has content above about 13 kHz [S: its Nyquist frequency]. **The boom-bap revival** is mastered as loud as trap but keeps the boom-bap balance: 5 dB less under 32 Hz than trap (no long 808 sub), 2-2.5 dB more at 97-291 Hz, 2-3.5 dB darker above 6.4 kHz.

**Each element, and how much it varies** (**shared** = the same in every wave, **varies** with how much; sources per cell):
| Element | Golden-age boom-bap (about 1988-1999) | Atlanta trap and the Luger years (about 2003-2014) | Streaming trap (about 2015-2022) | 2020s underground: rage, pluggnb, jerk (2020-2026) | Boom-bap revival and drumless (2010s-2026) | Change |
|---|---|---|---|---|---|---|
| Tempo | 85-100 for a hard pocket [craft]; old-school East Coast 100-120, early West Coast 90-100 [S: Berklee Today 2022]; G-funk 90-100 [S: Wikipedia "G-funk"]; catalogue `boom bap`: median **97** (middle half 92-104) in 1988-93, **91** (86-94) in 1994-99 [M] | "typically around 70 (140)", range 50-88 felt (100-176 written) [S: Wikipedia "Trap music"] | written 140-150, median 143 [M: Mixgraph, 176 tracks]; the catalogue's tempo estimates are too scattered to add to that (median 134-135, middle half 116-150) [M] | not measured; jerk "120-150" [S, weak: Melodigging]; rage and plugg: no source found | `boom bap` median 92 (2006-11), 90 (2012-17), **85** (80-95) in 2018-21 [M]: the revival is slower | **varies**: two pockets, about 90 and about 140 (felt 70); stable inside each |
| Groove | swung 16ths, about 55-66% [craft, CRAFT §1]; the MPC's swing | straight grid, swing only inside rolls [craft] | straight grid under a **triplet flow**, "one of the most aurally salient features of contemporary hip hop" [S: Duinker 2019] | plugg: "sparse, swinging" drums [S: Wikipedia "Plugg"]; jerk: "fidgety rhythms, staggered snares" [S: The Face via Wikipedia "Jerk"]; drums that make "4/4 sound so convoluted" [S: The Fader 2025] | the loop carries the time; drums sparse or absent [S: Tidal; drumless] | **varies** strongly |
| Drum pattern | kick on 1 and the "and" of 2, snare on 2 and 4, ghost notes, sampled breaks [craft; CRAFT §2] | snare or clap on 3 of the half-time bar; hats in 8ths and 16ths with **16th- and 32nd-note triplet** rolls [S: Lex Luger, PBS] | the same, rolls pitched; the 808 often does the kick's job [S: Wikipedia "Plugg"; CRAFT] | rage "basic, energetic trap rhythms" [S: Wikipedia "Rage"]; plugg claps on 2 and 4, sparse 8th hats, "beat skips" [S: Wikipedia "Plugg", Robinson Smith 2019]; jerk staggered, compressed snares [S: Dazed 2025] | sparse kick and snare or none | **varies**: the backbeat is shared, everything around it moves |
| Drum sound | sampled breaks and kits through 12-bit, 26.04 kHz samplers; records sampled at 45 rpm and tuned down [S: Wikipedia "E-mu SP-1200"; LANDR] | the TR-808 kit: long-decay kick tuned as a bass, crisp snares, fast hats [S: Wikipedia "Trap music"; Roland] | 808 kits, "more distorted, edited and compressed" as producers trade them [S: Splice "ATL Trap"] | overdriven, clipped kits; "snares that crack like rifle fire" [S: The Fader] | dusty, sampled kits | **varies** |
| Low end | the record's bass and the kick's knock: heavy at 97-183 Hz, little sub [M] | a tuned 808 with long decay [S]; sub rising [M] | distorted and compressed 808; the most sub of any wave (under 32 Hz +7.1) [M]; a duplicate 808 "smashed" or distorted and blended for 100 Hz harmonics [S: SOS, 21 Savage "A Lot", 2019] | the overdriven 808 is the lead: rage "bouncy, often overdriven" 808s, terror plugg's distorted 808s (2024-25) [S: Wikipedia "Rage", "Plugg"] | no long 808: 5 dB less sub than trap [M] | **varies** by 4-5 dB under 32 Hz |
| Harmony and lead | sampled jazz, soul and funk loops [S: Wikipedia "Trap music" (DJ Toomp's sample-driven side); CRAFT §4]; G-funk: a "high-pitched portamento saw wave synthesizer lead" over P-Funk samples or replays [S: Wikipedia "G-funk"] | "cinematic and symphonic" synth strings, brass, woodwinds and keys; minimalist, horror-like synth loops (Shawty Redd) [S: Wikipedia "Trap music"] | minor loops of keys, bells, plucks, strings; the 808 line as the bass melody [craft: CRAFT §3-5] | rage: stereo-widened, EDM- and trance-derived leads in short looped melodies, bells [S: Wikipedia "Rage"]; pluggnb: dreamy R&B synths, video-game tones [S: Wikipedia "Plugg"]; jerk: "loopy, synthy", sirens [S: Wikipedia "Impact"; The Fader 2025] | chopped soul, piano and cinematic loops [S: Tidal "Griselda primer"; Okayplayer] | **varies**; minor-key loops **shared** |
| Form and length | verse 16, hook 8 [S: eMastered]; three verses common [H]; `boom bap` median **4:19** (1988-93), 4:05 (1994-99) [M] | 4:02 median in 2009-11 [M] | 3:38 (2015-17), 3:31 (2018-20), 2:53 in 2021 (110 tracks, thin) [M]; hip hop -29 s from 2018 to 2024 [M: Chartmetric] | short; no measurement | `boom bap` 3:42 (2012-17), **2:49** (2018-21) [M] | **varies**: about 1 minute shorter in 15 years |
| Voice | dense rapped verses with a regional flow [S: Duinker 2020] | chanted hooks, shouted ad-libs; crunk's call and response [S: Wikipedia "Crunk"] | triplet flow; melodic Auto-Tune; ad-libs in their own space [S: Duinker 2019; SOS "Bodak Yellow"] | screamed Auto-Tune (rage), glitchy "punched-in" Auto-Tune (jerk), mellow singing (pluggnb) [S: Wikipedia "Rage", "Nettspend"; Dazed 2025] | dry rap over the loop [craft] | **varies**; the voice leading **shared** |
| Mixing moves | low-passed, bit-reduced, compressed samples [S: SP-1200]; bass mono for vinyl (E) | kick and 808 set first, the drum bus "almost hitting red" [S: SOS 2019] | parallel 808 distortion; "wet and wide" rap vocals [S: SOS, Lil Baby "Sum 2 Prove", 2020]; kick low end cut where it fights the 808 [S: SOS, Lil Tecca "Ransom"] | distortion and clipping on purpose, layered [S: Dazed 2025; musicproductionwiki, weak] | dusty, filtered loops | **varies** in how much distortion |
| Loudness (est., whole track) | -14.5 [M]; `boom bap` by period: -16.7 (1988-93), -13.3 (1994-99), -10.7 (2000-05), then -9.8 to -10.8 [M]: the jump is around 2000 | -10.3 [M] | -10.4 [M] | not measured | -10.3 [M] | **varies**: +4 dB after the 1990s, flat since 2009 |
| Tonal balance | heavy 97-183 Hz, dark top [M] | trap balance [M] | trap balance, most sub [M] | **not measured** | boom-bap balance, loud [M] | **varies** (E) |

### D. Scenes: the regions to 2009, and drill's cities
**The regions, about 1990-2009** (city as a real dimension; A2):
| Region | What defines it | Source |
|---|---|---|
| **East Coast** (New York) | the sampled boom-bap of C: breaks, jazz and soul loops, dense verses | Berklee Today; CRAFT §2 |
| **West Coast** (Los Angeles; G-funk 1992-1997) | 90-100 bpm; multi-layered melodic synths, a high portamento saw lead, deep bass, P-Funk samples or live replays, female backing vocals, a "slurred, lazy" delivery | Wikipedia "G-funk" |
| **South** (Atlanta, Memphis, Houston, New Orleans) | the 808 and the double-time feel (80 or 160 bpm, Berklee); crunk: TR-808 and 909, "sparse, truncated 808 handclaps", ostinato synths and heavy bass stabs, shouted call and response (Lil Jon's "Get Crunk" 78 bpm); the root of trap | Berklee Today; Wikipedia "Crunk", "Trap music" |

**Measured** [M] (same method as C; tags `east coast hip hop` 1990-2004, `west coast hip hop` or `g-funk` 1990-2004, `southern hip hop` or `dirty south` or `crunk` 1995-2009; up to 100 per year):
| Band (Hz, as analysed) | East Coast 1990-2004 | West Coast 1990-2004 | South 1995-2009 |
|---|---|---|---|
| tracks (lossless share) | 1,276 (5%) | 1,248 (6%) | 1,069 (19%) |
| under 32 | +2.1 | **+5.8** | **+6.2** |
| 32-97 | +15.2 | +15.3 | +15.5 |
| 97-140 | **+9.4** | +8.6 | +7.0 |
| 140-183 | **+5.8** | +5.3 | +3.9 |
| 183-291 | +6.9 | +6.8 | +5.2 |
| 6385-7698 | -5.2 | -5.7 | -4.4 |
| 7698-9485 | -6.2 | -7.1 | -5.1 |
| 9485-11983 | -8.3 | -9.2 | -6.4 |
| 11983-15493 | -12.2 | -11.3 | -8.8 |
| est. LUFS, median (middle half) | -12.2 (-16.0 to -10.3) | -13.0 (-16.3 to -10.4) | -11.1 (-13.5 to -9.6) |

Reading it: the **West Coast** has about 3.5 dB more under 32 Hz than the East (G-funk's "deep bass"), otherwise within about 1 dB; the **South** already has trap's balance (the most sub, 2-2.5 dB less at 97-183 Hz than the East, 1-3.5 dB brighter above 6.4 kHz, about 1 dB louder): the 808 turn of A1 shows up as a region before it shows up as an era. Two cautions: the South's years run five years later than the coasts', so part of its difference is time (C: loudness and top rose after 2000); and the coasts' sets are 94-95% lossy files, whose top is unreliable (C). No regional target is proposed: the East Coast is within about 2 dB of `boombap_golden` from 40 Hz to 6 kHz, and the South within about 1.5 dB of `hiphop_2015` below 10 kHz.

**Drill's branches** (2012-2026). Drill is the one strand where city still names the sound; the branches differ in drums and 808, and the difference travels with producers. **No measurement**: the open catalogue has too few drill records (the `drill` tag is mostly drill 'n' bass, and a query for rap drill returned too few usable tracks), so drill takes the trap figures.
| Branch | When | Tempo | Drums | 808 and bass | Melody, samples, voice | Source |
|---|---|---|---|---|---|---|
| **Chicago** | 2012- (Young Chop, Chief Keef) | half-time trap tempos (no measured figure found) | "busy snare drum patterns", crash cymbals; "skippy, syncopated" hats | trap 808s, no slides | "synth brass and bell melodic elements"; Auto-Tune, a grim, deadpan delivery | Wikipedia "Drill music" (Pitchfork, BBC); MusicRadar 2022 |
| **UK (London)** | 2013- (Brixton); first chart single 2018, first number one 2021 | **138-151**; "130-140 with a woozy halftime feel" | hats in a 3+3+2 ("1-2-2") figure taken from grime; snares displaced off 2 and 4 | **sliding 808s**, "warping basslines" (grime and garage) | dark minor melodies; less Auto-Tune than Chicago | Wikipedia "UK drill"; MusicRadar 2022; DJ Mag; Attack Magazine |
| **Brooklyn** | 2014 (Bobby Shmurda), 2016-17 (22Gz, Sheff G), mainstream 2019 (Pop Smoke) | as UK | as UK | distorted 808s, UK-style slides | beats by UK producers (808Melo, AXL Beats); vocal samples of popular tracks | Wikipedia "Brooklyn drill", "UK drill" |
| **Bronx sample drill** | 2020-2022; "sexy drill" 2024 | as UK | as UK | as UK | **uncleared samples of older records instead of synths**: R&B and hip hop (Cash Cobain), soul and funk (EPondabeat) | Wikipedia "Brooklyn drill"; Complex 2024 |
| **Jersey drill** | 2022-2023 | 140-160 [weak] | the Jersey club five-kick figure under drill flows | sliding 808s | chopped edits, bed-squeak sample | Soundtrap; Native Instruments [weak sources] |

CRAFT.md §2 gives drill one line (140-145, sliding 808s, off-placed snare, triplet hats): that is the UK and Brooklyn branch; Chicago drill has no slides.

**Other strands:**
- **Phonk**: Memphis-rap roots; drift phonk (Russia, late 2010s, spread on TikTok) uses distorted 808s and a cowbell as the lead; Brazilian phonk adds funk's tamborzão groove; Splice searches for phonk grew 3.1x in the 2026 report. Tempo sources disagree (90-120, 140-160): no figure [S: Wikipedia "Phonk"; Soundtrap; Native Instruments; Melodics; Splice/Chartmetric 2026].
- **Cloud rap** (one of the strands jerk was built from [S: Wikipedia "Jerk"]; tag `cloud rap` 2012-2021, 142 tracks, with some mis-tagged pop) [M]: within about 2 dB of `hiphop_2015` everywhere (1-2 dB less at 40-125 Hz, about 1 dB darker from 2 kHz up), -10.7 LUFS (middle half -12.7 to -9.7). No target of its own. Splice searches for cloud rap grew 5.1x in the 2026 report [S: Splice/Chartmetric].
- **Folk-fusion trap** (Spectre 003-006, 136-144 bpm): on the trap side it is streaming trap (C), with the folk instrument as the lead and the culture's rhythm on the percussion; the trap side's master is trap's. The culture briefs decide the rest.

### E. Mastering per subdivision
What the evidence says about how each wave is mastered, beyond the tonal curve. Where no hip-hop-specific number exists, the nearest measured one is named and labelled.
| | Golden-age boom-bap (1988-1999) | Trap, drill, streaming rap (2009-2026) | 2020s underground (rage, plugg, jerk) | Boom-bap revival (2010-2026) |
|---|---|---|---|---|
| Integrated loudness | about -14.5 LUFS (middle half -17.8 to -12.0) [M]; the 1990 Billboard top 30 averaged -12.5 [S: Țînț & Drăgulin 2025, all genres] | about -10.4 for the catalogue (C) [M]; chart hits about -8.3 (54 Global 200 top-10 songs, H1 2024, all genres) [M: iZotope 2024] | not measured | about -10.3 [M] |
| Loudest section | no source | short-term maximum about -6 LUFS, 2-4 LU over the integrated level (the 2024 chart set) [M: iZotope 2024] | no source | no source |
| True peak | no source for the era (CD masters were bound by 0 dBFS sample peaks; their true peaks are not measured anywhere found) | 80% of the 2024 chart set peaks above 0 dBTP, half between 0.00 and +0.75 [M: iZotope 2024] | no source; the practice of pushing "into the red" (below) suggests the same or more | no source |
| Dynamics | PLR 12.6 dB in 1990 (Billboard top 30, all genres) [S: Țînț & Drăgulin 2025] | PLR about 9.3 dB since 2010; LRA mostly 3.7-6.8 LU [S: Țînț & Drăgulin 2025; iZotope 2024] | no source | no source |
| How the loudness is reached | no source for hip hop | the 808 is the largest peak, so the kick and 808 (or the drum bus) are clipped before the limiter, which then only catches what is left [S: Sage Audio; Mastering.com, "Intentional clipping"]; the drum bus mixed "almost hitting red" [S: SOS 2019] | distortion and clipping as the sound itself: "intentional clipping", "the master pushed into the red" [S, weak: musicproductionwiki; Dazed 2025 ("layered distortions")] | no source |
| Low-end mono and width | records cut to vinyl (the DJ format of the era) need mono bass: cutting engineers sum the lows to mono with an elliptical equaliser, in one walkthrough up to about 200 Hz, and ask for mono bass in the mix [S: iZotope "Mastering for vinyl"; Emil Berliner Studios] | hip-hop/rap is the narrowest genre in the 2024 chart set (average side minus mid -8.5 LU across genres) [M: iZotope 2024] | no source | no source |
| Top end | dark: sampler bandwidth (SP-1200: nothing above about 13 kHz), vinyl sources, low-passed loops [M; S] | trap balance (C) | not measured | dark (C) [M] |
| Playback the masters are made for | vinyl (DJs), radio, cassette, car systems [H: no source with numbers] | streaming with loudness normalisation (Spotify and Tidal -14, YouTube -13, Apple -16) [S: Splice]; phones, so the 808 needs harmonics around 100 Hz "to be audible on small speakers" [S: SOS 2019]; cars and clubs [H] | streaming and SoundCloud [H] | streaming [H] |

**What this changes in Spectre's masters** (engine/master.py; proposed 2026-11-25, in engine/genres.json and engine/targets.json since 2026-11-26):
- **Golden-age boom-bap gets its own target and loudness.** Tonal target `boombap_golden` (C: 257 tracks, 1988-1999), integrated **-14 LUFS** (the measured median is -14.5; -14 is also where streaming normalises, so the era master is not turned up on playback), true peak -1 dBTP, low end mono below **150 Hz** (the vinyl practice above; the value is hand-tuned between the engine's 120 Hz and the 200 Hz of one cutting walkthrough). Configuration `hiphop_golden`.
- **The modern boom-bap revival gets its own target, at modern loudness.** `boombap_2010` (193 tracks, 2010-2021), -10.5 LUFS, -1 dBTP, mono below 120 Hz. Configuration `boombap`.
- **Trap, drill and streaming rap keep `hiphop_2015`.** The trap-only measurement (`trap_2015` in the proposal, 463 tracks) is within 1-1.5 dB of it everywhere; it is offered as an optional `--target trap_2015` for a pure trap, drill or rage brief (about 1 dB less at 100-250 Hz, 0.5-1.5 dB more above 5 kHz), not as a new default.
- **Rage and the 2020s underground** have no measured target and no hip-hop-specific loudness figure: use `hiphop_2015` or `trap_2015`, extrapolated. Their defining master move (clipping hard into a ceiling) is not a setting yet (G, item 4); until then, do it in the mix: `clip` on the 808 and drum buses, and drive on the 808 itself.
- **Loudness for modern hip hop stays at -10.5** (the open item in "The decision" stands: a louder master, about -9, is still to be tested): the catalogue's -10.4 agrees with it; the charts' -8.3 is louder.

### F. Bleeding edge (2024-2026): a checklist
For a brief that asks for "the newest sound" without naming a strand (PRODUCTION.md section 5, item 10). Sources in A-E; **engine** says what Spectre can do today (docs/MANUAL.md "Production" and "Modern strands"; engine/synth.py, engine/mixbus.py, engine/master.py).
| # | Element | Source | Engine |
|---|---|---|---|
| 1 | **Pick the strand first**: mainstream streaming trap, drill, or one of the underground waves (rage, pluggnb, jerk); the 2020s split is mainstream vs underground, not city vs city | [S] Duinker 2020 (post-regionalism); Wikipedia "Rage", "Plugg", "Jerk"; Complex 2025 | yes (a decision) |
| 2 | **Tempo**: trap 140-150 written, felt at 70-75 (Mixgraph trap median 143, middle half 140-150); hip hop as a whole is drifting up (median 93 in 2003, 110 in 2026) | [M] Mixgraph 2026 | yes |
| 3 | **The 808 is distorted and is the lead**: overdriven, clipped 808s are named as the core of rage (2020-), terror plugg (2024-25) and jerk; parallel distortion on a duplicate 808 is the documented mix move | [S] Wikipedia "Rage", "Plugg" (The Face 2024); The Fader; SOS Inside Track 21 Savage 2019 | yes: `808` `drive`/`tone`, a stack with a driven octave layer (B), `sat`, `clip` |
| 4 | **Rage leads**: stereo-widened, EDM- and trance-derived saw leads playing short looped melodies; chiming bells (Yeat) | [S] Wikipedia "Rage" | yes: `supersaw` model 2, `polysynth` unison with `spread`, `bell` |
| 5 | **Pluggnb palette**: dreamy R&B pads and chords, video-game square and xylophone tones, sparse swinging drums (claps on 2 and 4, sparse 8th hats), the 808 standing in for the kick, beat skips and cuts; the fastest-growing genre on Splice in 2024 (+342.8% downloads) | [S] Wikipedia "Plugg"; MIDiA/Splice "Sounds of 2025" | yes: `polysynth`, `ep`, `bell`, `pluck`, drum patterns with gaps; the 808 without a kick |
| 6 | **Jerk drums**: "fidgety rhythms, staggered snares", compressed snare patterns, sidechained bass, layered distortion; Splice searches for jerk grew 16.1x (2026 report) | [S] The Face via Wikipedia "Jerk"; Dazed 2025 (UK plugg-jerk); Splice/Chartmetric 2026 | yes: written snare patterns, `sidechain`, `drive`/`clip` |
| 7 | **Irregular drums over a plain 4/4**: stop-start snares, syncopated kicks, "make 4/4 sound so convoluted", pitched-up familiar fragments | [S] The Fader 2025 (#stepTeam) | patterns yes; pitched-up fragments only of Spectre's own rendered phrases (`sampler`, G 1) |
| 8 | **Voices processed as instruments**: punched-in, glitchy Auto-Tune pushed into the foreground (jerk, Nettspend), screamed Auto-Tune (rage) | [S] Wikipedia "Nettspend", "Rage"; Dazed 2025 | **no**: no pitch-correction or Auto-Tune effect; `singer` sings clean; `vox2` chops approximate |
| 9 | **Samples are back in places**: Bronx sample drill (2021-) and "sexy drill" (2024) built on R&B and soul samples; soul samples on mainstream trap albums (2024); drumless loops (the Griselda/Alchemist strand) | [S] Wikipedia "Brooklyn drill"; Complex 2024; Tidal | partly: no recordings (by design); render Spectre's own "record" (`ep`, `piano`, `strings` through `lofi`, `srr`, `bitcrush`, `vinyl`) and chop, pitch and flip it with `sampler` (G 1) |
| 10 | **Jersey club bounce** in drill and rap: the five-kick figure (16th steps 1, 5, 9, 12, 15), 130-145 bpm, bed-squeak and vocal stabs | [S] Native Instruments; Soundtrap (Jersey drill 2022-23) | kick pattern yes; the squeak is a sample: no |
| 11 | **Short songs**: hip hop lost 29 s from 2018 to 2024, the largest drop of any genre; aim 2:00-3:00 for the newest sound | [M] Chartmetric 2024 | yes |
| 12 | **Loud by clipping**: 808 and drum bus clipped before the limiter; chart masters mostly above 0 dBTP (80% of the 2024 top 10) | [S] Sage Audio; Mastering.com; [M] iZotope 2024 | partly: `clip` on buses and tracks; the master's soft clipper has a fixed amount and Spectre holds -1 dBTP on purpose (E) |
| 13 | **Narrow, mono low end**; width from doubles, ad-libs and the lead only | [M] iZotope 2024 (hip-hop/rap the narrowest genre) | yes: `mseq` `side_hpf`, master mono below 120 Hz |
| 14 | **Tonal target**: `trap_2015` for streaming trap and drill (E); measured to 2021, **extrapolated** to 2024-26 | [M] catalogue to 2021 | yes (`trap_2015` in engine/targets.json since 2026-11-26) |

### G. Engine mapping for the subdivisions
**What the engine has** (docs/MANUAL.md; engine/synth.py, engine/mixbus.py, engine/master.py):
| Need | Engine |
|---|---|
| Swing and pocket (boom-bap 55-66%, trap straight) | `swing` (global or per track), `push_ms`, `dyn` velocity shapes, correlated `humanize` |
| Hat rolls in 16th and 32nd triplets, pitched rolls | written steps on the 16th grid (triplets as steps of 4/3), `roll_pitch`, `metalhat` |
| The UK drill hat figure (3+3+2) and displaced snares | written patterns; nothing special needed |
| A long, tuned, sliding 808; distortion; harmonics for phones | `808` (`decay`, `glide_ms`, `drive`, `tone`), the 808 stack with a driven octave layer and a keyed `dyneq` notch (B), `sat`, `clip` |
| Sampled-record colour (boom-bap, drumless, sample drill, phonk) | `lofi` (wow, flutter, sample rate, dust), `srr` (sample-rate reduction: the SP-1200's 26.04 kHz), `bitcrush` (12 bits), `pitch`, `vinyl` and `tape` textures, low-pass filters, on `ep`, `piano`, `strings`, `organ`, `bell` phrases |
| G-funk portamento saw lead, deep synth bass | `lead` (`glide_ms`), `polysynth` saw with `glide_ms` and `~` slides, `bass` / `sub` |
| Atlanta orchestral trap (brass, strings, choir stabs) | `strings`, `choir`, `polysynth` brass-like saws; no dedicated brass model |
| Rage leads and bells | `supersaw` model 2, `polysynth` unison with `spread`, `bell` (`"clean": true`) |
| Pluggnb pads, video-game squares, xylophone-like tones | `polysynth` (square, pulse), `ep`, `bell`, `pluck`, `glockenspiel` |
| Phonk cowbell | partly: `cowbell` is the 808's two square tones (540 and 800 Hz, 80 ms decay) with no `tune` or decay parameter, so a melodic phonk cowbell line needs a stand-in (two `polysynth` squares a ratio of 1.48 apart, band-passed 500 Hz-3 kHz, short decay) |
| Jersey club five-kick figure | written kick pattern |
| Crash-and-cut transitions, tape stops, reversed swells | section `exit` (`riser`, `reverse`, `tapestop`, `silence`) |
| Narrow, mono low end | `mseq` `side_hpf`, master mono below 120 Hz |

**What is missing** (proposals; none blocks a session):
1. **No recordings, so no real samples** (by design: everything is synthesised). The sampled strands (golden-age boom-bap, drumless, Bronx sample drill, phonk's Memphis vocal chops, Jersey club's bed squeak) can only be imitated, but the chop workflow itself now exists: `sampler` (since 2026-11-25, from the bass-music work: engine/bass.py, documented with docs/DUBSTEP.md "Engine mapping"; not yet in docs/MANUAL.md when this was written) plays back audio the engine rendered from another track, pitched like a tape (`mode` "pitch": slower and lower) or cut into `slices` and re-sequenced by note, with `reverse` and slides. So: render a "record" (an `ep`, `piano`, `strings` or `vox2` phrase through `lofi`, `srr` at about 26 kHz and `bitcrush` 12, with `vinyl`), then chop, pitch and flip it with `sampler`, the way an SP-1200 or MPC was used. Not yet tried on a hip hop beat; say in a brief that the "sample" is Spectre's own.
2. **No pitch-correction or Auto-Tune effect.** The hard-tuned, glitchy or screamed Auto-Tune voice is a defining element of streaming trap, rage and jerk (F 8); `singer` sings clean and `vox2` is wordless. A hard-tune effect (pitch snapped to the scale with a retune-speed parameter, the stepped artefacts left in) would be a contained addition to engine/svs.py's output path; it is the largest gap for the 2020s strands.
3. **No rapped voice.** The engine sings; it does not rap. Spectre's beats leave the verses to a rapper (Configuration "Role"); a brief that needs rapped words cannot be met.
4. **The master's clipper is fixed.** engine/master.py runs a soft clipper (amount 0.5) before a true-peak limiter at the genre's ceiling (-1 dBTP). The rage and terror-plugg practice of pushing the whole master "into the red", and the chart practice of true peaks above 0 dBTP (E), are not settings. Proposal: a `clip` amount in the genre's `master` block (default 0.5, unchanged for every existing genre) so a rage master can clip harder at the same ceiling; the -1 dBTP ceiling stays (MP3 encoding, docs/MANUAL.md).
5. **A tunable `cowbell`** (`tune`, `decay`): small, and the only thing between the engine and a drift-phonk lead.
6. **No dedicated brass model** for the Luger-era orchestral stabs; `polysynth` saws and `strings` stand in.
7. **No measured tonal target after 2021** for any subdivision (E): only reference masters bought and measured locally can close it (PRODUCTION.md section 3).

### H. Which target and settings each kind of brief uses
`hiphop_golden`, `boombap` and `--target trap_2015` were proposed 2026-11-25 (with their curves; E) and are in engine/genres.json and engine/targets.json since 2026-11-26.

| The brief says | Subdivision | Configuration and master | Elements to build from |
|---|---|---|---|
| nothing about era or strand ("a hip hop beat", "trap") | current practice: streaming trap (C) | `--genre hiphop` (`hiphop_2015`, -10.5 LUFS, -1 dBTP) | C, streaming trap column; F |
| "the newest sound", "2025", "underground" | 2020s underground or current mainstream | `--genre hiphop` (or `--target trap_2015`), extrapolated | F (bleeding edge), C 2020s column |
| "90s", "golden age", "boom bap" with an era | golden-age boom-bap | `--genre hiphop_golden` (`boombap_golden`, -14 LUFS, mono below 150 Hz) | C golden column, D East or West Coast |
| "boom bap" today, "Griselda-style", "drumless" | boom-bap revival | `--genre boombap` (`boombap_2010`, -10.5 LUFS) | C revival column |
| "drill", "UK drill", "Chicago drill", "NY drill" | the named drill branch (D) | `--genre hiphop` (drill is not measured; trap figures) | D, drill table |
| "rage", "aggressive", "hard" (trap side) | rage or streaming trap | `--genre hiphop`, or `--target trap_2015` | C, F 3-4, "Aggressive hip hop" above |
| "G-funk", "West Coast 90s" | West Coast | `--genre hiphop_golden` | D regions |
| a folk-fusion trap brief (003-006 family) | streaming trap plus the culture's lead | `--genre hiphop` | C streaming trap; the culture brief |
| Spectre's released 001-006 | as released | `--published` | "The decision" |

### I. What this changes in the text above, and what stays unsourced
- **"The decision" said the tempo choice "doesn't change the master".** True for trap against the `hip hop` measurement (within 1-1.5 dB). Not true when the boom-bap pocket comes with its era or strand: golden-age boom-bap is about 4 dB quieter, 3-4 dB heavier at 97-183 Hz and 3-6 dB darker above 6.4 kHz than trap; modern boom-bap has 5 dB less under 32 Hz and is 2-3.5 dB darker above 6.4 kHz (C). Hence the two boom-bap configurations proposed in E. "No new entry for aggressive hip hop" stands: aggression is a strand and mix choice (C, F 3), and no measurement separates it.
- **"Era assessment" asked for a trap-only curve.** Measured (C): within 1-1.5 dB of `hiphop_2015`, so `hiphop_2015` stays the default.
- **CRAFT.md §2's drill line** (140-145, sliding 808s, off-placed snare, triplet hats) describes the UK and Brooklyn branches; Chicago drill has no slides (D).
- **CRAFT.md §1's swing values** (boom-bap 55-60%, heavy 62-66%, trap 50-52%) and §8's loudness ranges stay craft; the catalogue's loudness (-10.3 to -10.4 for trap and modern boom-bap) agrees with §8's "-9 to -11 for modern hip-hop".
- **Not sourced or not measured here:** any tempo for rage, plugg or Chicago drill; drill's tonal balance and loudness (too few records in the open data); everything tonal after 2021; the loudest-section loudness and true peaks of any hip hop subdivision (the only numbers are the all-genre 2024 chart set); the playback each wave was made for (marked [H]); the tempo of Mustard's 2024 West Coast sound. The catalogue's tempo estimates for trap are too scattered to use (C).

Sources for "Granularity" (read 2026-11-25): measurements: MusicBrainz search API and AcousticBrainz low-level data (CC0), through `tools/refcurve.py catalogue` and `tools/catalogue_stats.py tag` (sets and curve files in the orchestrator's proposal, 2026-11-25); Mixgraph, hip-hop and trap tempo: https://www.mixgraph.io/bpm-for/hip-hop , https://www.mixgraph.io/bpm-for/trap-hip-hop ; Chartmetric, shorter songs: https://hmc.chartmetric.com/shorter-songs-trend-streaming-history/ ; iZotope, mastering trends 2024: https://www.izotope.com/en/learn/mastering-trends ; Țînț & Drăgulin 2025 (Configuration). History and style: Wikipedia, "Trap music", "Drill music", "UK drill", "Brooklyn drill", "Rage (music genre)", "Plugg", "Jerk (music genre)", "Nettspend", "Impact (song)", "G-funk", "Crunk", "Phonk", "E-mu SP-1200" (each read for its cited claims; the citation behind each claim is named in the text where the article gives one); Roland, "The Future Is Still 808": https://articles.roland.com/?p=110003 ; LANDR, "SP-1200": https://blog.landr.com/sp-1200 ; PBS, "How trap music took over" (Lex Luger on hat rates): https://www.pbs.org/video/how-trap-music-took-over-7cdryn ; B. Duinker, "Good things come in threes: triplet flow in recent hip-hop music", Popular Music 38/3 (2019): https://www.cambridge.org/core/journals/popular-music/article/good-things-come-in-threes-triplet-flow-in-recent-hiphop-music/99BC46987A0BF369A0A3CCFC54F1CDBB ; B. Duinker, Diversification and Post-Regionalism in North American Hip-Hop Flow (PhD, McGill, 2020; abstract only): https://escholarship.mcgill.ca/downloads/7s75dh89t ; Splice, "The Sound: ATL Trap": https://splice.com/blog/the-sound-atl-trap ; Sound On Sound, Inside Track: 21 Savage "A Lot" (2019): https://www.soundonsound.com/techniques/inside-track-21-savage ; Lil Baby "Sum 2 Prove" (2020): https://www.soundonsound.com/techniques/inside-track-lil-baby-sum-2-prove ; Lil Tecca "Ransom": https://www.soundonsound.com/node/4920677 ; MusicRadar / Computer Music, "The beginner's guide to: drill" (2022): https://www.musicradar.com/news/the-beginners-guide-to-drill ; DJ Mag, "The evolving sound of UK drill": https://direct.djmag.com/longreads/evolving-sound-uk-drill ; Attack Magazine, "UK drill" beat dissected: https://www.attackmagazine.com/technique/beat-dissected/uk-drill/ ; MIDiA Research and Splice, "Sounds of 2025" (2025-01-22): https://www.midiaresearch.com/blog/sounds-of-2025-midia-and-splice-name-pluggnb-musics-fastest-growing-genre ; Splice, "Fastest-growing sounds on Splice" (with Chartmetric, 2026-07-27): https://splice.com/blog/fastest-growing-sounds-on-splice/ ; The Fader, ivvys and #stepTeam (2025-05-01): https://www.thefader.com/2025/05/01/ivvys-stepteam-producer-interview ; The Fader, the UK rap underground (2025-06-06): https://www.thefader.com/2025/06/06/uk-rap-underground-timeline-key-artists-fakemink-yt ; Dazed, the UK underground plugg-jerk sound (2025): https://www.dazeddigital.com/music/article/66317/1/5-highlights-from-plaqueboymaxs-uk-underground-livestream-yt-jim-legxacy-kwes-e ; Complex, rage as underground rap's sound (2025): https://complex.com/music/a/antonio-johri/best-rage-rap-songs-of-all-time ; Tidal, "Buffalo boom bap: a Griselda primer": https://tidal.com/magazine/article/griselda-primer/1-75548 ; Okayplayer, Daringer and "DR. BIRDS": https://www.okayplayer.com/griselda-dr-birds-daringer ; Native Instruments, Jersey club: https://blog.native-instruments.com/jersey-club/ ; Soundtrap, Jersey drill: https://blog.soundtrap.com/?p=1233 ; Melodigging, jerk (weak): https://www.melodigging.com/genre/jerk ; musicproductionwiki, rage beats (weak): https://musicproductionwiki.com/articles/how-to-make-rage-beats ; Sage Audio, mastering hip hop: https://www.sageaudio.com/articles/mastering-for-hip-hop-music ; Mastering.com, intentional clipping: https://mastering.com/intentional-clipping-the-anti-compressor/ ; iZotope, mastering for vinyl: https://www.izotope.com/en/learn/mastering-for-vinyl-tips-for-digital-mastering-engineers ; Emil Berliner Studios, vinyl mastering: https://emil-berliner-studios.com/en/vinyl/vinyl-mastering ; Berklee Today (2022): https://college.berklee.edu/node/2512271 ; a Cambridge University Press chapter, "Rhythm in contemporary rap music" (abstract line only).

## Unsourced in this brief
The 85-100 window for a hard boom-bap pocket (inside the measured ranges, but chosen by craft), the rate of change, the aggression cues beyond the emotion research in CRAFT.md, and the "two pockets" framing.

---

# Part 2: docs/CRAFT.md

_Rooted in hip-hop and trap production, where Spectre started; the genre briefs in `docs/` extend it to other traditions._

Distilled from production guides, producer interviews and music-emotion research. This is a starting vocabulary, not a rulebook; the feeling decides when to break it.

## 1. Groove is the first emotion

- **Swing.** In hip-hop the even 16ths (the "e" and "a") get pushed late. 50% = straight. Lo-fi / boom-bap sits around 55–60%; heavy, lazy pocket 62–66%; trap is mostly straight (50–52%), with swing reserved for hat rolls.
- **Pocket and micro-timing.** Snare 5–15 ms late = laid-back, head-nodding. Kick a little early = urgency, forward lean. Dilla time: different elements on different feels at once (straight hats over swung kicks, a snare that drags, a kick that rushes 20–30 ms). It reads as human, unsteady and intimate.
- **Velocity.** No two hits are equal. Main hits around 0.85–1.0, offbeat hats lower, ghost snares around 0.3–0.45 (usually the 16th before or after the backbeat). Shape velocity as a phrase (a curve across the bar), don't just randomize it.
- **Space.** What you leave out is a decision. A missing kick on the 1 after a fill hits harder than a kick.

## 2. Drum vocabulary

- **Boom-bap** (85–95 bpm): kick on 1 and the "and" of 2 or similar syncopation, snare on 2 and 4, swung 8th or 16th hats, ghost notes, dusty and compressed. Nostalgic, grounded, cerebral.
- **Lo-fi** (70–90 bpm): soft and swung, rimshots instead of snares, muffled kick, vinyl and tape. Warm, private, wistful.
- **Trap** (130–160 bpm, felt in half-time at 65–80): snare or clap on beat 3 of each bar, hats on 8ths or 16ths with rolls (1/32, 1/16 triplets, 1/64 bursts) and pitched rolls. The 808 carries the bass and often the melody. Cold, menacing, flexing, numb or euphoric depending on the melody.
- **Drill** (140–145): sliding 808s, syncopated kicks and snares (snare on 3 plus an off-placed one), triplet hats. Tension, threat.
- **By era, scene and strand** (the boom-bap eras, Atlanta and streaming trap, drill's Chicago, UK, Brooklyn and Bronx branches, rage, pluggnb, jerk, phonk), with measured tempos, lengths and masters: docs/HIPHOP.md "Granularity".
- **Rolls point at something.** A hat roll accents the beat it lands on. Use rolls to throw weight forward, not as decoration.
- **Layering.** Clap a few ms ahead of the snare = a bigger attack. Never stack two kicks that fight in the low end.

## 3. The 808 and the low end

- Tune the 808 to the key; it's a bass instrument, not a drum. Long decay = weight and dread; short = bounce.
- Glide (portamento) between notes = the signature slide. Sliding up = lift and swagger; down = sinking.
- Saturation gives the 808 harmonics so it's audible on small speakers; too much = aggression.
- Kick vs 808: either the kick is short and clicky and the 808 follows it, or sidechain the 808 under the kick. Don't let both own 50–60 Hz at the same instant.
- Sometimes the most powerful 808 moment is the silence right before it returns.

## 4. Harmony and melody (how the feeling gets its color)

- Mode and tempo are the two strongest emotion cues in research (Eerola et al. 2013; Micallef-Grimaud 2022), followed by register, dynamics, articulation and timbre.
- **Minor, slow, low register, soft, legato, dark timbre** → sadness. **Major, faster, higher, brighter, staccato** → joy. **Fast, loud, rough timbre, dissonance** → anger. **Unstable harmony, sudden dynamics, high register tension, sparse low drones** → fear.
- Hip-hop borrows jazz and soul harmony: m7, m9, maj7, add9, 7b9. Sevenths and ninths give "subtle sadness" or warmth without melodrama.
- Useful progressions:
  - i – VI (dark, cyclical): Am – F
  - i – iv – VI – V or i – VI – III – VII (sad, cinematic)
  - i – bII (Phrygian, menacing, drill/trap)
  - ii9 – V13 – Imaj9 (soulful, warm, resolved)
  - i9 – iv9 looping (lo-fi melancholy, unresolved)
  - Imaj7 – iii7 – vi7 – IVmaj7 (tender, bright-sad)
- Loops are 2, 4 or 8 bars. A hip-hop loop rarely resolves fully; the unresolved loop is the engine.
- Melody: a 2-bar motif that repeats with small changes. Simple beats complex. Leave room for a vocal in the 300 Hz–3 kHz zone during verses.

## 5. Sound and texture

- Timbre carries emotion: felt or electric pianos = intimacy and nostalgia; bells and music boxes = childhood and eerie fragility; choirs and strings = scale and grief; detuned synth leads = unease or euphoria; distorted 808 = aggression.
- "Sampled" sound: low-pass, sample-rate and bit reduction, wow and flutter, vinyl crackle, tape hiss. Pitched down = heavier and sadder; pitched up = chipmunk soul and nostalgia-joy.
- Reverb = distance and memory; dry = intimacy and confrontation. Delay throws fill space at phrase ends.
- Slight detune and imperfection make it human.

## 6. Arrangement (a "normal length" beat is about 2:30–3:30)

- Common form: Intro (4–8) – Hook (8) – Verse (16) – Hook (8) – Verse (16) – Hook (8) – [Bridge (8)] – Hook (8) – Outro (4–8). Everything in multiples of 4 bars.
- Intro: fewer elements, often the melody alone or filtered. Verse: a simpler beat that leaves room for a rapper. Hook: the fullest version of the beat.
- Change something every 4–8 bars: add or remove a layer, a hat variation, an 808 pattern flip, a counter-melody. A 16-bar verse with zero change is dead air.

## 7. Transitions: where the feeling moves

- **Drop-out:** cut drums or the 808 for the last beat or bar before a section. Silence = anticipation; the return = release.
- **Filter sweep:** low-pass the music for the last bars of a section and open it up on the downbeat (or close it for an exit).
- **Riser / reverse cymbal / reversed note** into the downbeat = lift. **Downlifter / impact** on the downbeat = weight.
- **Snare or hat roll** in the last half-bar = build.
- **808 stop**, then a slide back in on the hook.
- **Tape stop** = collapse, ending, exhaustion.
- **Half-time switch** (snare moves from 2 and 4 to 3) = weight drops and time slows: sadness, heaviness, swagger.
- **Bridge or switch-up**: a new chord, beat flip or key lift for the last section = a turn in the story.
- **Emotional mapping of transitions:** build and release = hope, triumph. Drop-out with no return = loss. Endlessly delayed resolution = longing. Abrupt cuts = shock and anger. Gradual erosion (elements leave one by one) = fading, memory, grief.

## 8. Mix and master

- Kick and snare are the loudest elements after any vocal; the 808 is felt more than heard; melodic elements sit under the drums in hip-hop.
- High-pass everything that isn't kick or bass (around 100–150 Hz).
- Glue compression on the drum bus; light saturation on the master; limiter to around -9 to -11 LUFS for modern hip-hop, -12 to -14 for lo-fi.
- Check in mono and low-passed: the groove should still hit.
