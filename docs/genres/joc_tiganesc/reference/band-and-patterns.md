# Joc țigănesc reference: the band, harmony and scales, the patterns, the engine mapping, session 010

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

Used by [../palette.md](../palette.md), [../harmony.md](../harmony.md), [../groove.md](../groove.md) and [../parts.md](../parts.md). Engine instrument names are v1 synth names; v2 casting (bank instruments) is in [../palette.md](../palette.md). The cimbalom stays Spectre's own synth: no third-party sample has an acceptable licence ([instrument-research.md](../../../v2/instrument-research.md) section 4).

Carried **verbatim** from `docs/JOC_TIGANESC.md` (v1, lines 48-74, 134-144) on 2026-11-30, so that nothing is lost when the v1 doc is retired. Paths such as `docs/...` and `examples/...` are repository paths. Step agents do not read this file whole: the step configs cite the section they need.

---

## Instruments and roles in a modern wedding band
- **Violin** (primaș): melody, preludes, interludes, improvisation. Engine: `violin` (docs/MANUAL.md, "Lăutar band").
- **Guitar:** chords on the afterbeats, short and damped (the țiitură, the job of the cobza in older tarafs, docs/ROMANIAN.md). A wedding band of the 2000s had "three accordionists, a violinist, a guitarist, a string bass player, and a cimbalom player" plus a synthesizer guest, amplified to "ear-splitting volume" ([Beissinger 2007](https://journals.ku.edu/folklorica/article/view/3757)). Engine: `acguitar` (nylon or steel, `chop` for the afterbeat chops).
- **Bass:** roots and fifths on the beats, approach notes into chord changes; in Romani style "the double bass may glide towards the right tone" ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)). Engine: `ebass` (fingers: `pick` 0.2).
- **Percussion (essential):** in Moldavia, Maramureș and Bihor, "medium sized drums with two skins and a cymbal mounted on the top", struck "with a wooden mallet on one skin and with a thinner stick on the rim or cymbal" ([eliznik](https://eliznik.org.uk/traditions-in-romania/traditional-music/percussion/)); the fanfares' big drum; modern wedding and manele bands add the drum kit and the "oriental" sound of synthesizer, electric violin, clarinet and drums, over the čoček/kyuchek rhythm in 2/4 and 4/4 ([RomArchive](https://www.romarchive.eu/en/music/balkan/manele/)); the dancers clap and snap their fingers ([SoCal Folk Dance](https://socalfolkdance.org/dances/D/Dans_Tiganesc_Rar-Dans_Tignanesc_Repede.pdf)). Engine: `toba` (boom, cinel, both, rim), `kitsnare` (tobă mică, afterbeats), `darbuka` (modern colour), `handclap`, `snap`.
- **Also in the world, not requested:** accordion (reinforces "the after-beat", [Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)), cimbalom (sets the rhythm, signals accelerations), synthesizer (manele).

### "Chitară rece", "vioară rece": the reading
*Rece* means "cold". Searches for "chitară rece", "vioară rece", "chitare reci" and "pe rece" with lăutar terms found no musical use (only shop pages), so it is **not an established term** in the sources reached. Readings, most plausible first:
1. **A timbre word: a dry, clean, natural acoustic sound** ("cold" against the "warm", sweetened, reverb- and chorus-heavy amplified sound of modern wedding bands: electric violin, synthesizer, effects, [RomArchive](https://www.romarchive.eu/en/music/balkan/manele/); Beissinger's "ear-splitting" amplification). This reading is adopted: an acoustic nylon or steel-string guitar played dry and close, an acoustic violin with a clear, unsentimental tone, short reverb sends.
2. **Unamplified / acoustic** as opposed to electric guitar and electric violin: leads to the same instruments.
3. A slip of the keyboard for another word: nothing obvious fits.
Engine: `acguitar` is dry by design (no amp, no chorus); `violin` has `cold` 0-1 (less and later vibrato, a leaner low body, a clearer 2.5-5 kHz). How cold is the producer's choice; a fully cold violin (`cold` 1) loses the "wide, slow vibrato" that defines the lăutar sound, so somewhere around 0.3-0.6 keeps both.

## Harmony and scales
- **Scale:** G minor with a raised 7th (F#) and a raised 4th (C#): G A Bb C# D Eb F#, two augmented seconds (Bb-C#, Eb-F#), the "Gypsy" or "Hungarian" minor; F natural in descending lines; the dominant's own colour D Eb F# G A Bb C is the Phrygian dominant, *hicaz* in Turkish terms (manele are "characterised by Turkish-derived scales (such as hicaz)", [RomArchive](https://www.romarchive.eu/en/music/balkan/manele/); docs/ROMANIAN.md). Much lăutar repertoire is built on Western major and minor scales, with "Turkish modal concepts" in a significant part ([Lăutărească music](https://en.wikipedia.org/wiki/L%C4%83ut%C4%83reasc%C4%83_music)); the Romani-style article warns that "exotic scales like the so-called 'Gypsy scale' are rarely used" in Hungarian Romani music ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)), so the augmented seconds are a colour of this tune family, not of every Romani tune.
- **Chords (in G minor):** i (Gm), the **major** V and V7 (D, D7), the diminished seventh on C# (C#dim7 = the raised 4th's chord, resolving to D or to Gm), iv (Cm), III (Bb), V/V (A7), one chord per 2/4 bar, i and V alternating. This is the implied harmony of the reference tune (analysis below) and matches the Romani-style "preference for diminished chords", the added "transitional chords at the ends of melodies" and the lingering on the dominant ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)). The flat II (Ab, the Neapolitan) is a possible colour from the Phrygian side of the mode: **craft, unsourced**; use it rarely.
- **Cadences:** V7-i at phrase ends; a final G major (B natural) is possible at the end of the last round (the score's last pass has a B natural).

## Rhythm patterns per instrument (one pattern bar = two bars of 2/4; 16 steps)
- **Bass (`ebass`):** beats: `0` `4` `8` `12` (root, fifth, root, fifth), length 2 steps (short, `legato` 0.6); approach notes on `14`-`15` into a chord change; a chromatic walk up into the climax.
- **Guitar (`acguitar`, `chop` 0.7-0.9):** afterbeats `..x...x...x...x.`, `stab_len` 1, `strum` down; a 16th push (`..x..xx...x..xx.`) or up-strums (`strum: alt`) to lift a round; full strums on the downbeat only at cadences.
- **Toba:** `boom` on the beats (`X...x...X...x...`), `both` or `cinel` on the 1 of each 2/4 bar (`X.......X.......`) or on the afterbeats in the hottest round; `rim` knocks for a sparse section.
- **Snare (`kitsnare` as tobă mică):** afterbeats `..x...x...x...x.` with ghost 16ths (`o`) before them; rolls (`R`, `T`) into a new round.
- **Darbuka (modern wedding colour):** `doum` on the beats, `tek` on afterbeats and 16ths, `ka` ghosts.
- **Claps and snaps:** afterbeats or 2 and 4 of the 2/4 pair; they are the dancers: let them join as the wedding heats up.
- **Violin:** the cells of the reference (below): 16-16-8-8-8, 8-8-8-16-16, straight 16ths, a long phrase-ending note with a grace, a three-16th pickup; slurred pairs and fours.

## Engine mapping (details in docs/MANUAL.md, "Lăutar band", "Tempo changes", "Other meters")
- `violin` (bowed waveguide, modal body, articulations after the length: `/g-1`, `/m+1`, `/tr+1`, `/ftr+1`, `/sl-3`, `/fall-3`, `/turn`, `/d=D4`, `/h`, `/pz`, `/sp`, `/trem`, `/s`, `/acc`, `cold` 0-1).
- `acguitar` (nylon by default, dry; `chop` for the țiitură), `ebass`, `toba` (boom, cinel, both, rim), `kitsnare`, `darbuka`, `handclap`, `snap`.
- Section `"bpm"`: a number or `[from, to]` for a tempo ramp (the accelerando of the last round). 2/4: one pattern bar = two bars of 2/4.
- A/B renders and spectrograms: `examples/joc/` (old `fiddle` against the new `violin`, the articulations one by one, the band at quarter = 110, the old `cleanguitar` against `acguitar`, an accelerando from 100 to 140, the phrase at quarter = 50).

## What session 010 ("Unison") learned
- **Tempo:** quarter = 50 worked as a metred slow-dance door (bass on the beat, the chop on the afterbeat), not a lament; the dance then ran 100 → 140 in steps between rounds and ramps where the room gets up and in the last round. The climb itself carried the wedding's lift.
- **"Rece":** `acguitar` almost dry, `violin` `cold` 0.45 with more bow noise, a short small room and no delay read as cold without losing the lăutar vibrato on long notes. Still an interpretation; check it with the brief's author.
- **Violin idiom in the engine:** hand-check double stops for playability (`d=` accepts impossible pairs; a same-pitch unison renders well); mark 16ths `nv` at slow tempos; velocity goes after the articulations (`step:note:len/art:vel`).
- **Mix:** body comes from the sources (guitar body EQ, bass drive, the toba tuned and notched away from the bass notes); the dry band's top end stays 5-6 dB under the borrowed rock curve above 10 kHz, and that is the band, not a fault. A measured folk/acoustic curve is still open.
