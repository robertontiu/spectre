# Dubstep: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). This is the genre's main craft step and it also carries what other genres put in Performance: the sound's movement on every note.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## What the step adds here

- **Writes** (`palette`): the sub; one to three mid-bass sounds, each a stack (body, bite, optional top) with its modulation and processing chain; **resampled prints** (a rendered bass phrase re-used as an instrument: chopped, re-pitched, processed again); the drum kit; atmosphere and FX sources.
- **The line with Loop:** Palette defines each sound and the set of modulation rates it can take; Loop writes which note takes which rate. **The line with Detail:** change across sections (a filter draining over a drop) is Detail's.
- **Core roles** (must not be empty in the drop): `kick`, `sub|808`, `upper-bass|bass`, `snare|clap`, `hats|cymbals|perc` [R S9].

## The bass as a chain

A modern bass is a chain, not a patch: a synthesis core with moving timbre, then distortion, then compression, often printed and processed again, then split from a clean sub [R S5]. The techniques, as a menu [R S5, S6]:

| Technique | What producers do | Numbers |
|---|---|---|
| **Wobble** | an LFO on filter cutoff (or volume, or distortion) of a sustained note, synced; the wobble's rhythm *is* the riff, and the rate changes from note to note | 1/8 triplet, triangle, on a 6 dB/oct low-pass; or 1/8 on a 24 dB filter, mono; or 1/8 dotted; 16th subdivisions |
| **FM growl** | one operator modulating another, the index moved by an envelope or LFO (the "honk"), operator feedback for a vocal timbre, unison; the most common growl technique | modulation 100 with a looping envelope on the modulator level as the wobble; the modulator +2 octaves; two sines 31 semitones apart driven into distortion; a lower bit resolution for grit |
| **Wavetable morph** | an LFO or envelope sweeps the table position; warp modes (mirror, sync, FM, bend) | position LFO over 2 bars, retriggered per note; envelope to warp over 1.7 s |
| **Vowel (talking) bass** | a formant filter, or a resonant band-pass stepping between vowel positions, driven by a stepped LFO; mid-range only; two LFOs at different rates make it speak | "ah" about 300 and 1,000 Hz, "ee" about 500 and 2,200 Hz |
| **Reese** | two or more detuned saws whose phasing beats slowly (from 1988 Detroit through jungle and D&B) | an LFO on the oscillators' shape at 1/16 dotted to make it drift |
| **Neuro** | a moving wavetable or FM core, then resampling and band-splitting: the high band takes the modulation, width and distortion, the low stays solid | |
| **Resampling** | render the bass to audio, then chop, re-pitch, warp, distort and re-render, serially (tearout) | |
| **Distortion, multiband** | bright overdrive so it cuts; multiband distortion; parallel distortion to keep the low end; comb filters, flangers and chorus for metallic screeches and a robotic slap-back | |
| **OTT, compression** | heavy compression; multiband OTT on the bass; OTT for crunch in riddim | |
| **Pitch movement** | pitch envelopes (dives, rises), portamento, an octave flourish at the end of each 4 or 8 bars, sub drops into a section | 250 ms glide |
| **Riddim's motif** | one tightly sculpted metallic motif that loops; square-wave LFO shapes, wide delays, flanger and chorus, dark textures and space; the sub follows the motif's envelope; chops of a bass loop pitched to a melody, each faded around the kick and clap | sub level LFO at 1/4 |
| **Colour bass** | growls made to ring as chords (vocoders, resonators, granular, pitch-mapping, or chords on the growl patch); major-leaning, extended chords (add9, maj7) | |
| **Call and response** | two bass voices answer each other inside a drop; drums thin out when the bass is busy and fill in when it rests | (the naming is hand-tuned) |

**Layer roles** [R S6, S7]; the must-not column is partly hand-tuned:

| Part | Layers and what each supplies | Must not |
|---|---|---|
| Sub | one sine (a little 2nd and 3rd harmonic for phones), mono, 40-60 Hz fundamental, following the bass's notes and envelope, sidechained to kick and snare | carry distortion, width or the riff's timbre |
| Mid-bass (the lead) | 1-3 voices per sound: a body (FM or wavetable growl, 100 Hz-1 kHz), a bite (a distorted upper layer, 1-4 kHz), optionally a screech or noise top (4-10 kHz, comb or flanger), each high-passed at about 100 Hz; a second sound for the response | reach under 100 Hz; be wide below 150-180 Hz |
| Kick | a sub layer (tuned near the key, 45-60 Hz), punch (100-200 Hz), click (2-5 kHz); layered, high-passed and limited so transients do not poke through; 300-500 Hz scooped | fight the sub: tune and sidechain |
| Snare, clap | a body near 200 Hz (909-style, compressed to bring out the 200 Hz note, shelved above it), a crack at 2-5 kHz, a clap or china top shelved high, a tail (room or gated reverb), printed and recompressed; tearout's metallic pan snare with a long noise tail; riddim's clap layers (a bright clap with reverb, a thicker short one, a snare for weight) | a boxy 300-600 Hz |
| Hats, percussion | metallic tones above 6-8 kHz, sparse; offbeat hats with a second layer, below kick and clap | a hiss bed |
| Atmosphere | pads, drones, foley, granular textures in intros and breakdowns, dark and filtered | sit in the drop's mid-bass range |
| Voice (wordless `vox2`) | a short pitched chop or a pre-drop call, used as an instrument | a sung line (Spectre makes instrumentals only) |
| FX | risers, reverse sweeps, impacts, sub drops, downlifters, silence | stack all at once on every build |

**The mono point** [R S6, S7]: a sine sub duplicated from the bass line, no filters or effects, sidechained to the kick and following the mid-bass's envelope; everything else high-passed at about 100 Hz and the sides cut at 150-180 Hz; widening only high up (above 7 kHz in one source). Mid below 100 Hz is the sub's; 100-180 Hz is mono mid-bass. In the engine: `sub` mono and clean, mid-bass layers high-passed 100-150 Hz with `mseq` `side_hpf` 150-180, the master's `mono_below` 150 (hand-tuned inside the sourced range).

## Instruments by role

[R S9; docs/MANUAL.md "Bass music", "Bass music, fitted"]: sub `sub` (phase-continuous sine, `~` glides, `harmonics` for phones); kick `kicksub` + `kickpunch` + `kickclick` or preset `kick`; snare `snare909` (body near 181 Hz, `tune` to 200) with `clap909` / `handclap`, or presets `snare` and `clap`; hats `metalhat`, `ride909`, 12/24-character bars for triplets; mid-bass presets `growl`, `riddim`, `wobble`, `reese`, `screech`, voices `fmgrowl`, `wavetable`, `polysynth`; modulation `mod` (note-value LFOs and envelopes, retriggered, a per-note rate `/r=`); `vowel` (formants within 2.5% of measured vowels); resampling `sampler` (a track or bus printed and played again); `multiband`; distortion `drive`, `sat`, `clip`, `bitcrush`, `fold`, `asym`, `hardclip`, then `suppress` for the whistles; `comb`, `flanger`, `ott`, `vocoder`, `resonator`, `autofilter`, `autopan`; freeze `granular` (`scan` 0); transitions `"fx_model": 2`.

**How the fitted sounds measured** [R S9] (118 openly licensed recordings, 6-11 per role): unfitted growls were 7-10 dB short at 2-16 kHz and their brightness barely moved (0.2 against 0.69 octaves); the riddim motif 16 dB short at 2-5 kHz and narrow; the snare stack 10 dB too strong at 500 Hz-2 kHz, 9 dB short at 150-500 Hz and 6.6 dB too peaky; the kick 6 dB too peaky; the wobble 6 dB and the reese 12 dB less dense (the fitted reese is still 7.5 dB short); the transitions mono and the impact a bare 40 Hz sine. The presets close these. Still open: warp modes on `wavetable`, time-stretch on `sampler`, a modulated downsampler, formant shift without pitch.

## Rules

- **palette.dubstep.R1** [tool] The sub is one clean, mono source: a sine (at most a little 2nd and 3rd harmonic for phones), no distortion, no width, low-passed at or below 150 Hz, with its fundamental at 40-60 Hz. *Checks:* `bass.sub_fundamental`, `clarity.sub_purity`. *Source:* [R S7, S6]; purity threshold (harmonics above the 3rd at least 30 dB down) hand-tuned.
- **palette.dubstep.R2** [tool] Every mid-bass layer is high-passed at 90-150 Hz, so that below 100 Hz only `sub` and `kick` carry energy. *Check:* `clarity.low_end_owner` with the sub line at 100 Hz. *Source:* [R S7, S6]; 12 dB down is the shared hand-tuned value.
- **palette.dubstep.R3** [tool] Bass modulation is tempo-synced: every LFO and looping envelope on a mid-bass sound has its rate in note values (1/4, 1/8, 1/8 triplet, 1/8 dotted, 1/16, 1/16 triplet, or bars), not in Hz, and retriggers per note. A rate declared as `roughness` (30-150 Hz amplitude modulation) is exempt. *Check:* `palette.mod_synced`. *Source:* [R S5, S13, S6, S1, S8].
- **palette.dubstep.R4** [tool] Each mid-bass sound moves in timbre inside a note: over a sustained note of one beat its spectral centroid travels at least the minimum. *Check:* `palette.timbre_motion`. *Source:* fitted references: recorded growls move 0.69 octaves, the unfitted engine voice moved 0.2 and read as dated [R S9]; minimum 0.4 octave hand-tuned between the two. Riddim motifs and a deep-strand soft wobble use the same check.
- **palette.dubstep.R5** [tool] The lead bass has bite: its energy above 150 Hz in the 2-5 kHz band is no more than 12 dB under its strongest band. *Check:* `palette.lead_bite` (lead = the mid-bass). *Source:* recorded growls -6.8 dB and riddim motifs -5.4 dB in 2-5 kHz; a voice at -13.7 dB was heard as not peaking [R S9]. Off for the `deep` strand ("almost no mid-range noise") [R S3].
- **palette.dubstep.R6** [tool] The snare has a body near 200 Hz: its strongest band below 1 kHz lies at 180-250 Hz. *Check:* `palette.snare_body`. *Source:* [R S6]; warn.
- **palette.dubstep.R7** [tool] The kick's sub layer and the sub do not share a pitch: their fundamentals differ by at least a minor third, or the palette declares that they never sound at the same instant. *Check:* `palette.kick_sub_tuning`. *Source:* [R S11].
- **palette.dubstep.R8** [judge] Each mid-bass sound is declared as a chain with its parts named: the core (FM, wavetable, saws, a resampled print), what moves and at which rates, the distortion and compression stages, and the split from the sub. A bass declared as a single preset name with no chain fails, unless it is a pool preset whose definition already lists these. *Source:* [R S5].
- **palette.dubstep.R9** [judge] Resampled prints are declared with their origin: which sound and phrase was rendered, and what was done to the print (chop, re-pitch, reverse, further processing). Prints the riff is expected to need are made here, before Loop. *Source:* [R S5]; [V S13, S6]; the "before Loop" part is [I], to keep the loop-back cheap.
- **palette.dubstep.R10** [judge] Where the brief has two bass voices, the palette states how they differ on at least two of: register, core type, modulation rate set, brightness, width. *Source:* call and response needs "a contrasting voice" [R S5, S6]; contrast, not copies [R S12].
- **palette.dubstep.R11** [guide] Keep the core bare and articulate: feedback, unison, fold and OTT all on made a flat wash from 100 Hz to 8 kHz whose rate changes never read as rhythm. Put width and grit in separate layers above the core. *Source:* [R S11].
- **palette.dubstep.R12** [guide] Fitted presets are loud at the same peak; set their level by ear, and drop a fitted preset into a stack layer by layer (a whole preset chain on a four-layer stack was hiss). *Source:* [R S9, S11].
- **palette.dubstep.R13** [guide] Roughness (30-150 Hz amplitude modulation) belongs in one voice that panics, with the other parts thinned around it. Across the whole mix it reads as hiss. *Source:* [R S11, S8].
- **palette.dubstep.R14** [guide] Imperfection by strand: UK strands take degraded samples (lower sample rate and bit depth) and swing; heavy strands are grid-tight and keep the imperfection in the sound (distortion, digital artefacts, resampling glitches). Wrong everywhere: a sub that wanders in level or phase, a wide sub, clipping that crackles on the sub. *Source:* [R S6].
- **palette.dubstep.R15** [guide] The top end comes from tonal content (metallic bass harmonics, screeches, hats), not from hiss; widen only high up (a source gives 7 kHz). *Source:* [R S7, S6].

## Rule room

**Fixed 50% / free 50%.** Below the shared 75/25, hand-tuned. Reason: sound design is the composition in this genre, so the config fixes only the low-end facts (the sub, the split, the tuning), synced modulation and measured bands; the core type, the chain, every rate and every timbre choice are free. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Nearest wrong sounds (used by palette.general.R10)

The 2010-era LFO wobble on a filtered saw as the main bass (reads 2011 brostep), unless the strand is `deep` and it is a soft wobble; a constant noise riser plus snare roll plus shout on every build (festival EDM); a wide or distorted sub; orchestral hits and choir stabs (game or trailer); trap hats throughout (that is the `hybrid` strand); a supersaw wash in the drops (that is the `melodic` strand) [R S10]; hand-tuned.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles: `kick`, `sub\|808`, `upper-bass\|bass`, `snare\|clap`, `hats\|cymbals\|perc` | [R S9] |
| palette.general.R5 | sub line 100 Hz (see R2) | [R S6] |
| palette.general.R6 | lead = mid-bass; band 2-5 kHz (see R5) | [R S9] |

## Shared rules, overridden

- palette.general.R6: replaced by palette.dubstep.R5. Reason: the lead is the mid-bass and its measured reference band is 2-5 kHz; off for the `deep` strand.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.sub_fundamental` (new) | fundamental of every `sub` note | 40-60 Hz; warn | [R S7] | R1 |
| `clarity.sub_purity` (new) | the sub stem: harmonics above the 3rd relative to the fundamental; side level | at least 30 dB down; side at least 30 dB under mid; error | principle sourced, values hand-tuned | R1 |
| `clarity.low_end_owner` | energy below the sub line in non-low-end stems | 12 dB down below **100 Hz**; warn | [R S6]; value hand-tuned | R2 |
| `palette.mod_synced` (new) | rate fields of LFOs and looping envelopes on `upper-bass` sounds | note values only, retrigger on; error | [R S5, S6] | R3 |
| `palette.timbre_motion` (new) | centroid travel in octaves over a one-beat sustained audition note, per mid-bass sound | at least 0.4; warn | [R S9] (0.69 against 0.2); value hand-tuned | R4 |
| `palette.lead_bite` | the mid-bass stem: 2-5 kHz against its strongest band | no more than 12 dB under; warn; off for `deep` | [R S9] | R5 |
| `palette.snare_body` (new) | strongest third-octave band of the snare stem below 1 kHz | 180-250 Hz; warn | [R S6] | R6 |
| `palette.kick_sub_tuning` (new) | fundamental of the kick's sub layer against the sub's notes that coincide with it | at least 3 semitones apart; warn | [R S11] | R7 |
| `clarity.role_empty`, `clarity.stack_overlap`, `ring.tone`, `phone.top_end`, `palette.in_pool`, `palette.roles_declared` | as shared | shared defaults | shared | palette.general |
