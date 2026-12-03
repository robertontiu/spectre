# jazz_swing_combo: workflow

The v2 pilot. The order of work for a swing small-combo track, verified against sources and against sessions 021-027. Machine form: `engine/genres/jazz_swing_combo/workflow.json` (written by the engineering pass; this file is its reasoning). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this session, [B] book cited from prior knowledge, [R] in this repository, [I] inference, hand-tuned.

## The row

Codes: B Brief, P Palette, H Harmony, M Melody, F Form, G Groove, A Parts, X Performance, D Detail.

| | |
|---|---|
| **Order** | B → (P) → H → M → F → G → A → X → Mix → Holistic → Master |
| **Light** | Palette (casting the band; the pool decides most of it) |
| **Merged** | none |
| **Skipped** | Detail (its v1 content is redistributed: [detail.md](detail.md)) |
| **Loop-backs (V2 2.2)** | X ↔ A (comping answers the solo); M → H (reharmonisation) |
| **Loop-backs added here** | Mix → A or X (a balance problem that is a played dynamic); Master → Mix (one peak the limiter has to take) |
| **Bass** | Parts (a walking or two-feel line, written from the changes) |
| **First musical step** | Harmony: it locks tempo and key |
| **Family** | oral tradition plus head arrangement (producer-workflow.md 2.5) |

**Verdict on the V2 row: confirmed, order unchanged.** Two loop-backs are added and one scheduling problem is flagged (below).

## Evidence for each position

| Position | Why it is here | Evidence |
|---|---|---|
| B first | the feeling and the frame come first in every workflow family | producer-workflow.md 4 [R] |
| (P) second, light | a combo's instruments are conventional; choosing them is casting, not sound design. The brief already names the ensemble | producer-workflow.md 3 ("in acoustic genres it collapses into instrumentation") [R]; the v1 jazz brief census: four instruments, no overdubs [R] |
| H before M | an original head is written on changes (the contrafact tradition: a new head on existing changes); a standard arrives with its changes. The **chorus form** (12, 16 or 32 bars) belongs to the changes | producer-workflow.md 6 [R, B: Berliner 1994]; "When soloing, a performer ... creates a new melodic line to fit a song's chord progression" [V: Wikipedia "Jazz improvisation"] |
| M after H, before F | the head is the composed line; the roadmap is built from whole choruses of it | Berliner via the v1 jazz brief "Form and arrangement" [R] |
| F before G and A | a head arrangement is an agreed roadmap, not a score: "a memorized (unwritten) arrangement", "worked out by the players themselves" [V: Wikipedia "Head arrangement"]. What changes per chorus (brushes or sticks, two-feel or walking, who leads) is decided as the roadmap, and the rhythm section then plays it | the v1 jazz brief "Form and arrangement": "something changes every chorus" [R] |
| G before A | the ride and the hi-hat are the time every other player places against (the bass within about 2 ms of the ride) | Hofmann et al. 2017 via the v1 jazz brief [R] |
| A before X | "when one instrumentalist ... is doing a solo, the other ensemble members play accompaniment parts"; in small groups the rhythm section improvises them ("comping") [V: Wikipedia "Jazz improvisation"]. For step agents the time-keeping parts are written first, then the lead plays over them | the order is the research's inference: real players do all three at once (producer-workflow.md 9, point 2) [I] |
| X creates the solos | improvising is composing and performing at once; the solo's notes do not belong to Melody | Berliner [B]; V2 2.1 [R] |
| D skipped | fills and set-ups are the drummer's playing; endings belong to the roadmap; there are no risers | producer-workflow.md 6 [R, I] |
| Mix, Master | one room, dynamics kept | the v1 jazz brief "Mixing", "Mastering per strand" [R] |

**What sessions 022-027 add (v1 runs of this strand) [R]:**
- The v1 DETAIL stage spent its moves on fills, ensemble kicks, the break's approach, the ending's cymbal and the ritardando (sessions 024, 026, 027). Each of those has an owner in the row above (Groove, Parts, Form, Performance), so skipping Detail loses nothing. The mapping is in [detail.md](detail.md).
- In 027 the section dynamics were "played, not mixed": note velocities, ride velocities and comping density, with level automation inside ±3 dB. When the mix found a section too quiet or too loud, the fix was a played one. That is the **Mix → A or X** loop-back.
- In 023 the limiter took 9.1 dB at one bar where five instruments landed together on a ramp, and in 027 7.2 dB on one piano hit; both were mix or performance fixes, not master settings. That is **Master → Mix**.

## Loop-backs

| From | To | When | Evidence |
|---|---|---|---|
| Performance | Parts (and back) | the solo exists, and the comping written before it does not answer it: it plays through the soloist's phrases or leaves the gaps empty | soloists "rely upon rhythm section players to improvise appropriate rhythmic feels or grooves" (Monson, via producer-workflow.md 2.5) [R] |
| Melody | Harmony | the head wants a different chord; a given tune's bar needs an approach chord or a substitute | Levine via the v1 jazz brief "Harmony" [R] |
| Mix | Parts or Performance | a section's level or density is wrong and the cause is played (velocities, comp density, a busy line) | session 027 [R]; producer-workflow.md 4 (Mix → Parts is the commonest real loop-back) [R] |
| Master | Mix | the limiter's largest gain reduction is over the limit at one place | sessions 023, 027 [R] |
| Groove | Harmony (tempo only) | the proposed tempo makes the ride pattern rush or drag; the swing ratio depends on the tempo, so a tempo change is a groove matter but Harmony holds the lock | groove.general.R20; the v1 jazz brief "The swing feel in numbers" [R, I] |

**Scheduling problem (open, for the build).** X ↔ A is not an exception in this genre; it happens on every track that has a solo. With V2 7.2's budget (4 reopenings per track, 2 per edge) one planned Parts re-run uses a quarter of it. Proposal: the manifest marks `performance → parts` as a **planned** loop-back that runs once without counting against the budget; a second one counts. Until that exists, Parts writes solo-section comping deliberately sparse ([parts.md](parts.md) R9) so that the loop-back is often not needed.

## Priority between steps (the tie-breaker, V2 7.3)

Highest first. A conflict between two steps is settled for the higher one unless a lock or a ruling says otherwise.

1. **Melody** (the head). A given tune is never bent; an original head is the track's identity.
2. **Performance** (the lead and the solos). "The voice carries the song" [R: the v1 jazz brief]; V2 7.3 names jazz: melody and lead beat mix concerns.
3. **Groove** (the time). "Get the time wrong and nothing else will save it" [R: the v1 jazz brief, opening]. The per-player swing and placement are measured values, so they outrank everything that is taste.
4. **Harmony.** Roots and functions stay on their bars; colour yields to the melody (M → H).
5. **Form.** The roadmap serves the head and the solos, not the reverse.
6. **Parts.** Comping and bass answer the lead and the form (X ↔ A resolves for X).
7. **Palette.**
8. **Mix.**
9. **Master.**

Positions 1, 2 and 8 follow V2 7.3 and the v1 jazz brief [R]. The order of 3-7 is this file's inference from the loop-backs above [I]: each loop-back's requester ranks above its target, except Mix and Master, which rank last because their requests are reports of a fault, not a claim to win.

## Variants that do not change the order

| Variant | What changes | Where |
|---|---|---|
| ballad, medium, up-tempo | tempo class; swing ratios and placements follow the tempo | [brief.md](brief.md), [groove.md](groove.md) |
| bebop / hard bop (a config, not a genre: V2 2.3) | tempo class `up`, contrafact heads, unison horn heads, longer eighth-note runs | [brief.md](brief.md), [harmony.md](harmony.md), [melody.md](melody.md), [performance.md](performance.md) |
| modal | the Harmony config: few chords, vamps, scale-based lines | [harmony.md](harmony.md) "Modal variant" |
| jazz Christmas (v1 strand C), classic 1960s (v1 strand D) | the master only | [master.md](master.md) |
| lead mode `vocal_ready` | Performance and Parts; the order stays | [README.md](README.md) "Lead modes" |

## Model notes

- Creative steps: Opus by default, swappable at prompt time (V2 section 10). Reviewer: Sonnet. Resolver: Opus or Fable.
- From the control run (prompts/control/README.md) [R]: on the same fixed brief the owner heard an improvement from Haiku to Sonnet to Opus to Fable. Sonnet stopped two stages early (mix after 3 iterations, master after 2). Haiku and Sonnet left flags open that Opus closed. Token cost rose from $1.96 to $25.38.
- The steps where the runs differed most were the ones that need many small played decisions: the solo (Performance), the comping and walking lines (Parts) and the mix. If a cheaper model is used anywhere, it should not be those three [I].
- The reviewer cannot hear: the swing, the static of the brushes and the solo's conviction were all judged by the owner's ear in 022-027. The checks named in [groove.md](groove.md), [palette.md](palette.md) and [performance.md](performance.md) are the measurable part of those three.

## Sources

- [V] Wikipedia, "Head arrangement": https://en.wikipedia.org/wiki/Head_arrangement ; "Jazz improvisation": https://en.wikipedia.org/wiki/Jazz_improvisation (opened 2026-11-30).
- [R] docs/v2/producer-workflow.md 2.5, 3-6, 8, 9; docs/V2.md 2.1-2.3, 7; the v1 jazz brief; the v1 lessons log session 021; sessions 022-027 (journals and state files); prompts/control/.
- [B] P. Berliner (1994), *Thinking in Jazz*; I. Monson (1996), *Saying Something*; M. Levine (1995), *The Jazz Theory Book*. Not re-opened.
