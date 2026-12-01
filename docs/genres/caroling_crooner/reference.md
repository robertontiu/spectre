# The crooner Christmas record: reference

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

The knowledge behind the step configs of `caroling_crooner`: what was researched and measured for this genre on 2026-12-01, the crooner material carried from the parent genre ([docs/genres/caroling/](../caroling/), v1 [docs/CAROLING.md](../../CAROLING.md), researched 2026-11-24/25), and the swing and mixing knowledge carried from the jazz research ([docs/JAZZ.md](../../JAZZ.md), 2026-11-28). The step configs cite sections of this file by name. Flat genre: what is carried is a copy made at writing time (V2 2.3), not a link.

Labels: the v2 labels of [docs/steps/README.md](../../steps/README.md) ([V], [B], [R], [I], hand-tuned), and inside carried text the v1 labels: **[M]** measured, **[S]** a named source, **[H]** hand-tuned.

## The idiom

- **Crooning.** "A crooner is a singer who performs with a smooth, intimate style that originated in the 1920s." It came with "improved microphones that picked up quieter sounds and a wider range of frequencies than before": before them "singers had to project to the rear seats of a theater"; "The microphone made a more personal style possible." "The crooning style developed among singers who performed with big bands" and "reached its height in the 1940s to late 1960s". The page's classic names: Bing Crosby, Frank Sinatra, Perry Como, Dean Martin, Tony Bennett; for the revival: Harry Connick Jr., who "played a pivotal role in bringing the crooner style back into mainstream media during the late 1980s and 1990s", and Michael Bublé, who "emerged in the early 2000s as a key figure in continuing this revival" (the page flags its modern section as possibly machine-written; the two names are confirmed by the catalogue below) [V: Wikipedia "Crooner"].
- **The Christmas record.** The canon was made by these singers with studio orchestras:
  - Bing Crosby's "White Christmas": "recorded the song with the John Scott Trotter Orchestra and the Ken Darby Singers" (1942); re-recorded in 1947 "with every effort made to reproduce the original recording session", and "recognizable by the addition of flutes and celesta in the beginning"; 3:02 and 3:04 long; "noted for Crosby's whistling during the second chorus" [V: Wikipedia "White Christmas (song)"]. "The second half of the song is performed by a choir", distant and faint [V: Classic FM].
  - Nat King Cole's "The Christmas Song", four recordings: the King Cole Trio alone in June 1946 (piano, guitar, bass); in August 1946 "The King Cole Trio with String Choir", a drummer added, "Charlie Grean, arranger and conductor of 4 string players and a harpist"; in 1953 "using the same arrangement with a full orchestra arranged and conducted by Nelson Riddle" (piano, guitar, bass, drums and harp named); in 1961 "a stereophonic version with another full orchestra arranged and conducted by Ralph Carmichael", "nearly identical to the 1953 version", "the first recorded in stereo" and "generally regarded as definitive" [V: Wikipedia "The Christmas Song"].
  - Frank Sinatra's *A Jolly Christmas from Frank Sinatra* (recorded July 1957 at Capitol Studio A, Hollywood): "features the Ralph Brewster Singers along with an orchestra conducted by Gordon Jenkins"; "Side One features secular holiday tunes, while Side Two has religious Christmas carols"; twelve tracks of 2:00 to 3:29 [V: Wikipedia].
  - The revival: Michael Bublé's *Christmas* (2011; produced by David Foster, Bob Rock and Humberto Gatica; recorded at the Warehouse, Vancouver and Capitol Studios, Hollywood; genres listed "Christmas", "swing", "traditional pop", "easy listening", "jazz"; tracks of 1:59 to 4:24; a reviewer: "smooth and steady, his lines wrap around these familiar pieces like fine ribbon") [V: Wikipedia "Christmas (Michael Bublé album)"].
- **What signals Christmas.** "Certain sounds, too, like sleigh bells, the celeste, the glockenspiel, and a choir also signal the holiday"; the songs share "a major key, an accessible pitch range and a moderate tempo" [V: J. Hodgers, Trinity College Dublin]. "Bells of all kinds—sleigh, tubular, and glockenspiel—chime in countless Christmas tunes"; of the 78 most-streamed Christmas tracks in one analysis (Joe Bennett, Berklee) "95 percent of the tunes are in a major key"; "many of the Christmas classics from the '40s, '50s, and '60s feature" the ii-V-I [V: Mental Floss]. "Sprinkling minor and diminished chords through a song or piece that's otherwise in a major key"; a "scrunchy half diminished chord" (D minor 7 flat 5) named as the Christmas chord [V: Classic FM]. The same analysis is reported with 38 percent of the songs using sleigh bells and 35 percent "a broken triplet rhythm, or 'swing rhythm'" [search summary only: Discover Magazine; the page did not load].
- **Nostalgia is the subject**: "it's not just the lyrics of Christmas songs that are nostalgic, but the music itself" [V: Mental Floss]; "Hearing a romanticised version of family and togetherness can provoke a keener sense of their absence" [V: Hodgers].

## Not this genre

| Neighbour | What differs | Where it lives |
|---|---|---|
| the carol at the door or in church: four-part harmony, bells, brass, organ, no rhythm section | no Groove step; the bass belongs to Harmony; a given tune comes first; a curve 4-6 dB leaner in the low end and 3.5-6.5 dB darker at 4-10 kHz | `caroling` (the parent) |
| the big-band chart: sax, trumpet and trombone sections, solis, a shout chorus | Parts before Groove (the drums set up the horns' figures); the high point is the band's, not the lead's | `jazz_bigband` (its strand `xmas` is the jazz Christmas record) |
| the small jazz combo playing Christmas tunes: a head arrangement and improvised solos | no orchestra; solos; one room | `jazz_swing_combo`, strand `xmas` or `classic` |
| the pop Christmas single: a backbeat, a wall of sound, electric instruments | another production family | not researched here |
| smooth-jazz and new-age Christmas albums | a pop production with a programmed rhythm section | not researched here; two such albums were looked up and left out of the lists |

## Strands

| `strand` | What it is | Measured | When |
|---|---|---|---|
| `null` (default) | a modern recording of the idiom: the revival's sound | 15 albums of 1992-2020, 202 tracks (194 with data) | always, unless the brief asks otherwise (no era named means the modern era: ORCHESTRATION.md standing rule 20) |
| `classic` | the mid-century record as it is heard today: short sides, a lean low end, a rolled-off top, mono or narrow | 14 albums recorded 1942-1968, measured in reissues, 179 tracks (165 with data) | only when the brief asks for the period sound |

The **instrumental** set below is not a strand: it is the evidence for the default lead mode.

## The instrumental record

The default lead mode has no sung words (V2 section 9). The same sound has a long instrumental tradition, usually filed as mood music or easy listening:

- **A cornet or trumpet in the singer's place, over strings.** Bobby Hackett "was a featured soloist on the first ten of the numerous Jackie Gleason mood music albums during the 1950s" [V: Wikipedia "Bobby Hackett"]; Gleason "asked for Hackett by name", "gave Hackett free rein to improvise over the melody", and "a distant and fading coda of Hackett's playing closed out many a Gleason number"; "wistful trumpet solos" [V: Space Age Pop]. Gleason's *Merry Christmas* (Capitol, 1956) is "an orchestral suite": "He lays his trademark strings and wordless choruses on thick", "adding electric celeste ... for flavor", and "the arrangements adhere to a mood (and tempo) for which 'relaxed' is an insufficient modifier, transforming the album - quite intentionally - into musical wallpaper" [V: hipchristmas.com]. No page read credits Hackett on that album track by track.
- **A trumpet with a band and a chorus.** Bert Kaempfert's *Christmas Wonderland* (1963) "is an instrumental Christmas album by Bert Kaempfert and his orchestra", twelve tracks of 2:14 to 3:23 [V: Wikipedia]; its elements: a "growl trumpet", the "knack" bass (a bass guitar plucked high with no sustain), "brass and woodwind choirs" and "wordless choral singing" [V: big10inchrecord]. Herb Alpert's *Christmas Album* (1968): trumpet-led, "a studio choir and string instruments are arranged by Shorty Rogers", ten tracks of 1:50 to 3:56, two of them sung [V: Wikipedia].
- **Other leads on record** (albums looked up for the list below; described from their line-ups, not from pages read [B]): vibraphone with guitar and piano (the George Shearing Quintet; Arthur Lyman), guitar with a big band and strings (Kenny Burrell, 1966), organ with a big band (Jimmy Smith, 1964), a brass choir (Stan Kenton, 1961), the big band itself (the Glenn Miller Orchestra's 1991 record; the Count Basie Orchestra, 2015), piano with vibraphone, flugelhorn and strings (Oscar Peterson, 1995), and the modern trumpet record with orchestra (Chris Botti, 2002).
- **Inside the sung records** the band already takes the tune for a passage: Crosby whistles the second chorus and the chorus sings the second half [V, above].

**What this gives the default mode:** the lead is one instrument with a vocal tone (trumpet or cornet first; then tenor saxophone, vibraphone, guitar, piano, or the strings); the wordless chorus and the celesta are part of the instrumental sound, not a trace of the missing singer; and the risk the sources name is wallpaper.

## The routine of the records

- **An arranger's introduction.** "Nelson Riddle put an introductory riff on to the song and it became a hit" (on "I've Got You Under My Skin"); "He was always able to take a melody composed by someone or other, and make it his own by using the colours of the orchestra, and layering the different sounds" [V: The Irish Times]. Arrangers for pop singers turn the published piano part into an orchestral score, "adding instrumental introductions, new underscoring, and (sometimes) interludes" [search summary only: T. Teachout, Commentary; the page refused the request].
- **The song as a 32-bar chorus**, with an optional sectional verse before it [V: Wikipedia "Thirty-two-bar form"; quotations in [harmony.md](harmony.md)].
- **A passage for the band**, then the lead's return; sometimes a late step up in key ("a truck driver's gear change", a whole step in the page's example) [V: Wikipedia "Modulation (music)"].
- **How many choruses fit.** A 32-bar chorus lasts 73 s at quarter = 105 (the catalogue's median) and 102 s at 75 (a ballad). With an introduction and an ending of about 20 s together, the default strand's median track of 3:31 holds about two and a half choruses at 105 and under two at 75; the classic strand's 2:46 holds two at 105 and one and a half at 75 [I, arithmetic on the measured lengths]. Hence form.caroling_crooner.R2 (one to three).

## How the orchestra is written against the lead

Quotations used by [parts.md](parts.md), all opened 2026-12-01:
- Tom Walsh: "The horns fill in the gaps, usually punctuating rhythmically in between vocal entries." "If there are horns underneath a vocal, it's usually long-note or pad-based material so as not to detract from the vocal line." "Know when to break out from unison (or unison octave) lines into voiced chords for maximum impact." "a Harmon mute on trumpet can add a nice buzz to certain lines". Wayne Jackson: "Don't step on the singer." Steve Sidwell: "You have to be sensitive to the chord structure and the vocals in particular." [V: Sound On Sound, "Top Brass" part 4]
- Marty Paich: too much writing lets bands "clutter up a number and get in a singer's way"; "Too many big, shouting bands overpowering singers is my chief complaint"; "I sit down for a week and listen carefully to what the singer's previously done"; "I like to take an arrangement and go over it with the singer so he or she feels what I'm trying to do" [V: "Marty Paich: Arranging for Vocalists"].
- Evan Rogers on backgrounds behind a soloist: "Here I've tried to keep them out of the way of any soloing that might be happening while keeping interest. There's a lot of unison and octaves apart from when chords are needed to keep the texture light."; "Don't clutter up the backgrounds so much the soloist has to fight them."; "They usually begin the second time around the A section"; "They help add excitement to the A theme's repetition and build the solo up." [V: E. Rogers, "Solos & Backgrounds"]
- The session and the mix of a revival record (Humberto Gatica): [mix.md](mix.md) "How the reference mixes are built" [V: Sound On Sound, "Inside Track"].

No source read gives numbers for any of this (how many bars of fill, how far a singer lies behind the beat). The thresholds in the configs are hand-tuned and say so.

## Catalogue measurements

**Method** (2026-12-01, the repo's route: [data/README.md](../../../data/README.md)). Album lists by strand in `data/catalogue_references.json` (`albums.caroling_crooner`; identifiers only), MusicBrainz releases, AcousticBrainz low-level data (Bark bands, ReplayGain, tempo, key, dynamic complexity; CC0; no audio is downloaded). `python3 tools/catalogue_stats.py albums caroling_crooner` prints the table (without the last column) and the strand summaries; `tools/refcurve.py catalogue` builds the curves (`targets.caroling_crooner`, `targets.caroling_crooner_classic`; `python3 tools/catalogue_stats.py targets` prints the commands). Dynamic complexity per album and the instrumental comparison curves came from a short script over the same records (not kept; tracks under 60 s left out there). Est. LUFS = -23.7 - ReplayGain (±1-2 dB). Tempo is Essentia's estimate folded into 70-140; it halves and doubles on swing and on ballads and is a rough guide only.

**How the lists were made.** 68 albums were looked up by artist and title. 14 had no AcousticBrainz data or too little (among them Kaempfert's and Al Hirt's Christmas albums, Percy Faith, Boots Randolph, Lou Rawls, the Ramsey Lewis Trio). Of the 54 with data, 15 were left out: five second albums or compilations of singers already listed, and ten records of another kind (a rockabilly big band, two smooth-jazz records, two piano trios and a jazz jam, two records on which a studio chorus sings the words, an orchestra with no rhythm section, a New Orleans jazz record). With the Como compilation of v1's set, forty are measured. Four of the classic albums are from v1's crooner set of seven releases (Crosby, Cole, Andy Williams, Como; one edition each, where v1 had two editions of three of them), and Bublé's 2011 album is v1's "current retro" record.

**Limits.**
- AcousticBrainz stopped taking submissions in 2022 and holds users' own files, CD rips and lossy files alike (21-30% lossless here).
- **The classic strand is measured on reissues**: the loudness and the extremes of the spectrum are the reissue masters', not the original pressings' ("The Christmas Song" measures -23.3 LUFS in its original transfer and -14.1 in the 1999 remaster: iZotope 2025, via docs/CAROLING.md [R]).
- **Every album of the two strands is sung.** The default lead mode is instrumental; the instrumental set is the check on that, and it is the weakest of the three: 11 albums over sixty years, 125 tracks with data, from a quintet to a big band.
- Five revival albums are also in v1's `jazz_bigband` list (docs/JAZZ.md).
- The selection is this research's. Nobody publishes a list of "crooner Christmas records".

| strand | album (first release; year and id of the MusicBrainz release measured) | tracks (with AcousticBrainz data) | median length (middle half) | tempo median (range), folded into 70-140 | est. LUFS median (range) | minor keys | dynamic complexity |
|---|---|---|---|---|---|---|---|
| classic | Bing Crosby, *Merry Christmas* (1945; 1995, 7bf4f9a8) | 12 (10) | 2:51 (2:43 to 3:00) | 98 (78 to 122) | -15.3 (-17.4 to -12.1) | 1/10 | 4.7 |
| classic | Nat King Cole, *The Christmas Song* (1963; 1986, 2910ed7b) | 14 (14) | 2:05 (1:51 to 2:50) | 103 (74 to 136) | -13.9 (-24.1 to -11.0) | 2/14 | 5.2 |
| classic | Andy Williams, *The Andy Williams Christmas Album* (1963; 2004, 1ce6af91) | 12 (11) | 2:38 (2:28 to 3:12) | 92 (75 to 139) | -15.6 (-20.7 to -11.8) | 3/11 | 4.2 |
| classic | Perry Como, *A Perry Como Christmas* (2001; 2001, 1aebbbf0) | 22 (19) | 3:01 (2:38 to 3:35) | 98 (74 to 133) | -13.6 (-17.6 to -9.7) | 6/19 | 5.0 |
| classic | Frank Sinatra, *A Jolly Christmas From Frank Sinatra* (1957; 1999, e6789298) | 14 (13) | 2:41 (2:26 to 3:03) | 112 (72 to 140) | -15.1 (-26.1 to -14.1) | 0/13 | 5.3 |
| classic | Dean Martin, *A Winter Romance* (1959; 1959, 1a6a2936) | 12 (12) | 2:36 (2:21 to 3:02) | 130 (72 to 139) | -14.3 (-17.4 to -12.3) | 2/12 | 4.8 |
| classic | Dean Martin, *The Dean Martin Christmas Album* (1966; 2017, ac0a96cb) | 10 (7) | 2:27 (2:17 to 2:43) | 102 (71 to 135) | -13.4 (-19.2 to -8.8) | 1/7 | 4.7 |
| classic | Johnny Mathis, *Merry Christmas* (1958; 1958, c2860d90) | 12 (12) | 3:42 (3:16 to 4:00) | 103 (86 to 133) | -16.8 (-19.4 to -11.4) | 6/12 | 3.8 |
| classic | Ella Fitzgerald, *Ella Wishes You a Swinging Christmas* (1960; 1989, b24ae333) | 12 (11) | 2:56 (2:24 to 3:01) | 112 (74 to 132) | -11.7 (-16.1 to -7.6) | 2/11 | 4.1 |
| classic | Tony Bennett, *Snowfall: The Tony Bennett Christmas Album* (1968; 1994, 4344f335) | 11 (11) | 2:37 (2:13 to 2:58) | 124 (77 to 139) | -13.4 (-18.6 to -9.4) | 1/11 | 4.9 |
| classic | Peggy Lee, *Christmas Carousel* (1960; 2010, 1fdfa5c2) | 12 (10) | 2:27 (2:10 to 2:42) | 110 (76 to 123) | -12.0 (-15.7 to -10.3) | 0/10 | 4.7 |
| classic | Doris Day, *The Doris Day Christmas Album* (1964; 1964, bd6c726a) | 12 (12) | 2:56 (2:44 to 3:06) | 98 (74 to 132) | -10.8 (-16.0 to -9.3) | 2/12 | 5.1 |
| classic | Andy Williams, *Merry Christmas* (1965; 1965, d3e45f9b) | 12 (11) | 2:43 (2:13 to 3:21) | 107 (70 to 136) | -14.1 (-17.2 to -12.6) | 4/11 | 4.6 |
| classic | Jack Jones, *The Jack Jones Christmas Album* (1964; 1964, ad689bfb) | 12 (12) | 2:42 (2:28 to 3:09) | 113 (96 to 136) | -14.0 (-15.7 to -13.1) | 3/12 | 5.1 |
| revival | Mel Tormé, *Christmas Songs* (1992; 1992, 3f7f07bb) | 16 (16) | 3:51 (3:25 to 4:15) | 92 (71 to 137) | -16.5 (-26.8 to -14.1) | 7/16 | 7.0 |
| revival | Harry Connick, Jr., *When My Heart Finds Christmas* (1993; 1993, 7f95fc4f) | 14 (14) | 3:46 (3:16 to 4:38) | 113 (73 to 136) | -14.6 (-19.5 to -11.9) | 2/14 | 6.3 |
| revival | Natalie Cole, *Holly & Ivy* (1994; , a5164e01) | 12 (10) | 3:37 (3:20 to 4:22) | 91 (72 to 130) | -14.0 (-16.7 to -11.6) | 2/10 | 6.0 |
| revival | Rosemary Clooney, *White Christmas* (1996; 1996, b21c634f) | 21 (20) | 2:47 (1:26 to 3:31) | 106 (71 to 140) | -13.7 (-17.4 to -11.0) | 1/20 | 5.3 |
| revival | Barry Manilow, *A Christmas Gift of Love* (2002; 2002, e4ee311e) | 11 (11) | 2:46 (2:26 to 3:10) | 90 (81 to 137) | -11.7 (-15.5 to -10.5) | 2/11 | 4.0 |
| revival | Harry Connick, Jr., *Harry for the Holidays* (2003; 2003, a8bbfcd5) | 17 (16) | 3:49 (3:27 to 4:42) | 108 (80 to 139) | -11.4 (-14.2 to -9.7) | 3/16 | 5.5 |
| revival | Diana Krall, *Christmas Songs* (2005; 2005, 5fad0797) | 12 (12) | 3:38 (3:23 to 4:12) | 101 (73 to 133) | -12.2 (-15.1 to -9.4) | 0/12 | 5.4 |
| revival | Michael Bublé, *Let It Snow!* (2003; 2005, eb6702eb) | 5 (5) | 3:41 (3:40 to 3:59) | 105 (72 to 136) | -10.8 (-11.5 to -10.1) | 0/5 | 6.5 |
| revival | Tony Bennett, *A Swingin' Christmas* (2008; 2008, e42df9d5) | 11 (10) | 3:22 (2:54 to 3:46) | 122 (91 to 136) | -10.6 (-13.9 to -9.2) | 1/10 | 4.8 |
| revival | Michael Bublé, *Christmas* (2011; 2011, a8e3dc79) | 16 (16) | 3:32 (2:52 to 3:51) | 85 (71 to 139) | -10.1 (-20.2 to -7.4) | 0/16 | 4.7 |
| revival | Rod Stewart, *Merry Christmas, Baby* (2012; 2012, 43238967) | 16 (16) | 3:42 (3:21 to 3:50) | 95 (71 to 137) | -9.7 (-11.4 to -8.4) | 3/16 | 4.6 |
| revival | Johnny Mathis, *Sending You a Little Christmas* (2013; 2013, 1ac8afb4) | 12 (12) | 3:38 (3:22 to 3:54) | 93 (76 to 132) | -10.8 (-13.4 to -9.7) | 0/12 | 5.3 |
| revival | Seth MacFarlane, *Holiday for Swing!* (2014; 2014, 42e45c89) | 13 (12) | 3:02 (2:46 to 3:55) | 122 (74 to 140) | -9.8 (-16.5 to -9.0) | 4/12 | 6.1 |
| revival | Kurt Elling, *The Beautiful Day* (2016; 2016, 3d477bca) | 14 (14) | 3:48 (2:10 to 5:53) | 96 (76 to 140) | -14.6 (-23.0 to -11.9) | 4/14 | 6.6 |
| revival | Jamie Cullum, *The Pianoman at Christmas* (2020; 2020, 0fb0a90c) | 12 (10) | 3:29 (3:17 to 4:36) | 115 (76 to 137) | -11.5 (-15.0 to -9.0) | 2/10 | 5.7 |
| instrumental | Jackie Gleason, *Merry Christmas* (1956; 1956, 749ced36) | 14 (5) | 2:55 (2:43 to 3:24) | 128 (87 to 140) | -17.7 (-18.2 to -14.0) | 1/5 | 4.7 |
| instrumental | Stan Kenton, *A Merry Christmas!* (1961; , c0df343f) | 12 (11) | 2:12 (1:57 to 2:42) | 120 (77 to 135) | -16.1 (-19.3 to -14.7) | 3/11 | 5.6 |
| instrumental | Jimmy Smith, *Christmas Cookin'* (1964; 1992, 77048d70) | 10 (9) | 4:26 (3:50 to 5:52) | 89 (72 to 136) | -13.0 (-15.0 to -11.7) | 2/9 | 4.5 |
| instrumental | Kenny Burrell, *Have Yourself a Soulful Little Christmas* (1966; 1966, 9723fc67) | 12 (11) | 3:10 (2:59 to 3:29) | 104 (72 to 132) | -15.4 (-18.1 to -14.2) | 3/11 | 5.4 |
| instrumental | Herb Alpert & the Tijuana Brass, *Christmas Album* (1968; 1988, 14839480) | 10 (10) | 3:10 (3:02 to 3:39) | 82 (76 to 117) | -15.5 (-18.9 to -12.6) | 3/10 | 5.6 |
| instrumental | The Glenn Miller Orchestra, *In the Christmas Mood* (1991; , b3a31f5e) | 17 (15) | 3:34 (3:15 to 4:04) | 79 (72 to 140) | -14.1 (-18.6 to -10.7) | 3/15 | 5.4 |
| instrumental | Oscar Peterson, *An Oscar Peterson Christmas* (1995; 1995, b1310681) | 14 (14) | 3:35 (3:19 to 3:59) | 87 (71 to 129) | -18.6 (-26.8 to -16.2) | 3/14 | 5.2 |
| instrumental | Arthur Lyman, *With a Christmas Vibe* (1996; 1996, f5d4a543) | 13 (9) | 2:12 (2:04 to 2:47) | 114 (72 to 137) | -20.5 (-25.1 to -18.2) | 3/9 | 6.4 |
| instrumental | George Shearing, *Christmas with The George Shearing Quintet* (1998; 1998, 8c50d71f) | 15 (15) | 3:26 (2:50 to 5:43) | 93 (71 to 135) | -27.7 (-31.5 to -21.0) | 4/15 | 5.4 |
| instrumental | Chris Botti, *December* (2002; 2006, b65662d4) | 16 (15) | 4:07 (3:07 to 4:36) | 118 (71 to 133) | -12.4 (-22.3 to -11.3) | 1/15 | 6.1 |
| instrumental | The Count Basie Orchestra, *A Very Swingin' Basie Christmas!* (2015; 2015, a8bd6a77) | 11 (11) | 3:51 (3:30 to 4:41) | 120 (71 to 133) | -10.5 (-13.1 to -9.5) | 1/11 | 4.9 |

**By strand** (median, middle half; `catalogue_stats.py`, tracks counted once per release):

| strand | tracks (with data) | length | tempo (folded 70-140) | est. LUFS | minor keys (Essentia) | dynamic complexity |
|---|---|---|---|---|---|---|
| revival (default) | 202 (194) | **3:31** (3:00 to 4:02) | 104 (83 to 124) | **-12.1** (-14.3 to -10.5) | 16% | **5.4** (4.6 to 6.5) |
| classic | 179 (165) | **2:46** (2:22 to 3:09) | 106 (86 to 123) | **-14.1** (-15.8 to -12.5) | 20% | **4.7** (4.1 to 5.3) |
| instrumental (for comparison) | 144 (125) | 3:21 (2:48 to 4:04) | 104 (78 to 124) | -15.8 (-19.1 to -13.3) | 22% | 5.4 (4.7 to 6.2) |
| all | 525 (484) | 3:11 (2:37 to 3:50) | 105 (82 to 124) | -13.8 (-16.0 to -11.6) | 19% | 5.2 (4.4 to 6.1) |
| for comparison: v1's crooner set (docs/CAROLING.md; 7 releases) | 55 | 2:49 | | -14.1 (-16.1 to -12.5) | | 4.8 (4.3 to 5.4) |
| for comparison: v1 big band / crooner, not Christmas (docs/JAZZ.md) | 67 | 3:31 (2:59 to 4:05) | 123 (111 to 136; folded 80-240) | -11.8 (-16.2 to -9.9) | 17% | 5.2 (4.1 to 6.0) |

**Reading.**
- **Length.** The classic sides are short (2:46; a tenth of them under 2:06): the 78 rpm and early LP format. The revival's tracks are 45 seconds longer (3:31) and equal v1's big-band and crooner records (3:31). The instrumental records sit between (3:21).
- **Loudness.** Three levels: the sung revival records at -12.1, with a clear trend by year (albums of 1992-1996: -16.5 to -13.7; 2002-2008: -12.2 to -10.6; 2011-2014: -10.8 to -9.7); the classic reissues at -14.1 (the same as v1's smaller set); the instrumental records at -15.8, with the widest spread (-27.7 to -10.5 by album).
- **Dynamics.** The classic reissues are pop-dynamic (4.7; v1 measured 4.8 on its seven releases and kept the normal master for them). The revival and the instrumental records measure 5.4, inside the 5.2-6.1 of the acoustic jazz strands that master on the `keep` path [R: docs/JAZZ.md "Dynamics"]. The two loudest revival albums (about -10) are among the least dynamic (4.6).
- **Tempo.** About a third of the tracks fold under 90 (29% classic, 33% revival, 40% instrumental): the ballads. The medians (104-106) and the middle half (83-124) are slower than v1's vocal swing combo (123, 106-143, on a wider fold). The estimate cannot tell a ballad at 70 from a swing tune at 140.
- **Keys.** Essentia labels 16-22% of the tracks minor, against 5% in Bennett's count of streamed hits. Its key estimate confuses relative keys, and these albums carry minor carols that a hit list does not [I]. The home key of an original song is major (harmony.caroling_crooner.R5).

### Tonal balance

`tools/refcurve.py catalogue`, dB re 1 kHz, 1/3-octave curves fitted to the medians of Essentia's Bark bands. Fit residual at most 1.1 dB for both targets (mean 0.3 dB), 1.6 dB for the instrumental set.

| Hz | `caroling_crooner` (revival: 15 albums, 193 tracks, 1992-2020; middle-half width in brackets) | `caroling_crooner_classic` (14 albums, 163 tracks, recorded 1942-1968) | instrumental, all (11 albums, 125 tracks, 1956-2015; no target) | instrumental, 1991-2015 only (6 albums, 79 tracks; thin) | v1's crooner curve (docs/CAROLING.md: 7 releases, 55 tracks) | `caroling_ref` (the parent genre's default) | `jazz_bigband` (v1: 11 albums, 145 tracks, 2003-2020) | `jazz_combo` (v1: 14 albums, 172 tracks, 2013-2021) |
|---|---|---|---|---|---|---|---|---|
| 31.5 | **-15** (7.1) | **-26** (10) | -18 | -15 | -28 | -18.5 | -15.5 | -21 |
| 40 | **-9.5** (5.6) | **-20** (8.7) | -12 | -9 | -21 | -14 | -9.5 | -14 |
| 50 | **-4** (5.6) | **-14** (8.7) | -6.5 | -3 | -15 | -9.5 | -4.5 | -7 |
| 63 | **-0.5** (5.6) | **-9** (8.7) | -2 | +1.5 | -9.5 | -6.5 | -1 | -1 |
| 80 | **+1** (5.6) | **-6** (8.7) | +0.5 | +3 | -6.5 | -4.5 | +0.5 | +2 |
| 100 | **0** (5.7) | **-4.5** (5.5) | +0.5 | +2.5 | -4.5 | -4 | 0 | +2.5 |
| 125 | **-1** (5.7) | **-3.5** (5.5) | -0.5 | 0 | -3.5 | -4.5 | -1 | +1 |
| 160 | **-0.5** (5.4) | **-2** (5.9) | -1.5 | -1.5 | -1.5 | -5 | -0.5 | -0.5 |
| 200 | **+1** (5.6) | **-0.5** (4.7) | -0.5 | -1.5 | +0.5 | -3.5 | 0 | -0.5 |
| 250 | **+2.5** (5.6) | **+1** (4.7) | +0.5 | 0 | +1 | -1 | +1 | +0.5 |
| 315 | **+3** (5.1) | **+2** (4.9) | +1.5 | +1 | +1 | 0 | +1.5 | +1.5 |
| 400 | **+3** (4.1) | **+2.5** (3.7) | +2.5 | +2 | +2 | +2 | +2 | +1.5 |
| 500 | **+3.5** (4.1) | **+3** (3.7) | +2.5 | +3 | +2.5 | +4 | +2.5 | +1.5 |
| 630 | **+3** (2.2) | **+2.5** (2.3) | +2 | +2 | +2 | +4 | +2.5 | +1.5 |
| 800 | **+1** (1.8) | **+1** (2.1) | +1 | +1 | +1 | +1.5 | +1.5 | +1 |
| 1000 | **0** (1.9) | **0** (2) | 0 | 0 | 0 | 0 | 0 | 0 |
| 1250 | **-1** (1.7) | **-1** (1.8) | -1.5 | -1.5 | -1 | -1.5 | -1 | -2 |
| 1600 | **-2.5** (1.8) | **-3** (2.5) | -3 | -3.5 | -3.5 | -4 | -2 | -3.5 |
| 2000 | **-4.5** (3.3) | **-5** (3.6) | -4.5 | -5.5 | -5.5 | -6.5 | -4 | -5 |
| 2500 | **-6** (3) | **-6.5** (3.4) | -6.5 | -8 | -6 | -7 | -5.5 | -7 |
| 3150 | **-8** (4.2) | **-7.5** (4.2) | -9 | -10.5 | -7 | -8.5 | -7.5 | -9 |
| 4000 | **-9.5** (4.1) | **-10** (4.2) | -11.5 | -12 | -9.5 | -13 | -9.5 | -12.5 |
| 5000 | **-11** (4.4) | **-12.5** (5.2) | -13 | -13 | -12.5 | -17 | -11 | -15 |
| 6300 | **-11.5** (4.5) | **-14.5** (6.1) | -14 | -14.5 | -14.5 | -18 | -12 | -15.5 |
| 8000 | **-12.5** (5.9) | **-16** (7.9) | -15 | -15.5 | -17 | -18 | -13.5 | -15 |
| 10000 | **-14.5** (7.1) | **-20** (8.9) | -17.5 | -17 | -23 | -20.5 | -15.5 | -16.5 |
| 12500 | **-18** (7.1) | **-26.5** (11.2) | -20.5 | -20 | -30.5 | -28 | -19 | -20 |
| 16000 | **-22** (10.8) | **-33.5** (13.3) | -26 | -23 | -37.5 | -36 | -23.5 | -24.5 |

- **The modern record is full and open.** `caroling_crooner` has the upright and the kick at full weight (63-100 Hz within 1 dB of the 1 kHz level) and a top that falls slowly (-12.5 dB at 8 kHz, -22 at 16 kHz).
- **It is `jazz_bigband`'s curve.** The two differ by at most 1.5 dB at any band (mean 0.6 dB). Five of the fifteen albums are in both lists, so the measurements are not independent; the ten that are not did not move the curve either. For mastering there is one curve here under two names.
- **It is not the parent's curve.** Against `caroling_ref`, `caroling_crooner` has 4 to 6 dB more at 40-100 Hz and 3.5 to 6.5 dB more at 4-10 kHz (10-14 dB more above). `caroling_ref` blends choirs, a cappella groups and a studio chorus; none of them has a rhythm section.
- **The classic reissues** have the same midrange as the revival (within 1.5 dB from 160 Hz to 5 kHz) and lose the extremes: 7 to 11 dB less at 31.5-80 Hz, 3 to 3.5 dB less at 6.3-8 kHz, 5.5 to 11.5 dB less from 10 kHz up. They stay within 4.5 dB of `caroling_ref` from 50 Hz up, as v1 found on its smaller set, and within 1.5 dB of v1's own crooner curve up to 8 kHz (the larger set is 3-4 dB brighter at 10-16 kHz).
- **The instrumental records are darker on top than the sung ones.** Records of 1991-2015 against the revival curve: 2 to 3 dB less from 2.5 to 10 kHz, and 2 to 2.5 dB more at 63-100 Hz. The whole instrumental set: 1 to 3 dB less from 3 kHz up. The set is thin and its spread is large (middle-half widths of 9-13 dB above 3 kHz), so this is a direction, not a target. The same direction was measured for instrumental cool jazz against sung combo records (docs/genres/jazz_cool/reference.md) [R].

### Mastering per strand

| `strand` | Target | LUFS | TP | Dynamics | Label |
|---|---|---|---|---|---|
| `null` (default) | **`caroling_crooner`** | **-14** | -1 | `keep` | measured curve; the level is a choice between the sung revival records (-12.1) and the instrumental ones (-15.8), inside both middle halves; `eq` 0.4, `translate` 0.2 and mono below 80 Hz are the jazz strands' hand-tuned values |
| `classic` | `caroling_crooner_classic` | -14 | -1 | `normal`, no low-end boosts | measured on reissues (median -14.1); `eq` 0.3 |

Why -14 and not the sung records' -12: the default mode is instrumental, the instrumental records are about 4 dB quieter, and -14 is the level streaming services play at (Spotify, YouTube; Apple -16) [R: docs/MASTERING.md]. Why `keep`: the revival's and the instrumental records' dynamic complexity is that of the jazz strands. Neither level has been tested in the engine; no track of this genre exists.

## Carried from the parent genre (docs/CAROLING.md, strand C)

What v1 knew about this strand, copied so that this genre does not depend on the parent's files [R; v1 labels kept]:

- **The strand.** "C. Choral pop and the crooner standards (Tin Pan Alley and mid-century: Bing Crosby, Nat King Cole, Andy Williams, Perry Como; the studio choruses of Ray Conniff, Harry Simeone, Mitch Miller, Norman Luboff): a soloist or a studio chorus of about 25 with orchestra, celesta and bells; mono or early stereo. It separates from B by its studio sound and loudness (reissues at -14 to -18.5 LUFS, half B's dynamics) and from D by its dark top [M]." The studio choruses stay with the parent; this genre took the soloist.
- **The mid-century period, about 1945-1966.** "From the crooners' albums to the studio choruses: Conniff's Singers (1959: 12 women and 13 men, the women written where a big band's trumpets would be and the men on the saxophone lines, 'wordless vocals that backed the melody' at first: Space Age Pop)". "Mono mixes on the early-1960s classics ('Jingle Bell Rock', the Ronettes' 'Sleigh Ride'), hard-panned early stereo on Brenda Lee's (iZotope 2025)."
- **Measured per album** (est. LUFS / dynamic complexity / tracks with data): Crosby *Merry Christmas* (1995 CD) -15.3 / 4.7 / 10, (2019 digital) -13.8 / 4.6 / 9; Cole *The Christmas Song* (1986 CD) -14.0 / 5.3 / 11, (1999) -13.9 / 5.2 / 14; Andy Williams (2004 CD) -15.6 / 4.2 / 11; Como (2001) -13.4 / 5.0 / 18; Bublé 2011 -9.9 / 4.6 / 15. Pooled: "C crooner standards (Crosby, Cole, Williams, Como; CD reissues 1986-2019): 7 releases, 55 tracks, **-14.1** (-16.1 to -12.5), dynamic complexity 4.8 (4.3-5.4), length 2:49"; "C current retro (Michael Bublé, *Christmas*, 2011): 1 album, 15 tracks, -9.9 (-10.9 to -9.1), 4.6 (4.0-5.2), 3:37".
- **Low end:** "lean: -4.5 to -15 at 50-100 Hz (crooner); Bublé's 2011 retro album full (+2.5 to +3.5 at 63-100)".
- **v1's reading:** "The crooner standards measure as CD and streaming reissues (-14.1), not as originals (Cole's original transfer -23.3, iZotope). Their curve is within 4.5 dB of `caroling_ref` from 125 Hz to 8 kHz: no separate target needed." v1's crooner curve is the fifth column of the table above. This research replaces that verdict for the modern record (its curve is far from `caroling_ref`) and keeps it for the classic strand.
- **The mid-century sound in practice:** "mono (early 1960s) or hard-panned early stereo (Brenda Lee: backing vocals hard left, band hard right; iZotope 2025); reissues are brighter, louder and wider than the originals and can sound 'flat and distorted' (iZotope on Cole's 1999 remaster)". "The mid-century recordings as streamed today span -10.5 to -23.3 LUFS (Andy Williams -10.5, the Ronettes -11.5, Brenda Lee -15.9, Cole's original -23.3: iZotope 2025)."
- **Current practice:** "Retro orchestral pop remains the canon's sound: Bublé's 2011 album was reissued in 2021, 2024 and 2025 editions" (MusicBrainz releases).
- **Engine gap carried:** "A mono master (C, mid-century): the master has `mono_below` only; a mono mix is possible by panning every track centre."
- **v1's releases** (first 8 characters of the MusicBrainz ids): crooner 7bf4f9a8, 4711abca, 2910ed7b, 26ee61fd, 1ce6af91, be161b56, 1aebbbf0; retro 16fec7a7, a8e3dc79. Looked up again here: two editions each of Crosby's, Cole's and Andy Williams's albums and one Como compilation; this list keeps 7bf4f9a8, 2910ed7b, 1ce6af91, 1aebbbf0 and a8e3dc79.
- **v1's master row for the strand:** `caroling_ref`, -14 LUFS, -1 dBTP, `eq` 0.3, no low-end boosts, the normal dynamics path. Strand `classic` of this genre keeps every value but the target.

## Carried from the jazz research (docs/JAZZ.md)

The rhythm section of this record is a swing rhythm section, and what the repository knows about one was measured for the jazz genres [R]:
- **Swing ratios and placement** (published measurements: Friberg & Sundström 2002; Honing & de Haas 2008; Nelias et al. 2022; Hofmann, Wesolowski & Goebl 2017; Butterfield 2010; Kilchenmann & Senn 2015): the table and its reading are copied into [groove.md](groove.md) and [performance.md](performance.md). They describe jazz drummers and soloists, not studio orchestras on a pop date.
- **The players' vocabulary** (Riley 1994; Thigpen 1981): [groove.md](groove.md).
- **One comper at a time; re-voice, never replace; the bass as the only low source; mono below 80 Hz** (Levine 1995; Senior 2008; White 2019): [parts.md](parts.md), [harmony.md](harmony.md), [mix.md](mix.md).
- **The static guard** and its measurements (sessions 022, 023) and the control runs' findings on space, variety and the level of the brush tap (sessions 024-027; docs/v2/control-run1-analysis.md): [palette.md](palette.md), [groove.md](groove.md), [melody.md](melody.md).
- **What was not carried:** the head arrangement, the improvised solos and their rules, the offbeat lock at up-tempo, the bebop idiom, the level budget of the control brief.

## Sources

Opened 2026-12-01 unless marked.
- Wikipedia: "Crooner" https://en.wikipedia.org/wiki/Crooner ; "The Christmas Song" https://en.wikipedia.org/wiki/The_Christmas_Song ; "White Christmas (song)" https://en.wikipedia.org/wiki/White_Christmas_(song) ; "A Jolly Christmas from Frank Sinatra" https://en.wikipedia.org/wiki/A_Jolly_Christmas_from_Frank_Sinatra ; "Christmas (Michael Bublé album)" https://en.wikipedia.org/wiki/Christmas_(Michael_Bubl%C3%A9_album) ; "Bobby Hackett" https://en.wikipedia.org/wiki/Bobby_Hackett ; "Christmas Wonderland" https://en.wikipedia.org/wiki/Christmas_Wonderland ; "Christmas Album (Herb Alpert album)" https://en.wikipedia.org/wiki/Christmas_Album_(Herb_Alpert_album) ; "Thirty-two-bar form" https://en.wikipedia.org/wiki/Thirty-two-bar_form ; "Modulation (music)" https://en.wikipedia.org/wiki/Modulation_(music) ; "Nelson Riddle" https://en.wikipedia.org/wiki/Nelson_Riddle (read; nothing on his method was found on the page).
- Sound On Sound: P. Tingen, "Inside Track: Michael Bublé 'You're Nobody Till Somebody Loves You'" (2010) https://www.soundonsound.com/techniques/inside-track-michael-buble-youre-nobody-till-somebody-loves-you ; "Top Brass" part 4 https://www.soundonsound.com/techniques/top-brass-part-4
- "Marty Paich: Arranging for Vocalists" https://cerra.substack.com/p/marty-paich-arranging-for-vocalists
- E. Rogers, "Solos & Backgrounds" (big band arranging) https://evanrogersmusic.com/blog-contents/big-band-arranging/solos-and-backgrounds
- The Irish Times, "Adding a swing to the stars" (on Nelson Riddle) https://www.irishtimes.com/culture/adding-a-swing-to-the-stars-1.1036446
- J. Hodgers (Trinity College Dublin), "Christmas music: is there a magic formula behind festive chart-toppers?" https://www.tcd.ie/news_events/articles/christmas-music-is-there-a-magic-formula-behind-festive-chart-toppers/
- Mental Floss, "Why Christmas Music Sounds So Christmassy" https://www.mentalfloss.com/holidays/christmas/why-christmas-music-sounds-so-christmassy
- Classic FM, "What makes Christmas music so Christmassy?" https://www.classicfm.com/discover-music/what-makes-christmas-music-so-christmassy/
- Space Age Pop, "Bobby Hackett" https://www.spaceagepop.com/hackett.htm ; hipchristmas.com, Jackie Gleason https://hipchristmas.com/artists/g/gleason.php ; big10inchrecord, "Christmas with Kaempfert" https://big10inchrecord.blogspot.com/2024/12/christmas-with-kaempfert.html
- **Not opened, known only from search summaries:** Discover Magazine, "What Makes Christmas Music Sound... Christmassy?" (the page returned no text); T. Teachout, "Nelson Riddle remade Sinatra", Commentary (HTTP 403); reviews of Gleason's *Merry Christmas* naming Hackett.
- **Looked for and not found:** a description of Nelson Riddle's method for singers in his own words (his 1973 textbook *Arranged by Nelson Riddle* is not online); any measurement of a singer's "back phrasing"; an engineer's account of a mid-century Christmas session with settings.
- [B] not opened: N. Riddle (1973), *Arranged by Nelson Riddle*; W. Friedwald (1995), *Sinatra! The Song Is You*; M. Levine (1995), *The Jazz Theory Book*; S. Adler, *The Study of Orchestration*; J. Riley (1994), *The Art of Bop Drumming*; E. Thigpen (1981), *The Sound of Brushes*.
- Data: MusicBrainz (CC0 core data) and AcousticBrainz (CC0), through tools/catalogue_stats.py and tools/refcurve.py.
