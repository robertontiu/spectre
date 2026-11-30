# Hip hop: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs inside the Loop merge. Evidence: [reference.md](reference.md) CRAFT 4; B "Loops"; C "Harmony and lead".

## The chart here

A loop of 1, 2, 4 or 8 bars that rarely resolves; mostly minor. The whole track usually has one chord form, sometimes a second for a bridge or switch-up.

Vocabulary [R: reference.md CRAFT 4]: m7, m9, maj7, add9, 7b9 (sevenths and ninths give "subtle sadness" or warmth without melodrama). Useful loops: i-VI (dark, cyclical); i-iv-VI-V or i-VI-III-VII (sad, cinematic); i-bII (Phrygian, menacing: drill, trap); ii9-V13-Imaj9 (soulful, resolved); i9-iv9 (lo-fi melancholy); Imaj7-iii7-vi7-IVmaj7 (tender, bright-sad). Anger: Phrygian or b5 colour [R: reference.md "Aggressive hip hop"].

## Rules

- **harmony.hiphop.R1** [tool] The main section form is 1, 2, 4 or 8 bars long and the track has at most three distinct chord forms. *Check:* `harmony.loop_form`. *Source:* [R: reference.md B; CRAFT 4]; "at most three" is hand-tuned (loop, hook variant, bridge).
- **harmony.hiphop.R2** [tool] Chords change at most twice per bar and on beats 1 or 3 (the written bar in half time). *Check:* `harmony.rhythm`. *Source:* shared default; [I] for the genre.
- **harmony.hiphop.R3** [judge] If the loop resolves to its tonic at its end, the ledger says so and why; an unresolved loop needs no reason. The loop's centre is still stated. *Source:* "A hip-hop loop rarely resolves fully; the unresolved loop is the engine" [R: reference.md CRAFT 4].
- **harmony.hiphop.R4** [guide] Colour by strand: jazz and soul chords in boom-bap and lo-fi; bare minor triads and the flat second in trap and drill; "cinematic and symphonic" minor in Atlanta-style; dreamy extended chords in pluggnb. *Source:* [R: reference.md C "Harmony and lead"].
- **harmony.hiphop.R5** [guide] A bridge or switch-up (a new chord, a key lift) for the last section is a turn in the story; use one, late. *Source:* [R: reference.md CRAFT 7].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: loop length, few forms, slow changes. Free: the chords. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R5 | phrase unit: the loop length (1, 2, 4, 8) | CRAFT 4 |
| harmony.general.R6 | allowed tensions on strong beats: 7, 9, 11 on minor chords; 7, 9, 13 on major and dominant; b9 on dominant | CRAFT 4 (the chord vocabulary); the list as a threshold is hand-tuned |

## Shared rules, overridden

- harmony.general.R9: the "last chord returns to the tonic or is named as a deliberate non-resolution" clause is replaced by harmony.hiphop.R3. Reason: non-resolution is the norm, so resolution is the thing to name. Source: CRAFT 4.
- harmony.general.R10: off for the loop form; on for a bridge. Reason: a loop has no cadence by design. Source: CRAFT 4.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.loop_form` (new) | length of the main section form; number of distinct chord forms | 1, 2, 4 or 8 bars; at most 3; warn | CRAFT; hand-tuned | R1 |
| `harmony.rhythm` | chord onsets on beats 1 or 3; changes per bar | at most 2; error and warn as shared | shared | R2 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `harmony.phrase_grid`, `melody.chord_fit`, `ledger.tempo_key_lock` | as shared | shared | shared | harmony.general |
