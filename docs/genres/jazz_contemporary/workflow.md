# Contemporary jazz: workflow

The step order for `jazz_contemporary` (small-group jazz composition since about 2000: odd and layered meters, ostinati, straight eighths, written rhythm-section parts), written 2026-11-30. **This genre has no row in [V2.md](../../V2.md) 2.2**: it was split off in V2 2.3 on the basis of [producer-workflow.md](../../v2/producer-workflow.md) section 8 ("composition-first ... ostinati written for piano and bass; meter is designed, not inherited from a 32-bar form"). The row below is drafted here from sources and is a proposal until a session has run it. Evidence labels as in [docs/steps/README.md](../../steps/README.md). The manifest (`engine/genres/jazz_contemporary/workflow.json`) is written later from this file.

**Family:** composition-first, a mix of the score model (the piece is written, including the rhythm section's figures) and the loop-first model (the piece grows from a rhythmic cell). Improvisation happens inside the composition, over its cycles.

## Order

**B → (P) → [G+H] ⇄ M → F → A → X → Mix → Holistic → Master.** Detail is skipped.

| # | Step | What it does here | Weight |
|---|---|---|---|
| 1 | Brief | the feeling, the strand (acoustic or groove), the ensemble, the meter idea and the feel (straight, swing, mixed) | normal |
| 2 | Palette | casting a trio to a sextet; in the `groove` strand the electric and electronic colours | **light** |
| 3a | **Groove + Harmony (one merged step, id `cycle`)** | **the first musical step.** The meter and its grouping, the ostinato (bass, and the kick with it), the drum layer against it, and the chord cycle that sits on it. Locks tempo and key | **main** |
| 3b | Melody | the theme over the cycle. May run before 3a when the piece starts from a tune (`⇄`) | normal |
| 4 | Form | the sections and their cycles, the solo sections (over a vamp, the theme's form or separate changes), the dynamic arc | normal |
| 5 | Parts | the piano's two hands against the bass, unisons, comping figures, pads and second lines | normal |
| 6 | Performance | the theme's phrasing, **the solos** (created here), the written unisons played together | normal |
| 7-9 | Mix, Holistic, Master | as shared, with the genre's configs | |

## The drafted row, with evidence

`B → (P) → [G+H] ⇄ M → F → A → X`, skipped `D`, loop-backs `M ↔ [G+H]`, `F → [G+H]`, `X → F`, `Mix → A`.

| Part of the row | Verdict | Evidence |
|---|---|---|
| The rhythmic design is composed, not left to the players | **sourced** | A study built on interviews with 15 professional jazz musicians concludes that "the techniques previously employed by soloists have now become part of compositional structures"; its examples are written ostinati (one of 40 eighth notes, grouped 6+7+5+4+6+7+5), a piece in 5/4 whose melody groups 2+3+2+3 over a timeline of 1+2+2+2, a piece on 5/8 with an A section grouped 7+7+7+4 [V: Orco, "Meter in Contemporary Jazz. A Practitioner-Based Approach", *Revue musicale OICRM* 2025]. Asymmetrical meter, ostinati and cycles are "a crucial component of [the] compositional language" of one of the idiom's central composers, across thirteen albums [V: Schumann, "Asymmetrical Meter, Ostinati, and Cycles in the Music of Tigran Hamasyan", *Music Theory Online*] |
| Groove and Harmony as one step | **[I], from sourced facts** | The analyses read these pieces in layers: "Layer 1" is the asymmetrical ostinato, whose bar lengths are set by the harmonic and melodic content; "Layer 2" is usually a symmetrical layer, most often a 2/4 or 4/4 backbeat in the drum set [V: Schumann 2.8]. The pitch content of the ostinato is the harmony; its rhythm is the groove. Separating them would have one agent write a chord chart for a meter another agent has not designed. V2 2.1 allows any merge in a genre's row; the Latin pop row has the same `[G+H]` merge for the same reason (a rhythm cell with roots) |
| The bass in Groove | **sourced for the fact, [I] for the layer** | "ostinati written for piano and bass" [R: producer-workflow.md 8, from Orco]; in one analysed piece the kick drum plays with the asymmetrical layer while cymbals and snare carry the backbeat [V: Schumann 5.1]. Bass and kick form one unit with the cell: V2 2.1's test for putting the bass in Groove |
| `⇄` Melody | **sourced that both occur** | pieces are analysed as growing from the ostinato [V: Schumann], and the same literature has melody-led pieces whose grouping crosses the timeline ("Pendulum") [V: Orco]. Bands also start from loops made on a computer and then play them [V, search result text only: Relix, "Swing Time: GoGo Penguin"]. No source ranks the two starts |
| Form after the cycle and the theme | **[I]** | the sections are defined by their cycles (a cycle may be "phrasal", "structural" or "developmental", returning later reduced: 5 to 4, 7 to 5) [V: Schumann 2.5-2.7]; they cannot be laid out before the cycles exist |
| Parts after Form | **[I], from the loop-first and score models** | producer-workflow.md 2.2, 2.3 [R] |
| Solos are created in Performance, over the composition's cycles | **sourced in general, thin here** | improvisation is composing and performing at once [B: Berliner, via producer-workflow.md 6]. The two analyses read do not describe where the solos fall or over what (Schumann names improvisation as future research). Musicians practise by superimposing groupings over forms [V: Orco] |
| Palette light | **[I]** | the core is an acoustic trio or quartet; the `groove` strand adds electric piano, electric bass and pads, but as colours on the same writing |
| Detail skipped | **kept from the swing combo row, [I]** | fills are the drummer's playing, builds are the form and the parts. One band of the reference list avoids synths and post-production altogether [V, search result text only: Electronic Sound]. A `groove`-strand brief that asks for produced transitions is an open issue (README) |

**What differs from the swing combo's row** (`B → (P) → H → M → F → G → A → X`): Groove moves from after Form to the front and merges with Harmony; the bass moves from Parts to Groove; Melody may start; the loop-backs differ. This is a different order of work, which is V2 2.3's first test for a genre of its own.

## Merges, skips, loop-backs

- **Merge:** `cycle` = `[groove, harmony]` (a custom merge: V2 2.1). It has no shared merge doc. The merged agent reads both shared step docs and both genre configs; what the merge adds is stated in [groove.md](groove.md) (R1-R3, R8).
- **Either order:** `cycle` and `melody`. Whichever runs first locks tempo and key.
- **Skip:** Detail ([detail.md](detail.md)).
- **Light:** Palette.
- **Loop-backs:**
  - `M ↔ cycle`: the theme wants a different grouping, or the cell has to change to let the theme breathe [V: Orco, a melody grouping against its timeline; the loop-back itself is I].
  - `F → cycle`: a new section needs its own cycle, a reduced return of the first one, or a metric modulation that Groove has to write [V: Schumann 2.7; Orco on two kinds of metric modulation].
  - `X → F`: a solo over a vamp needs more or fewer bars than the form gave it [I].
  - `Mix → A`: masking is fixed by re-registering a part (the commonest loop-back in practice: producer-workflow.md 4) [R]. Likely here because the piano's left hand and the bass share a register.

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody**, when the tune is given: never changed for another step.
2. **The cycle (Groove + Harmony).** The rhythmic design is the composition; a part, a solo or a mix concern adapts to it.
3. **Melody** (an original theme).
4. **Form.**
5. **Parts.**
6. **Performance.**
7. **Mix**, then **Master** (V2 7.3: in jazz, melody and lead beat mix concerns).

Rank 1 rests on LESSONS.md 021 [R], rank 7 on V2. The rest is [I] from the sources' emphasis on the rhythmic design; no session has run this workflow.

## Where the bass lives

**Groove.** The bass line is part of the cell: the ostinato, written with the kick as one unit and with the chord cycle in the same step. In swing sections of a piece (they occur) the bass still belongs to this layer and walks from the chart ([groove.md](groove.md) R7). Parts may double the bass (the piano's left hand, a baritone voice) but does not rewrite it.

## Lead modes (V2 section 9)

| Mode | What changes |
|---|---|
| `instrument` (default) | piano, saxophone, trumpet, guitar or vibraphone carries the theme |
| `vocal_ready` | no lead; the cycle, the parts and the form stay; `exports/guide_melody.mid` carries the theme; the vocal window is kept open; odd groupings are kept singable ([melody.md](melody.md)) |
| `voice` (experimental, only when the prompt asks) | the voice replaces the instrument lead on the theme (words or wordless); instruments answer between phrases. [reference.md](reference.md) "Voice mode" and [docs/voice/](../../voice/) apply |

## Model notes

- Creative model: the track's default (Opus unless the owner names another); reviewer Sonnet; resolver Opus or Fable (V2 section 10). No per-step exception.
- The merged `cycle` step carries the most craft and the checks most likely to fail first (grouping, alignment of cycles).
- **Bar counting is the main practical risk.** An engine pattern bar is always four beats; 5/4, 7/8 and layered cycles are written on step grids across those bars [R: reference.md "Engine mapping"]. Every step counts in the piece's own bars and pulses and states both in its ledger block.

## Sources

- [V] Orco, A., "Meter in Contemporary Jazz. A Practitioner-Based Approach", *Revue musicale OICRM* (2025): https://revuemusicaleoicrm.org/rmo-vol12-n1/meter-contemporary-jazz/
- [V] Schumann, S., "Asymmetrical Meter, Ostinati, and Cycles in the Music of Tigran Hamasyan", *Music Theory Online*: https://mtosmt.org/ojs/index.php/mto/article/view/688/152
- [V, search result text only, pages not opened] Relix, "Swing Time: GoGo Penguin": https://relix.com/features/detail/swing-time-gogo-penguin ; Electronic Sound, a review of the same band: https://www.electronicsound.co.uk/?p=11375
- [B] Berliner, *Thinking in Jazz* (1994). Not re-opened.
- [R] docs/v2/producer-workflow.md 2.2, 2.3, 4, 6, 8; docs/V2.md 2.1-2.3, 7.3, 9; docs/LESSONS.md (021); [reference.md](reference.md).
