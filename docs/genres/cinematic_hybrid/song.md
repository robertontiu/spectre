# Cinematic hybrid: Song (genre config for the merged step)

Adds to [docs/steps/song.md](../../steps/song.md). The merged step reads this file, [harmony.md](harmony.md) and [melody.md](melody.md), and the three shared docs. It is short here: a theme and a chord plan per act. It is the first musical step, so it locks tempo and key. The ostinato figure and every accompaniment are Parts.

## Rules

- **song.cinematic_hybrid.R1** [judge] The hook is the theme's head, and the chart's largest arrival is placed with the theme's full statement: the ledger names the head (its first one or two bars) and the bar where the whole theme is meant to be stated at full scale, and the chart's marked climax arrival ([harmony.md](harmony.md) R2) is at that statement's start or at its last phrase. *Source:* the theme at full scale in the climax [R: reference.md "The shared core" 1, 2]; a lift placed for the last phrase of the full statement [R: case-ode-relay.md, the arc]. This makes shared song.general.R4 specific; it adds no new requirement beyond naming the head.
- **song.cinematic_hybrid.R2** [guide] Write the theme so it survives every size: test it alone, then over the bare chart. If it needs the orchestra to be recognised, it is not the theme yet. *Source:* [R: reference.md "Configuration", Role]; [I].
- **song.cinematic_hybrid.R3** [guide] One of the two is the simple one, and here it is the harmony. *Source:* shared song.general.R7; [R: harmony.md].

## Rule room

The values of the steps it merges: Harmony and Melody, as stated in [harmony.md](harmony.md) and [melody.md](melody.md).

## Shared rules, overridden

- song.general.R3: off. Reason: the genre has one theme in several sizes, not contrasting verse and chorus themes; contrast between acts comes from scale (Form, Parts). In the `pop` strand it stays on (song form). Source: [R: reference.md "Strands"]. `song.section_contrast` is `"off"` except for `pop`.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| (all `harmony.*` and `melody.*` checks) | as configured in harmony.md and melody.md | | | shared R1 |
| `scope.layer_ownership` | configured: `harmony` and `melody` | error | V2 2.1 | shared R2 |
| `song.section_contrast` | shared | off (on in `pop`) | [R] | shared R3 |
