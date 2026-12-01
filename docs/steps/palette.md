# Step 2: Palette

Choosing and designing the sounds: which instruments, which presets, which layers make one perceived sound. In acoustic genres this is casting the band. It has no fixed position in the workflow: first in loop-first genres, a light casting decision in combo and folk genres, after orchestration in a chamber score (V2 2.1).

Conventions: [README.md](README.md). Background this doc condenses: [PRODUCTION.md](../PRODUCTION.md) sections 1 and 4.

## What the step owns

- **Writes:** the `palette` layer: the instrument definitions in use (source, articulation set, processing preset: V2 8.3), their layers (stacks) and each track's `role`.
- **Reads:** the brief, the genre's instrument pool (`engine/genres/<genre>/pool.json`), the genre's EQ map, any layers already written.
- **Does not:** write notes, set mix levels and sends (Mix), or shape a sound's movement over a phrase (Performance). The line with Performance: Palette owns what a sound does **on every note** (its envelope, its built-in drift, its LFO); Performance owns what changes **from note to note and across a phrase**.

## How to work

**Sound is not decoration; it carries the feeling.** Timbre is one of the cues listeners read emotion from, next to mode and tempo: felt and electric pianos read intimate, bells fragile, choirs and strings large, a distorted bass aggressive [R: CRAFT.md 5]. So start from the brief's feeling and its wrong feelings, not from a favourite preset.

1. **List the parts the genre's ensemble needs** (low end, rhythm, harmony, lead, space) and, for each, the roles that must be supplied. The role vocabulary is shared across genres [R: PRODUCTION.md 1]:

   | Role | Supplies | Typical range |
   |---|---|---|
   | sub | weight you feel | 30-90 Hz |
   | body | the note's size and warmth | 90-400 Hz |
   | mid bite | what small speakers play; the pitch you follow | 700 Hz-4 kHz |
   | top / air | openness, breath | 8-14 kHz |
   | transient | where the note starts; how close it feels | first 5-30 ms, mostly above 1 kHz |
   | width | size | above about 200-300 Hz only |
   | centre | focus, mono safety | |

   The genre's EQ map gives the real ranges.

   **Three things are called "role"; keep them apart.**
   - *What a layer supplies* (the table above): sub, body, bite, air. This is how you think about a stack.
   - *The track's `role`* (`tracks.<t>.role`): its job in the mix, one word from the shared vocabulary in `engine/eqmaps.json` (`_roles`): `sub`, `808`, `kick`, `bass`, `upper-bass`, `lead`, `support`, `air`, `pluck`, `arp`, `pad`, `keys`, `organ`, `strings`, `low-strings`, `choir`, `vocal`, `guitar`, `acoustic`, `bells`, `brass`, `snare`, `clap`, `hats`, `cymbals`, `perc`, `texture`, `fx`, `return`, `other`. The checks, the EQ map and the `eq: auto` presets read it. Some genres say the same thing with another word; these are accepted and read as the role beside them (`_role_aliases`): `voice` = `vocal`, `piano`, `ep`, `comp`, `chords` = `keys`, `ride` = `cymbals`, `brush`, `brushes` = `snare`, `drone` = `pad`. A genre whose map has rows of its own (a `horn` beside the lead) adds them to its map; the role is then valid in that genre.
   - *The pool role* (`inst.role` of a bank instrument, the `role` of a `pool.json` entry): an instrument slot of the genre's pool, such as `tenor_sax` or `upright_bass`. It says which instrument is cast, not what the track does: a tenor sax may be the `lead` in one track and a `brass` section voice in another. A track with a pool instrument still declares its own `role`.

   A role that is in the vocabulary but has no row in the genre's EQ map (a `perc` track in a jazz combo, `bells` in psytrance) is allowed and reported as a warning: it gets no EQ check and no preset. An instrument's **family** (wind, voice, bowed, plucked, struck, organ, bellows, drone, synth) is a fourth thing, used by Performance to decide which of its checks apply; it is read from the instrument and can be declared in `palette.marks.family` ([performance.md](performance.md), "Which checks apply to which instrument").
2. **Choose the two or three sounds the track stands on first** (kick, bass, lead; or snare, guitar, lead; or the solo instrument and its accompanist). Third-party instruments first where the pool rates them positively; own synthesis as the fallback (V2 8.2).
3. **Audition in context, not in solo.** Render each candidate as a short loop with whatever already exists, in two or three variants, and compare numbers and views. A bass that is excellent alone can be ruined by the drums beside it; judge the loop as a whole [R: producer-workflow.md 4, Noisia]. Sound exploration is a different mode of work from finishing: gather more than is needed, then choose [R: producer-workflow.md 2.2, Gelineck & Serafin].
4. **Build each perceived sound from layers only where a role is missing.** What a listener hears as one sound is often several sources, each supplying what the others lack [R: PRODUCTION.md 1]. The aim is every role filled once, not a layer count: one large, well-treated lead is a legitimate answer.
5. **Give sounds a life of their own.** A sound in which nothing moves after the note starts reads as dated and thin [R: PRODUCTION.md, point 1]. Free-running oscillator phases, slow drift of detune, filter and pan, round-robin variants, a second envelope: each makes every note slightly different without touching the grid.
6. **In acoustic genres, cast.** Few players, each with a conventional role; the layering is in the band's roles and in doublings at climaxes, not in stacks [R: PRODUCTION.md 1, joc and chamber rows]. The decision is who plays, in which register, with which articulation set.
7. **Check what the sounds do to the top end and the low end before anyone builds on them.** Synthesized noise gives itself away on a phone; a pitched hit repeated at one tuning becomes a held whistle [R: LESSONS.md].

## Rules

- **palette.general.R1** [tool] Every instrument is a definition from the genre's pool, and every pool entry it uses resolves to a bank instrument with an allowed license (no NC, none unclear). *Check:* `palette.in_pool`. *Source:* V2 8.2, 8.3, section 12 [R].
- **palette.general.R2** [tool] Every track declares a `role` from the shared role vocabulary (or one of its accepted other names, or a role the genre's EQ map adds), no role the genre forbids, and no more tracks of a role than the genre allows. *Check:* `palette.roles_declared`. *Source:* PRODUCTION.md section 6, engine item 2 [R]; the vocabulary is `engine/eqmaps.json` `_roles`. Calibrated on sessions 016-027: accepting only the rows of the genre's own map failed 5 of the 12 for `perc`, `bells` and `texture` tracks, which are now a warning.
- **palette.general.R3** [tool] In an audition loop of the track's fullest texture so far, none of the genre's core roles is empty. *Check:* `clarity.role_empty`. *Source:* PRODUCTION.md 2, layer census [R]; the list of core roles is the genre's.
- **palette.general.R4** [tool] Inside one stack, one layer owns each role: no two layers each supply more than the threshold share of the same region, and only one layer carries the transient. *Check:* `clarity.stack_overlap`. *Source:* "one layer owns each role", Native Instruments, via PRODUCTION.md 1 [R]; the 35% share is hand-tuned.
- **palette.general.R5** [tool] Below the genre's sub line (default 150 Hz) only tracks whose role is `sub`, `kick`, `bass` or `808` carry energy; every other layer is at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* "only the sub lives below about 150 Hz" (Cold Rush), "only use the sounds in the frequency ranges you want them to be active in" (van Buuren), via PRODUCTION.md 1 [R]; 12 dB is hand-tuned. Acoustic genres override it (a piano's low octave is not a fault).
- **palette.general.R6** [tool] The lead's sound has energy in the band small speakers play: its 700 Hz-4 kHz level is no more than the threshold under its strongest band. *Check:* `palette.lead_bite`. *Source:* the mid-bite role, PRODUCTION.md 1 [R]; 12 dB is hand-tuned. Not applied in `vocal_ready` mode (there is no lead).
- **palette.general.R7** [tool] No audition loop shows a persistent ringing tone. *Check:* `ring.tone`. *Source:* PRODUCTION.md 4c (d), ECMA-74 prominence, calibrated on session 019 [R].
- **palette.general.R8** [tool] Noise-based sources (hats, breath, vinyl, rain, driven noise) stay under the genre curve on the phone view. *Check:* `phone.top_end`. *Source:* LESSONS.md "The top end is where synthesized noise gives itself away" [R].
- **palette.general.R9** [judge] Every layer of a stack states what it supplies that the other layers of that stack lack (a role, a register, an attack, width), and no two layers state the same thing. *Source:* "successful layering is all about contrast" (Native Instruments), via PRODUCTION.md 1 [R].
- **palette.general.R10** [judge] For each of the sounds the track stands on, the palette states in one line how the sound serves the brief's feeling, and no chosen sound is one the genre config lists among its "nearest wrong sounds" for the brief's strand or era. *Source:* PRODUCTION.md section 5, item 7 [R].
- **palette.general.R11** [judge] In `vocal_ready` mode the palette casts no lead instrument. *Source:* V2 section 9 [R].
- **palette.general.R12** [guide] Contrast, not copies: choose each added layer for the one thing the first lacks. Main layer centred, support wide. *Source:* PRODUCTION.md 1 [R].
- **palette.general.R13** [guide] Put movement in the sound: free-running phases, slow drift, round-robin. In machine genres this is where the life comes from, because the grid stays tight. *Source:* PRODUCTION.md 4, point 4 [R].
- **palette.general.R14** [guide] Keep the core of a sound bare and articulate; put width and grit in separate layers. Unison, feedback and heavy multiband compression together turn a bass into a flat wash. *Source:* LESSONS.md session 017 [R].
- **palette.general.R15** [guide] Tune the low end at the source: the kick's fundamental and the bass's register are chosen so they do not sit on the same pitch at the same instant. A notch cannot fix a tuning clash. *Source:* LESSONS.md session 008 [R].
- **palette.general.R16** [guide] Articulation decides the feeling as much as the instrument: the same fiddle danced like a wedding band or, with the bow dug in, read as work. Choose the articulation set with the instrument. *Source:* LESSONS.md session 004 [R].
- **palette.general.R17** [guide] Judge a tonal layer on a sustained cymbal, and any air layer, between the hits and on the phone view, not by the band average. *Source:* LESSONS.md, remix pass, session 008 [R].
- **palette.general.R18** [guide] Fewer sounds, each doing more, beats many sounds each doing little. Spectre's v1 arrangements measured thin (1-2.5 sources per band), so the usual fault is an empty role, not a crowd; but add a layer only to fill a named gap, and take it out again if the census does not change. *Source:* PRODUCTION.md 1 and section 6, process item 3 [R].
- **palette.general.R19** [tool] A sound with grit is fed so it does not fold: every `drive`, `sat` or amp stage (`eguitar`, `cleanguitar`, `ebass`), run on its real input, aliases at most -10 dB ANMR against the same stage oversampled 32x. The engine runs these stages oversampled with antiderivative antialiasing since 2026-12-01 (MANUAL "Oversampled distortion"; before, at 44.1 kHz, every harmonic above 22 kHz came back as an inharmonic tone under the note); what is left grows with what goes in. Gain-stage into the stage (the input level sets the drive as much as the `drive` value), and put brightness after it, not before: what folds back is the stage's harmonics above 22 kHz, and a bright input (a high shelf in front, a high register, a pick attack) carries more of them. A sound that fails here is recast or re-staged at Palette, not EQ'd at the mix. *Check:* `mix.aliasing`. *Source:* Kahles, Esqueda & Välimäki 2019 (-10 dB ANMR audibility threshold; naive hard clipping audible above about 554 Hz) [R]; Esqueda, Bilbao & Välimäki 2016 [R]; a listener's feedback on 029 ("frequencies sound broken"): of its stages only gtrL's `cleanguitar` amp at drive 3.0 folded audibly (-6.8 dB ANMR; gtrR at drive 2.2 read -11.8, the lead's 34 dB `drive` after a +6 dB high shelf -31.7) [R: measured].
- **palette.general.R20** [judge] In a ported track every track is cast fresh from the genre's pool: no v1 instrument, preset or layer stack is carried over or named as a target (the port leaves the tracks uncast, with their names and roles only). In a composition port the kept parts must fit their new instruments (range, articulation, density); a part that does not fit goes back to its unit through `tools/v2.py request ... --lock` naming the port lock, never edited in place. *Source:* the owner's port decision, 2026-12-01 (a complete instrument change in both modes) [R].

## Rule room

**Fixed 75% / free 25%.** First value; evidence: inferred.

The fixed share is the genre's pool, the roles and hard caps on sounds known to fail (the control's static-guard filters and its 12 dB margin held in 4 of 4 runs and removed the fault they were written for). Free: the choice inside the pool, layering, and every tone parameter of an instrument.

The control fixed about 90% of this step and only one run of four shaped its sounds at all; the value is loosened for that reason. A config that fixes an instrument list still leaves its tone parameters free. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Preset first, feeling second.** The sound is fine and says the wrong thing.
- **One oscillator per role, nothing moving** (v1's trance tracks).
- **Copies stacked for size**: two layers doing the same job clog the midrange.
- **A sound chosen in solo** that disappears or fights in the loop.
- **Noise sources left bright**: static on a phone.
- **A pitched percussion hit on one tuning**, many times a bar: a ring through the whole track.
- **In acoustic genres, a studio trick where a player was needed**: carving and stacking a string quartet instead of orchestrating it.

## Ledger block

- **Decisions:** the sounds the track stands on, one line each (instrument, why it fits the feeling); stacks and what each layer supplies; the casting in acoustic genres.
- **Locked:** the lead instrument (or "none" in `vocal_ready`), the kick and bass sources and their tuning, the instrument list. A later step that needs a different sound queues Palette (the normal loop-backs are Groove to Palette and Mix to Palette: producer-workflow.md 4).
- **Open items:** roles still empty and which step is expected to fill them; sounds rated weak in the pool (for the librarian).
- **Render and readout:** the audition loop's version; role census, stack shares, ring and phone results.

## Views

V2 6.1 lists no view set for Palette. Proposal, reusing views that exist:
- the `clarity` stack view (each layer's share per region) for every stack;
- the spectrum of each audition loop against the genre target (the Mix view), as a first look only.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `palette.in_pool` | every instrument id is in the genre's `pool.json`, and resolves to a bank entry with an allowed license | error | V2 8.2, section 12 | R1 |
| `palette.roles_declared` | every track has a `role` from the shared vocabulary, its aliases, the genre's map or the genre's `extra` list; none of the genre's `forbidden` roles; the genre's `counts` per role (`{"bass": 1}`); a valid role without a row in the genre's map is a warn | error | PRODUCTION.md; engine/eqmaps.json; sessions 016-027 | R2 |
| `clarity.role_empty` | existing `listen --clarity` warning: a core role with no source in the section | error at Palette for the fullest loop; also used by Parts and Mix | PRODUCTION.md 2; core roles per genre | R3 |
| `clarity.stack_overlap` | from the stack view: per region, the number of layers of one stack with a share above the threshold; and the number of layers with a transient (onset energy above 1 kHz in the first 30 ms) | fail above 1 layer over 35% in the same region; warn | hand-tuned | R4 |
| `clarity.low_end_owner` | per stem, energy below the genre's sub line relative to its own strongest band, for stems whose role is not a low-end role | at least 12 dB down below 150 Hz; warn | sources name the principle; values hand-tuned | R5 |
| `palette.lead_bite` | the lead stem's level at 700 Hz-4 kHz against its strongest third-octave band | no more than 12 dB under; warn | hand-tuned | R6 |
| `ring.tone` | existing `listen --ring` | existing thresholds (8 dB over ±1/6 octave, half the frames, a third of the 8-bar blocks) | PRODUCTION.md 4c, calibrated | R7 |
| `phone.top_end` | existing `listen --phone`: top end and hiss per section against the genre curve | existing thresholds | MANUAL.md; LESSONS.md | R8 |
| `mix.aliasing` | each `drive`, `sat` and guitar or bass amp stage on its real input in a window render of the loudest section, as the engine runs it against 32x, as an A-weighted noise-to-mask ratio | at most -10 dB; warn | Kahles et al. 2019; listening level hand-tuned | R19 (and mix.general.R29) |

## Sources

- [R] docs/PRODUCTION.md sections 1, 2, 4, 5, 6 and its source list (Native Instruments "How to layer leads"; Sound On Sound 2009 on van Buuren; Attack Magazine; MusicRadar; Deruty, Meredith & Lattner 2023).
- [R] docs/LESSONS.md "Across genres" and "Remix pass"; docs/CRAFT.md 5.
- [R] docs/v2/producer-workflow.md 2.2 (Gelineck & Serafin 2009: exploratory and pragmatic modes), 4 (Noisia: judge the loop as a whole).
- [R] docs/V2.md 2.1, 8, 9, 12.
- [R] J. Kahles, F. Esqueda, V. Välimäki (2019), "Oversampling for nonlinear waveshaping: choosing the right filters", JAES 67(6):440-449; F. Esqueda, S. Bilbao, V. Välimäki (2016), "Aliasing reduction in clipped signals", IEEE Trans. Signal Processing 64(20):5255-5267.
- [B] R. Snoman, *Dance Music Manual* (sound design chapters). [B] S. Adler, *The Study of Orchestration* (instrumentation as the acoustic counterpart of sound choice).
