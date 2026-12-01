# Pop rock: Holistic pass (genre config)

Nothing replaces or switches off the shared doc: [docs/steps/holistic.md](../../steps/holistic.md) applies whole.

## Rules

- **holistic.pop_rock.R1** [tool] After the pass the chorus still lifts and the backbeat holds: `form.energy_curve` (chorus over verse), `song.section_contrast` and `groove.backbeat_share` pass as before. *Checks:* those three, inside `holistic.no_regression`. *Source:* [R: reference.md C "The shared core"]; V2 7.1.
- **holistic.pop_rock.R2** [guide] The usual connected fix is the low end across three layers: the kick's tune (palette), the bass's register in the verses (parts), the kick's head level (mix). Tune first. *Source:* [R: LESSONS.md "Fix low end by tuning, not EQ (008)"].
- **holistic.pop_rock.R3** [guide] Gated loudness misreads a one-hit-plus-tail section (a coda, a ring-out): check those second by second before acting on a contour figure. *Source:* [R: LESSONS.md remix pass (009's coda)].

## Rule room

**Fixed 100% on scope**, as shared.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `holistic.no_regression` | includes the three checks named in R1 | error | V2 7.1 | R1 |
| all other `holistic.*` checks | as shared | shared | shared | holistic.general |
