# What a producer actually does, start to finish, and how it differs by genre

Research for Spectre v2's step library (docs/V2.md section 2.1). 2026-11-30.

## How to read the evidence labels

- **[V]** verified in this research session: the page was found or opened and says this (URL in "Sources").
- **[B]** a named book or paper cited from the researcher's prior knowledge of it. It was **not** re-opened in this session; check the passage before a rule is built on it.
- **[R]** already sourced or measured in this repo (the genre docs).
- **[I]** my inference. No source says it in this form.

Honest limits, up front:
- Most of the canonical books (Burgess, Owsinski, Senior, Snoman, Berliner, Schloss, Butler, Katz) are not open-access. They are cited [B].
- Two papers I wanted for the jazz split could not be opened: Corcoran & Frieler 2021 (bot-blocked) and Frieler et al. 2017, "Chasing the Difference". Their existence is verified, their findings are not.
- The folk genres have the thinnest sourcing (encyclopedic pages only). Their workflows are mostly [I].
- Trap, psytrance and trailer-music ordering rests on tutorials and producer interviews, not scholarship. Those sources themselves say the order is debated.

---

## 1. The short answer

1. **There is no single canonical order. There are five workflow families**, and each of Spectre's genres belongs to one or mixes two: the record-production (band) model, the loop-first DAW model, the score model, the track-and-hook model, and the oral-tradition (tune-given) model.
2. **Three layers are stable across all of them** (Zak 2001 [V]): the **song** (melody, harmony, words), the **arrangement** (which instruments realise it, and how), and the **track** (the sound of the recording itself). Every family produces all three; they differ in which comes first and which are merged.
3. **V2's 10-step list has one real gap and two blurred steps.**
   - The gap: nobody owns the **accompaniment parts** (the bass line outside groove genres, comping, counter-melodies, pads, doublings). In real practice this is the arranger's or orchestrator's craft, with its own literature.
   - Blurred: "Arrangement and form" is two different acts (laying out the timeline, and writing parts). "Lead (performance)" is too narrow: performance craft applies to every part, and in jazz the solo's notes and its performance are one act.
4. **Recommended library: 12 steps** (section 7): Brief, Palette, Harmony, Melody, Groove, Form, Parts, Performance, Detail, Mix, Holistic pass, Master, plus two sanctioned merges (**Song** = Harmony + Melody; **Loop** = Palette + Groove + hook) that genres switch on.

---

## 2. The canonical workflows

### 2.1 The record-production (band) model

The classic sequence in producer handbooks is: **pre-production → tracking (basics) → overdubs → editing → mixing → mastering** (Burgess, *The Art of Music Production* [B]; Owsinski, *The Music Producer's Handbook* [B]). Hepworth-Sawyer's *From Demo to Delivery* is organised as Preparation, The Sessions, To Market [V], the same shape.

- **Pre-production** is where the song is chosen and fixed: key, tempo, form, the arrangement, rehearsals, demos [B: Burgess; Owsinski].
- **Tracking** records the rhythm section first (drums, bass, rhythm instrument, a guide lead), **overdubs** add leads, doubles and "sweetening" (strings, percussion, ear candy) [B].
- **Editing** is comping takes and fixing timing and tuning; Mike Senior's *Mixing Secrets for the Small Studio* treats it as mix preparation, with chapters on timing and tuning adjustments and on comping and arrangement before any balancing [B].
- **Mixing** and **mastering** are done by different specialists with different literature (Owsinski, *The Mixing Engineer's Handbook*; Izhaki, *Mixing Audio*; Katz, *Mastering Audio*) [B].

Zak's linear reading of this model is "song, then arrangement, then track", and he notes the process can also be simultaneous [V].

### 2.2 The loop-first DAW model (electronic, most hip hop)

- Gelineck & Serafin interviewed 18 electronic musicians: the process divides into an **exploratory mode** and a pragmatic one. "The explorer starts and when there is enough material, the worker takes over and puts it all together creating the form"; all subjects described early gathering of sonic material as exploratory, and they need more accurate control the closer they get to finishing [V].
- DeSantis (*Making Music: 74 Creative Strategies*, Ableton) organises the whole craft as problems of beginning, progressing and finishing [B]. His chapter "Arranging as a Subtractive Process" states the standard problem ("You have more than enough ideas to make up a finished song but don't know how to actually put the arrangement together") and the fix: fill the whole timeline with material on every track, then remove [V].
- A common tutorial version: start with an 8- or 16-bar loop, add, copy it out, then take things away [V: EDMProd].
- Mixing is not a later stage here. Roads (*Composing Electronic Music*, 2015) describes mixing as implicated in many phases of the process [V, abstract only]; Nordström's 2024 thesis compares integrated and separated mixing with six professional producers [V, existence; findings not opened].

So: **sound → loop (groove + hook) → form → detail → final mix → master**, with sound design, composition and rough mixing happening in one act at the start.

### 2.3 The score model (orchestral, chamber, film)

Karlin & Wright's *On the Track* runs from spotting through the scoring stage to the final dub [V, chapter list]. The practice described by Sound on Sound and Film Independent [V]:
- **Spotting**: where music goes and what it must feel like.
- **Sketch**: thematic material; many composers write a short score first.
- **Orchestration**: "his sketch is turned over to an orchestrator, who fills out the parts". This is a separate job with separate books (Adler, *The Study of Orchestration*; Rimsky-Korsakov) [B].
- **Mockup**: a sample-based performance so the director can hear it. Controller (CC) programming is described as the biggest single factor in whether it sounds real [V: beatkitchen guide; tutorial-level source].
- **Recording, then mixing.**

So: **concept → themes (melody + harmony) → form → orchestration (parts) → performance → mix**.

### 2.4 The track-and-hook model (modern pop, Latin pop, much hip hop)

A producer builds an instrumental track first; a topliner writes melody and words over it. Seabrook's *The Song Machine* documents it [B]; Bennett (2011, *Journal on the Art of Record Production*) lists "top-line writing" among several collaborative songwriting models (others include Nashville-style co-writing and jamming) [V for the paper; B for the model list]. Tainy's interviews show the order is not fixed: sometimes a beat exists first, sometimes a sung chorus does ("he sang a chorus he had in mind, and I showed him a beat") [V].

So: **groove + chords (track) → melody (topline) → form → production**.

### 2.5 The oral-tradition model (folk, the jazz standard)

The tune already exists. The band's roles are conventional; the arrangement is worked out in playing.
- Jazz: the head and its changes are the given; a "head arrangement" is agreed, not written; the rhythm section improvises its parts from the changes (Berliner, *Thinking in Jazz* [B]; Monson, *Saying Something* [V, summary]: soloists "rely upon rhythm section players to improvise appropriate rhythmic feels or grooves").
- Lăutari: traditionally played by ear; each taraf is led by a primaș (lead violin); a second instrument gives harmonic-rhythmic accompaniment and a bass the foundation [V: Wikipedia "Lăutari", "Taraf"; eliznik.org.uk; a UNESCO file].

So: **tune (given) → roles → form in performance → performance is the main craft**.

---

## 3. Which steps are separate crafts, and which merge

| Craft | Separate? | Evidence |
|---|---|---|
| **Concept / pre-production** | Separate, and always first | Burgess, Owsinski [B]; spotting in film [V] |
| **Harmony and melody (the song)** | Separate literatures (harmony texts; Perricone, *Melody in Songwriting*), but **written together** by songwriters. Split in jazz contrafacts (new head on old changes) and in chorale harmonisation (given tune, new harmony) | Zak's "song" layer [V]; Wikipedia "Contrafact" [B]; chorale harmonisation guides [V] |
| **Lyrics / topline** | Separate craft (Pattison [B]); out of scope for instrumental Spectre except vocal-ready mode | V2 section 9 [R] |
| **Sound selection and design** | Separate craft in electronic music (synthesis literature: Snoman, *Dance Music Manual* [B]). In acoustic genres it collapses into instrumentation (an orchestration decision) plus recording | Gelineck [V]; Adler [B] |
| **Groove (drums, percussion, feel)** | Separate craft with its own literature (Riley, *The Art of Bop Drumming* [R]; microtiming research [R]) | docs/genres/jazz_cool/README.md "The swing feel in numbers" [R] |
| **Arranging / orchestration (the parts)** | **Separate craft, a separate profession**, large literature: Adler; Nestico, *The Complete Arranger*; Dobbins, *Jazz Arranging and Composing: A Linear Approach*; Rayburn Wright, *Inside the Score* [B, R] | Zak's "arrangement" layer [V]; the film orchestrator [V] |
| **Form** | Part of composing in song and score genres; **its own late stage in DAW music** ("the arrangement") | DeSantis [V]; Gelineck's "worker" mode [V]; Butler, *Unlocking the Groove* [B] |
| **Performance** | Separate craft and separate science: the KTH rule system models about 30 performance aspects (phrasing, articulation, accents, timing) as what a musician adds to a score [V] | Friberg, Bresin & Sundberg 2006 [V]; swing studies [R] |
| **Editing** | A real stage **for recorded audio** (comping, timing, tuning). With programmed notes there are no takes to comp: it collapses into performance and mix preparation | Senior [B]; the collapse is [I] |
| **Detail / automation / transitions** | A real late stage in electronic and pop ("sweetening", FX, risers). In jazz, folk and chamber it is not separate: fills are the drummer's performance, transitions are the orchestration | Burgess [B]; Psytrance course outline: automation and effects "to blend sections" at a later stage [V]; the second half is [I] |
| **Mixing** | Separate craft; merged with production in electronic music | section 2.2 |
| **Mastering** | Separate craft, usually a separate person with fresh ears | Katz [B] |

**Merges that are normal in practice:**
- harmony + melody (songwriters);
- sound + groove + hook (the electronic loop);
- sound design + melody (dubstep basses, psytrance leads: the sound's movement *is* the line) [I, from the interviews in section 6];
- form + parts (the arranger; the film orchestrator);
- melody + performance (improvised solos);
- composition + rough mix (DAW producers).

---

## 4. Ordering and iteration

**What comes first.** The feeling and the reference frame, in every family. After that, **whatever is the genre's identity**: the kick and bass in psytrance ("the basic framework of every psytrance track is the combination of kick and bass" [V: Bonedo]); the melody in trance (Armin van Buuren's process "starts with crafting melodies", his studio series runs melody → more leads → groove and bass → percussion and arranging [V]); the bass sound in dubstep; the tune in folk and jazz; the theme in a score.

**Loop-backs that the sources describe:**

| From | Back to | Why | Source |
|---|---|---|---|
| Melody | Harmony | a line wants a different chord; reharmonising under a fixed melody | Levine [R]; chorale guides [V] |
| Groove | Palette | a kick or bass sound does not sit; retune or replace it. Noisia: "work on the loop as a whole", a good bass can be ruined by a poor drum loop | [V: MusicRadar] |
| Form | Parts | thinning when the lead enters; the subtractive method | DeSantis [V] |
| Performance | Melody | a phrase is unplayable or leaves no breath | [I] |
| Mix | Parts / Form | masking is fixed by muting or re-registering a part, not by EQ. Senior puts arrangement decisions in mix preparation; Owsinski's five arrangement elements (foundation, pad, rhythm, lead, fills) with a limit on how many sound at once | [B] |
| Mix | Palette | replace the sound instead of processing it | [B: Senior] |
| Master | Mix | the mastering engineer returns a mix for revision | [B: Katz] |
| Detail | Form | a transition needs an extra bar or a stop | [I] |

**What this means for V2's queue (section 7):** the commonest real loop-backs are **adjacent** (melody↔harmony, groove↔palette) or **mix → parts**. The second is the one V2's lock system must make cheap, because in real practice the arrangement, not the mixer, fixes most mix problems [B: Senior].

---

## 5. Where specific parts are written

- **Drums and percussion.** In loop-first genres: at the very start, with the sound. In band genres: in pre-production and tracked first [B]. In jazz: improvised by the drummer from the feel agreed for each chorus (brushes, two-feel, sticks on the ride) [R].
- **The bass line.** It sits at the junction of harmony and rhythm, and its home changes by family:
  - *Electronic:* written **with the kick as one unit**, at the start (psytrance [V]; trance's offbeat and rolling bass [R]; techno's rumble, derived from the kick [R]).
  - *Hip hop / trap:* the 808 carries rhythm and pitch, tuned to the key, and is commonly added to follow the kick pattern [V: tutorial-level].
  - *Pop / rock / Latin:* a rhythm-section part locked to the kick, fixed in pre-production, tracked with the drums [B].
  - *Jazz:* improvised from the changes: "a quarter-note based melody" giving the metric and harmonic foundation [V: Marshall University handout]; two-feel or walking is a per-chorus arrangement choice [R].
  - *Chorale and score writing:* the bass is a **voice of the harmony** and is written with it; "the bass line is crucial to a successful hymn re-harmonization" [V].
- **Comping and accompaniment.** The arranger's work, written (or improvised, in jazz) **after** the song and the groove exist. Hodson's scheme gives the rhythm section three functions: defining harmony, defining pulse and meter, and comping [V]. Chord *voicings* belong here, not to the chord chart: the same changes are voiced differently by a guitar, a piano and a string section [B: Levine; Adler].
- **Counter-melodies.** Written after the lead line, into its gaps [B: Nestico; Dobbins]. Cool jazz makes this a defining feature: compositions "written in two voices ... occasionally contrapuntally" [V].
- **The lead melody vs its performance.** Separate people in the score tradition (composer, performer), which is why performance has its own science [V: KTH]. **Merged** in an improvised solo, and merged with sound design where the "performance" is the movement of a filter or a resampled bass [I].

---

## 6. Genre by genre

Step names are the recommended ones from section 7. "+" means merged into one act; "↔" a normal loop-back.

### Jazz (modern small combo: the pilot)
**Family:** oral tradition + head arrangement. **Order:** Brief → Palette (casting the band; light) → Harmony (the changes and the chorus form) → Melody (the head) → Form (the roadmap: intro, head, solo choruses, trading, out head, tag) → Groove (the time feel per chorus) → Parts (walking bass, comping, kicks) → Performance (head phrasing **and the solos**) ↔ Parts → Mix → Holistic → Master.
- V2 says "harmony, then form, then melody". The sources support **harmony before melody** for originals (the contrafact tradition: a new head on existing changes [B]) and "the tune arrives whole" for standards. Form in the sense of the chorus structure comes *with* the changes; the **roadmap** is a separate, later decision (Berliner [R]). So "form" splits: chorus form in Harmony, roadmap in Form.
- **The solo's notes are created in Performance**, not Melody: improvisation is composing and performing at once (Berliner [B]).
- **Comping answers the soloist** (Monson [V]). Simultaneous in real life; for step agents I suggest time-keeping parts first, then the solo, then a comping pass that responds [I].
- **Detail is skipped**: fills and setups are the drummer's performance; endings belong to Form.
- Mix and master: one room, dynamics kept [R: docs/genres/jazz_*/README.md].

### Techno
**Family:** loop-first. **Order:** Brief → **Loop** (Palette + Groove: kick, rumble, hats, one stab or hook; rough balance) → Form (long DJ-friendly form by muting and unmuting) → Detail + Performance merged (automation rides: the track's expression) → Mix → Holistic → Master.
- Harmony is a line in the Loop step (a root, a drone), Melody is usually skipped, Parts is minimal.
- Techno's form is often **performed**: Butler's *Playing with Something That Runs* describes performers managing pre-made running elements in real time [V, summary]; recording a jam into the timeline is the same act in the studio [I].

### Trance
**Family:** song-first inside a DAW. **Order:** Brief → **Song** (the breakdown's chords and lead melody) → Palette (lead, pluck and pad layers) → Groove (kick with offbeat or rolling bass) → Parts (arps, pads, layering) → Form (intro, build, breakdown, climax, outro) → Detail (risers, snare rolls, filter automation; heavy) → Performance (light: gating, glide, filter movement on the lead) → Mix → Holistic → Master.
- Melody-first is van Buuren's stated process [V]. The repo's trance layering research lives in the Palette and Parts configs (docs/genres/trance/) [R].

### Psytrance
**Family:** loop-first, foundation-first. **Order:** Brief → **Loop** (kick + bass first, then percussion) → Palette second pass (lead and FX sound design) + Melody merged (short motifs; the sound's modulation is the line) → Form (16- and 32-bar blocks; "the build and the cliff" [R]) → Detail (heavy) → Mix → Holistic → Master.
- Kick-and-bass first is the one ordering every source agrees on [V]. Harmony is near-skipped (one root). The key is effectively locked by the kick and bass tuning [I].

### Dubstep
**Family:** loop-first, sound-design-first. **Order:** Brief → Palette (the bass sounds: design and resampling) → **Loop** (the drop: half-time drums + bass call-and-response; Melody merged into it) → Harmony (intro and breakdown chords; light) → Form (intro, build, drop, break, second drop varied) → Detail (heavy) → Mix (loudness-critical) → Holistic → Master.
- Resampling and effects as the core of the process: secondary source on Skrillex [V, weak]. Noisia on judging the loop as a whole [V].

### Hip hop
**Family:** loop-first; two schools. **Order (melody- or sample-first):** Brief → **Loop** (Palette + Harmony + Melody: a 4-8 bar melodic loop) → Groove (drums, then the 808 or bass under them) → Form (verse and hook by muting; space left for the lead) → Performance (the instrumental lead, where there is one) → Detail → Mix → Holistic → Master.
- Sample-based practice: the producer's ear for the source, then pairing it with a drum track (Schloss, *Making Beats* [V summary; B detail]).
- Drums-first is equally real: guides call the order "a much-debated subject" [V]. The workflow file should allow Groove ↔ Loop in either order.

### Pop / rock
**Family:** record-production, song-first. **Order:** Brief → **Song** (chords, melody and the verse/chorus form together) → Palette (the band, guitar tones) → Groove (drums + bass) → Parts (rhythm guitars, keys, counter-lines, doubles) → Form (confirm dynamics: who enters where; docs/genres/pop_rock/README.md calls dynamics "the main tool" [R]) → Performance (the lead) → Detail (fills, sweetening) → Mix → Holistic → Master.
- This mirrors tracking order: basics, overdubs, lead, sweetening [B].

### Latin pop
**Family:** track-and-hook over a genre-defining rhythm. **Order:** Brief → Groove (the rhythm pattern per instrument [R]) + Harmony (a short progression) → Melody (the topline over the track) → Form → Palette + Parts → Performance → Detail → Mix → Holistic → Master.
- The dembow or its relative is "the most foundational element" [V: Splice]. The order varies by artist (Tainy [V]), so Melody ↔ Groove may start from either side.

### Cinematic hybrid
**Family:** score model with an electronic front end. **Order:** Brief (the story; the three-act shape) → Palette (the signature sound design and template, early) → **Song** (theme and ostinato as a short sketch) → Form (three acts, hard cut points) → Parts (orchestration and layering; epic percussion written here with Groove merged) → Performance (mockup programming: dynamics curves, articulations) → Detail (braams, risers, hits, stops) → Mix → Holistic → Master.
- Three-act structure matters in trailer music [V: Sound on Sound]; trailer composers describe it as harmonically simple, full in arrangement, a blend of orchestra and synthetic sound [V].

### Chamber score
**Family:** score model. **Order:** Brief (the scene and feeling) → **Song** (themes; short score) → Form (small forms, tempo map, rubato) → Parts (orchestration: this is the main step) → Palette (sample and articulation choice, after orchestration; light) → Performance (heavy: phrasing, dynamics, rubato) → Mix → Holistic → Master.
- Groove and Detail are skipped: the pulse lives in the parts, the transitions in the orchestration [I].

### Caroling
**Family:** given tune + chorale harmonisation. **Order:** Brief → Melody (the verified public-domain tune: **given and locked**) → Harmony (harmonisation, including the bass voice) → Form (the verse plan: plainer first verses, a re-harmonised last verse with descant [V]) → Parts (voice distribution, descant, accompaniment) → Performance (phrasing, breath, dynamics) → Mix → Holistic → Master.
- Melody **precedes** Harmony here, the reverse of jazz. Groove and Detail are skipped; Palette is light.

### Romanian, Latvian, Ukrainian (folk for trap)
**Family:** oral tradition feeding a loop-first beat. These three docs describe folk material used in trap [R], so the workflow is a hybrid: **Order:** Brief → Melody (the folk material: tune, mode, rhythm cell) → Palette (folk instruments + the trap kit) → Harmony (drone or modal; light) → Groove (trap drums and 808 against the folk cell) → Form → Parts (folk accompaniment roles) → Performance (ornamentation on the folk lead; heavy) → Detail → Mix → Holistic → Master.
- Entirely [I] as an order: tune-first from the tradition, then the hip hop order. The three genres may share this workflow shape and differ only in configs; under V2's flat rule that is three copies.

### Joc țigănesc
**Family:** oral tradition, dance band. **Order:** Brief (the dance and its tempo: function first) → Melody (the strains) → Harmony (conventional accompaniment harmony) → Groove + Parts merged (the taraf's roles: accompaniment rhythm, bass) → Form (the chain of strains, accelerations) → Performance (**the main step**: the violin's ornaments, slides and bowing; docs/genres/joc_tiganesc/brief.md [R]) → Mix → Holistic → Master.
- Roles [V: encyclopedic]. Detail skipped; Palette is casting.

---

## 7. Recommendation: the shared step library

Twelve steps. Each owns one output layer.

| # | Step | Scope (one line) | Output layer it owns |
|---|---|---|---|
| 1 | **Brief** | the feeling, references by description, genre, lead mode, ensemble, length; *proposes* tempo and key | `brief` |
| 2 | **Palette** | sound selection and design: instruments, presets, layers; in acoustic genres, casting the band | `palette` |
| 3 | **Harmony** | the changes: key plan, progression, harmonic rhythm, the form of one chorus or section. **Not** instrument voicings | `harmony` (a chord chart) |
| 4 | **Melody** | the composed line: theme, head, hook, topline; contour, rhythm, fit to the chords | `melody` |
| 5 | **Groove** | drums and percussion patterns and the time feel (swing, placement, accents); **the bass where the genre says kick and bass are one unit** | `groove` |
| 6 | **Form** | the timeline: sections, lengths, the energy curve, who is in and out | `form` |
| 7 | **Parts** | arranging and orchestration: comping, pads, counter-melodies, doublings, per-instrument voicings; the bass in genres where it is a written or walking part | `parts` |
| 8 | **Performance** | how it is played: phrasing, articulation, timing feel, ornaments, dynamics curves; the lead first, then exposed ensemble lines; **improvised solos are created here** | `performance` |
| 9 | **Detail** | transitions, fills as effects, risers, automation, ear candy | `detail` |
| 10 | **Mix** | balance, space, EQ, dynamics | `mix` |
| 11 | **Holistic pass** | as V2 section 5: the one rare pass with write access everywhere | all |
| 12 | **Master** | | `master` |

**Two sanctioned merges** (one agent, two or three layers, switched on per genre):
- **Song** = Harmony + Melody. For song-first and score genres.
- **Loop** = Palette + Groove + the hook (plus a rough balance recorded in the ledger). For loop-first genres.

**Where the bass belongs** is a per-genre line in the workflow file: Groove (techno, trance, psytrance, dubstep, hip hop, Latin pop), Parts (jazz, pop/rock, joc, cinematic, chamber, folk-for-trap accompaniment), Harmony (caroling).

### Departures from V2's provisional list, and why

1. **New step: Parts.** V2 has no owner for bass, comping, counter-melodies and voicings. Arranging and orchestration is the most clearly separate craft in the whole literature (its own profession in film [V], its own textbooks [B], Zak's middle layer [V]).
2. **"Arrangement and form" is split into Form and Parts.** They happen at different times: in loop-first music the parts exist before the form (DeSantis, Gelineck [V]); in song and score music the form comes with the song and the parts come after.
3. **Voicings move from Harmony to Parts.** Harmony owns the chart; Parts owns how each instrument voices it [B: Levine; Adler].
4. **"Rhythm and groove" becomes Groove and may own the bass.** Kick and bass are written as one unit in every electronic genre [V, R].
5. **"Lead (performance)" becomes Performance.** The craft applies to every part (KTH [V]; the swing placement data per instrument in docs/genres/jazz_*/README.md [R]). The lead stays its first priority, so V2's reason for the step (lifelessness sits in a stiffly played line) is kept. In jazz it also creates the solo.
6. **"Sound" becomes Palette and has no fixed position.** First in loop-first genres, after orchestration in chamber, a light casting decision in combo and folk genres.
7. **Song and Loop merges.** V2 names "loop" in the electronic order but has no step for it, and V2's rule "a step writes only its own layer" needs an exception for merged steps. This is a real departure from section 5; the alternative (separate Harmony and Melody agents for a pop song) contradicts how songs are written [V: Zak; B: Bennett].
8. **No Editing step.** Its real content (comping takes, timing, tuning) has no object when notes are programmed [I]. What remains is a mechanical pre-mix check.
9. **Detail is skippable**, and is skipped in jazz, chamber, caroling and joc [I].
10. **Tempo and key are proposed in Brief and locked by the first musical step** (Song, Loop or Harmony). In practice tempo is found with the groove and key with the instrument's range or the kick's tuning [I, from sections 4-6].

### Per-genre workflow orders

B Brief, P Palette, H Harmony, M Melody, G Groove, F Form, A Parts, X Performance, D Detail; every row ends Mix → Holistic → Master. `[ ]` is one merged step; `( )` is light; `~` skipped.

| Genre | Order | Skips | Main loop-backs |
|---|---|---|---|
| Jazz, modern small combo | B → (P) → H → M → F → G → A → X | D | X ↔ A (comping answers the solo); M → H (reharmonisation) |
| Techno | B → Loop[P+G+(H)] → F → [D+X] | M, A minimal | F → P; Mix → P |
| Trance | B → Song[H+M] → P → G → A → F → D → (X) | none | P ↔ M (the lead sound changes the line); Mix → A |
| Psytrance | B → Loop[P+G] → [P+M] → F → D | H near-skip, A minimal, X in D | G ↔ P (kick and bass tuning) |
| Dubstep | B → P → Loop[G+M] → (H) → F → D | A minimal, X in P | Loop ↔ P (resampling) |
| Hip hop | B → Loop[P+H+M] ⇄ G → F → X → D | A minimal | G ↔ Loop (either may start) |
| Pop / rock | B → Song[H+M] → (P) → G → A → F → X → D | none | Mix → A; X → M |
| Latin pop | B → [G+H] ⇄ M → F → [P+A] → X → D | none | M ↔ G (either may start) |
| Cinematic hybrid | B → P → Song[H+M] → F → [A+G] → X → D | none | A → F; D → F (stops, cut points) |
| Chamber score | B → Song[H+M] → F → A → (P) → X | G, D | A → H (voice leading); X → A |
| Caroling | B → M (given) → H → F → A → X | G, D, (P) | H ↔ A |
| Romanian, Latvian, Ukrainian | B → M → P → (H) → G → F → A → X → D | none | G ↔ M (the folk cell against the trap grid) |
| Joc țigănesc | B → M → H → [G+A] → F → X | D, (P) | X ↔ M (ornaments reshape the line) |

---

## 8. Jazz: does the research support a split?

V2's rule: a style is its own genre when the research shows a different **workflow** or different **measured targets**.

### What differs in workflow (sourced)

| Strand | Workflow difference | Evidence | Split supported? |
|---|---|---|---|
| **Small combo on standards and standard-like tunes** (the repo's strand A; the pilot) | tune and changes first; head arrangement; improvised rhythm section; head-solos-head | Berliner [R]; Monson [V] | the baseline |
| **Big band / crooner orchestra** | **score-first**: a written arrangement with sections, backgrounds and a shout chorus; an arranger's genre | Rayburn Wright [R]; Nestico [B]; docs/genres/jazz_*/README.md says the engine lacks shout-chorus writing [R] | **Yes, on both tests.** Workflow differs, and the repo already measured different targets: `jazz_bigband` vs `jazz_combo` curves, -11.8 vs -13.8 LUFS, 3:31 vs 4:03, lower dynamic complexity [R] |
| **Cool / chamber jazz** | arranged in advance; counterpoint; "short improvised solos" woven into written arrangements, against bebop's unison head and long solos | [V: Wikipedia "Birth of the Cool", "Cool jazz"; EBSCO; Project MUSE excerpt] | **Yes on workflow** (Parts becomes written counterpoint and precedes the solos). No measured targets yet. Caveat from the same sources: many cool groups were quartets that got the style "through feel alone", so part of cool is a config, not a workflow |
| **Bebop / hard bop** | same head-solos-head workflow as the baseline; contrafact heads, faster tempos, unison horn heads; hard bop adds arranged horn harmonies and blues and gospel grooves | Wikipedia "Bebop", "Contrafact", "Hard bop" [B]; docs/genres/jazz_swing_combo/README.md (timeline) [R] | **Not yet.** The workflow is the baseline's. A split would rest on measured targets (tempo distribution, swing ratio at those tempos, the period's recorded sound), and those are not measured. The Weimar Jazz Database labels solos Bebop, Cool, Hardbop and Postbop with tempo per solo [V], and Frieler et al. 2017 compare post-bop, hard bop and bebop solos [V, existence only]: that is where the numbers would come from |
| **Contemporary small-group composition** (post-2000 originals: odd and ambiguous meters, ostinati, straight eighths) | **composition-first**: "the techniques previously employed by soloists have now become part of compositional structures"; ostinati written for piano and bass; meter is designed, not inherited from a 32-bar form | Orcos, "Meter in Contemporary Jazz" (15 musician interviews) [V] | **Yes on workflow** (Groove and Parts are composed with the tune; Harmony is no longer "the changes"). No measured targets |
| **Modal** | few chords, scale-based lines, vamps | [B] | **No.** It changes the Harmony config, not the order of work |
| **Classic 1960s recordings** (strand D) | same as baseline | one album measured (-15.2 LUFS; narrower stereo is hand-tuned there) [R] | **No**, on present evidence: one album. A mastering variant, not a genre |
| **Jazz Christmas** (strand C) | repertoire, not workflow; measured together with B | [R] | **No** |

### What differs in measured targets

- **In the repo, measured:** combo vs big band (curve, loudness, length, dynamics) [R]. That is the only split with numbers behind it today.
- **Swing ratio is a function of tempo and of the instrument**, not obviously of style: the ride near 2.2:1 at medium tempo and falling toward 1.3-1.5:1 at 200 and over, soloists 1.3-1.6:1 [R: Friberg & Sundström 2002; Corcoran & Frieler 2021 as cited in docs/genres/jazz_*/README.md]. A bebop genre would differ from the pilot mainly because it is *faster*, which the tempo-dependent rule already covers. Whether style adds anything beyond tempo is the question Corcoran & Frieler address; I could not open their results.

### A naming problem to settle before the pilot

"Modern combo" is ambiguous. The repo's strand A is **a modern recording of the classic swing idiom** ("the classic idioms played straight", 2013-2021 records) [R]. In jazz writing, "modern small-group jazz" more often means the **contemporary composition** strand (Orcos's subject). Their workflows differ. Since the pilot must be comparable with 022-027, it should be strand A, and I suggest the genre be named for what it is, for example `jazz_swing_combo`, with `jazz_contemporary` reserved [I].

### Recommended split

1. **`jazz_swing_combo`** (pilot): strand A, with C and D as mastering variants and modal as a harmony variant.
2. **`jazz_bigband`**: separate now (workflow and measured targets).
3. **`jazz_cool`** (arranged, contrapuntal small group) and **`jazz_contemporary`**: separate on workflow; each needs its own catalogue measurement before it has targets.
4. **Bebop / hard bop**: keep inside the swing combo as a tempo and repertoire config until the Weimar data and a reference measurement show different targets. This contradicts V2's expectation ("probably become separate genres such as bebop, cool and modern combo") for bebop; the research is followed (AGENTS.md rule 9).

---

## 9. Open points for the owner

1. **Merged steps break "a step writes only its own layer."** Song and Loop need either a two-layer ownership exception or one combined layer.
2. **Jazz ordering for step agents** (time-keeping parts → solo → responsive comping) is my inference; real players do it simultaneously.
3. **The three folk-for-trap genres share one inferred workflow.** Their sourcing is the weakest in this report.
4. **Caroling and the lead mode.** The genre is choral; with voices experimental (V2 section 9), its instrumental form needs a decision before its workflow means much.
5. **Unverified this session:** every [B] citation, and the findings of Corcoran & Frieler 2021, Frieler et al. 2017 and Nordström 2024.

---

## Sources

**Verified in this session [V]**
- Zak, *The Poetics of Rock* (2001), song / arrangement / track: https://www.ucpress.edu/books/the-poetics-of-rock/pdf ; summary: https://ethanhein.com/wp/2015/the-poetics-of-rock/
- Gelineck & Serafin, "From Idea to Realization: Understanding the Compositional Processes of Electronic Musicians" (Audio Mostly 2009): https://vbn.aau.dk/ws/files/18293398/AUDIOMOSTLY09_Gelineck.pdf
- DeSantis, *Making Music*, "Arranging as a Subtractive Process": https://makingmusic.ableton.com/arranging-as-a-subtractive-process
- EDMProd, subtractive production: https://www.edmprod.com/subtractive-music-production/
- Roads, *Composing Electronic Music* (2015), "The art of mixing": https://academic.oup.com/book/26841/chapter/195873141
- Nordström, "The Collaborative Music Producer: a Comparative Study of Integrated and Separated Mixing Methods" (2024): https://www.theseus.fi/handle/10024/875588
- Hepworth-Sawyer, *From Demo to Delivery*, introduction: https://www.oreilly.com/library/view/from-demo-to/9780240811321/xhtml/08_Introduction.xhtml
- Karlin & Wright, *On the Track*: https://www.routledge.com/On-the-Track-A-Guide-to-Contemporary-Film-Scoring/Karlin-Wright/p/book/9780203643907
- Film Independent, the scoring process: https://www.filmindependent.org/blog/know-score-composing-process-work/
- Sound on Sound, "From DAW to score": https://www.soundonsound.com/techniques/daw-score
- Beat Kitchen, "From score to mix" (CC programming): https://beatkitchen.io/guides/orchestral/12-from-score-to-mix/
- Bennett, "Collaborative songwriting: the ontology of negotiated creativity in popular music studio practice" (JARP 5, 2011): https://researchspace.bathspa.ac.uk/864
- Tainy interviews: https://www.spinmagazine.com/2020/12/tainy-marco-masis-interview-bad-bunny/ ; https://splice.com/blog/tainy-q-and-a ; dembow as foundation: https://splice.com/blog/beyond-reggaeton/
- Armin van Buuren, MasterClass chapter list: https://www.masterclass.com/classes/armin-van-buuren-teaches-dance-music/chapters/in-the-studio-part-1-melody ; https://www.masterclass.com/classes/armin-van-buuren-teaches-dance-music/chapters/in-the-studio-part-4-adding-groove-and-bass ; https://www.masterclass.com/classes/armin-van-buuren-teaches-dance-music/chapters/in-the-studio-part-7-percussion-and-arranging
- Psytrance, kick and bass first: https://www.bonedo.de/artikel/psytrance-produzieren-workshop-1-kick-bass-percussion/ ; course outline: https://www.pluginboutique.com/product/66-Music-Courses/78-Video-Interactive-Courses/2571-Psytrance-Production-in-Logic-Pro-by-Re-Creation
- Noisia interview: https://musicradar.com/news/tech/interview-noisia-on-beats-basslines-software-and-more-513071 ; Sound on Sound, dubstep: https://www.soundonsound.com/techniques/dubstep-basics , https://www.soundonsound.com/techniques/dubstep-drums
- Schloss, *Making Beats* (2004): https://digital.lib.washington.edu/researchworks/items/07f7b603-53b5-4496-a259-1d36581e5828/full
- Trap order debated: https://flypaper.soundfly.com/produce/10-tips-for-making-your-first-trap-beat/ ; https://create.routenote.com/blog/how-to-make-trap-melodies/ ; https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat
- Butler, *Playing with Something That Runs* (2014), as summarised in: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A76CD5A8900C091CB18519CA76533036/S1355771824000268a.pdf/improvising-with-machines-a-taxonomy-of-musical-interactions.pdf
- Trailer music: https://blog.native-instruments.com/jacob-yoffee-on-scoring-movie-trailers/ ; https://www.soundonsound.com/music-business/all-about-library-music-part-7
- Friberg, Bresin & Sundberg, "Overview of the KTH rule system for musical performance" (2006): https://doaj.org/article/b9777deda14d4bfd918b6112f9f21c85 ; https://www.speech.kth.se/music/performance/performance_intro.html
- Monson, *Saying Something* (1996): https://doi.org/10.7208/chicago/9780226534794.001.0001 ; rhythm-section functions (Hodson, via Givan): https://www.mtosmt.org/issues/mto.16.22.3/mto.16.22.3.givan.php ; https://www.marshall.edu/music/files/Rhythm-Section-Roles-in-standard-swing.pdf
- Cool jazz and the nonet: https://en.wikipedia.org/wiki/Birth_of_the_Cool ; https://en.wikipedia.org/wiki/Cool_jazz ; https://www.ebsco.com/research-starters/music/davis-develops-1950s-cool-jazz ; https://muse.jhu.edu/books/9781611682984/9781611682984-16.pdf
- Orcos, "Meter in Contemporary Jazz. A Practitioner-Based Approach": https://revuemusicaleoicrm.org/rmo-vol12-n1/meter-contemporary-jazz/
- Weimar Jazz Database: https://jazzomat.hfm-weimar.de/dbformat/dbcontent.html ; glossary: https://jazzomat.hfm-weimar.de/dbformat/glossary.html
- Corcoran & Frieler, "Playing It Straight" (*Music Perception* 38(4), 2021, doi 10.1525/mp.2021.38.4.372): existence only
- Frieler, Pfleiderer, Abeßer & Zaddach, "Chasing the Difference" (*Jazzforschung* 46, 2017): existence only, via https://jazzomat.hfm-weimar.de/publications.html
- Lăutari and taraf roles: https://en.wikipedia.org/wiki/L%C4%83utari ; https://eliznik.org.uk/traditions-in-romania/traditional-music/taraf-ensembles/ ; https://ich.unesco.org/doc/src/44167.pdf
- Chorale and hymn arranging: https://music.web.ox.ac.uk/files/choraleharmonisationinstructions-2pdf ; https://blog.preludemusicplanner.org/2017/02/how-to-re-harmonize-hymns ; https://organistsonline.org/choir-trainers-toolkit/arranging.aspx

**Cited from prior knowledge, not re-opened [B]**
- Burgess, *The Art of Music Production* (Oxford UP). Owsinski, *The Music Producer's Handbook*; *The Mixing Engineer's Handbook*. Senior, *Mixing Secrets for the Small Studio* (Part 2, mix preparation). Izhaki, *Mixing Audio*. Katz, *Mastering Audio*.
- Snoman, *Dance Music Manual*. Butler, *Unlocking the Groove* (2006). Seabrook, *The Song Machine* (2015). Perricone, *Melody in Songwriting*. Pattison, *Writing Better Lyrics*.
- Berliner, *Thinking in Jazz* (1994). Levine, *The Jazz Theory Book* (1995). Nestico, *The Complete Arranger*. Dobbins, *Jazz Arranging and Composing: A Linear Approach*. Rayburn Wright, *Inside the Score* (1982). Adler, *The Study of Orchestration*.
- Wikipedia: "Contrafact", "Bebop", "Hard bop", "Modal jazz".

**In this repo [R]**
- docs/genres/jazz_*/README.md (strands, swing numbers, catalogue measurements, mastering per strand), docs/genres/trance/, docs/genres/psytrance/, docs/genres/techno/, docs/genres/pop_rock/README.md, docs/genres/latin_pop/README.md, docs/genres/joc_tiganesc/README.md, docs/genres/romanian/README.md, docs/genres/latvian/README.md, docs/genres/ukrainian/README.md, docs/V2.md sections 2-5 and 9.
