# Transylvanian string band: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). **A light step: casting the band.** The pool: `engine/genres/transylvania_strings/pool.json`; the librarian's ranking: [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3.

## The band

"The most common band" consists "of a fiddle, a three-stringed kontra with flat bridge, and a bass (without cimbalom/ţambal)" [V: Szalay 2021]; the players are a prímás on the violin, a kontrás and a bass player (bőgő) [V: Kotansky]. There is no percussion: the gardon, "the only percussion instrument known in Hungarian folk music", belongs to Csík, Gyergyó and Gyimes, and the bass itself "is used as a percussion instrument: it is beaten with the bow or a stick, or it is plucked" [V: Szalay 2021].

| Role | Instrument | What it is | Cast today |
|---|---|---|---|
| `lead` | violin (hegedű, vioară): the prímás, primaş | carries every tune; often sounds "a neighboring open string beside the melody string" [V: Szalay 2021] | own `violin` (the only instrument here with slides, ornaments and double stops) |
| `lead` (second, optional) | a second violin | plays the tune with the first, in unison or at the octave; "melody-playing instruments mainly follow the melodic rhythm" [V: Szalay 2021] | own `violin`, a second track |
| `comp` | **kontra** (contră, braci; "three-string viola") | a viola, less often a violin, with a bridge cut flat so "all three strings sound together"; tuned g-d1-a (the a is a G string raised a tone, so the whole compass of its chords is g-a1, "only a ninth", which gives "the dense sound") [V: Árendás 2018 ch. 2.3, my translation; Wikipedia, "Kontra"]. It plays chords only | **gap.** A declared stand-in: `strings` (pool role `comp`), short bowed chords inside g-a1. The solo `viola` plays one line and two-note stops, not triads |
| `comp` (second, optional) | a second kontra | the Inner Mezőség (Magyarszovát, Magyarpalatka) "usually" has two [V: Pávai 1993 p. 94, my translation] | as above |
| `bass` | bowed bass (bőgő, gordună, contrabas) | in the old style two or three home-made gut strings and a short, thick bow; a standard four-string bass where the band follows the town [V: Szalay 2021]. Bowed in every dance; plucked "mainly ... to highlight the tempo of fast pair dances" | **gap.** A declared stand-in: own `cello` played low (bowed); `upright` only for a plucked passage. Third-party candidates the librarian ranks for a bowed double bass (`meatbass` arco, `vsco2ce` contrabass) are not in the bank yet |
| (colour, by region) | cimbalom | chordal in Bonchida and Szatmár, melodic elsewhere in the Mezőség; "essential" only in the Maros country's turning dances [V: Szalay 2021] | own `cimbalom`; cast only where the brief names such a village |
| wordless voice | dancers' whoops and calls | an instrument (`vox: "instrument"`), never the lead | by the engine's voice-as-instrument route ([workflow.md](workflow.md) "Lead modes") |

**Nearest wrong sounds:** a drum or a tapped pulse; a guitar, cobza or accordion afterbeat; a plucked jazz bass through a whole dance; a section of orchestral strings playing the kontra's chords wide and sustained; a concert violin's continuous vibrato [I for the last; the others: V: Szalay 2021; R: reference.md "Carried from the Romanian research"].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R2, `palette.roles_declared` | forbidden roles: `kick`, `snare`, `clap`, `hats`, `cymbals`, `perc`, `808`, `sub`, `guitar`, `acoustic` | the band has no percussion and no plucked chord instrument [V: Szalay 2021] |
| palette.general.R5, sub line | 150 Hz (shared); the bass is the only low-end role | shared |
| palette.general.R1 | the kontra and the bass are stand-ins from the pool, declared (R2 below) | [pool.json] |

## Shared rules, overridden

- palette.general.R4: off. Reason: the genre has no stacks; every instrument is one player. `clarity.stack_overlap` is `"off"`.

## Rules

- **palette.transylvania_strings.R1** [tool] The band is a string band: one or two lead violins, one or two kontras, exactly one bass, no drum track, and three to six instruments in all (a cimbalom or a second violin counted, wordless voices not). *Check:* `palette.string_band`. *Source:* [V: Szalay 2021; Pávai 1993 p. 94]; the upper bound of six is hand-tuned.
- **palette.transylvania_strings.R2** [judge] Every stand-in is declared: the ledger says which instrument plays the kontra and which the bass, that each is a stand-in, and what it lacks. A second kontra or a cimbalom is cast only where the brief's village has one, and the ledger says so. *Source:* the gaps above; [V: Pávai 1993 p. 94; Szalay 2021].
- **palette.transylvania_strings.R3** [guide] Three players, each whole: put the body into the sources (the kontra's dense middle, the bass's attack) and not into added layers. *Source:* [R: docs/genres/joc_tiganesc/parts.md (session 010)]; [I] for this band.
- **palette.transylvania_strings.R4** [guide] Choose the key with the kontra in view: on three strings a D major chord sounds only as a six-four, G major in root position or as a sixth chord; chords lie in first or second position. *Source:* [V: Árendás 2018 ch. 2.3, after Halmos 1982].
- **palette.transylvania_strings.R5** [guide] The bass is short and percussive in the dances: a bowed attack more than a sustained tone. The old instrument has two or three strings and often uses only one. *Source:* [V: Szalay 2021].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the ensemble, the forbidden roles, the declaration of stand-ins. Free: the sound of each player (bow pressure, brightness, the room), a second violin or kontra inside the bounds.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.string_band` (new) | leads 1-2, kontras 1-2, one bass, no drum, 3-6 instruments; wordless voices not counted | error | Szalay 2021; Pávai 1993; 6 hand-tuned | R1 |
| `palette.roles_declared` | forbidden roles (drums, sub, guitar) | error | Szalay 2021 | palette.general.R2 |
| `palette.in_pool` | every instrument in the pool | error | shared | palette.general.R1 |
| `clarity.stack_overlap` | | off | no stacks | palette.general.R4 |
| `clarity.role_empty`, `clarity.low_end_owner`, `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared | shared | palette.general |

## Sources

[reference.md](reference.md) "Sources".
