# Techno: Palette

Genre config for step 2 (Palette). Read the shared doc [docs/steps/palette.md](../../steps/palette.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Runs inside the Loop step. All roles are Spectre's own synthesis: the librarian found no drum-machine or synth sample set with a clean licence, and these genres are synthesis by nature ([README.md](README.md) "Instrument roles").

## Layer roles

**Layer roles** [S where cited, else H]:
| Part | Layers and what each supplies | Must *not* |
|---|---|---|
| Kick | body (a tuned sine with a pitch drop, 45-60 Hz; in a rumble track high-passed near 50 Hz), punch (100-200 Hz), click or 909 noise top (2-5 kHz); hard techno: the body and punch distorted together, the transient kept | ring past the next 16th at fast tempos; carry 300-600 Hz box |
| Rumble | the kick's reverb tail, distorted and low-passed (under 100-250 Hz), mono, ducked by the kick; tuned by the kick's pitch | be wide; fight an offbeat sub (one sub source) |
| Bass | offbeat sine sub, or a rolling saw / acid / distorted lead-bass high-passed about 150 Hz above a rumble | own the kick's fundamental |
| Hats, ride | 909 closed 16ths, open offbeat, ride 8ths; top above 6-8 kHz, metallic, from tones and 6-bit grit, not hiss | a hiss bed; a 200 Hz-1 kHz rattle |
| Clap / snare / percussion | a 909 clap or snare on 2 and 4 (or none), toms, congas and bongos (hard groove), rims | a pop snare backbeat that turns it into house or EDM |
| Hook sound | one acid line, one stab or one distorted riff in the 200 Hz-4 kHz band; optional rave stab or hoover in the revival strands | play a song-like melody |
| Atmosphere | pads, drones, static and noise in intros and breakdowns, filtered | sit in the hook's band during the peak |
| Voice | a shouted or spoken loop, a chopped phrase, a pitched-down command | a sung song (standing rule 15) |
| FX | sweeps, risers, reverse hits, delay throws | replace the groove as the build |

Numbers for each sound (kick layers and tuning, the rumble chain and its disputed low-pass, 909 hats, acid, stabs, FX) are in reference.md "Sound design: kick, rumble, groove, bass, stabs". Open it before designing the kick or the rumble.

## By strand

| Strand | Kick | Sub source | Hook sound |
|---|---|---|---|
| `default`, `newest` | punchy, layered | rumble or offbeat sub, sidechained | a stab, a riff of one or two notes |
| `hard` (and schranz) | short, punchy, **distorted**, transient intact, pitch falling to the fundamental over the first 10-20 ms | **the rumble is the only sub**; all under 150 Hz mono | acid, distorted lead-bass (100-400 Hz activity), rave stabs, hoovers, noise hits |
| `industrial` | heavy, dry, distorted | rumble | static, drones, metallic noise, EBM bass sequences |
| `hypnotic` | rounded | a deep sub or rumble | dub chord stabs through delay and reverb; filtered loops |
| `dub` | rounded | deep sub | single chord stabs through tape delay and reverb |
| `minimal` | light | small sub | almost none: one element changes |
| `melodic` | clean | deep offbeat sub (no rumble: the measured curve has 4-4.5 dB less at 50-160 Hz) | cinematic arps and plucks, granular wash, big pads |
| hard groove (`strand_detail`) | "tough but not too short", a noticeable pitch, 30-80 Hz | as host | distorted melodic loops, occasional acid; the percussion loops are half the identity |

[R: reference.md "Strands of the modern era"; "Tonal balance" reading 3] [S, M].

## Engine instruments by role (the pool: `engine/genres/techno/pool.json`)

kick: `kicksub` + `kickpunch` + `kickclick` as a stack, `kick909`, `hardkick`, `clubkick` · rumble: return `"type": "rumble"` or a kick track's `"rumble": true`, `tone` sub 96.6 / deep 150 / warm 250 / grit 800 Hz · offbeat sub, rolling bass: `sub`, `trancebass`, `polysynth` · acid: `acid` · hats, ride: `hat909`, `openhat909`, `ride909`, `metalhat` · clap, snare: `clap909`, `snare909` · percussion: `conga`, `bongo`, `tom909`, `rim909`, `tom`, `kittom`, `rim`, `cowbell`, `shaker` · stabs and leads: `polysynth`, `supersaw` model 2, `hoover`, `fmgrowl`, `wavetable` · textures: `granular`, `shimmer`, `comb`, `resonator`, noise via `polysynth`. Fit numbers and what each was measured against: reference.md "Engine mapping", "Built 2026-11-26". Honest limit carried over: the 909 kick and hats match the one recorded machine they were fitted to and are no better than the older stand-ins on other 909 recordings [M].

## Characteristic imperfection, and what is wrong

Right: hardware grit (6-bit cymbals, 303 slides that overshoot, overdriven mixers), a ride or open hat that varies hit to hit. Wrong in every strand: a wide or phasey sub, a rumble that masks the next kick (no ducking), distortion that eats the kick's transient [R: reference.md "Characteristic imperfection"] [S, H].

## Nearest wrong sounds (for palette.general.R10)

A big-room "tok" kick and white-noise riser builds (EDM); a supersaw anthem breakdown (trance); orchestral hits and taiko (score); car and engine samples or any sound effect that illustrates the brief's subject; a wide, chorused sub or a rumble without ducking (mud); a hardstyle reverse-bass or donk kick; trap hi-hat rolls; a clean, undistorted 2010s kick at 150 bpm in the `hard` strand (reads as sped-up peak-time); a pop snare backbeat (house or EDM); a hiss bed in place of metallic hats; a song-like lead melody [R: reference.md "Nearest wrong sounds"; "Layer roles", Must not] [H].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| palette.general.R2 role vocabulary | `kick`, `sub`, `bass`, `clap` / `snare`, `hats`, `perc`, `lead` (the hook: stab, pluck, acid), `pad` (texture), `vocal`, `fx`, `return` | [R: reference.md "EQ map" (engine/eqmaps.json `techno`)] |
| palette.general.R3 core roles | `kick`, `sub`, `hats`, `lead`; `minimal` strand: `kick`, `sub`, `hats` | [R: reference.md "Layer roles"; "Strands"] [S]; the list is hand-tuned |
| palette.general.R5 sub line | 150 Hz; only `kick` and `sub` below it. A `bass` (rolling, acid, lead-bass) is high-passed 120-160 Hz whenever a rumble plays | [R: reference.md "Configuration" Low end; "EQ map" bass row (Futureproof: "Below 150 Hz, everything is mono"; acid high-passed about 150 Hz)] [S] |
| palette.general.R6 `palette.lead_bite` | on for the hook in every strand but `dub` and `minimal` (their hook is dark or absent) | hand-tuned |

## Rules

- **palette.techno.R1** [tool] The kick is tuned: its fundamental lies at 45-60 Hz (30-80 Hz for a hard-groove kick) and its pitch class is the root of the key the Loop step locks. *Check:* `palette.kick_tuning` (new). *Source:* [R: reference.md "Configuration" Low end; "Sound design", The kick (MusicRadar 2023: tune the kick to the key; Futureproof); hard groove 30-80 Hz (MusicRadar 2025)] [S].
- **palette.techno.R2** [tool] There is exactly one sub source beside the kick: a rumble, or an offbeat sub, or a rolling bass with its own sub. A rumble and an offbeat sub never sound together. *Check:* `palette.sub_sources` (new): tracks or returns with role `sub` sounding in the same bars, at most 1. *Source:* [R: reference.md "The shared core" 2; "Layer roles", Rumble ("one sub source")] [S].
- **palette.techno.R3** [tool] A rumble is mono, low-passed between 90 and 800 Hz, high-passed at 20-30 Hz, silent or ducked on each kick hit and swelling between hits, and sits 5-10 dB under the kick half-way through the beat. *Check:* `palette.rumble_shape` (new). *Source:* [R: reference.md "Sound design", The rumble (low-pass 96.6 Hz MusicRadar; 150-250 Hz Futureproof, Bonedo; 800 Hz Computer Music; 8 dB under, Bonedo); "Built 2026-11-26" (8 recorded loops: -6.1 dB at mid-beat; fitted -6.8)] [S, M]; the 5-10 dB window is hand-tuned around those.
- **palette.techno.R4** [tool] The top end is metal, not hiss: hats, ride and noise FX pass the phone check against the strand's curve. *Check:* `phone.top_end`. *Source:* [R: reference.md "Layer roles", Hats ("from tones and 6-bit grit, not hiss"); LESSONS.md "The top end is where synthesized noise gives itself away"].
- **palette.techno.R5** [tool] No tuned percussion voice rings: a conga, bongo, tom or rim struck many times per bar at one tuning passes the ring check in the 8-bar loop. *Check:* `ring.tone`. *Source:* [R: PRODUCTION.md 4c (d): owner on session 019 v030, "a continuous ringing sound through most of it"; the open bongo on E5, 14 hits per two bars, 11.6 dB over its neighbourhood] [M, owner verdict].
- **palette.techno.R6** [judge] The kick type, the sub source and the hook sound match the brief's strand in the table "By strand", or the ledger names the departure and its reason. *Source:* [R: reference.md "Strands of the modern era"] [S].
- **palette.techno.R7** [guide] Build the kick in three layers (body, punch, click) and distort body and punch together in the hard strands, keeping the transient. At 145-155 bpm the kick ends before the next 16th (about 100 ms) or rings on purpose into the rumble. *Source:* [R: reference.md "Sound design", The kick; "What is missing", gap 2] [S].
- **palette.techno.R8** [guide] Choose the rumble's low-pass for the job: the lower, the more it is sub only; the higher, the more rattle and grit is heard. The fitted tail is short (0.67 s): the loop swells from silence each beat. *Source:* [R: reference.md "EQ map", Disagreements kept; "Built 2026-11-26"] [S, M].
- **palette.techno.R9** [guide] Let the open hat and ride vary hit to hit (a shorter decay on one, longer on the next; every second ride hit shorter and quieter). *Source:* [R: reference.md "Sound design", Hats and cymbals] [S].
- **palette.techno.R10** [guide] One acid line, one stab or one riff. A second hook sound is a weapon used in 8-bar calls, not a second lead. *Source:* [R: reference.md "Layer roles", Hook sound; "The strand for this brief", Arc] [S, H].
- **palette.techno.R11** [guide] Give percussion loops grit (time-stretch, distortion, filters); alternate strokes or tunings on hand drums so no single pitch repeats all bar. *Source:* [R: reference.md "Sound design", Percussion and groove; PRODUCTION.md 4c (d)].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the one-sub-source low end, the tuned mono kick, the rumble's shape, the role list. Free: which hook, how it moves, the percussion, all sound design inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Locked in addition: the kick's fundamental and note; which of the three sub sources is used; the rumble `tone`.

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `palette.kick_tuning` | the kick body's fundamental (from the definition, confirmed on the stem) in Hz and as a pitch class against the locked key's root | 45-60 Hz (hard groove 30-80); pitch class = root; error | reference.md "Sound design" [S] | R1; harmony.techno.R2 |
| `palette.sub_sources` | number of tracks and returns with role `sub` sounding in the same bar | at most 1; error | reference.md "The shared core" [S] | R2 |
| `palette.rumble_shape` | for a rumble return: width, low-pass and high-pass settings, a duck keyed by the kick, level at mid-beat relative to the kick's peak level | mono; low-pass 90-800 Hz; high-pass 20-30 Hz; duck present; 5-10 dB under; warn (error for mono and duck) | reference.md "Sound design", "Built 2026-11-26" [S, M]; window hand-tuned | R3 |
| `phone.top_end` | existing; against the strand's curve | existing thresholds | MANUAL.md | R4 |
| `ring.tone` | existing; on the 8-bar loop | existing thresholds; error | PRODUCTION.md 4c, calibrated on session 019 | R5 |
| `clarity.low_end_owner` | configured: sub line 150 Hz; low-end roles `kick`, `sub` | 12 dB down; warn | reference.md "Configuration" [S]; 12 dB hand-tuned | palette.general.R5 |

## Sources

- [R] reference.md "Sound design", "Layering and EQ carving", "Strands of the modern era", "Nearest wrong sounds", "Engine mapping", "Built 2026-11-26"; docs/PRODUCTION.md 4c (d); docs/v2/instrument-research.md section 3 (techno) and section 4.
