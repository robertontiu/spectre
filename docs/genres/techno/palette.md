# Techno: Palette

Genre config for step 2 (Palette). Read the shared doc [docs/steps/palette.md](../../steps/palette.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

Runs inside the Loop step. All roles are Spectre's own synthesis: the librarian found no drum-machine or synth sample set with a clean licence, and these genres are synthesis by nature ([README.md](README.md) "Instrument roles").

## Layer roles

**Layer roles** [R S5, S6]; the must-not column is partly hand-tuned:
| Part | Layers and what each supplies | Must *not* |
|---|---|---|
| Kick | body (a tuned sine with a pitch drop, 45-60 Hz; in a rumble track high-passed near 50 Hz), punch (100-200 Hz), click or 909 noise top (2-5 kHz); hard techno: the body and punch distorted together, the transient kept | ring past the next 16th at fast tempos; carry 300-600 Hz box |
| Rumble | the kick's reverb tail, distorted and low-passed (under 100-250 Hz), mono, ducked by the kick; tuned by the kick's pitch | be wide; fight an offbeat sub (one sub source) |
| Bass | offbeat sine sub, or a rolling saw / acid / distorted lead-bass high-passed about 150 Hz above a rumble | own the kick's fundamental |
| Hats, ride | 909 closed 16ths, open offbeat, ride 8ths; top above 6-8 kHz, metallic, from tones and 6-bit grit, not hiss | a hiss bed; a 200 Hz-1 kHz rattle |
| Clap / snare / percussion | a 909 clap or snare on 2 and 4 (or none), toms, congas and bongos (hard groove), rims | a pop snare backbeat that turns it into house or EDM |
| Hook sound | one acid line, one stab or one distorted riff in the 200 Hz-4 kHz band; optional rave stab or hoover in the revival strands | play a song-like melody |
| Atmosphere | pads, drones, static and noise in intros and breakdowns, filtered | sit in the hook's band during the peak |
| Voice (wordless `vox2`) | a short pitched-down, gated or delayed vowel fragment, used in 8-bar calls | a sung line (Spectre makes instrumentals only) |
| FX | sweeps, risers, reverse hits, delay throws | replace the groove as the build |

## Sound design numbers

- **Kick:** three layers (body, transient, an optional click), tuned to the key, the fundamental boosted 1-3 dB; roll off under 30 Hz; high-passed about 50 Hz in a rumble track (the rumble supplies the sub); about 3 dB cut near 500 Hz; a 909-style kick has a strong pitch envelope and is compressed. Hard techno: short, punchy, distorted with the transient intact, the pitch falling to the fundamental over the first 10-20 ms; A and C are common keys. The kick sits about 5-6 dB under the mix total [R S5, S6]. A hard-groove 909 kick needs heavy processing, tough but not too short [R S7].
- **Rumble:** the kick (or a second, longer, softer kick) sent to a return: reverb 100% wet, then distortion, then a low-pass, ducked by the dry kick so it swells between hits (the oompa); the channel mono. Reverb 3-5 s in one source; low-pass from 96.6 Hz through about 150-250 Hz to 800 Hz at 48 dB/oct with lighter distortion; high-pass 20-30 Hz; a boxy notch near 135 Hz; about 8 dB under the dry kick. Distortion before the reverb washes it, after the reverb distorts the large sound again, after the filter regenerates overtones [R S6, S5]. A rhythmic rumble puts a delay before the reverb; a MIDI rumble plays 16ths with the on-beat 16ths nearly silent; a multiband rumble splits rates by band [R S6].
- **Hats and cymbals:** 909 closed hats on the 16ths with the first 16th left to the kick, velocities varied; a 909 open hat on the offbeat, its decay alternating shorter and longer; a ride on 8ths or quarters, every second hit shorter and quieter, ducked by the kick, rolled off below 1 kHz; the 909's hats, crash and ride are 6-bit samples [R S5, S6, S7, S3].
- **Bass:** the rumble (hard and industrial: the only sub); the offbeat sub (a sine root on the offbeats, lightly ducked, the kick's fundamental cut from it); the rolling bass (saw or square, a fast filter envelope, 16ths with the first 16th of each beat rested, audible in the mids); hard techno's mid-bass activity sits at about 100-400 Hz [R S5].
- **Acid:** a 303 line (minor, 8 or 16 steps, accents, slides, ghost notes), high resonance, cutoff, resonance and envelope amount ridden over 8-16 bars, saturated or distorted; high-passed about 150 Hz in a rumble track [R S5, S3].
- **Stabs, riffs, leads:** a riff of one or two notes; Detroit chord patches; dub techno's single chord stabs through tape delay and reverb; melodic techno's detuned saw arps through a 12 dB low-pass with light downsampling grit and granular space; hard techno's distorted lead-bass (saw or square, unison, heavy drive) and the revival's rave stabs and hoovers [R S5, S3, S4].
- **FX and noise:** noise sweeps, risers and filtered loops in breakdowns; reverse claps and snare rolls in transitions; sends ridden; industrial static and drones [R S5, S3].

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
| hard groove (`strand_detail`) | tough but not too short, a noticeable pitch, 30-80 Hz | as host | distorted melodic loops, occasional acid; the percussion loops are half the identity |

[R S3, S2].

## Engine instruments by role (the pool: `engine/genres/techno/pool.json`)

kick: `kicksub` + `kickpunch` + `kickclick` as a stack, `kick909`, `hardkick`, `clubkick` · rumble: return `"type": "rumble"` or a kick track's `"rumble": true`, `tone` sub 96.6 / deep 150 / warm 250 / grit 800 Hz · offbeat sub, rolling bass: `sub`, `trancebass`, `polysynth` · acid: `acid` · hats, ride: `hat909`, `openhat909`, `ride909`, `metalhat` · clap, snare: `clap909`, `snare909` · percussion: `conga`, `bongo`, `tom909`, `rim909`, `tom`, `kittom`, `rim`, `cowbell`, `shaker` · stabs and leads: `polysynth`, `supersaw` model 2, `hoover`, `fmgrowl`, `wavetable` · textures: `granular`, `shimmer`, `comb`, `resonator`, noise via `polysynth`. **How the fitted instruments measured** [R S10] (lower is closer):
- rumble (return `"type": "rumble"`, or a kick track's `"rumble": true`): reverb 0.67 s, 24 dB drive, a 48 dB/oct low-pass, mono, silent on each hit and swelling back over 1.43 beats, 9.5 dB under the kick. Against 8 recorded kick-and-rumble loops: level half-way through the beat -6.8 dB under the kick (references -6.1); pump shape 4.0 dB RMS; 25-800 Hz spectrum 4.9 dB.
- `hardkick`: against 15 recorded hard-techno kicks, third-octave RMS 7.0 dB; crest 3.8-4.1 dB against the references' 7.0 (distort, then check the transient: mix.techno.R6).
- `kick909`, `hat909`, `openhat909`: close to the one recorded 909 they were fitted to; on other 909 recordings no better than the older stand-ins (`clubkick`, `metalhat`).
- `conga`, `bongo` (open stroke fitted; slap, mute and bass strokes hand-tuned), `tom909`, `rim909`: closer than `darbuka`, `tom`, `rim` against recordings. `hoover`: third-octave RMS 6.2 dB against 6 recordings, peakier (crest 17 against 12.4 dB).
- Not available: a return feeding a return (no delay into a rumble reverb; no tape echo with saturation in the feedback path); one ramp spanning several sections (split it per section with matching end and start values).

## Characteristic imperfection, and what is wrong

Right: hardware grit (6-bit cymbals, 303 slides that overshoot, overdriven mixers), a ride or open hat that varies hit to hit. Wrong in every strand: a wide or phasey sub, a rumble that masks the next kick (no ducking), distortion that eats the kick's transient [R S6, S7]; hand-tuned.

## Nearest wrong sounds (for palette.general.R10)

A big-room tok kick and white-noise riser builds (EDM); a supersaw anthem breakdown (trance); orchestral hits and taiko (score); car and engine samples or any sound effect that illustrates the brief's subject; a wide, chorused sub or a rumble without ducking (mud); a hardstyle reverse-bass or donk kick; trap hi-hat rolls; a clean, undistorted 2010s kick at 150 bpm in the `hard` strand (reads as sped-up peak-time); a pop snare backbeat (house or EDM); a hiss bed in place of metallic hats; a song-like lead melody [R S11, S5]; hand-tuned.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| palette.general.R2 role vocabulary | `kick`, `sub`, `bass`, `clap` / `snare`, `hats`, `perc`, `lead` (the hook: stab, pluck, acid), `pad` (texture), `vocal`, `fx`, `return` | [R S5, S6, S10] |
| palette.general.R3 core roles | `kick`, `sub`, `hats`, `lead`; `minimal` strand: `kick`, `sub`, `hats` | [R S5, S3]; the list is hand-tuned |
| palette.general.R5 sub line | 150 Hz; only `kick` and `sub` below it. A `bass` (rolling, acid, lead-bass) is high-passed 120-160 Hz whenever a rumble plays | [R S5, S6] |
| palette.general.R6 `palette.lead_bite` | on for the hook in every strand but `dub` and `minimal` (their hook is dark or absent) | hand-tuned |

## Rules

- **palette.techno.R1** [tool] The kick is tuned: its fundamental lies at 45-60 Hz (30-80 Hz for a hard-groove kick) and its pitch class is the root of the key the Loop step locks. *Check:* `palette.kick_tuning` (new). *Source:* [R S5, S6, S7].
- **palette.techno.R2** [tool] There is exactly one sub source beside the kick: a rumble, or an offbeat sub, or a rolling bass with its own sub. A rumble and an offbeat sub never sound together. *Check:* `palette.sub_sources` (new): tracks or returns with role `sub` sounding in the same bars, at most 1. *Source:* [R S3, S5].
- **palette.techno.R3** [tool] A rumble is mono, low-passed between 90 and 800 Hz, high-passed at 20-30 Hz, silent or ducked on each kick hit and swelling between hits, and sits 5-10 dB under the kick half-way through the beat. *Check:* `palette.rumble_shape` (new). *Source:* [R S6, S5, S10]; the 5-10 dB window is hand-tuned around those.
- **palette.techno.R4** [tool] The top end is metal, not hiss: hats, ride and noise FX pass the phone check against the strand's curve. *Check:* `phone.top_end`. *Source:* [R S5, S6, S12].
- **palette.techno.R5** [tool] No tuned percussion voice rings: a conga, bongo, tom or rim struck many times per bar at one tuning passes the ring check in the 8-bar loop. *Check:* `ring.tone`. *Source:* [R S12] (an owner verdict: an open bongo on one pitch, 14 hits per two bars, rang through the track).
- **palette.techno.R6** [judge] The kick type, the sub source and the hook sound match the brief's strand in the table "By strand", or the ledger names the departure and its reason. *Source:* [R S3].
- **palette.techno.R7** [guide] Build the kick in three layers (body, punch, click) and distort body and punch together in the hard strands, keeping the transient. At 145-155 bpm the kick ends before the next 16th (about 100 ms) or rings on purpose into the rumble. *Source:* [R S5, S6, S10].
- **palette.techno.R8** [guide] Choose the rumble's low-pass for the job: the lower, the more it is sub only; the higher, the more rattle and grit is heard. The fitted tail is short (0.67 s): the loop swells from silence each beat. *Source:* [R S5, S6, S10].
- **palette.techno.R9** [guide] Let the open hat and ride vary hit to hit (a shorter decay on one, longer on the next; every second ride hit shorter and quieter). *Source:* [R S5, S6].
- **palette.techno.R10** [guide] One acid line, one stab or one riff. A second hook sound is a weapon used in 8-bar calls, not a second lead. *Source:* [R S5, S11]; hand-tuned.
- **palette.techno.R11** [guide] Give percussion loops grit (time-stretch, distortion, filters); alternate strokes or tunings on hand drums so no single pitch repeats all bar. *Source:* [R S7, S12].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the one-sub-source low end, the tuned mono kick, the rumble's shape, the role list. Free: which hook, how it moves, the percussion, all sound design inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Locked in addition: the kick's fundamental and note; which of the three sub sources is used; the rumble `tone`.

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `palette.kick_tuning` | the kick body's fundamental (from the definition, confirmed on the stem) in Hz and as a pitch class against the locked key's root | 45-60 Hz (hard groove 30-80); pitch class = root; error | [R S5, S6] | R1; harmony.techno.R2 |
| `palette.sub_sources` | number of tracks and returns with role `sub` sounding in the same bar | at most 1; error | [R S3, S5] | R2 |
| `palette.rumble_shape` | for a rumble return: width, low-pass and high-pass settings, a duck keyed by the kick, level at mid-beat relative to the kick's peak level | mono; low-pass 90-800 Hz; high-pass 20-30 Hz; duck present; 5-10 dB under; warn (error for mono and duck) | [R S6, S10]; window hand-tuned | R3 |
| `phone.top_end` | existing; against the strand's curve | existing thresholds | docs/MANUAL.md | R4 |
| `ring.tone` | existing; on the 8-bar loop | existing thresholds; error | [R S12], calibrated | R5 |
| `clarity.low_end_owner` | configured: sub line 150 Hz; low-end roles `kick`, `sub` | 12 dB down; warn | [R S5, S6]; 12 dB hand-tuned | palette.general.R5 |
