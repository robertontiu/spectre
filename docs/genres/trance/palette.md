# Trance: Palette

Genre config for step 2 (Palette). Read the shared doc [docs/steps/palette.md](../../steps/palette.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Runs after Song: the sounds are chosen to carry a theme that exists. The loop-back **Palette ↔ Melody** is normal here: the lead sound changes what the line wants (a pluck wants shorter notes, a stack an octave double) [R S14].

**Why this step is heavy in trance.** A professional trance producer heard Spectre's first two trance tracks and found the instruments dated, lacking the richness and depth of modern electronic music; trance is extremely layered (one perceived sound can be 5-10 instruments playing the same melody) [S S6]. Measured, those tracks had one layer per role and thin, not muddy, drops [M S6, S8].

## Layer blueprint

**Layer blueprint for a trance track** (roles from a practitioner's EQ map, checked against the other sources [S S6, S8]):
| Part | Layers and their jobs | Count |
|---|---|---|
| **Kick** | **sub/body** 45-80 Hz (one tuned sine or the kick's own tail), **punch** 100-200 Hz kept short, **click/top** 2-5 kHz (a second, short top kick or a noise tick); mono; 200-500 Hz cut | 2-3 |
| **Bass** | **sub** 40-90 Hz, a sine, low-passed at 80-120 Hz, the only thing down there besides the kick; **rolling bass** high-passed 90-150 Hz with body at 150-250 Hz and bite at 700 Hz-2 kHz; **upper bass** high-passed 180-250 Hz, speaking at 800 Hz-3 kHz (often an octave up, an acid or a saw pluck) | 3 (some producers up to 5-7) |
| **Lead** | **main supersaw** high-passed 120-200 Hz, the body at 1-4 kHz, centre; **supporting saws** high-passed 200-350 Hz, 2-6 kHz, wide, slower attack, often an octave up or down; **air layer** high-passed 500-1,000 Hz, 8-14 kHz (bright thin saw, noise or a breathy sample); optionally a **transient** (pluck or piano above 1 kHz) and a **mono centre** (square or sine at pitch) [S] | 3-5 |
| **Pad** | a warm body layer and a bright or airy layer, each high-passed 150-300 Hz, cut at 200-500 Hz, emphasised 1-3 kHz and 8-12 kHz; strings (2-4 kHz) and choir are the classic second and third colours | 2-3 |
| **Pluck / arp** | pluck 2-5 kHz, arp 2-8 kHz, high-passed 150-400 Hz; a pluck is often itself the transient layer of the lead | 1-2 |
| **Clap / snare** | a snappy snare, a short mono clap, a wider clap [S S5]; high-pass 120-200 Hz, cut 400-800 Hz, 2-8 kHz | 2-3 |
| **Hats** | high-pass 500-2,000 Hz, tame 5-8 kHz, 8-14 kHz | 1-3 |
| **FX and returns** | risers high-passed 150-400 Hz; reverb returns high-passed 200-500 Hz, cut 300-600 Hz, low-passed 6-12 kHz | |

**What a current lead patch adds to the 2000-era sound** [R S7]; hand-tuned except where a source is named:

1. More than one sound source per note: a second stack an octave up or down, a narrow mono centre layer, a noise or "air" layer, a pluck or piano transient [S S6].
2. Movement: slow filter and pan drift, pulse-width or wavetable motion, delayed vibrato; everything has to grow, and no part of the track may sound the same twice [S S6].
3. Density by dynamics: OTT-style upward compression, then saturation, per layer or on the stack's bus [S S6].
4. Space made for it: sidechained and filtered reverb and delay returns, a dotted-8th delay offset from the grid (a track that is too tight sounds sterile and lifeless) [S S6].

**The supersaw:** about 7 voices and 15-25 cents of detune (under 10 sounds thin, over 30 out of tune), chords high-passed around 200 Hz and kept wide [S S1]. The oscillator's exact behaviour [R S7]:
- Seven saws: one centre, six detuned. At full detune the six sit at about -11.0, -6.3, -3.0, +3.0, +6.2 and +10.7% of the centre frequency (one measurement; the engine's offsets put the inner pair at about ±2.0%). Uneven on purpose.
- The **detune knob is not linear**: a slowly rising curve with a steep end. In a listening test (11 expert listeners) a linear detune sounded rougher than the curved original; the curve is the most important element of the sound.
- The **mix knob lowers the centre saw** as it raises the sides (centre 1.0 falling to about 0.45, sides rising to about 0.6).
- The oscillators are **free-running**: each note starts with random phases, so no two notes are alike.
- A **high-pass that tracks the note** cuts the beating rumble below the fundamental; a fixed `hpf` at 200-900 Hz instead thins low notes and leaves rumble under high ones. The aliasing above adds an airy fullness.
- One oscillator through one low-pass for every lead, chord, pluck, arp and pad is the most likely reading of "dated" [I]. **Plucks:** 0 attack, 100-150 ms decay, no sustain. **Pads:** attack 0.5-2 s, release 2-4 s. **The counter-voice:** one large synth lead, filled with reverb and delay, rather than a stack, is a legitimate answer [S S6].

## By strand

| Strand | Kick | Bass | Lead |
|---|---|---|---|
| `mainfloor` | 50-55 Hz fundamental, a 2-4 kHz click | clean sub + offbeat or rolling bass + upper bass | the supersaw stack as the hook |
| `progressive` | the same, rounder | sub + rolling bass | an arp or pluck ostinato; the supersaw as the wash; grit on one layer |
| `hard` | 50-55 Hz with a 2-4 kHz click, soft-clipped | a rolling 16th or arpeggiated bass loop an octave down over a clean sub | acid, a distorted mid lead (1-3 kHz) over a lower classic pad; 909 drums in `raw` |
| `melodic_techno` | clean | deep sub | unison-detuned saws through a 12 dB low-pass, about 20% downsampling grit, granular space that turns a pluck into a pad |

[S S10].

## Engine instruments by role (the pool: `engine/genres/trance/pool.json`)

kick: `kicksub` (tuned 48-55 Hz) + `kickpunch` + `kickclick`, `clip` on the bus; `clubkick` for a single layer · bass: `sub`, `trancebass` (`"sub": 0`), an upper `polysynth` layer · lead, chords, plucks, pads: `supersaw` `"model": 2`, `polysynth`, `air`, `acid` · hats: `metalhat` (tonal: flatness 0.31 against 0.57 for the noise `hat`), `ride909` · clap, snare: `handclap` (model 2, fitted to recorded claps), `snare`, `clap909`, `snare909` · breakdown: `pad`, `strings`, `choir`, `piano` · spaces: a short room, a long hall, a ping-pong delay, `granular`, `shimmer`. Third-party candidates exist for two acoustic roles only (breakdown piano and strings: [README.md](README.md)).

**Recipes** (one track per part, its layers in `"layers"`, each with its role so it gets the role's EQ preset, glued on the stack's bus; parameters in docs/MANUAL.md "Production") [R S6, S16]; levels hand-tuned:
- *Kick:* `kicksub` tuned to the key (48-55 Hz), `kickpunch` (high-passed 80-90 Hz, short), `kickclick` (2-5 kHz, high-passed 1.5 kHz); the bus soft-clips (`clip`, 1-2 dB). Its fundamental is not carved.
- *Bass:* `sub` (role `sub`, low-passed near 100 Hz by the preset), the rolling `trancebass` with `"sub": 0` (role `bass`, high-passed 90-115 Hz, body at 150-250 Hz), an upper bass an octave up (`polysynth` saw or pulse pluck, role `upper-bass`); sidechain and a 2:1 `comp` on the bus. When the bass line sits on the kick's own note, keep the bass's sub 4-5 dB lower: the two subs share 45-50 Hz [M S13].
- *Lead:* main `supersaw` `"model": 2` (role `lead`, `drift` 0.3-0.5, a delayed `vibrato` of about 10 cents), a support `supersaw` model 2 an octave up (role `support`, slower attack, longer release, `width` 0.5, 6-8 dB down), `air` (role `air`), optionally a mono centre (`polysynth` square, `"eq": "none"`, low-passed, 10-12 dB down); the bus runs `ott` (depth 0.3), `comp` 2:1, the sidechain and the sends.
- *Pad:* a `polysynth` body with a slow cutoff LFO and drift (role `pad`), a bright layer an octave up (role `support` or `air`), strings or choir as the third colour; `ott` 0.2 and a deeper sidechain on the bus.
- *Hats:* `metalhat`, role `hats`, `"eq": "auto"`: the brighter top comes from metal partials, not hiss.
- *Spaces:* `mix.returns` with a short `room` and a long `hall` (high-passed 250-500 Hz, cut at 300-600 Hz, low-passed 6-12 kHz, ducked by the lead), and a `pingpong` delay with a few ms of `offset_ms`.
- *The modern strands:* the ostinato on chord `"style": "arp"` or a written `polysynth` pattern (`sustain_level` 0 for plucks); slow change with `lfo` and `drift` and section `auto` ramps (which also reach instrument and fx parameters); grit with `bitcrush`, `srr`, `drive` on a quieter parallel layer; a pluck turned into a pad through a long `hall` or the `granular` return (`scan` 0 freezes); `shimmer`; the `acid` voice with `!` accents and `~` slides; `snare909`, `clap909`, `ride909`; the `suppress` fx for resonances.
- Rebuilding kick, bass and lead this way on the same notes moved one second-wave drop from -6.7 to +1.2 dB at 50-80 Hz and from -8.2 to -1.6 dB at 8-12.5 kHz against `trance_2015` [M S8].
- Check every stack with the stack view of `listen --clarity --genre trance` (each layer's share per region).

## Nearest wrong sounds (for palette.general.R10)

One supersaw carrying the lead (reads 2000s); a noise-only top end (hiss, and dated); a kick at 100 Hz or a carved kick fundamental (2000s); riser plus white-noise sweep plus snare roll on every build (festival EDM); a full stop with a reverb crash before each peak (EDM); bit-crushed grit on the whole mix instead of one layer (lo-fi, not trance); space ambience and field sounds (cosmic kitsch) [R S10]; hand-tuned. And one from the owner's ear: a clap that rings or clicks destroys a track. A sound repeated hundreds of times must be convincing on its own; judge it soloed and in context [R S13, S5].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| palette.general.R2 role vocabulary | `kick`, `sub`, `bass`, `upper-bass`, `lead`, `support`, `air`, `pluck`, `arp`, `pad`, `piano`, `strings`, `vocal`, `clap` / `snare`, `hats`, `fx`, `return` | [S S6, S8] |
| palette.general.R3 core roles | `kick`, `sub`, `bass`, `lead`, `pad`, `hats`, `clap` | [R S6]; the list is hand-tuned |
| palette.general.R5 sub line | 150 Hz (the shared default): only `kick` and `sub` below it; the rolling bass is high-passed 90-150 Hz | [S S6, S8] |

## Rules

- **palette.trance.R1** [tool] The kick's fundamental lies at 45-60 Hz (aim 48-55), on a tone of the key, and no EQ cut is applied at it. *Check:* `palette.kick_tuning`. *Source:* [S/M S8, S10]. Spectre's tracks have tuned it to scale tones other than the root (G1 in E Dorian) [R S13].
- **palette.trance.R2** [tool] The bass has a sub layer of its own: a `sub` track sounds wherever the `bass` does, and the `bass` layer is at least 12 dB down below 90 Hz. *Check:* `clarity.role_empty` (role `sub`); `clarity.low_end_owner`. *Source:* [S/M S6, S8].
- **palette.trance.R3** [tool] The lead and the pad move: each declares at least one moving parameter (drift, an LFO, a delayed vibrato, pulse-width or wavetable motion). *Check:* `palette.motion_declared` (new). *Source:* [R S7, S6, S13].
- **palette.trance.R4** [tool] The top end is tonal: hats and air layers pass the phone check against the strand's target. *Check:* `phone.top_end`. *Source:* [M S9, S13].
- **palette.trance.R5** [judge] Each of kick, bass, lead and pad is built to the blueprint (a stack in which every layer names its role), or the ledger names it as the single-sound exception and says what fills the roles the stack would have filled. *Source:* [S S6]; a professional producer's verdict on Spectre's first trance tracks [R S13].
- **palette.trance.R6** [guide] Contrast between layers: the main lead mono in the centre, supports wide with slower attacks and longer releases so they bloom as the lead decays; only one layer carries the transient. *Source:* [S S6].
- **palette.trance.R7** [guide] Grit goes on one layer (saturation, about 20% downsampling), never on the whole mix. *Source:* [S S10].
- **palette.trance.R8** [guide] A layer that supplies nowhere more than a few percent comes out again. *Source:* [R S6].
- **palette.trance.R9** [guide] Solo the clap and the hats before building on them. A clap never rings: a narrow, long-decaying resonance reads as metal or wood. *Source:* [R S5, S13].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: a tuned uncarved kick, a sub of its own, movement in lead and pad, stacks or named exceptions. Free: every sound choice inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Locked in addition: the kick's note; the lead stack's main layer. Open items: a line the chosen lead cannot play as written (queue Song: the P ↔ M loop-back).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `palette.kick_tuning` | kick body fundamental in Hz and as a pitch class against the key's scale; EQ bands of the kick at its fundamental | 45-60 Hz; a scale tone; no cut over 1 dB there; error | [S/M S8] | R1 |
| `clarity.role_empty` | shared; role `sub` where `bass` sounds | error | [S S6] | R2 |
| `clarity.low_end_owner` | shared; sub line 150 Hz; the `bass` layer below 90 Hz | 12 dB down; warn | [S S6]; 12 dB hand-tuned | R2 |
| `palette.motion_declared` | lead and pad stacks: at least one declared drift, LFO, vibrato or motion parameter with non-zero depth | at least 1 each; error | [R S7] | R3 |
| `phone.top_end` | existing; against the strand's target | existing thresholds | docs/MANUAL.md | R4 |
