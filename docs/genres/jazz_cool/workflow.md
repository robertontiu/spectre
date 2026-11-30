# Cool jazz: workflow

The step order for `jazz_cool`, written 2026-11-30. **This genre has no row in [V2.md](../../V2.md) 2.2**: it was split off in V2 2.3 on the basis of [producer-workflow.md](../../v2/producer-workflow.md) section 8 ("arranged in advance; counterpoint; short improvised solos woven into written arrangements"). The row below is drafted here from sources and is a proposal until a session has run it. Evidence labels as in [docs/steps/README.md](../../steps/README.md). The manifest (`engine/genres/jazz_cool/workflow.json`) is written later from this file.

**Family:** oral tradition (the tune and its changes) **plus a written arrangement** (the score model in small). The tune may be a standard, a contrafact (a new head on existing changes) or an original; what makes the record cool jazz is what is written around it and how quietly it is played.

## Order

**B → P → H → M → F → (G) → A → X → Mix → Holistic → Master.** Detail is skipped.

| # | Step | What it does here | Weight |
|---|---|---|---|
| 1 | Brief | the feeling, the strand, the ensemble (3-9 players), which voices carry lines, whether a chordal instrument plays at all | normal |
| 2 | Palette | **casting is an arranging decision here**: which instruments pair, who can blend with whom, piano or no piano; the tone of each (light, no vibrato) | **full** (light in the swing combo) |
| 3 | Harmony | the changes and the chorus form (12, 16 or 32 bars). **The first musical step: locks tempo and key** | normal |
| 4 | Melody | the head: one lyrical line in the lead's middle register | normal |
| 5 | Form | the roadmap: arranged intro, head, short solos, a written ensemble passage or interlude, out head, a written ending | normal |
| 6 | Groove | the time feel per section: brushes or sticks, two-feel or four, the ride's ratio for the tempo | **light** |
| 7 | Parts | **the main step**: the counter-line, the paired and harmonised horn writing, backgrounds behind solos, the walking bass, sparse comping | **main** |
| 8 | Performance | the head's phrasing, **the solos** (created here), the ensemble passages played as one section | normal |
| 9-11 | Mix, Holistic, Master | as shared, with the genre's configs | |

## The drafted row, with evidence

`B → P → H → M → F → (G) → A → X`, skipped `D`, loop-backs `A → F`, `A → H`, `X → A`, `M → H`.

| Part of the row | Verdict | Evidence |
|---|---|---|
| Arrangement and composition come before improvisation | **sourced** | West Coast jazz relied more on composition and arrangement than on the individual improvised playing of other jazz styles [V: Wikipedia "West Coast jazz"]. "Cool jazz often employs formal arrangements and incorporates elements of classical music" [V: Wikipedia "Cool jazz"]. Arrangements and compositions took priority over complex improvised solos [V: Carnegie Hall, Timeline of African American Music, "Cool jazz"]. So Parts is the main step and the solos (Performance) come after it and are shorter |
| Palette is a full step, before Harmony | **sourced for the principle, [I] for the position** | The nonet's instrumentation was chosen for the arranging: by Gil Evans's account the smallest number of instruments that could produce the Thornhill sound and still express its harmonies, built around paired instruments [V: Wikipedia "Birth of the Cool"]. Dropping the piano changes what every later step must do: the pianoless quartet played "improvised contrapuntal textures free from the rigid confines of a piano-enforced chordal structure" [V: Wikipedia "Gerry Mulligan"]. The casting therefore has to exist before the chart (keys that suit the horns) and before Parts. Its place right after Brief is [I] |
| Harmony before Melody | **kept from the swing combo row** | the contrafact tradition and the standard: the changes are the given [B: Berliner 1994, via producer-workflow.md 6]. The Tristano school's heads are new lines on standard changes [B]. For a standard or a tune the user hands over, the tune arrives whole and Melody only transposes it (melody.general.R7) |
| Form before Parts | **[I], from arranging practice** | an arranger lays out the roadmap (who has the head, where the ensemble passage and the solos fall) before writing the parts of each section [B: Nestico, *The Complete Arranger*; Dobbins, *Jazz Arranging and Composing: A Linear Approach*, as cited in producer-workflow.md 3; not re-opened]. One recording keeps the plain bebop plan: "Budo" bookends its solos like a bebop head arrangement [V: "Birth of the Cool"], so the roadmap is a real decision |
| Groove light, before Parts | **sourced for "light", [I] for the position** | "moderate volume, quiet rhythm sections" [V: Columbia University Jazz Glossary, "cool jazz"]; "rhythmic restraint" [V: Carnegie Hall]. The feel is the swing combo's, measured in [reference.md](reference.md) "The swing feel in numbers"; what the step decides here is small (tools, two or four, the ratio for the tempo). It stays before Parts because written figures and the walking bass sit against the declared ride placement |
| Parts is written counterpoint | **sourced** | In "Move" the melody is given to trumpet and alto, baritone saxophone and tuba provide counterpoint, and trombone and French horn supply the harmonies; Thornhill's and Evans's writing moved from call-and-response between sections toward horns voiced together [V: "Birth of the Cool"]. The Modern Jazz Quartet "played classical forms quite precisely" [V: "Cool jazz"]; some composers adopted rondos and fugues [V: Carnegie Hall] |
| Solos are created in Performance and are short | **sourced and measured** | producer-workflow.md 6 (improvisation is composing and performing at once [B: Berliner]). Measured here on the Weimar Jazz Database: 54 solos labelled COOL have a median of 2 choruses and 67 s (middle half 51-144 s), against 3 choruses and 101 s for 76 HARDBOP solos [R: reference.md "Measured on the Weimar Jazz Database"] |
| Detail skipped | **kept from the swing combo row** | fills and set-ups are the drummer's performance, endings belong to Form and Parts [I: producer-workflow.md 3 and 6] |
| Bass in Parts | **kept** | a walking or written line (V2 2.1). In a pianoless group it is also the only statement of the roots [I] |

**What differs from the swing combo's row** (`B → (P) → H → M → F → G → A → X`): the order of the steps is the same. The differences are (1) Palette is a full step, (2) Groove is light, (3) Parts is the main step and is *written* (in the swing combo it is time-keeping parts plus comping that answers the solo), (4) the loop-backs, (5) the tie-breaker puts the written parts above the solos. This is weaker than "a different order": the research that split the genre says the workflow differs in that "Parts becomes written counterpoint and precedes the solos" [R: producer-workflow.md 8], and that is what the drafted row implements. The same research carries a caveat that applies here: many cool groups were quartets that got the style "through feel alone" [R: producer-workflow.md 8], so for the smallest ensembles part of this genre is a config of the swing combo (README, open issue 1).

## Merges, skips, loop-backs

- **Merge:** none.
- **Skip:** Detail ([detail.md](detail.md) says where its usual content lives).
- **Light:** Groove.
- **Loop-backs:**
  - `A → F`: the arrangement asks for a bar the roadmap does not have (an interlude, a pickup bar, a shorter solo so a background can enter) [I, from the arranger's practice of form and parts as one job: producer-workflow.md 3 "form + parts (the arranger)"].
  - `A → H`: an inner line or the counter-line wants a different chord colour or a passing chord (voice leading) [I, as in the chamber-score row of V2 2.2].
  - `X → A`: a solo needs its background thinned, moved or delayed; a written line cannot be played in one breath [I].
  - `M → H`: reharmonisation under the head, as in the swing combo row [R: V2 2.2].

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody.** A given tune is never changed for another step's convenience [R: LESSONS.md 021].
2. **Parts.** The written texture is the genre's identity; a solo adapts to its backgrounds, not the reverse [V: the sources in the table above; the ranking itself is I].
3. **Harmony.**
4. **Performance.**
5. **Form**, **Groove**.
6. **Mix**, then **Master** (V2 7.3: in jazz, melody and lead beat mix concerns).

Only rank 1 and rank 6 rest on repo sources. The middle of the order is [I]; no session has run this workflow.

## Where the bass lives

**Parts.** Walking quarters or a two-feel from the chart, or a written line in arranged passages ([parts.md](parts.md) R1). Groove declares the ride's placement; the bass is written against it and sits within a few ms of it.

## Lead modes (V2 section 9)

| Mode | What changes |
|---|---|
| `instrument` (default) | a horn (trumpet, flugelhorn, alto, tenor or baritone saxophone), vibraphone, piano or guitar carries the head; a second voice carries the counter-line |
| `vocal_ready` | no lead track; the counter-line, backgrounds and rhythm section stay, written so that 300 Hz-3 kHz is open under the guide melody; `exports/guide_melody.mid` carries the head; fills fall between its phrases |
| `voice` (experimental, only when the prompt asks) | the voice replaces the instrument lead and sings the head; the horns keep the counter-line and answer between phrases. [reference.md](reference.md) "Voice mode" and [docs/voice/](../../voice/) apply |

## Model notes

- Creative model: the track's default (Opus unless the owner names another); reviewer Sonnet; resolver Opus or Fable (V2 section 10). No per-step exception.
- Parts carries most of the craft and most of the mechanical checks. Expect the two-round review limit to be reached there first.
- Eighth-note swing is per track (`swing8`), never the engine's 16th `swing` [R: reference.md "Engine mapping"]. Every step that writes eighth notes must know this.

## Sources

- [V] Wikipedia, "Cool jazz", "Birth of the Cool", "West Coast jazz", "Gerry Mulligan" (opened 2026-11-30): https://en.wikipedia.org/wiki/Cool_jazz ; https://en.wikipedia.org/wiki/Birth_of_the_Cool ; https://en.wikipedia.org/wiki/West_Coast_jazz ; https://en.wikipedia.org/wiki/Gerry_Mulligan
- [V] Carnegie Hall, Timeline of African American Music, "Cool Jazz": https://timeline.carnegiehall.org/genres/cool-jazz
- [V] Columbia University, Jazz Glossary, "cool jazz": https://ccnmtl.columbia.edu/projects/jazzglossary/c/cool_jazz.html
- [B] Berliner, *Thinking in Jazz* (1994); Nestico, *The Complete Arranger*; Dobbins, *Jazz Arranging and Composing: A Linear Approach*. Not re-opened.
- [R] docs/v2/producer-workflow.md 3, 6, 8; docs/V2.md 2.1-2.3, 7.3, 9; docs/LESSONS.md (021); [reference.md](reference.md).
