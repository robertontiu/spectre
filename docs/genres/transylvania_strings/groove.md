# Transylvanian string band: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). **Runs merged with Parts, as one agent** ([workflow.md](workflow.md) "The merged step"): read [parts.md](parts.md) with this file. There is no drum. The groove of this music is the **kontra rhythm**: "the joint rhythm of the kontra's and the bass's playing", which "determines above all the rhythmic possibilities of the dance" (Martin 1965, as given in [V: Árendás 2018 ch. 3.1], my translation). This layer holds the feel of the two accompanying players (placement, accents, the limp); the notes they play are in Parts.

## The three rhythms

One pattern bar = four quarters = 16 steps; a bow stroke of the kontra carries two pulses ("dűvő") except where said.

| `rhythm` | Kontra | Bass | Steps (kontra / bass) |
|---|---|---|---|
| `slow_duvo` | four quarter pulses a bar, "two to a bow stroke" | quarters; more often each on its own stroke | `x...x...x...x...` / the same |
| `limping_duvo` | four pulses a bar, every other one lengthened (2-3-2-3 or 4-5-4-5); each pulse on its own stroke, "rarely two" | each pulse on its own stroke | on a ten-step grid `x.x..x.x..` / the same |
| `fast_duvo` | eighths, "two eighths to a bow stroke"; for the men's dances choppy, "every second pulse usually accented staccato"; for the turning couple dances "more continuous", "softer, rocking" | slow men's dances: quarters only. Fast men's dances: eighths too, "each on its own stroke" (quarters in the northern Mezőség) | `x.x.x.x.x.x.x.x.` / `x...x...x...x...` or the same |
| `esztam` | the off-beat eighths; in the Mezőség a "long esztam": the off-beat tied over the next beat, "a chain of syncopations", turning short at cadences | "the eighth notes on the beats" | `..x...x...x...x.` / `x...x...x...x...` |

Sources: [V: Pávai 1993 pp. 87-95; Szalay 2021]. Further facts the step uses:
- **The limp is not a metre of ten.** "The essence of this rhythm is not the given ratio but the short-long-short-long order of the four pulses"; "it is not fortunate to speak of a 10/8 or 18/16 bar here" [V: Pávai 1993 p. 88, my translation]. The engine writes it as one: a section `metre` of `2+3+2+3/8` over one pattern bar ([form.md](form.md)), or a chord rhythm string of ten characters. The players "intend to alternate the short and long pulses in the same ratio", and do not always manage [V: Pávai 1993 p. 88]. The Romanian slow dances limp otherwise: short-short-long-long or short-long-long-long.
- **Two kontras** (Inner Mezőség): "one plays staccato fast dűvő, the other ... long esztam"; "if only one kontra is present, it always plays fast dűvő, but with the bass the result is esztam all the same". In the sűrű csárdás "both kontras play long esztam" [V: Pávai 1993 p. 94, my translation].
- **The slow dance shaken up:** when the Mezőség slow dance speeds into the next, "the choppy kontra accompaniment becomes continuous" [V: Árendás 2018 ch. 8].
- **One player, one stroke.** A kontrás accents every dance "with the same bowing technique", whatever its tempo; the Szék kontrás gave "the accent with the same quick jerk of the bow in every Szék dance" [V: Árendás 2018 ch. 3.2, my translation].
- **A listening tune** (`rubato`): "the bow moves continuously down and back, from its tip to its end", faster toward a cadence [V: Árendás 2018 ch. 3.2, my translation].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1, `groove.feel_declared` | the rhythm tracks are the kontra and the bass; each declares straight time (`swing` 0.5), a placement and humanizing | no drum [V: Szalay 2021] |
| groove.general.R2, `groove.microtiming_range` | SD at most 15 ms, max 40 ms (shared) | shared; unmeasured for this band |
| groove.general.R4, `groove.velocity_levels` | at least 2 levels per busy voice; the ghost range is not used | a bow carries two pulses, one of them accented [V: Pávai 1993 p. 91]; 2 is hand-tuned |
| groove.general.R10, `loops.run_bars` | as shared; sameness of the accompaniment inside a dance is in style, variation comes at cadences | [V: Pávai 1993 p. 94] |
| groove.general.R12 | the hierarchy: the bass states the beat, the kontra the pulse or the off-beat | the table above |
| groove.general.R13 | there are no fills; a "cut-off" (levágás) that copies the dancers' stamps and claps belongs to the men's dances and sits at a tune's cadence | [V: Pávai 1993 p. 91] |

## Shared rules, overridden

- groove.general.R5: off. Reason: `groove.syncopation_index` measures a combined drum pattern, and the band has no drum; the rhythm of the accompaniment is fixed by the dance and checked by groove.transylvania_strings.R1. `groove.syncopation_index` is `"off"`.
- groove.general.R8: off. Reason: the bass is in Parts and there is no kick. `clarity.masked_share` is `"off"` at this step and runs under Parts.
- groove.general.R9: off. Reason: as above; parts.general.R4 applies instead.
- groove.general.R11: off. Reason: Melody is the first musical step and holds the tempo and key lock.

## Rules

- **groove.transylvania_strings.R1** [tool] In every dance the accompaniment plays the dance's kontra rhythm: in at least 80% of the bars in which the kontra plays, its onsets (and for esztam the bass's) fit the pattern of the section's declared `rhythm`. Esztam is met either by a kontra on the off-beats or by one kontra in fast dűvő over a bass that plays the beats only. A section with no declared dance or rhythm fails; `rubato` sections are exempt. A limping dance written with even pulses passes with a warning. *Check:* `groove.kontra_rhythm`. *Source:* [V: Pávai 1993 pp. 87-95]; the 80% (room for cadence bars) is hand-tuned.
- **groove.transylvania_strings.R2** [judge] The bow is declared and audible in the writing: for each dance the ledger says how many pulses the kontra takes to a stroke and which pulse carries the accent, and the kontra's velocities show that accent pattern in most bars. A kontra with one velocity throughout fails. *Source:* [V: Pávai 1993 pp. 90-91; Árendás 2018 ch. 3.2].
- **groove.transylvania_strings.R3** [guide] The pulse is the attack of two bows. Put the life in the stroke: a quick start, a short note, a little air before the next one in the men's dances; a rocking, joined stroke for the turning dances. *Source:* [V: Pávai 1993 pp. 91-92; Árendás 2018 ch. 3.2].
- **groove.transylvania_strings.R4** [guide] Keep the limp alive and a little irregular; it evens out as the dance speeds up. Do not quantise it into a clean 5/8. *Source:* [V: Pávai 1993 pp. 88-90].
- **groove.transylvania_strings.R5** [guide] Never add a drum, a stamp loop or a click to "help" the pulse. If the dance does not move, the fault is in the bow accents or the bass's attack. *Source:* [V: Szalay 2021]; [I].
- **groove.transylvania_strings.R6** [guide] Under a fiddle passage on the G string, shorten the kontra (short esztam): the long stroke covers the weaker low string. *Source:* [V: Pávai 1993 p. 94].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the rhythm of each dance (by the dance), straight time, the declared bow. Free: the accent depth, the placement, the cadence variants, how choppy or joined the stroke is.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.kontra_rhythm` (new) | share of a dance's bars in which the kontra (with the bass) plays the declared rhythm; an even "limp" (warn) | at least 80%; error and warn | Pávai 1993; share hand-tuned | R1 |
| `groove.velocity_levels` | velocity levels per busy voice | at least 2; warn | hand-tuned | groove.general.R4 |
| `groove.syncopation_index` | | off | no drum pattern | groove.general.R5 |
| `clarity.masked_share`, `bass.follows_chart`, `ledger.tempo_key_lock` (at this step) | | off | the bass is in Parts; Melody holds the lock | groove.general.R8, R9, R11 |
| `groove.feel_declared`, `groove.microtiming_range`, `groove.humanize_structure`, `groove.roll_rate`, `loops.run_bars`, `ring.tone` | as shared | shared | shared | groove.general |

## Sources

[reference.md](reference.md) "Sources".
