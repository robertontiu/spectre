# Caroling reference: public-domain carols and the two verified melodies

Used by [../melody.md](../melody.md) and [../brief.md](../brief.md). The underlay tables (syllables on notes) are needed only in `voice` mode; the phrase boundaries are needed in every mode.

Carried **verbatim** from `docs/CAROLING.md` (v1, lines 362-448) on 2026-11-30, so that nothing is lost when the v1 doc is retired. Paths such as `docs/...` and `examples/...` are repository paths. Step agents do not read this file whole: the step configs cite the section they need.

---

## Public-domain carols (melody AND words published before 1929)
Dates come from the linked references (the Wikipedia list of carols, hymnary.org, the carol books); "to confirm" marks a date not checked in a source during this research. Confirm every date again when a carol is verified.

Rule for every Spectre track: a quoted carol must be public domain as melody and words (published before 1929); later arrangements, harmonizations and translations are not (write your own harmony). **Only the two carols under "Verified melodies" may be quoted as they stand**; any other carol in this list needs the same verification (two independent scores, an engine check, a phrase table) before a session quotes it, or the producer writes an original melody in the idiom.

| carol | words | melody | status |
|---|---|---|---|
| **It Came Upon the Midnight Clear** | Edmund H. Sears, 1849 (Massachusetts) | CAROL, Richard Storrs Willis, 1850 (*Church Chorals and Choir Studies*) | **verified below**; American text and tune ([hymnary.org](https://hymnary.org/tune/carol_willis)) |
| **The First Nowell** | traditional (Gilbert 1823; Sandys 1833) | traditional (Sandys 1833) | **verified below** ([Gresham](https://www.gresham.ac.uk/node/13042); [Wikipedia list](https://en.wikipedia.org/wiki/List_of_Christmas_carols)) |
| Silent Night | Joseph Mohr 1818; English John Freeman Young 1859 | Franz Xaver Gruber 1818, published 1833; the sung version differs "slightly (particularly in the final strain)" from Gruber's | candidate; verify which version ([Wikipedia](https://en.wikipedia.org/wiki/Silent_Night); [hymnary.org](https://hymnary.org/tune/stille_nacht_gruber)) |
| Hark! The Herald Angels Sing | Charles Wesley 1739 (altered by Whitefield, Madan) | Felix Mendelssohn (adapted; dates of the adaptation to confirm) | candidate ([list](https://en.wikipedia.org/wiki/List_of_Christmas_carols)) |
| O Come, All Ye Faithful | J. F. Wade c. 1743; English Frederick Oakeley 1841 | ADESTE FIDELES, Wade c. 1743-51 | candidate |
| Joy to the World | Isaac Watts 1719 | ANTIOCH, adapted by Lowell Mason from Handel (19th century; date to confirm) | candidate ([hymnary.org](https://hymnary.org/tune/antioch_handel)) |
| O Little Town of Bethlehem | Phillips Brooks 1867-68 | ST. LOUIS, Lewis H. Redner 1868 (published by 1894) | candidate; American ([hymnary.org](https://hymnary.org/tune/st_louis_redner)) |
| We Three Kings | John Henry Hopkins (published 1863) | Hopkins | candidate; American |
| Jingle Bells | James Lord Pierpont, "The One Horse Open Sleigh", Boston 1857 | Pierpont 1857; the familiar chorus is a later variant (recorded by 1898, still before 1929) | candidate; secular ([Wikipedia](https://en.wikipedia.org/wiki/Jingle_Bells)) |
| God Rest Ye Merry, Gentlemen | traditional (Sandys 1833; Rimbault 1847) | traditional (minor) | candidate; Hutchins 1916 prints it twice (carols 509, 722) |
| Good King Wenceslas | J. M. Neale 1853 | TEMPUS ADEST FLORIDUM (Piae Cantiones 1582) | candidate; Mutopia has Hutchins's 1916 setting |
| Here We Come A-wassailing | traditional (Yorkshire), Bramley & Stainer 1871 | traditional | candidate; the door-to-door song ("we are not daily beggars that beg from door to door, but we are neighbours' children whom you have seen before"); Hutchins carol 670 |
| Deck the Halls | English words Thomas Oliphant 1862 | Welsh "Nos Galan" (traditional; date to confirm) | candidate |
| What Child Is This? | William Chatterton Dix 1865 | "Greensleeves" (16th century) | candidate |
| Angels We Have Heard on High | French 1842; English James Chadwick 1862 | "Les Anges dans nos campagnes" (1842 publication) | candidate; **not** Edward Shippen Barnes's later arrangement ([Wikipedia](https://en.wikipedia.org/wiki/Angels_We_Have_Heard_on_High)) |
| Go Tell It on the Mountain | African American spiritual, published 1901-1909 (Work; Fenner 1909) | spiritual | candidate ([Wikipedia](https://en.wikipedia.org/wiki/Go_Tell_It_on_the_Mountain_(song))) |
| Up on the Housetop | Benjamin Hanby (1860s; date to confirm) | Hanby | candidate |
| **Not usable as sung** | | | "We Wish You a Merry Christmas": the familiar West Country tune was unknown before Arthur Warrell's 1935 arrangement (Oxford University Press) ([Wikipedia](https://en.wikipedia.org/wiki/We_Wish_You_a_Merry_Christmas)); "Carol of the Bells": Wilhousky's English words (1936) are copyrighted, Leontovych's melody (before 1916, published in Ukraine) is older ([Wikipedia](https://en.wikipedia.org/wiki/Carol_of_the_Bells)); everything from the 1930s on (Rudolph, White Christmas, Winter Wonderland, Let It Snow, The Little Drummer Boy, ...) |

## Verified melodies
Both melodies were read from two independent public-domain scores, compared note by note with a third machine-readable source, and played back by the engine and pitch-tracked. They are in `examples/caroling/check/melodies.py` (the strings below), with a piano check render `examples/caroling/carols-check.mp3` (CAROL at 84 bpm, then THE FIRST NOWELL at 104 bpm) and `examples/caroling/project.json`.

**The grid.** A carol bar of three beats is **12 steps** (4 carol bars = 3 engine bars). CAROL is in 6/8: an eighth = 2 steps, the engine bpm counts the carol's quarter notes (dotted quarter = bpm / 1.5; 84 bpm = dotted quarter 56). THE FIRST NOWELL is in 3/4: a quarter = 4 steps, bpm = quarter notes. Each tune has a one-bar pickup pattern (the upbeat sits at the end of that bar) and a body pattern whose step 0 is the first downbeat; carol bar *n* starts at step 12(*n*-1). Carol barlines therefore fall inside engine bars: count phrases in steps, not engine bars. Change key with the track's `"transpose"`. Drums and chord stabs that should follow the carol's bars need the same 12-step thinking (e.g. a 3-engine-bar pattern = 4 carol bars).

### It Came Upon the Midnight Clear (CAROL, R. S. Willis 1850; words E. H. Sears 1849). B-flat major, 6/8, 16 bars + upbeat
```
"carol_pickup": {"bars": 1, "<track>": "14:F4:2"}
"carol": {"bars": 12, "<track>": "0:D5:4 4:C5:2 6:C5:2 8:Bb4:2 10:G4:2 12:F4:4 16:G4:2 18:F4:4 22:F4:2 24:G4:2 26:A4:2 28:Bb4:2 30:Bb4:2 32:C5:2 34:D5:2 36:C5:10 46:F4:2 48:D5:4 52:A4:2 54:C5:2 56:Bb4:2 58:G4:2 60:F4:4 64:G4:2 66:F4:4 70:F4:2 72:G4:4 76:G4:2 78:A4:2 80:G4:2 82:F4:2 84:Bb4:10 94:D5:2 96:D5:4 100:D4:2 102:D4:2 104:E4:2 106:F#4:2 108:G4:4 112:A4:2 114:Bb4:4 118:D5:2 120:C5:2 122:Bb4:2 124:A4:2 126:G4:2 128:A4:2 130:G4:2 132:F4:10 142:F4:2 144:D5:4 148:A4:2 150:C5:2 152:Bb4:2 154:G4:2 156:F4:4 160:G4:2 162:F4:4 166:F4:2 168:G4:4 172:G4:2 174:A4:2 176:G4:2 178:F4:2 180:Bb4:12"}
```
Form: A (lines 1-2, ending on the dominant), A' (lines 3-4, ending home), B (lines 5-6, "Peace on the earth": the low D4 and the rising chromatic F#4-G4 line, ending on F), A' (lines 7-8). Range D4-D5.

**Quote by phrase, not by bar.** Every line begins on an eighth-note upbeat (the last eighth of the previous bar). Each phrase runs from its own upbeat to its last note; drop the next line's upbeat:

| line | text (stanza 1, Hutchins 1916) | notes | syllables on notes (melismas joined with `_` style) |
|---|---|---|---|
| 1 | It came upon the midnight clear, | `carol_pickup` + `carol` 0-21 (ends 18:F4 "clear"; drop 22:F4 "That") | It F4 / came D5 / up- C5 / -on C5-Bb4 / the G4 / mid- F4 / -night G4 / clear F4 |
| 2 | That glorious song of old, | 22-45 (ends 36:C5:10 "old"; drop 46) | That F4 / glo- G4-A4 / -rious Bb4 / song Bb4-C5 / of D5 / old C5 |
| 3 | From angels bending near the earth | 46-69 (ends 66:F4; drop 70) | From F4 / an- D5 / -gels A4 / bend- C5-Bb4 / -ing G4 / near F4 / the G4 / earth F4 |
| 4 | To touch their harps of gold: | 70-93 (ends 84:Bb4:10; drop 94) | To F4 / touch G4 / their G4 / harps A4-G4 / of F4 / gold Bb4 |
| 5 | "Peace on the earth, good will to men, | 94-117 (ends 114:Bb4; drop 118) | Peace D5 / on D5 / the D4 / earth D4-E4 / good F#4 / will G4 / to A4 / men Bb4 |
| 6 | From heaven's all-gracious King;" | 118-141 (ends 132:F4:10; drop 142) | From D5 / then C5 Bb4 A4 G4 A4 G4 for "heav'n's all-gracious" / King F4. The scan does not show the melismas of this bar clearly: play it, or set your own underlay and say so in the journal |
| 7 | The world in solemn stillness lay | 142-165 (ends 162:F4; drop 166) | The F4 / world D5 / in A4 / sol- C5-Bb4 / -emn G4 / still- F4 / -ness G4 / lay F4 |
| 8 | To hear the angels sing. | 166-191 (ends 180:Bb4:12) | To F4 / hear G4 / the G4 / an- A4-G4 / -gels F4 / sing Bb4 |

Lines 1, 3 and 7 share their shape; lines 2, 4 and 8 answer it. Other stanzas (Hutchins): 2 "Still through the cloven skies they come", 3 "O ye, beneath life's crushing load", 4 "For lo! the days are hastening on"; stanza 3 ("O rest beside the weary road, and hear the angels sing") is the most human one.

**Sources and checks (CAROL).**
- *Carols Old and Carols New* (C. L. Hutchins, Boston: Parish Choir, 1916), carol 607, p. 491, B-flat, 6/8, SATB, stanzas 1-4 ([archive.org scan, leaf 523](https://archive.org/details/carolsoldcarolsn00hutc/page/n523)): read bar by bar for pitches, rhythm, ties and the stanza 1 underlay.
- hymnary.org, tune CAROL: incipit **5 3 2 2 1 6 5 6 5 5 6 7 1 1 2**, one hymnal (LDS 1985) **5 3 7 2 1** ([hymnary.org](https://hymnary.org/tune/carol_willis)).
- Mutopia Project, "Carol (hymntune)", typeset from cyberhymnal.org, public domain ([carol.mid / carol.ly](https://www.mutopiaproject.org/ftp/WillisRS/carol/), MD5 of carol.mid a779e06106657fbec961e67f475b4534, kept outside the repo in ~/.cache/spectre/refs/carols/).
- **The one disagreement:** the second note of line 1 ("up-") is C5 in Hutchins and in hymnary's standard incipit, A4 in Mutopia (and the LDS hymnal). Lines 3 and 7 have A4 in every source. The block keeps **C5** (two sources against one).
- `examples/caroling/check/check_midi.py`: the block against Mutopia's soprano: 65/66 notes at the same pitch and onset, the miss being that note; Mutopia's slurs on one pitch (re-struck in its MIDI) are tied in the scores and merged.
- `examples/caroling/check/check_render.py`: the engine's piano render pitch-tracked (pYIN): **66/66** notes at the written pitch.

### The First Nowell (traditional; Sandys 1833; as in Bramley & Stainer 1871). D major, 3/4, 24 bars + upbeat
```
"nowell_pickup": {"bars": 1, "<track>": "12:F#4:2 14:E4:2"}
"nowell": {"bars": 18, "<track>": "0:D4:6 6:E4:2 8:F#4:2 10:G4:2 12:A4:8 20:B4:2 22:C#5:2 24:D5:4 28:C#5:4 32:B4:4 36:A4:8 44:B4:2 46:C#5:2 48:D5:4 52:C#5:4 56:B4:4 60:A4:4 64:B4:4 68:C#5:4 72:D5:4 76:A4:4 80:G4:4 84:F#4:8 92:F#4:2 94:E4:2 96:D4:6 102:E4:2 104:F#4:2 106:G4:2 108:A4:8 116:B4:2 118:C#5:2 120:D5:4 124:C#5:4 128:B4:4 132:A4:8 140:B4:2 142:C#5:2 144:D5:4 148:C#5:4 152:B4:4 156:A4:4 160:B4:4 164:C#5:4 168:D5:4 172:A4:4 176:G4:4 180:F#4:8 188:F#4:2 190:E4:2 192:D4:6 198:E4:2 200:F#4:2 202:G4:2 204:A4:8 212:D5:2 214:C#5:2 216:B4:8 224:B4:4 228:A4:8 236:A4:4 240:D5:4 244:C#5:4 248:B4:4 252:A4:4 256:B4:4 260:C#5:4 264:D5:4 268:A4:4 272:G4:4 276:F#4:12"}
```
Form: verse = two identical 8-bar halves (bars 1-16), chorus 8 bars (bars 17-24) that opens like the verse and ends on "Born is the King of Israel". The whole tune circles the same four-bar descent (D C# B A); range D4-D5.

| phrase | text (stanza 1, Stainer 1871) | notes | syllables on notes |
|---|---|---|---|
| v1 | The first Nowell the Angel did say | `nowell_pickup` + `nowell` 0-43 (ends 36:A4:8 "say"; drop 44, 46 "Was to") | The F#4-E4 / first D4-E4 / Now- F#4-G4 / -ell A4 / the B4-C#5 / An- D5 / -gel C#5 / did B4 / say A4 |
| v2 | Was to certain poor shepherds in fields as they lay; | 44-91 (ends 84:F#4:8; drop 92, 94 "In") | one syllable per note: Was B4 / to C#5 / cer- D5 / -tain C#5 / poor B4 / shep- A4 / -herds B4 / in C#5 / fields D5 / as A4 / they G4 / lay F#4 |
| v3 | In fields where they lay keeping their sheep, | 92-139 (ends 132:A4:8; drop 140, 142 "On a") | In F#4-E4 / fields D4-E4 / where F#4-G4 / they A4 / lay B4-C#5 / keep- D5 / -ing C#5 / their B4 / sheep A4 |
| v4 | On a cold winter's night that was so deep. | 140-187 (ends 180:F#4:8; drop 188, 190 "Now-") | On B4 / a C#5 / cold D5 / win- C#5 / -ter's B4 / night A4-B4 / that C#5 / was D5-A4 / so G4 / deep F#4 (Hutchins 1916: "freezing so deep") |
| c1 | Nowell, | 188-199 | Now- F#4-E4 / -ell D4-E4 |
| c2 | Nowell, | 200-211 | Now- F#4-G4 / -ell A4 |
| c3 | Nowell, | 212-223 | Now- D5-C#5 / -ell B4 |
| c4 | Nowell, | 224-239 | Now- B4 / -ell A4 (held, re-struck at 236 under one slur) |
| c5 | Born is the King of Israel. | 240-287 (ends 276:F#4:12) | Born D5 / is C#5 / the B4 / King A4-B4 / of C#5 / Is- D5-A4 / -ra- G4 / -el F#4 |

The four "Nowell" calls (c1-c4) each stand alone: a call at the door can be one of them. Other stanzas: 2 "They looked up and saw a Star", 3 "And by the light of that same Star", up to 6 (Stainer; Hutchins prints 6 with small word differences).

**Sources and checks (THE FIRST NOWELL).**
- *Christmas Carols New and Old*, first series (H. R. Bramley and J. Stainer, London: Novello, about 1871), no. VI, pp. 12-13, D major, 3/4 ([archive.org](https://archive.org/details/christmascarolsn00staiiala)): read bar by bar, all 24 bars and the stanza 1 underlay.
- Hutchins 1916, carol 266, E-flat major ([archive.org, leaf 262](https://archive.org/details/carolsoldcarolsn00hutc/page/n262)): the verse agrees with Stainer bar for bar (transposed); the chorus differs in two bars: bar 17 (E-flat half note and two eighths, not the verse's dotted rhythm) and bar 20 (a dotted half instead of a half slurred to a quarter). The block follows Stainer and Mutopia (two against one).
- Mutopia Project, "The First Noel (hymntune)", public domain ([first_noel.mid / .ly](https://www.mutopiaproject.org/ftp/Traditional/first_noel/), MD5 of first_noel.mid bfded4cef3167f399a4fbcec8725536e, outside the repo): **73/73** notes at the same pitch and onset as the block (`check_midi.py`).
- Engine render pitch-tracked: **73/73** (`check_render.py`).
