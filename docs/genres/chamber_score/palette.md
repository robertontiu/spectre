# Chamber score: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). **A light step, after Parts** ([workflow.md](workflow.md)). The family of instruments was named in the brief and the roles were assigned by Parts; Palette chooses, for each role, the source from the pool, its articulation set and its preset, and auditions the fullest section. It may not change a role or a note: if the chosen source cannot play a part as written, it queues Parts. In the `piano` strand the step is not light: the piano, its felt and its distance are most of the record.

**Nearest wrong sounds** (for shared palette.general.R10; derived from the wrong feelings in [brief.md](brief.md), [I] where marked):
- ukulele, whistling, glockenspiel and handclaps used as cuteness (the twee ad) [R];
- a detuned music box over minor chords (reads as creepy, not tender) [R];
- a drum kit or a backbeat [R];
- a synth pad standing in for strings ("low strings read as a synth pad": session 012) [R: docs/LATIN_POP.md engine mapping; LESSONS.md];
- an 808-like bass added to chase the curve's sub [R: master.md];
- a children's choir faked by pitch-shifting [R: the former voice.md, in git history].

## Rules

- **palette.chamber_score.R1** [judge] Acoustic instruments, or samples and models standing in for them, carry the music: no synthesizer is the lead or carries the theme, and any synth layer is named in the ledger as colour or sketch. *Source:* [R: reference.md "The shared core" 1].
- **palette.chamber_score.R2** [judge] Where a role is cast on a stand-in the mapping below rates weak, approximate or missing (the close piano, whistle, harp, ukulele, free reeds), the ledger says so under open items and names what was checked soloed. *Source:* "The producer works with the approximations for those and judges each soloed" [R: "Engine mapping" below].
- **palette.chamber_score.R3** [tool] Every part's notes fit the chosen source: its range, its longest note and its articulations exist in the definition. *Check:* `parts.range`, re-run here against the chosen definitions (and the definition's note-length ceiling). *Source:* the piano's notes are capped at 6 s and click on a long final chord [R: LESSONS.md session 015]; pool definitions.
- **palette.chamber_score.R4** [guide] The top of the struck colours (glockenspiel, celesta, music box, vibraphone) is a casting decision: air for what is remembered and far, plainness for what is near. Choose mallet hardness and register for it. *Source:* [R: mix.md "Struck colours"; LESSONS.md session 012].
- **palette.chamber_score.R5** [guide] Choose the articulation set with the instrument: pizzicato, spiccato, legato and the swelling long bow for strings; `felt` for the piano. *Source:* [R: "Engine mapping" below]; shared palette.general.R16.
- **palette.chamber_score.R6** [guide] Noise is character only in the `piano` strand (creaks, hammers, pedal, breath belong there); none is wanted in a score. *Source:* [R: reference.md C, "Noise as character"]. The engine has no mechanism noise.

## Shared rules, overridden

- palette.general.R5: off. Reason: an acoustic genre; the piano's low octave and the celli are the bass, and the low side image is kept ("Don't mono the low end of the side image as you might on other genres", Sage Audio [R: reference.md "Configuration"]). `clarity.low_end_owner` is `"off"`.
- palette.general.R6: applies except for leads whose role is `bells` (glockenspiel, celesta, music box), for which `palette.lead_bite` is n/a (its `skip_roles` param; a warning for every other lead). Reason: their fundamentals lie above the 700 Hz-4 kHz band by register; a glockenspiel tune "reads dull by register alone" on the phone view [R: LESSONS.md session 015].
- palette.general.R8: warn only. Reason: the same register effect misreads struck leads on `phone.top_end`; there are no noise instruments here. `phone.top_end` is `"warn"`.

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | core roles: `keys` or `lead` or `bells`; `strings` or `low-strings` or `acoustic` | eqmaps.json `chamberscore` [R] |
| palette.general.R1 (`palette.in_pool`) | roles come from Parts; definitions from the pool | V2 8.3 |

## Carried from v1: engine mapping

**Updated since this was written:** orchestral woodwinds (`woodwind`), brass (`brass`), a contrabass section (`strings_section` `basses`), `timpani`, `suscymbal`, `accordion` and the `hall` return were built on 2026-11-26 for the cinematic genre (docs/MANUAL.md "Orchestra and trailer"). Still missing: toy piano, ukulele, harp, whistle, harmonium and melodica, brushes, a solo double bass, piano mechanism noise. The librarian's third-party candidates per role are in [README.md](README.md).

### Engine mapping (what exists, what is weak, what is missing)
| need | engine today | quality | gap |
|---|---|---|---|
| piano (close, felted) | `piano` (additive, 13 inharmonic partials, `felt` 0-1 darkens, notes capped at 6 s), `ep` | **usable, weak in close-up**: soft and thin in attack and body; no sustain pedal or sympathetic resonance, no hammer, damper or pedal noise, no felt mechanism | a sampled-quality or modelled grand/upright; felt-piano noises (the creaks and breath of *Felt*) |
| music box | `musicbox` (sine plus two decaying partials, fixed 2.5 s, no params) | **usable** | no decay or brightness params, no comb-and-cylinder mechanism, no winding slowdown |
| glockenspiel | **`glockenspiel`** (built 2026-11-24: steel-bar modes at the ratios measured per register on the Iowa orchestral bells, `hardness` from yarn to brass, long ring, no click); `bell` (FM) stays for other uses, with `"clean": true` to stop its clicks | **good**: 4.8 dB (1/3-octave, first second) from the Iowa plastic-mallet bells, fundamental T60 within 15%, no noise spray above 10 kHz (docs/MANUAL.md "Chamber score instruments"; A/B `examples/chamberscore/a-` vs `b-`, `c-`) | none essential |
| celesta | **`celesta`** (built 2026-11-24: resonator-borne fundamental ringing 4-6 s, plate overtones 40 dB down and gone within a second, felt-hammer onset, damper or `pedal`) | **good**: measured on 12 recorded notes; T60 within 10% on 9 of 12, envelope within 1.4-2.8 dB on most (A/B `d-` musicbox vs `e-` celesta) | none essential |
| vibraphone | **`vibraphone`** (built 2026-11-24: bars with the measured 4 x and ~10 x overtones and decays, resonator build-up, `pedal`, `motor` 1-12 Hz) | **good** for the bars (envelope within 1.2 dB, T60 within 11% of the Iowa vibraphone); the motor's depth is **hand-tuned** (no motor-on recording measured) | none essential |
| toy piano | none | missing | **no toy piano** (struck metal rods: inharmonic, short, slightly out of tune) |
| pizzicato | `violin` `/pz` (solo), **`strings_section` with `"pizz": true` or `/pz`** (violins, violas, celli), **`cello` and `viola` `/pz`** (built 2026-11-24: a plucked string with the measured decays) | **good** (A/B `j-pizzicato-section`, `k-cello`) | no double bass |
| string section (legato, the swell) | **`strings_section`** (built 2026-11-24: violins, violas or celli; every player its own bowed string, body, intonation, vibrato and timing, spread across the stage; chords divisi; `"bow_env": "swell"` for the long swelling bow), **`cello`** and **`viola`** solo lines (bodies measured from recordings, 0.9 / 0.7 dB from them); `strings` (the synth pad) stays | **good**: chorus width, flutter and top end measured against Versilian's sections (MANUAL); A/B `h-strings-old-pad` vs `i-strings-section`, the mix `m-` vs `n-` | no double bass |
| acoustic guitar | `acguitar` (nylon or steel, strums, `chop`) | **good** (sessions 010, 014) | none essential |
| ukulele | `acguitar` nylon, high register | **approximate**: a full-size body, no re-entrant tuning, no small-body bark | **no ukulele** |
| harp | `pluck` (Karplus-Strong), `kokle`, `acguitar` | **approximate**: no harp body, no glissando gesture | **no harp** |
| whistle | `nai` (pure tone plus a breathy chiff; `breath` low), `sine`, `lead`, `vox2` "oo" | **approximate**: a pan flute, not lips; no whistled scoops and wobble | **no whistle** |
| woodwinds (clarinet, flute, oboe, bassoon) | `ney`, `nai` (flutes), `lead` (square: a crude clarinet) | **weak to missing** | **no orchestral woodwinds** |
| brass (French horn swell, muted trumpet) | none | missing | **no brass** (also missing for caroling and Latin pop) |
| accordion, melodica, harmonium | `organ`, `lira` | **weak** | **no free-reed instruments** |
| orchestral percussion (timpani, suspended cymbal roll, brushes) | `tom`, `kitcrash`, `reverse` fx; `shaker` | **weak** | **no timpani, no cymbal roll, no brushes** |
| double bass (pizzicato) | `ebass` fingers | approximate | **no upright bass** |
| voices | `vox2`, `vox2choir`, `choir` (the `singer` was removed 2026-12-01) | usable as a wordless colour | no child voice, no children's choir |

Built for session 015 on 2026-11-24, each modelled on measured recordings (docs/MANUAL.md "Chamber score instruments"; A/B and spectrograms against the recordings in `examples/chamberscore/`): `celesta`, `glockenspiel`, `vibraphone`, `cello`, `viola`, `strings_section` (with section pizzicato and a swelling long bow), and `bell` `"clean": true`. Still missing: toy piano, ukulele, harp, whistle, woodwinds, brass (no French horn for the swell: the section swell carries it), free reeds, timpani and cymbal rolls, double bass. The producer works with the approximations for those and judges each soloed: the whistle is now the weakest link.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.range` | shared; re-run against the chosen definitions, with their note-length ceiling | error | pool definitions; LESSONS.md | R3 |
| `clarity.low_end_owner` | shared | off | [R] | override |
| `palette.lead_bite` | shared | off for `bells` leads | [R] | override |
| `phone.top_end` | shared | warn | [R] | override |
