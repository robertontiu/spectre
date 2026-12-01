# Trance: Palette

Genre config for step 2 (Palette). Read the shared doc [docs/steps/palette.md](../../steps/palette.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Runs after Song: the sounds are chosen to carry a theme that exists. The loop-back **Palette ↔ Melody** is normal here: the lead sound changes what the line wants (a pluck wants shorter notes, a stack an octave double) [R: V2 2.2 row; workflow.md].

**Why this step is heavy in trance.** A professional trance producer heard Spectre's first two trance tracks and said the instruments "sound somewhat dated and lack the richness and depth of modern electronic music"; trance is "extremely layered" (one perceived sound can be 5-10 instruments playing the same melody). Measured, those tracks had one layer per role and thin, not muddy, drops [R: reference.md "Modern trance production", opening; B, "How Spectre's two trance tracks are built today"] [M].

## Layer blueprint

**Layer blueprint for a trance track** (roles from the producer's EQ map [P], checked against the sources above; ranges are his unless marked):
| Part | Layers and their jobs | Count |
|---|---|---|
| **Kick** | **sub/body** 45-80 Hz (one tuned sine or the kick's own tail), **punch** 100-200 Hz kept short, **click/top** 2-5 kHz (a second, short top kick or a noise tick); mono; 200-500 Hz cut. Engine today: one `clubkick`, plus a `sine` thump in 013 | 2-3 |
| **Bass** | **sub** 40-90 Hz, a sine, low-passed at 80-120 Hz, the only thing down there besides the kick; **rolling bass** high-passed 90-150 Hz with body at 150-250 Hz and bite at 700 Hz-2 kHz; **upper bass** high-passed 180-250 Hz, speaking at 800 Hz-3 kHz (often an octave up, an acid or a saw pluck). Engine today: one `trancebass` (two saws and a sine in one sound, EQ'd as one) | 3 (Cold Rush: up to 5-7) |
| **Lead** | **main supersaw** high-passed 120-200 Hz, the body at 1-4 kHz, centre; **supporting saws** high-passed 200-350 Hz, 2-6 kHz, wide, slower attack, often an octave up or down; **air layer** high-passed 500-1,000 Hz, 8-14 kHz (bright thin saw, noise or a breathy sample); optionally a **transient** (pluck or piano above 1 kHz, van Buuren) and a **mono centre** (square or sine at pitch) [S]. Engine today: one `supersaw`, in 007's second wave an octave double | 3-5 |
| **Pad** | a warm body layer and a bright or airy layer, each high-passed 150-300 Hz, cut at 200-500 Hz, emphasised 1-3 kHz and 8-12 kHz; strings (2-4 kHz) and choir are the classic second and third colours. Engine today: one `supersaw` pad (plus choir in 007) | 2-3 |
| **Pluck / arp** | pluck 2-5 kHz, arp 2-8 kHz, high-passed 150-400 Hz; a pluck is often itself the transient layer of the lead | 1-2 |
| **Clap / snare** | a snappy snare, a short mono clap, a wider clap (this brief, "Claps in trance"); high-pass 120-200 Hz, cut 400-800 Hz, 2-8 kHz | 2-3 |
| **Hats** | high-pass 500-2,000 Hz, tame 5-8 kHz, 8-14 kHz | 1-3 |
| **FX and returns** | risers high-passed 150-400 Hz; reverb returns high-passed 200-500 Hz, cut 300-600 Hz, low-passed 6-12 kHz | |

**What a current lead patch adds to the 2000-era sound** [R: reference.md A] [H except where the source is named there]:

1. More than one sound source per note: a second stack an octave up or down, a narrow mono centre layer, a noise or "air" layer, a pluck or piano transient (sources in B).
2. Movement: slow filter and pan drift, pulse-width or wavetable motion, delayed vibrato; "everything has to grow... No part of the track can sound the same" (van Buuren, SOS 2009) [S].
3. Density by dynamics: OTT-style upward compression, then saturation, per layer or on the stack's bus [S: MusicRadar].
4. Space made for it: sidechained and filtered reverb and delay returns, a dotted-8th delay offset from the grid ("when a track is too tight, it can sound a little sterile and lifeless", Ferry Corsten, MusicRadar 2017) [S].

**The supersaw:** about 7 voices and 15-25 cents of detune (under 10 sounds thin, over 30 out of tune), chords high-passed around 200 Hz and kept wide [R: reference.md "Leads, chords, plucks, gates, pads"] [S]. The oscillator's exact behaviour (uneven detune, the non-linear detune curve, free-running phases, the tracking high-pass) is in reference.md A, "The supersaw, exactly". **Plucks:** 0 attack, 100-150 ms decay, no sustain. **Pads:** attack 0.5-2 s, release 2-4 s. **The counter-voice:** "one large synth lead, filled with reverb and delay, rather than stacking layers" (Ferry Corsten) is a legitimate answer [R: reference.md B].

## By strand

| Strand | Kick | Bass | Lead |
|---|---|---|---|
| `mainfloor` | 50-55 Hz fundamental, a 2-4 kHz click | clean sub + offbeat or rolling bass + upper bass | the supersaw stack as the hook |
| `progressive` | the same, rounder | sub + rolling bass | an arp or pluck ostinato; the supersaw as the wash; grit on one layer |
| `hard` | 50-55 Hz with a 2-4 kHz click, soft-clipped | a rolling 16th or arpeggiated bass loop an octave down over a clean sub | acid, a distorted mid lead (1-3 kHz) over a lower classic pad; 909 drums in `raw` |
| `melodic_techno` | clean | deep sub | unison-detuned saws through a 12 dB low-pass, about 20% downsampling grit, granular space that turns a pluck into a pad |

[R: reference.md E, F, G] [S].

## Engine instruments by role (the pool: `engine/genres/trance/pool.json`)

kick: `kicksub` (tuned 48-55 Hz) + `kickpunch` + `kickclick`, `clip` on the bus; `clubkick` for a single layer · bass: `sub`, `trancebass` (`"sub": 0`), an upper `polysynth` layer · lead, chords, plucks, pads: `supersaw` `"model": 2`, `polysynth`, `air`, `acid` · hats: `metalhat` (tonal: flatness 0.31 against 0.57 for the noise `hat`), `ride909` · clap, snare: `handclap` (model 2, fitted to recorded claps), `snare`, `clap909`, `snare909` · breakdown: `pad`, `strings`, `choir`, `piano` · spaces: a short room, a long hall, a ping-pong delay, `granular`, `shimmer`. Recipes: reference.md B "How to build it in Spectre"; I; "Engine mapping". Third-party candidates exist for two acoustic roles only (breakdown piano and strings: [README.md](README.md)).

## Nearest wrong sounds (for palette.general.R10)

One supersaw carrying the lead (reads 2000s); a noise-only top end (hiss, and dated); a kick at 100 Hz or a carved kick fundamental (2000s); riser plus white-noise sweep plus snare roll on every build (festival EDM); a full stop with a reverb crash before each peak (EDM); bit-crushed grit on the whole mix instead of one layer (lo-fi, not trance); space ambience and field sounds (cosmic kitsch) [R: reference.md H, "Nearest wrong sounds"] [H]. And one from the owner's ear: a clap that rings or clicks. "Those claps destroy it" (session 007): a sound repeated hundreds of times must be convincing on its own; judge it soloed and in context [R: LESSONS.md session 007; reference.md "Claps in trance"].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| palette.general.R2 role vocabulary | `kick`, `sub`, `bass`, `upper-bass`, `lead`, `support`, `air`, `pluck`, `arp`, `pad`, `piano`, `strings`, `vocal`, `clap` / `snare`, `hats`, `fx`, `return` | [R: reference.md B, the EQ map (engine/eqmaps.json `trance`)] [P, S] |
| palette.general.R3 core roles | `kick`, `sub`, `bass`, `lead`, `pad`, `hats`, `clap` | [R: reference.md B, layer blueprint]; the list is hand-tuned |
| palette.general.R5 sub line | 150 Hz (the shared default): only `kick` and `sub` below it; the rolling bass is high-passed 90-150 Hz | [R: reference.md B (Cold Rush: a clean sub alone owns everything below about 150 Hz); "What this changes for a trance session"] [S] |

## Rules

- **palette.trance.R1** [tool] The kick's fundamental lies at 45-60 Hz (aim 48-55), on a tone of the key, and no EQ cut is applied at it. *Check:* `palette.kick_tuning`. *Source:* [R: reference.md "What this changes for a trance session" (tune the kick to 48-55 Hz and do not carve its fundamental); G row 2 (50-55 Hz, "tuned to the key, never carved")] [S, M]. Spectre's tracks tuned it to scale tones other than the root (G1 in E Dorian, 016).
- **palette.trance.R2** [tool] The bass has a sub layer of its own: a `sub` track sounds wherever the `bass` does, and the `bass` layer is at least 12 dB down below 90 Hz. *Check:* `clarity.role_empty` (role `sub`); `clarity.low_end_owner`. *Source:* [R: reference.md B (bass = a clean sub, 2-4 mid-bass layers); "How Spectre's two trance tracks are built today" (no sub layer: 20-60 Hz 14-17 dB under the mix)] [S, M].
- **palette.trance.R3** [tool] The lead and the pad move: each declares at least one moving parameter (drift, an LFO, a delayed vibrato, pulse-width or wavetable motion). *Check:* `palette.motion_declared` (new). *Source:* [R: reference.md A, "What a current lead patch adds" 2 (van Buuren: "No part of the track can sound the same") [S]; PRODUCTION.md point 1 (nothing moving after the note starts reads as dated)].
- **palette.trance.R4** [tool] The top end is tonal: hats and air layers pass the phone check against the strand's target. *Check:* `phone.top_end`. *Source:* [R: reference.md C, "A current target" 3 (a brighter target must be reached with tonal content); "What session 007 learned" (open hats read as hiss on phones)] [M].
- **palette.trance.R5** [judge] Each of kick, bass, lead and pad is built to the blueprint (a stack in which every layer names its role), or the ledger names it as the single-sound exception and says what fills the roles the stack would have filled. *Source:* [R: reference.md B (van Buuren, Cold Rush, Native Instruments; the counter-voice of Corsten)] [S]; the professional producer's verdict in "Modern trance production".
- **palette.trance.R6** [guide] Contrast between layers: the main lead mono in the centre, supports wide with slower attacks and longer releases so they bloom as the lead decays; only one layer carries the transient. *Source:* [R: reference.md B (Native Instruments)] [S].
- **palette.trance.R7** [guide] Grit goes on one layer (saturation, about 20% downsampling), never on the whole mix. *Source:* [R: reference.md F, G row 5] [S].
- **palette.trance.R8** [guide] A layer that supplies nowhere more than a few percent comes out again. *Source:* [R: reference.md B, "How to build it in Spectre"].
- **palette.trance.R9** [guide] Solo the clap and the hats before building on them. A clap never rings: a narrow, long-decaying resonance reads as metal or wood. *Source:* [R: reference.md "Claps in trance"; LESSONS.md session 007 (owner verdict)].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: a tuned uncarved kick, a sub of its own, movement in lead and pad, stacks or named exceptions. Free: every sound choice inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Locked in addition: the kick's note; the lead stack's main layer. Open items: a line the chosen lead cannot play as written (queue Song: the P ↔ M loop-back).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `palette.kick_tuning` | kick body fundamental in Hz and as a pitch class against the key's scale; EQ bands of the kick at its fundamental | 45-60 Hz; a scale tone; no cut over 1 dB there; error | reference.md "What this changes" [S, M] | R1 |
| `clarity.role_empty` | shared; role `sub` where `bass` sounds | error | reference.md B | R2 |
| `clarity.low_end_owner` | shared; sub line 150 Hz; the `bass` layer below 90 Hz | 12 dB down; warn | reference.md B [S]; 12 dB hand-tuned | R2 |
| `palette.motion_declared` | lead and pad stacks: at least one declared drift, LFO, vibrato or motion parameter with non-zero depth | at least 1 each; error | reference.md A | R3 |
| `phone.top_end` | existing; against the strand's target | existing thresholds | MANUAL.md | R4 |

## Sources

- [R] reference.md "Leads, chords, plucks, gates, pads", "Claps in trance", "Modern trance production" A, B, E, F, G, H, I, "Engine mapping"; docs/LESSONS.md session 007; docs/v2/instrument-research.md section 3 (trance).
