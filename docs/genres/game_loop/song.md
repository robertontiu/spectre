# game_loop: Song (genre config for the merged step)

Adds to [docs/steps/song.md](../../steps/song.md). The merged step reads this file, [harmony.md](harmony.md) and [melody.md](melody.md), and the three shared docs. Source ids resolve in [README.md](README.md). It is the first musical step, so it locks tempo, key and metre. It is short here: a modal chart that circles and one motif. The ostinato figure is Parts.

## Rules

- **song.game_loop.R1** [judge] The ledger names the family's shared material in three items: the tonic and mode, the tempo, and the motif's head (its first one or two bars, as notes), and states the motif's head in a form of at most 8 notes. *Source:* other cues join on a bar line in the same key and quote the same material; a stinger must fit the key and the beat [V S7]; a short figure survives quotation [I]. This makes shared song.general.R4 specific; it adds no second hook.
- **song.game_loop.R2** [guide] One of the two is the simple one, and here both are: the chart circles on a few chords and the motif is a handful of notes. The interest is in how they return, not in how much there is. *Source:* shared song.general.R7; recurring motifs "very subtle, very low-keyed" [V S6].
- **song.game_loop.R3** [guide] Write the motif so it still reads when a stinger plays only its head, and when the fight cue plays it over a darker mode on the same tonic. *Source:* README "Adaptive music" [I].

## Rule room

The values of the steps it merges: Harmony and Melody, as stated in [harmony.md](harmony.md) and [melody.md](melody.md).

## Shared rules, overridden

- song.general.R3: applies only where the chart declares a contrast form; a loop with one chart form skips it. Reason: the genre may run on a single section form with its contrast made by layers (Form), and the check then has nothing to compare.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| (all `harmony.*` and `melody.*` checks) | as configured in harmony.md and melody.md | | | shared R1 |
| `scope.layer_ownership` | configured: `harmony` and `melody` | error | V2 2.1 | shared R2 |
| `ledger.tempo_key_lock` | tempo and key locked in this step's block | error | V2 2.1 | harmony.general.R7 |
