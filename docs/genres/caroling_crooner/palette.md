# caroling_crooner: Palette

Genre config for [docs/steps/palette.md](../../steps/palette.md). A **light** step here: the band is cast, not designed. It runs right after Brief and before Song, because the lead's range sets the key ([workflow.md](workflow.md)). Read the shared doc whole first.

## Casting the record

The reference records are a singer in front of a small rhythm section with an orchestra laid over it. The King Cole Trio recorded "The Christmas Song" in 1946 as a trio (piano, guitar, bass), then again with a drummer, "4 string players and a harpist", and in 1953 and 1961 with "the same arrangement with a full orchestra" [V: Wikipedia "The Christmas Song"]. A 2009 session of the modern revival: drums, piano, upright bass and guitar in isolation rooms, the horns in a horseshoe (trombones left, saxes right, trumpets centre), strings tracked live, everything recorded at once [V: Sound On Sound, Inside Track: Michael Bublé]. The cast therefore has four layers:

| Layer | Role (`role`) | What it is | Instruments (first choice first) | Notes |
|---|---|---|---|---|
| the lead | `lead` | carries the tune where the singer would | see "The lead instrument" below | one lead; in `voice` mode the singer (`role: vocal`) |
| rhythm section | `keys` or `guitar` | the comper | piano; archtop guitar | one comper at a time [R: reference.md "Carried from the jazz research"] |
| | `bass` | the low end and the time | upright bass, pizzicato | the only low source |
| | `snare`, `hats`, `cymbals`, `kick` | the time, played quietly | brushes (sweep and tap), hi-hat foot, a ride for the swing choruses, a feathered kick | no backbeat ([groove.md](groove.md)) |
| the orchestra | `strings` (and `low-strings`) | pads under the lead, counter-lines and fills in its rests | a string section | "luscious strings" is the sound of the mood-music Christmas records [V: reviews of Gleason's *Merry Christmas*, via search] |
| | `brass` | pads (trombones), punctuation between phrases, muted lines | trombones, trumpets (open or muted), horns | the big-band variant of the record (Bennett with the Count Basie Big Band; MacFarlane) [R: reference.md, catalogue list] |
| | `pad` | woodwind pads and doublings | flutes, clarinets | "the addition of flutes and celesta in the beginning" of Crosby's 1947 "White Christmas" [V: Wikipedia "White Christmas (song)"] |
| | `choir` | a wordless chorus: "oohs" and "aahs" as a pad or an answer | the engine's `choir` or `vox2` pad; a singer track with `vox: "instrument"` | an instrument, allowed in every lead mode, never the lead (V2 section 9). "Wordless choruses" on Gleason's record [V: hipchristmas.com]; "wordless choral singing" as a Kaempfert element [V: big10inchrecord] |
| seasonal colour | `bells` | celesta, glockenspiel, chimes (tubular bells) | `celesta`, `glockenspiel`, `bell` | "sleigh bells, the celeste, the glockenspiel, and a choir also signal the holiday" [V: Hodgers, Trinity College Dublin] |
| | `perc` | sleigh bells | `sleighbells` | a drum instrument in the engine; declared as a colour ([Rules](#rules) R2) |
| | `pluck` | harp | a harp (not in the engine: [README.md](README.md) "Instrument roles") | Cole's 1946 and 1953 recordings carry a harp [V: Wikipedia] |
| the room | (a return) | one shared room or chamber | the engine's room | "outboard reverb from the live chambers at Capitol", room microphones on a balcony [V: Sound On Sound] |

`clarity.role_empty` core roles: `lead` (or `vocal`), `bass`, `keys` or `guitar`, and one of `strings`, `brass`, `pad`, `choir`.

## The lead instrument (the default mode)

By default no words are sung (V2 section 9): an instrument takes the singer's place. What the instrumental Christmas records of the same sound did [reference.md "The instrumental record"]:

| Lead | Evidence | Engine instrument today |
|---|---|---|
| **trumpet or cornet, often muted** | the featured soloist of Jackie Gleason's mood-music albums was a cornet over a large string orchestra: Gleason "gave Hackett free rein to improvise over the melody", "wistful trumpet solos" [V: Space Age Pop; Wikipedia "Bobby Hackett"]; a "growl trumpet" leads Bert Kaempfert's instrumental *Christmas Wonderland* (1963) [V: big10inchrecord; Wikipedia]; Herb Alpert's *Christmas Album* (1968) is a trumpet in front of "a studio choir and string instruments" [V: Wikipedia] | `brass` with `section: "trumpets"`, `players: 1`: fitted as an orchestral trumpet, with no mute and no falls, scoops or half-valve (a muted trumpet is on the pool's wanted list) |
| **tenor saxophone, soft (subtone)** | the instrument Spectre's sessions 021-027 used "in the voice's role" [R: docs/genres/jazz_swing_combo/brief.md]; Boots Randolph's Christmas record [R: catalogue list, no data] | `sax` (`voice` tenor): modelled slurs, breath and subtone; **the engine's first choice** |
| **vibraphone** | the George Shearing Quintet's sound (vibraphone, guitar and piano on the tune) [B: not opened] | `vibraphone` |
| **the string section, or a solo violin** | the orchestral Christmas albums (Percy Faith, Mantovani) carry the tune in the strings [B: not opened] | `strings` (section), `violin` (solo, controllable) |
| **piano** | the trio's own lead in the 1946 recording's instrumental passages [V: Wikipedia]; Guaraldi's Christmas record [R: docs/JAZZ.md strand D] | `jazzpiano` |
| whistling | Crosby whistles the second chorus of "White Christmas" [V: Wikipedia] | none |

**Which one.** The idiom's own answer is a trumpet or cornet with a soft, vocal tone. The engine's trumpet is an orchestral one with no mute and none of the inflections that make it sing, so the working default is the **tenor saxophone in subtone**, and the muted trumpet is on the wanted list of the pool. This is an engine limit, stated as one [I].

**What the lead needs from its sound:** a soft end (breath, subtone, a late vibrato), a legato, and a range that holds the tune with a third to spare at the top for the last statement after a key lift ([harmony.md](harmony.md)).

## Modes

- `instrument` (default): one `lead` track, as above.
- `vocal_ready`: the `lead` track carries the guide and is muted by the merge; everything else is cast as usual. This is the crooner chart as it is written for a singer [R: docs/genres/jazz_bigband/README.md].
- `voice` (opt-in): the singer replaces the lead (`role: vocal`, `vox: "vocal"`). The instrument that would have led may stay in the cast as the answering voice, without the lead role ([parts.md](parts.md)).
- A wordless chorus (`vox: "instrument"`, or the `choir` and `vox2` synths) may sound in all three.

## The pool

`engine/genres/caroling_crooner/pool.json`. **What the pool plays** (`engine/genres/caroling_crooner/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `archtop_guitar` (`guitar.archtop.shinyguitar`), `upright_bass` (`bass.upright.meatbass.pizz`), `kit` (`kit.jazz.virtuosity`), `strings_section` (`strings.ensemble.vsco`), `trombones` (`trombone.vsco.sus`), `flute` (`flute.vsco`), `glockenspiel` (`glockenspiel.vcsl`), `chimes` (`chimes.vcsl`), `sleigh_bells` (`perc.sleighbells.vcsl`), `harp` (`harp.vcsl`). Own synths: `lead_tenor_sax`, `lead_trumpet`, `lead_vibraphone`, `lead_violin`, `trumpets`, `clarinet`, `celesta`, `kit_brushes`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Per role: [README.md](README.md) "Instrument roles". The wordless chorus has no positive definition (the engine's `choir` and `vox2choir`, or a singer track with `vox: "instrument"`, are named directly); the harp is now the sampled VCSL harp.

## Nearest wrong sounds (palette.general.R10 reads this list)

- an electric or synth bass; a kick with a sub [R: reference.md "Carried from the jazz research"];
- a snare backbeat on 2 and 4, or a drum machine: that is the rock-and-roll Christmas single or the modern pop Christmas hit, not this record [I; the pop hits are a different production: reference.md "Not this genre"];
- a "big, shouting band" over the lead: "Too many big, shouting bands overpowering singers is my chief complaint" [V: Marty Paich, quoted in "Marty Paich: Arranging for Vocalists"];
- strings and wordless chorus laid on so thick that the track becomes "musical wallpaper" (a reviewer's phrase for Gleason's record) [V: hipchristmas.com];
- a church organ and a cathedral reverb: that is `caroling` [R: docs/genres/caroling/];
- sleigh bells from the first bar to the last (a colour used as a bed) [I];
- brushes as a constant hiss (the "static" of sessions 022 and 023) [R: docs/genres/jazz_swing_combo/palette.md].

## The static guard (carried from the swing combo)

The brush sweep is a continuous noise; unfiltered it carried about half of a mix's energy above 3 kHz in sessions 022 and 023 and the owner heard "static" [R: docs/genres/jazz_swing_combo/palette.md, measured there]. The guard for the engine's own brushes, hi-hat and ride (hand-tuned on two tracks of that genre): sweep low-pass 2800 Hz at 24 dB/oct and high-pass 300 Hz; tap high-pass 350 Hz, low-pass 6000 Hz; hi-hat foot high-pass 600 Hz, low-pass 6500 Hz; ride low-pass 9000 Hz. **Sleigh bells are a second bright, noise-like source** and are held to the same measured check, not to a filter list [I].

## Rules

- **palette.caroling_crooner.R1** [tool] The cast has the record's four layers: one lead (in `vocal_ready` the muted guide track; in `voice` the singer), a rhythm section (exactly one bass, a drummer, at least one comping instrument) and at least one orchestral family (`strings`, `low-strings`, `brass`, `pad` or `choir`). *Check:* `palette.crooner_cast`. *Source:* Wikipedia "The Christmas Song"; Sound On Sound, Inside Track [V]; the counts are hand-tuned.
- **palette.caroling_crooner.R2** [tool] One to three seasonal colours are cast (sleigh bells, celesta, glockenspiel, chimes, harp), each named in `palette.marks.colour` where its role or instrument name does not say so. *Check:* `palette.seasonal_colour`. *Source:* Hodgers [V]; "Bells of all kinds—sleigh, tubular, and glockenspiel—chime in countless Christmas tunes" [V: Mental Floss]; the band of one to three is hand-tuned, so the check warns.
- **palette.caroling_crooner.R3** [tool] Own-synth brushes, hi-hat foot and ride carry the static-guard filters above, or tighter ones. The filters are track `fx`, which the Mix layer owns (own synths take no instrument fx): Palette names them in a ledger lock, Mix applies them, and the check runs at both steps (a warn at Palette until Mix has applied them). *Check:* `palette.static_guard`. *Source:* sessions 022, 023 of the swing combo [R]; values hand-tuned.
- **palette.caroling_crooner.R4** [tool] In the audition loop the brush sweep is at least 12 dB under the lead by stem level. *Check:* `clarity.noise_bed`. *Source:* measured on session 023 [R: docs/genres/jazz_swing_combo/palette.md]; the line is hand-tuned.
- **palette.caroling_crooner.R5** [tool] The bass is the only low source: below 100 Hz the kick stem is at least 6 dB under the bass stem and no other stem has energy there. *Check:* `clarity.low_end_owner`. *Source:* the upright's body resonance at 60-70 Hz, "the kick stays soft ... never a sub" [R: docs/JAZZ.md "Low end and top end"]; the catalogue's lean low end (reference.md) [R]; the 6 dB is hand-tuned.
- **palette.caroling_crooner.R6** [judge] Outside `voice` mode no track sings words: every singer track is declared `vox: "instrument"`, has a pad or answer role, and is not the lead. *Source:* V2 section 9 (owner, 2026-12-01) [R].
- **palette.caroling_crooner.R7** [judge] The palette names one shared room and at most one further space (a chamber or plate for the lead), and says which sources go to which. *Source:* Sound On Sound, Inside Track (room microphones and the Capitol chambers) [V]; the count is carried from the swing combo [R].
- **palette.caroling_crooner.R8** [guide] Choose the lead for the feeling and its register first, then the answering voice (the instrument that fills its rests), then the pad. Three functions, three different colours. *Source:* [I] from the fills-and-pads practice in [parts.md](parts.md).
- **palette.caroling_crooner.R9** [guide] Set the lead's soft end first: the whole record lives there. "A smooth, intimate style" is what the microphone made possible [V: Wikipedia "Crooner"].
- **palette.caroling_crooner.R10** [guide] Cast the seasonal colour as punctuation: decide where it sounds (the introduction, the turnarounds, the ending) before deciding how it sounds. *Source:* the celesta "in the beginning" of the 1947 "White Christmas" [V].
- **palette.caroling_crooner.R11** [guide] A piano that comps needs a hammer: move its level, not its velocities under about 0.5. *Source:* session 027 of the swing combo [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the four layers, the roles, the static guard as caps, the colour band. Free: which lead, which orchestral families, which colours, and every tone parameter.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| palette.general.R3 | core roles: `lead` or `vocal`, `bass`, `keys` or `guitar`, and one of `strings`, `brass`, `pad`, `choir` | above |
| palette.general.R5 | low-end roles `bass` and `kick`; sub line 100 Hz | docs/JAZZ.md [R]; hand-tuned |
| palette.general.R6 | lead bite: the shared default | shared |
| palette.general.R8 | curve `caroling_crooner`; the sources to watch are the brushes, the hi-hat and the sleigh bells | above |

## Shared rules, overridden

- palette.general.R1: changed to `warn`. Reason: the wordless chorus has no bank definition, so the engine synth named directly for it (`choir`, `vox2choir`, a singer track) would fail the check by construction (docs/steps/README.md "Rule room", point 3). It returns to `error` when the pool has a chorus definition. `palette.in_pool` is `"warn"`.
- palette.general.R4: off. Reason: the record has no stacks; a doubling (celesta on the tune, flutes over the strings) is an orchestration decision of Parts, with separate tracks. `clarity.stack_overlap` is `"off"`.
- palette.general.R9: off. Reason: as above; there is no stack whose layers could state what they supply.

## Ledger block, additions

- **Decisions:** the cast by layer and role; the lead and why; the answering voice; the seasonal colours and where each is meant to sound; the spaces.
- **Locked:** the cast; the lead's sounding range (Song reads it for the key); the static-guard preset.
- **Open items:** roles filled by an engine instrument because the pool wants a sampled one.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.crooner_cast` (new) | the cast by role: bass tracks, drum voices, compers, lead tracks, orchestral families | one bass; a drummer; at least 1 comper; exactly 1 lead; at least 1 orchestral family; error | the reference records [V]; hand-tuned counts | R1 |
| `palette.seasonal_colour` (new) | tracks that are a seasonal colour (`palette.marks.colour`, the role `bells`, or the instrument's name) | 1 to 3; warn | Hodgers; Mental Floss [V]; hand-tuned | R2 |
| `palette.static_guard` | filters on own-synth brush, hat and ride tracks | as the swing combo; warn | sessions 022, 023; hand-tuned | R3 |
| `clarity.noise_bed` (also Groove, Mix) | the sweep stem under the lead stem | at least 12 dB under; error | session 023; hand-tuned | R4 |
| `clarity.low_end_owner` | energy below the sub line per stem | sub line 100 Hz; kick 6 dB under the bass; warn | docs/JAZZ.md; hand-tuned | R5 |
| `clarity.role_empty` | core roles in the audition loop | as above; error | above | shared R3 |
| `palette.in_pool` | instruments against the pool | warn | this file | (shared R1, changed) |
| `palette.roles_declared`, `palette.lead_bite`, `phone.top_end`, `ring.tone` | as shared | shared defaults | shared | shared R2, R6-R8 |
| `clarity.stack_overlap` | n/a | off | this file | (shared R4, off) |

## Sources

- [V] Wikipedia, "The Christmas Song", "White Christmas (song)", "Crooner", "Bobby Hackett", "Christmas Wonderland", "Christmas Album (Herb Alpert album)"; Sound On Sound, "Inside Track: Michael Bublé"; Space Age Pop, "Bobby Hackett"; hipchristmas.com on Jackie Gleason; big10inchrecord, "Christmas with Kaempfert"; J. Hodgers, Trinity College Dublin; Mental Floss; "Marty Paich: Arranging for Vocalists" (URLs and reading dates in [reference.md](reference.md) "Sources").
- [R] docs/genres/jazz_swing_combo/palette.md and brief.md (the static guard, the tenor in the voice's role); docs/JAZZ.md; docs/genres/caroling/; docs/v2/instrument-research.md; docs/V2.md section 9.
