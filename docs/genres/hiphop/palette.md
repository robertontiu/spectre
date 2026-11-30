# Hip hop: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs inside the Loop merge. Read [reference.md](reference.md) "Layering and EQ carving" (layer roles, EQ map, how to build it), C "Drum sound" and "Low end" rows, G, and CRAFT 3 and 5.

## The parts of a beat

| Part | Layers and jobs | Source |
|---|---|---|
| **Kick and 808** | one low-end instrument made of two: the kick is the hit (a short body at 50-70 Hz and a click), the 808 the sustained note under it; apart in time (a short kick tail), frequency (a keyed notch on the 808 at the kick's fundamental) and level (the 808 ducked) | iZotope "How to mix 808s" |
| **808** | a stack: a sine for the fundamental (30-60 Hz); an octave layer or 2nd and 3rd harmonics so it "rings out in many more types of speakers" | iZotope |
| **Snare / clap** | snare for body (150-250 Hz) and crack (2-3.5 kHz), a clap for width and top a few ms early; a rim or snap as a third colour in drill and trap | iZotope cheat sheet; CRAFT 2 |
| **Hats** | closed, open, sometimes shaker or ride; different decay and tone, panned a little apart | hand-tuned in v1 |
| **Melody / sample** | the main instrument plus what it lacks: an octave double, a pad or strings for body, a bell or pluck for attack, a texture as "air" | PRODUCTION.md 1; choices hand-tuned |

All [R: reference.md "Layer roles"]. **By strand:** golden: sampled breaks and kits through 12-bit, 26.04 kHz colour, records pitched down; trap: the 808 kit, long-decay tuned kick, crisp snares; streaming trap and the underground: kits "more distorted, edited and compressed", overdriven 808s; revival: dusty kits, loops filtered [R: reference.md C]. Timbre and feeling: felt or electric piano for intimacy; bells and music boxes for childhood and eerie fragility; choir and strings for scale and grief; detuned leads for unease or euphoria; a distorted 808 for aggression [R: reference.md CRAFT 5].

**Core roles:** `kick`, `808|sub|bass`, `snare|clap`, `hats`, `keys|lead|pluck|pad|strings|choir` [R: engine/eqmaps.json `hiphop`].

## Rules

- **palette.hiphop.R1** [tool] The 808 or bass has its fundamentals at 30-60 Hz and carries harmonics for small speakers: its level at 100-300 Hz is no more than 18 dB under its fundamental band. *Checks:* `bass.sub_fundamental` (30-60 Hz), `palette.bass_harmonics`. *Source:* [R: reference.md "EQ map", 808 (iZotope); E (SOS 2019: harmonics around 100 Hz "to be audible on small speakers")]; 18 dB hand-tuned. Off for `golden`, `boombap`, `gfunk` where the bass is a record-style bass (role `bass`), which follows `parts.range` only.
- **palette.hiphop.R2** [tool] The kick is short under an 808: where both are cast, the kick's level 150 ms after its onset is at least 20 dB under its peak. *Check:* `palette.kick_tail`. *Source:* "shorten the kick's decay so only its punch is left"; `tail` 0.06-0.09 [R: reference.md "Layer roles"; "How to build it in Spectre"]; 150 ms and 20 dB hand-tuned from those tail values.
- **palette.hiphop.R3** [tool] Kick and 808 are tuned apart or keyed apart: the kick's fundamental is not within a semitone of an 808 note that sounds with it, unless the palette declares the keyed notch or the duck. *Check:* `palette.kick_sub_tuning`. *Source:* [R: reference.md "Aggressive hip hop" (002: kick at 62 Hz, 808 notched); CRAFT 3 ("Don't let both own 50-60 Hz at the same instant")].
- **palette.hiphop.R4** [tool] Driven drums stay off the phone's static band: `phone.top_end` passes on the audition loop. *Check:* `phone.top_end`. *Source:* in 002 about 95% of the 4-12 kHz energy was the snare hits; "drive the body, then shelve or low-pass the top" [R: reference.md "Aggressive hip hop"].
- **palette.hiphop.R5** [tool] Textures (vinyl, tape, rain) are low-passed at 4-6 kHz unless one is declared the only "air" source. *Check:* `palette.texture_lpf`. *Source:* [R: reference.md "EQ map", Textures; MASTERING.md "Top end"].
- **palette.hiphop.R6** [judge] The palette matches the strand's source of sound: a sampled strand (`golden`, `boombap`, `lofi`, sample drill) declares its record colour (bit depth, sample rate, pitch, filter) on the loop's instruments; a synthesised strand (`trap`, `rage`, `pluggnb`, `drill_uk`) does not put record colour on its 808 and leads unless the ledger says why. *Source:* "Source of the sound: sampled or synthesised" [R: reference.md A 3; C "Drum sound"].
- **palette.hiphop.R7** [guide] Top end from tonal content (`metalhat`, bells, plucks), not from hiss. *Source:* [R: reference.md "Era assessment" ("The top end has the same condition as in trance")].
- **palette.hiphop.R8** [guide] 808 character: long decay for weight and dread, short for bounce; saturation for audibility, too much for aggression; in the newest strands the distorted 808 is the lead. *Source:* [R: reference.md CRAFT 3; F 3].
- **palette.hiphop.R9** [guide] Strand palettes: rage: stereo-widened saw leads, bells; pluggnb: dreamy pads, video-game squares, xylophone tones; G-funk: a high portamento saw lead over deep bass; Atlanta: synth strings, brass and woodwind stabs; drift phonk: a cowbell lead (the engine's `cowbell` is not tunable: use the stand-in). *Source:* [R: reference.md C, D, F 4-5, G].
- **palette.hiphop.R10** [guide] Pitched down is heavier and sadder; pitched up is chipmunk soul and nostalgia-joy. Reverb is distance and memory; dry is intimacy and confrontation. *Source:* [R: reference.md CRAFT 5].

## Nearest wrong sounds (used by palette.general.R10)

Hand-tuned from reference.md C: a long sub-heavy 808 in a `golden` or `boombap` brief (reads trap: the revival has 5 dB less under 32 Hz); a bright, wide top in `golden` (the SP-1200 has nothing above about 13 kHz); swung dusty breaks in a `trap` brief; sliding 808s in `drill_chicago` (slides are UK and Brooklyn); an EDM supersaw outside `rage`; a clean, undistorted 808 in `rage`.

## Rule room

**Fixed 75% / free 25%**, as shared (inferred there). Fixed: the low-end facts and the strand's source of sound. Free: every instrument and tone choice. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles above | engine/eqmaps.json |
| palette.general.R5 | sub line 100 Hz; low-end roles `kick`, `808`, `sub`, `bass` | reference.md "EQ map" |
| palette.general.R6 | applies to the instrument lead; off in `vocal_ready` | shared |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.sub_fundamental` | fundamentals of `808` and `sub` notes | 30-60 Hz; warn | iZotope via reference.md | R1 |
| `palette.bass_harmonics` (new) | the 808 stem: 100-300 Hz against its fundamental band | no more than 18 dB under; warn | SOS 2019; value hand-tuned | R1 |
| `palette.kick_tail` (new) | kick stem level 150 ms after onset against its peak | at least 20 dB under; warn | engine tail values; hand-tuned | R2 |
| `palette.kick_sub_tuning` | kick fundamental against coinciding 808 notes | more than 1 semitone apart, or notch or duck declared; warn | reference.md | R3 |
| `phone.top_end` | existing | existing thresholds, `--genre hiphop` | MANUAL.md | R4 |
| `palette.texture_lpf` (new) | low-pass on `texture` tracks | at or below 6 kHz unless declared air; warn | reference.md "EQ map" | R5 |
| `palette.in_pool`, `palette.roles_declared`, `clarity.role_empty`, `clarity.stack_overlap`, `clarity.low_end_owner`, `palette.lead_bite`, `ring.tone` | as shared | shared | shared | palette.general |
