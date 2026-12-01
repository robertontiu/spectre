# Chamber score: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). **The main step of this genre: orchestration is the mix.** The bass lives here. Groove and Detail are skipped, so the pulse, any light percussion and the played transitions are written here too ([workflow.md](workflow.md)). Parts assigns each part an instrument **role**; Palette then chooses the source for it. Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Roles in short | the piano holds the harmony and is the narrator; a struck or blown lead is the child's voice of the theme; pizzicato and guitar are the running feet; strings are time passing and the swell; a bass only where the waltz needs a floor | [R S1, S22] |
| Waltz accompaniment | bass on beat 1, chords on beats 2 and 3 (steps 0, 4 and 8 of a 12-step waltz bar), written as notes | [R S1]; form.md "Form, in engine terms" |
| Doublings | the theme plus one doubling colour: glockenspiel or celesta an octave or two above (attack, air); a violin or whistle in unison (sustain); pizzicato under a legato line (articulation) | [R S1, S19]; the pairings hand-tuned |
| Strings | three layers: highs (violins), mids (violas), lows (celli, basses), spaced by fifths and octaves "rather than packing them closely" | [R S19] |
| Low mids | one sustained source at 150-400 Hz at a time. A past track's tutti had seven within 10 dB there | [R M5] |
| Top octave | in a sparse texture the struck colours carry most of the energy above 5 kHz; in a past track only the glockenspiel sounded above 6 kHz | [R M5] |

## Rules

- **parts.chamber_score.R1** [tool] There is no drum kit: no part uses a kick, snare or hi-hat instrument, and no percussion part accents beats 2 and 4 of a 4/4 bar as a backbeat. Brushes, a shaker, claps from a few hands and feet are allowed. *Check:* `parts.kit_absent` (new). *Source:* "No drum kit, no backbeat" [R S1, M2] (brief.md "The shared core" 6).
- **parts.chamber_score.R2** [tool] In the peak section no more than 4 sources lie within 10 dB of each other at 150-400 Hz, no stem is more than 90% masked, and no core role is empty. *Checks:* `clarity.lowmid_crowd` (4), `clarity.masked_share`, `clarity.role_empty`. *Source:* the shared values; a past track measured seven sources there, the densest low-mid of the five tracks analysed, and the fix was orchestration [R M5].
- **parts.chamber_score.R3** [tool] Sustained string and wind parts move efficiently (mean motion per voice at most 2.5 semitones), and between the top and bottom voices of one declared string or wind texture there are no parallel perfect fifths or octaves, declared doublings excepted. *Checks:* `parts.voice_motion`, `parts.parallels` (on, warn). *Source:* shared parts.general.R7, R9; V2 2.2 names voice leading as this genre's loop-back to Harmony; enabling the parallels check for a film-score idiom is [I], so it warns only.
- **parts.chamber_score.R4** [tool] The bass voice plays the chart's root or stated bass note on chord onsets in at least 80% of cases. *Check:* `bass.follows_chart`. *Source:* shared parts.general.R4.
- **parts.chamber_score.R5** [judge] The theme is passed around: the ledger lists who carries the theme in each section; at least two different instruments carry it across the track (in the `piano` strand: the piano in at least two registers or textures); and no instrument role is outside the brief's `ensemble` family unless the ledger names the addition. *Source:* a theme that is passed around and recoloured: piano, glockenspiel, whistle, violin, the full group [R S1] (brief.md "The shared core" 2; form.md "The idiom").
- **parts.chamber_score.R6** [judge] Doublings are declared and sparing: each doubling of the theme names its instrument, its octave and what it supplies (attack and air, sustain, articulation); outside the swell the theme has at most one doubling colour at a time. *Source:* doubling as layering [R S19] ("Orchestration is the mix: layer roles" below; the pairings hand-tuned).
- **parts.chamber_score.R7** [guide] Fix balance by orchestration: thin the 150-400 Hz doublings, move one up an octave, let a string line or the room carry some air. Carving each instrument its own frequency slot "breaks up the natural blend of sections". *Source:* [R S19].
- **parts.chamber_score.R8** [guide] Check which instrument owns a band before anyone equalises it: a glockenspiel-plus-piano texture has nothing at 4 kHz; the fix is casting (a guitar's nail, pizzicato, bow air). *Source:* a past track's lesson [R M5].
- **parts.chamber_score.R9** [guide] The whimsical colours carry the theme and its losses: nothing is cute for its own sake, and the colours go quiet when the memory hurts. *Source:* what separates the target from the twee ad [R S8] (brief.md "Nearest wrong feelings").
- **parts.chamber_score.R10** [guide] The swell is the one place where all three string layers double; a horn or a cymbal swell may join it now that the engine has them. *Source:* [R S1, S19] ("Layer roles" below); [I] for the horn (the pool has one).
- **parts.chamber_score.R11** [guide] In model (b), layers join and leave every 8 bars over the ostinato; one pad-like source at a time. *Source:* [R S3, S4] (form.md; "Layer roles" below).

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R1 (`parts.range`) | the role's range in the pool (Palette runs later) | [README.md](README.md) open issue 3 |
| parts.general.R6 (`clarity.lowmid_crowd`, `clarity.role_empty`) | 4; core roles `keys` or `lead` or `bells`, and `strings` or `low-strings` or `acoustic` | eqmaps.json `chamberscore` |
| parts.general.R9 (`parts.parallels`) | on, warn (R3) | [I] |
| parts.general.R8 (`parts.vocal_window`) | default (`vocal_ready` only) | shared |

## Instruments and roles

The reference cue's orchestra (acoustic, mostly symphonic instruments, no electronic sounds) [R S1]: **piano** (staccato accents on beats 2 and 3 in the happy passages; alone and soft in the sad ones); **strings** (legato, pizzicato and spiccato; organic legato textures); **muted trumpet** (harmon mute) carrying the first statement; **vibraphone and glockenspiel** for the dream of a child; **clarinet** (the stagnant sad tone, rising intervals of hope); **flute** (a rising motif opening a section); **harp** (light glissandi); **acoustic guitar** (strumming in the later chapters); **double bass and brushes** (the swing-waltz opening).

Other colours of the idiom [R S22]: accordion, harpsichord, banjo, bass guitar and vibraphone in one European score; ukulele, cuatro, mandolin, harmonium, viola and clarinet in the indie-folk strand, which values the immediacy of folk music and randomness, spontaneity, surprise; a **felted, close-miked upright** in the neo-classical piano (felt first to dampen the sound for night-time playing, then kept for its sound; microphones deep inside the piano; the scrapes and creaks of the instrument and the floor, and the player's breathing, left on the record).

Roles in short: the piano holds the harmony and is the narrator; a struck or blown lead (glockenspiel, celesta, vibraphone, whistle, clarinet) is the child's voice of the theme; pizzicato and guitar are the running feet; strings are time passing and the swell; a bass (pizzicato double bass) only where the waltz needs a floor.

## Orchestration is the mix: layer roles

An orchestral sound is made of doublings (one line on two timbres in unison or at the octave) and of register spacing, and the orchestral mixing sources say plainly that pop habits harm it: carving each instrument its own frequency slot "breaks up the natural blend of sections"; EQ should be gentle and broad, subtle tonal shaping, not frequency surgery; fix balance with dynamics and voicing first; keep the dynamic contrast. Strings work as three layers, highs (violins), mids (violas), lows (celli and basses), with parts spaced by fifths and octaves rather than packed closely [R S19].

| Part | Layers and their jobs | Source |
|---|---|---|
| **Theme** | the narrator instrument (piano, or a whimsical lead) plus one doubling colour: glockenspiel or celesta an octave or two above for the attack and the air; a violin or whistle in unison for sustain; pizzicato under a legato line for articulation | [R S1]; the pairings hand-tuned, standard orchestration practice (craft) |
| **Harmony** | piano left hand and guitar for the pulse; violas and second violins as the sustained middle; one pad-like source at a time | [R S1, S19] |
| **Bass** | celli (pizzicato or bowed), the piano's bottom octave, the contrabass section or the pool's `contrabass` where the waltz needs a floor | the pool ([palette.md](palette.md)) |
| **The swell** | all three string layers at once, the one place where everything doubles; a horn or a cymbal swell may join | [R S1, S19] |
| **Space** | the piano near, the strings behind it in a hall: two depths | [R S18] ([mix.md](mix.md)) |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.kit_absent` (new) | kit drum instruments in the layers; a percussion accent pattern on beats 2 and 4 | none; error | [R S1, M2] | R1 |
| `clarity.lowmid_crowd` | shared | more than 4; warn | shared | R2 |
| `clarity.masked_share`, `clarity.role_empty` | shared | 90%; core roles above | shared; eqmaps.json | R2 |
| `parts.voice_motion` | shared | 2.5 semitones; warn | hand-tuned | R3 |
| `parts.parallels` | shared | on; warn | traditional rule; [I] for this idiom | R3 |
| `bass.follows_chart` | shared | 80%; warn | hand-tuned | R4 |
