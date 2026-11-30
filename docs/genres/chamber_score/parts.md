# Chamber score: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). **The main step of this genre: orchestration is the mix.** The bass lives here. Groove and Detail are skipped, so the pulse, any light percussion and the played transitions are written here too ([workflow.md](workflow.md)). Parts assigns each part an instrument **role**; Palette then chooses the source for it.

## Targets

| Item | Value | Source |
|---|---|---|
| Roles in short | the piano holds the harmony and is the narrator; a struck or blown lead is the child's voice of the theme; pizzicato and guitar are the running feet; strings are time passing and the swell; a bass only where the waltz needs a floor | [R: below] |
| Waltz accompaniment | bass on beat 1, chords on beats 2 and 3 (steps 0, 4 and 8 of a 12-step waltz bar), written as notes | [R: form.md "Form, in engine terms"] |
| Doublings | the theme plus one doubling colour: glockenspiel or celesta an octave or two above (attack, air); a violin or whistle in unison (sustain); pizzicato under a legato line (articulation) | [R: "Layer roles" below; the pairings are hand-tuned there] |
| Strings | three layers: highs (violins), mids (violas), lows (celli, basses), spaced by fifths and octaves "rather than packing them closely" | Thinkspace [R: below] |
| Low mids | one sustained source at 150-400 Hz at a time. Session 015's tutti had seven within 10 dB there | measured [R: mix.md "Where Spectre stands"] |
| Top octave | in a sparse texture the struck colours carry most of the energy above 5 kHz; in session 015 only the glockenspiel sounded above 6 kHz | measured [R: mix.md] |

## Rules

- **parts.chamber_score.R1** [tool] There is no drum kit: no part uses a kick, snare or hi-hat instrument, and no percussion part accents beats 2 and 4 of a 4/4 bar as a backbeat. Brushes, a shaker, claps from a few hands and feet are allowed. *Check:* `parts.kit_absent` (new). *Source:* "No drum kit, no backbeat" [R: reference.md "The shared core" 6; mix.md "No drum kit"].
- **parts.chamber_score.R2** [tool] In the peak section no more than 4 sources lie within 10 dB of each other at 150-400 Hz, no stem is more than 90% masked, and no core role is empty. *Checks:* `clarity.lowmid_crowd` (4), `clarity.masked_share`, `clarity.role_empty`. *Source:* the shared values; session 015 measured seven sources there, "the densest low-mid of the five tracks analysed", and the fix was orchestration [R: mix.md].
- **parts.chamber_score.R3** [tool] Sustained string and wind parts move efficiently (mean motion per voice at most 2.5 semitones), and between the top and bottom voices of one declared string or wind texture there are no parallel perfect fifths or octaves, declared doublings excepted. *Checks:* `parts.voice_motion`, `parts.parallels` (on, warn). *Source:* shared parts.general.R7, R9; V2 2.2 names voice leading as this genre's loop-back to Harmony [R]; enabling the parallels check for a film-score idiom is [I], so it warns only.
- **parts.chamber_score.R4** [tool] The bass voice plays the chart's root or stated bass note on chord onsets in at least 80% of cases. *Check:* `bass.follows_chart`. *Source:* shared parts.general.R4.
- **parts.chamber_score.R5** [judge] The theme is passed around: the ledger lists who carries the theme in each section; at least two different instruments carry it across the track (in the `piano` strand: the piano in at least two registers or textures); and no instrument role is outside the brief's `ensemble` family unless the ledger names the addition. *Source:* "a theme that is passed around and recoloured" [R: reference.md "The shared core" 2]; "piano, glockenspiel, whistle, violin, the full group" [R: form.md "The idiom"].
- **parts.chamber_score.R6** [judge] Doublings are declared and sparing: each doubling of the theme names its instrument, its octave and what it supplies (attack and air, sustain, articulation); outside the swell the theme has at most one doubling colour at a time. *Source:* "doubling as layering" [R: "Layer roles" below].
- **parts.chamber_score.R7** [guide] Fix balance by orchestration: thin the 150-400 Hz doublings, move one up an octave, let a string line or the room carry some air. Carving each instrument its own frequency slot "breaks up the natural blend of sections". *Source:* Thinkspace [R: below; mix.md].
- **parts.chamber_score.R8** [guide] Check which instrument owns a band before anyone equalises it: a glockenspiel-plus-piano texture has nothing at 4 kHz; the fix is casting (a guitar's nail, pizzicato, bow air). *Source:* LESSONS.md session 015 [R].
- **parts.chamber_score.R9** [guide] The whimsical colours carry the theme and its losses: nothing is cute for its own sake, and the colours go quiet when the memory hurts. *Source:* what separates the target from the twee ad [R: brief.md "Nearest wrong feelings"].
- **parts.chamber_score.R10** [guide] The swell is the one place where all three string layers double; a horn or a cymbal swell may join it now that the engine has them. *Source:* [R: below; palette.md]; [I] for the horn (v1 had none).
- **parts.chamber_score.R11** [guide] In model (b), layers join and leave every 8 bars over the ostinato; one pad-like source at a time. *Source:* [R: form.md; "Layer roles" below].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R1 (`parts.range`) | the role's range in the pool (Palette runs later) | [README.md](README.md) open issue 3 |
| parts.general.R6 (`clarity.lowmid_crowd`, `clarity.role_empty`) | 4; core roles `keys` or `lead` or `bells`, and `strings` or `low-strings` or `acoustic` | eqmaps.json `chamberscore` [R] |
| parts.general.R9 (`parts.parallels`) | on, warn (R3) | [I] |
| parts.general.R8 (`parts.vocal_window`) | default (`vocal_ready` only) | shared |

## Carried from v1: instruments and roles

### Instruments and roles (the "Married Life" orchestra as a reference)
From the AAU analysis of "Married Life" ("acoustic, mostly symphonic instruments only; no electronic sounds"): **piano** (staccato accents on beats 2 and 3 in the happy passages; alone and soft in the sad ones); **strings** (legato, pizzicato and spiccato; "organic" legato textures); **muted trumpet** (harmon mute) carrying the first statement; **vibraphone and glockenspiel** ("klokkespil") for the dream of a child; **clarinet** (the stagnant sad tone, rising intervals of hope); **flute** (a rising motif opening a section); **harp** (light glissandi); **acoustic guitar** (strumming in the later chapters); **double bass and brushes** (the swing-waltz opening).
Other colours of the idiom: **accordion, piano, harpsichord, banjo, bass guitar, vibraphone** on *Amélie* (Wikipedia, Amélie (soundtrack)); **ukulele, cuatro, mandolin, harmonium**, viola and clarinet in the Penguin Cafe Orchestra (Simon Jeffes wanted folk music's "immediacy and spirit" and valued "randomness, spontaneity, surprise": [Wikipedia, Penguin Cafe Orchestra](https://en.wikipedia.org/wiki/Penguin_Cafe_Orchestra)); a **felted, close-miked upright** in neo-classical piano (Frahm's *Felt*: felt "initially to dampen the sound for nighttime playing and later because he liked the sound it produced", "microphones placed deep within the piano", "a more intimate sound": [Wikipedia, Felt](https://en.wikipedia.org/wiki/Felt_(Nils_Frahm_album)); "the ambient scrapes and creaks produced by the instrument and wooden floorboards" and his breathing are part of the record: [Textura](https://www.textura.org/reviews/frahm_felt.htm)).
Roles in short: the piano holds the harmony and is the narrator; a struck or blown lead (glockenspiel, celesta, vibraphone, whistle, clarinet) is the child's voice of the theme; pizzicato and guitar are the running feet; strings are time passing and the swell; a bass (pizzicato double bass) only where the waltz needs a floor.

## Carried from v1: orchestration is the mix; layer roles

### Layering and EQ carving (researched 2026-11-25)
The cross-genre method is in [PRODUCTION.md](../../PRODUCTION.md). Labels: **[M]** measured, **[S]** a named source, **[P]** carried over from a professional trance producer's EQ map (2026) where it applies, **[H]** hand-tuned.

**Here orchestration is the mix.** The trance producer who prompted this research compared trance layering to classical music; the direction of the lesson runs the other way too. An orchestral sound is made of doublings (one line on two timbres in unison or at the octave) and of register spacing, and the mixing sources say plainly that pop habits harm it: carving each instrument its own frequency slot "breaks up the natural blend of sections"; EQ should be "gentle and broad, subtle tonal shaping, not frequency surgery"; fix balance with dynamics and voicing first; keep the dynamic contrast (Thinkspace) [S]. Strings work as three layers, highs (violins), mids (violas), lows (celli and basses), with parts spaced by fifths and octaves "rather than packing them closely" (Thinkspace) [S].

**Layer roles** (doubling as layering):
| Part | Layers and their jobs | Label |
|---|---|---|
| **Theme** | the narrator instrument (piano, or a whimsical lead) plus one doubling colour: glockenspiel or celesta an octave or two above for the attack and the air; a violin or whistle in unison for sustain; pizzicato under a legato line for articulation | [S] "Instruments and roles" above; the pairings [H], standard orchestration practice (Rimsky-Korsakov's *Principles of Orchestration* treats such doublings; not re-read for this brief) |
| **Harmony** | piano left hand and guitar for the pulse; violas and second violins as the sustained middle; one pad-like source at a time | [S] this brief |
| **Bass** | celli (pizzicato or bowed) and the piano's bottom octave; no double bass in the engine | [M] "Engine mapping" above |
| **The swell** | all three string layers at once, the one place where everything doubles | [S] this brief |
| **Space** | the piano near, the strings behind it in a hall: two depths | [S] "Mixing and recording practice" above |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.kit_absent` (new) | kit drum instruments in the layers; a percussion accent pattern on beats 2 and 4 | none; error | [R] | R1 |
| `clarity.lowmid_crowd` | shared | more than 4; warn | PRODUCTION.md | R2 |
| `clarity.masked_share`, `clarity.role_empty` | shared | 90%; core roles above | [R] | R2 |
| `parts.voice_motion` | shared | 2.5 semitones; warn | hand-tuned | R3 |
| `parts.parallels` | shared | on; warn | traditional rule; [I] for this idiom | R3 |
| `bass.follows_chart` | shared | 80%; warn | hand-tuned | R4 |
