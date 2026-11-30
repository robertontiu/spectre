# Dubstep: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). This is the genre's main craft step and it also carries what other genres put in Performance: the sound's movement on every note. Read [reference.md](reference.md) "Sound design: the bass in depth", "Drums", "Layering and EQ carving" (layer roles, EQ map) and "Nearest wrong sounds" before working.

## What the step adds here

- **Writes** (`palette`): the sub; one to three mid-bass sounds, each a stack (body, bite, optional top) with its modulation and processing chain; **resampled prints** (a rendered bass phrase re-used as an instrument: chopped, re-pitched, processed again); the drum kit; atmosphere and FX sources.
- **The line with Loop:** Palette defines each sound and the set of modulation rates it can take; Loop writes which note takes which rate. **The line with Detail:** change across sections (a filter draining over a drop) is Detail's.
- **Core roles** (must not be empty in the drop): `kick`, `sub|808`, `upper-bass|bass`, `snare|clap`, `hats|cymbals|perc` [R: engine/eqmaps.json `dubstep`].

## The bass as a chain

A modern bass is a chain, not a patch: a synthesis core with moving timbre, then distortion, then compression, often printed and processed again, then split from a clean sub [R: reference.md "Sound design"]. The techniques and their sourced numbers (wobble rates, FM ratios, vowel formants, reese, neuro band-splitting, riddim's motif, colour bass) are in that table; use it as the menu. What follows is what must hold.

## Rules

- **palette.dubstep.R1** [tool] The sub is one clean, mono source: a sine (at most a little 2nd and 3rd harmonic for phones), no distortion, no width, low-passed at or below 150 Hz, with its fundamental at 40-60 Hz. *Checks:* `bass.sub_fundamental`, `clarity.sub_purity`. *Source:* [R: reference.md "Mid-bass versus sub, the mono point" (Cymatics; sub guides)]; purity threshold (harmonics above the 3rd at least 30 dB down) hand-tuned.
- **palette.dubstep.R2** [tool] Every mid-bass layer is high-passed at 90-150 Hz, so that below 100 Hz only `sub` and `kick` carry energy. *Check:* `clarity.low_end_owner` with the sub line at 100 Hz. *Source:* [R: reference.md "EQ map", upper-bass row (Cymatics: high-pass at 100; EDMProd)]; 12 dB down is the shared hand-tuned value.
- **palette.dubstep.R3** [tool] Bass modulation is tempo-synced: every LFO and looping envelope on a mid-bass sound has its rate in note values (1/4, 1/8, 1/8 triplet, 1/8 dotted, 1/16, 1/16 triplet, or bars), not in Hz, and retriggers per note. A rate declared as `roughness` (30-150 Hz amplitude modulation) is exempt. *Check:* `palette.mod_synced`. *Source:* [R: reference.md "Sound design", Wobble (MusicRadar 1/8 triplet; SOS 1/8; EDMProd 1/8 dotted; Mixgraph 16th subdivisions); Arnal et al. 2015 for the roughness range].
- **palette.dubstep.R4** [tool] Each mid-bass sound moves in timbre inside a note: over a sustained note of one beat its spectral centroid travels at least the minimum. *Check:* `palette.timbre_motion`. *Source:* fitted references: recorded growls move 0.69 octaves, the unfitted engine voice moved 0.2 and read as dated [R: MANUAL.md "Bass music, fitted"]; minimum 0.4 octave hand-tuned between the two. Riddim motifs and a deep-strand soft wobble use the same check.
- **palette.dubstep.R5** [tool] The lead bass has bite: its energy above 150 Hz in the 2-5 kHz band is no more than 12 dB under its strongest band. *Check:* `palette.lead_bite` (lead = the mid-bass). *Source:* recorded growls -6.8 dB and riddim motifs -5.4 dB in 2-5 kHz; a voice at -13.7 dB was heard as not peaking [R: MANUAL.md "Bass music, fitted"; reference.md "Engine mapping", fitted 2026-11-26]. Off for the `deep` strand ("almost no mid-range noise") [R: reference.md "Strands"].
- **palette.dubstep.R6** [tool] The snare has a body near 200 Hz: its strongest band below 1 kHz lies at 180-250 Hz. *Check:* `palette.snare_body`. *Source:* [R: reference.md "Drums", Snare (iZotope / Skrillex 2011: "tune it at about 200")]; warn.
- **palette.dubstep.R7** [tool] The kick's sub layer and the sub do not share a pitch: their fundamentals differ by at least a minor third, or the palette declares that they never sound at the same instant. *Check:* `palette.kick_sub_tuning`. *Source:* [R: LESSONS.md session 017: both on F♯1 made one spike at 46-50 Hz and put the master EQ at its limit; the kick's sub layer moved to the fifth fixed it].
- **palette.dubstep.R8** [judge] Each mid-bass sound is declared as a chain with its parts named: the core (FM, wavetable, saws, a resampled print), what moves and at which rates, the distortion and compression stages, and the split from the sub. A bass declared as a single preset name with no chain fails, unless it is a pool preset whose definition already lists these. *Source:* [R: reference.md "Sound design" opening].
- **palette.dubstep.R9** [judge] Resampled prints are declared with their origin: which sound and phrase was rendered, and what was done to the print (chop, re-pitch, reverse, further processing). Prints the riff is expected to need are made here, before Loop. *Source:* [R: reference.md "Sound design", Resampling]; [V: SOS, Cymatics]; the "before Loop" part is [I], to keep the loop-back cheap.
- **palette.dubstep.R10** [judge] Where the brief has two bass voices, the palette states how they differ on at least two of: register, core type, modulation rate set, brightness, width. *Source:* call and response needs "a contrasting voice" [R: reference.md "Sound design", Call and response]; contrast, not copies [R: PRODUCTION.md 1].
- **palette.dubstep.R11** [guide] Keep the core bare and articulate: feedback, unison, fold and OTT all on made a flat wash from 100 Hz to 8 kHz whose rate changes never read as rhythm. Put width and grit in separate layers above the core. *Source:* [R: LESSONS.md "Unison and feedback blur rhythm in FM (017)"].
- **palette.dubstep.R12** [guide] Fitted presets are loud at the same peak; set their level by ear, and drop a fitted preset into a stack layer by layer (a whole preset chain on a four-layer stack was hiss). *Source:* [R: MANUAL.md "Bass music, fitted"; LESSONS.md session 017 revision].
- **palette.dubstep.R13** [guide] Roughness (30-150 Hz amplitude modulation) belongs in one voice that panics, with the other parts thinned around it. Across the whole mix it reads as hiss. *Source:* [R: LESSONS.md "Put roughness only in the voice that panics (017)"; Arnal et al. 2015].
- **palette.dubstep.R14** [guide] Imperfection by strand: UK strands take degraded samples (lower sample rate and bit depth) and swing; heavy strands are grid-tight and keep the imperfection in the sound (distortion, digital artefacts, resampling glitches). Wrong everywhere: a sub that wanders in level or phase, a wide sub, clipping that crackles on the sub. *Source:* [R: reference.md "Characteristic imperfection"].
- **palette.dubstep.R15** [guide] The top end comes from tonal content (metallic bass harmonics, screeches, hats), not from hiss; widen only high up (a source gives 7 kHz). *Source:* [R: reference.md "Low end and top end facts" (iZotope / Skrillex)].

## Rule room

**Fixed 50% / free 50%.** Below the shared 75/25, hand-tuned. Reason: sound design is the composition in this genre, so the config fixes only the low-end facts (the sub, the split, the tuning), synced modulation and measured bands; the core type, the chain, every rate and every timbre choice are free. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Nearest wrong sounds (used by palette.general.R10)

The 2010-era LFO wobble on a filtered saw as the main bass (reads 2011 brostep), unless the strand is `deep` and it is a soft wobble; a constant noise riser plus snare roll plus shout on every build (festival EDM); a wide or distorted sub; orchestral hits and choir stabs (game or trailer); trap hats throughout (that is the `hybrid` strand); a supersaw wash in the drops (that is the `melodic` strand) [R: reference.md "Nearest wrong sounds"; hand-tuned there].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles: `kick`, `sub\|808`, `upper-bass\|bass`, `snare\|clap`, `hats\|cymbals\|perc` | engine/eqmaps.json `dubstep` |
| palette.general.R5 | sub line 100 Hz (see R2) | Cymatics via reference.md |
| palette.general.R6 | lead = mid-bass; band 2-5 kHz (see R5) | fitted references |

## Shared rules, overridden

- palette.general.R6: replaced by palette.dubstep.R5. Reason: the lead is the mid-bass and its measured reference band is 2-5 kHz; off for the `deep` strand.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.sub_fundamental` (new) | fundamental of every `sub` note | 40-60 Hz; warn | sub guides via reference.md | R1 |
| `clarity.sub_purity` (new) | the sub stem: harmonics above the 3rd relative to the fundamental; side level | at least 30 dB down; side at least 30 dB under mid; error | principle sourced, values hand-tuned | R1 |
| `clarity.low_end_owner` | energy below the sub line in non-low-end stems | 12 dB down below **100 Hz**; warn | Cymatics; value hand-tuned | R2 |
| `palette.mod_synced` (new) | rate fields of LFOs and looping envelopes on `upper-bass` sounds | note values only, retrigger on; error | MusicRadar, SOS, EDMProd via reference.md | R3 |
| `palette.timbre_motion` (new) | centroid travel in octaves over a one-beat sustained audition note, per mid-bass sound | at least 0.4; warn | fitted references (0.69 against 0.2); value hand-tuned | R4 |
| `palette.lead_bite` | the mid-bass stem: 2-5 kHz against its strongest band | no more than 12 dB under; warn; off for `deep` | fitted references | R5 |
| `palette.snare_body` (new) | strongest third-octave band of the snare stem below 1 kHz | 180-250 Hz; warn | iZotope / Skrillex via reference.md | R6 |
| `palette.kick_sub_tuning` (new) | fundamental of the kick's sub layer against the sub's notes that coincide with it | at least 3 semitones apart; warn | LESSONS.md session 017 | R7 |
| `clarity.role_empty`, `clarity.stack_overlap`, `ring.tone`, `phone.top_end`, `palette.in_pool`, `palette.roles_declared` | as shared | shared defaults | shared | palette.general |
