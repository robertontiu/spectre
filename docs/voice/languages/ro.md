# Voice: Romanian

The Romanian profile (standing rule 10), written 2026-11-24 (queue item 5b) for upcoming Romanian sessions (docs/ROMANIAN.md, docs/JOC_TIGANESC.md). General findings and their sources are in [../GENERAL.md](../GENERAL.md); the voices in [../VOICES.md](../VOICES.md).

## Can a voice sing Romanian? (searched and tested 2026-11-24)

**Approved for use (2026-11-26):** the owner judged the Hanami mapping below "good enough" by ear (`examples/vocals/svs/romanian-hanami-experiment.mp3`), so a session may sing Romanian words with `"voice": "hanami-ro"` (or `"lang": "ro"` on a Hanami voice; `engine/lang_ro.py`, the experiment's mapping unchanged). No licence-clean voice was trained on Romanian: this is Hanami steered by phonemes from her other languages, with a foreign accent and approximate ă and î. Lotte V's terms still forbid political use: never in a track with a political subject (an anthem, a protest line). Write the lyrics as "Writing Romanian lines for Spectre" below says.

- **DiffSinger (`svs`):** no Romanian DiffSinger voicebank was found (web searches in English for DiffSinger, OpenUtau and UTAU Romanian voicebanks; the community wiki is blocked from the sandbox). Hanami's dictionaries cover English, Japanese, German, Korean, Spanish, Mandarin, Cantonese, Vietnamese and French (`dsdur/dsdict-*.yaml`), and its readme lists no Romanian data; LEONA has English and Japanese only.
- **The experiment: Hanami steered into Romanian by phoneme mapping** (`examples/vocals/svs/romanian.py`, audition `examples/vocals/svs/romanian-hanami-experiment.mp3`, results `romanian.json`). Romanian letters are mapped to phonemes Hanami knows from its other languages: Spanish vowels, unaspirated stops (`px tx kx`), clear l (`l1`) and tapped r (`rx`); the German schwa `ax` for **ă**; the Korean ㅡ vowel `eu` (close, unrounded, central-back) for **î/â**; Japanese palatalized `ky`/`gy` for ch/gh before e/i; glides for the rising diphthongs and offglides `I1`/`U1` for the falling ones; a final non-syllabic i as `I1`; initial e as [je] in the pronouns and forms of "a fi". Five lines, dry, Whisper small forced to Romanian:

  | path | word accuracy | character accuracy (spaces, diacritics ignored) | Whisper hears Romanian |
  |---|---|---|---|
  | Romanian mapping | 48% | **0.90** | 1 of 5 lines (others: Polish, Japanese x2, Italian) |
  | control: the Spanish G2P on the same spelling | 51% | 0.85 | 0 of 5 |

  Lines: "acum e primăvară", "în ochii tăi e lumină", "ține-mă de mână", "noaptea vine încet", "dor de casă, dor de voi". Two lines came out right ("Acum e prima vara", "DOR DE CASA, DOR DE VOI"), one nearly ("Sine-mă de mână"); "noaptea" was heard as "nu o te" (the `w` glide of oa sounds like a separate "u") and "tăi e lumină" as "te ieru mine". **Whisper drops diacritics, so it cannot judge ă and î at all**: the Spanish control scored as well while singing every ă as "a". Verdict: partly intelligible, with an audible foreign accent likely; not proper Romanian by this measure. It needed a native ear before any use; the owner judged it "good enough" by ear on 2026-11-26, and the engine now has `"lang": "ro"` (`engine/lang_ro.py`).
- **Licence of that route:** the Hanami terms allow any creative use with credit, commercial included, and derivative voices only through synth settings, which this is; so it would be fit for CC BY tracks with the Hanami credit line, **but never in a track with a political subject** (Lotte V's terms; for example session 011, the anthem). For political Romanian content there is no sung voice.
- **Speech synthesizers are not a route:** Spectre sings with singing models only. A male Romanian voice waits on the male-voice search (VOICES.md, "What is missing").

## Vowels
- **Seven vowels: /i e a o u ə ɨ/**, written i e a o u **ă** and **î/â** (î at the start and end of a word, â inside: "în", "coborî", "mână", "român"; the two letters are one sound) ([Chițoran, *The Phonology of Romanian*, Mouton de Gruyter 2002, doi:10.1515/9783110889185](https://doi.org/10.1515/9783110889185); [Renwick, *The Phonetics and Phonology of Contrast: The Case of the Romanian Vowel System*, De Gruyter 2014, doi:10.1515/9783110362770](https://doi.org/10.1515/9783110362770)).
- **ă and î, measured:** in stressed position [ɨ] is a high central vowel and [ə] a mid central one; their F1 ranges barely overlap; [ɨ] is short, close to the high vowels, and varies more in F2 (fronted next to palato-alveolars), [ə] is longer, like the mid vowels; both lean somewhat back; the data favour [ə] over [ʌ] for stressed ă ([Recasens & Sánchez-Miret 2025, Languages 10(1), 12, doi:10.3390/languages10010012](https://doi.org/10.3390/languages10010012); six speakers). Cross-study averages quoted there: [ɨ] about F1 415 / F2 1490 Hz, [ə] about 568 / 1410 Hz. Renwick (2014) treats several Romanian vowel contrasts, /ɨ/ among them, as marginal (few minimal pairs, low type frequency) yet maintained.
- **No reduction of e and o:** unstressed e and o stay mid (unlike English schwa); unstressed a often alternates with ă in related forms (carte / cărticică), but that is morphology, written in the spelling. So, as in Spanish, every written vowel is sung full, and ă is a real vowel that can be held.
- **For singing:** ă (mid central) sustains well and sounds like a darker, rounder "uh"; î/â is short and high, closer to a tense "i" pulled back: on a long note it is hard to keep (singers open it toward ă), and above about C5 it collapses with the other close vowels (GENERAL.md "High notes"). Put î/â on short notes or low in the line; put the long notes on a, o, e, ă.

## Diphthongs and glides
- **Rising diphthongs /e̯a/ and /o̯a/** ("mea", "beată", "noapte", "foarte") are phonologically distinct from the glide-vowel sequences /ja/ and /wa/ ("biată", "ziua"); a production and perception study supported the difference for [ea] vs [ja] but not clearly for [oa] vs [wa] ([Chițoran 2002, JIPA 32(2), 203-222, doi:10.1017/S0025100302001044](https://doi.org/10.1017/S0025100302001044)). They come from stressed e and o (stressed mid vowels break into diphthongs: "poartă" / "portar", "seară" / "serile"), so they almost always carry the stress.
- **Falling diphthongs** /aj aw ej ew ow uj ɨw/ ("mai", "sau", "lei", "greu", "ou", "pui", "râu") and triphthongs (/e̯aw/ "beau", /jaw/ "iau", /e̯o̯a/ "pleoapă", /jo̯a/ "creioane") are frequent (Chițoran 2002; summary with examples: [Wikipedia, "Romanian phonology"](https://en.wikipedia.org/wiki/Romanian_phonology)).
- **For singing:** one diphthong is one syllable and one note. In a rising diphthong the glide is the start of the note and the a holds ("noap-", "sea-"); in a falling one the first vowel holds and the glide closes the note ("mai", "greu"), as in English and Spanish. The experiment's `w` for oa was heard as a separate "u"; a faster onglide (or the plain vowel o + a on one note) is the first thing to try if the mapping is taken further.

## Consonants
- **Spelling to sound** (Chițoran 2002; Wikipedia summary above): c and g are /k g/ except before e and i, where they are /tʃ dʒ/ ("cer", "ger"); ch and gh before e/i are /k g/ ("chem", "ghem"), palatalized; in ce, ci, ge, gi before another vowel the e/i is only a spelling mark ("ceas" /tʃas/, "giulgiu"); **ș** /ʃ/, **ț** /ts/, **j** /ʒ/; **h** /h/, [x] at a word end and before consonants ("duh", "hrean"), [ç] before i.
- **Voiceless stops are unaspirated** (as in Spanish and Italian), and b d g stay stops after vowels (no Spanish-style softening): the svs mapping uses `px tx kx` and plain `b d g`.
- **r** is described as an alveolar trill (Chițoran 2002); the mapping uses the Spanish tap `rx` everywhere. Between vowels the native readers tap it (65 / 45 ms; "Native references" below); `hanami-ro2` trills it after a pause, a consonant and n/l/s ("r" below). l is clear (`l1`).
- **Final non-syllabic i and secondary palatalization:** a word-final i after a consonant is not a syllable but palatalizes the consonant (plural "pomi" [pomʲ], "lupi", 2nd person "rupi", "roți" [rotsʲ]); it marks plurals and the 2nd person, so it carries meaning. Acoustically the contrast is larger for labials and dorsals than for coronals ([Spinu, Vogel & Bunnell 2012, Journal of Phonetics 40, 54-66, doi:10.1016/j.wocn.2011.08.001](https://doi.org/10.1016/j.wocn.2011.08.001); fricatives, 31 speakers). **For singing:** never give it a note; it is a brief i-coloured release at the end of the syllable (the mapping's `I1`). Where the plural matters ("ochi" vs "ochii", "eyes" vs "the eyes"), the double ii is one syllable with a full i ([o.kʲij]).
- **Initial e as [je]** in the personal pronouns and forms of "a fi" ("eu" [jew], "el", "ea", "ei", "ele", "e", "este", "ești", "era"): the standard pronunciation (the normative dictionary DOOM2, Academia Română 2005, not read here; the Wikipedia summary above transcribes "eu" as /jew/). The mapping adds the glide.

## Stress and rhythm
- **Stress is lexical and unmarked in writing.** The regularity: words ending in a vowel (an open syllable) are mostly stressed on the penultimate ("MA-mă", "CA-să", "fe-REAS-tră"), words ending in a consonant on the final syllable ("co-PIL", "fru-MOS", "a-CUM", "în-CET"); exceptions keep the stress further back ("RE-pe-de", "PA-să-re", numerals like "DOI-spre-ze-ce"); derivational suffixes move the stress, inflections don't ("CAR-te" / "CĂRȚI", "co-PIL" / "co-PII") ([Franzen & Horne 1997, "Word stress in Romanian", Lund Working Papers in Linguistics 46, 75-91](https://journals.lub.lu.se/LWPL/article/download/2449/2024/5103); also Chițoran 2002). Some forms differ only by stress ("VE-se-lă" cheerful vs "ve-SE-lă" crockery; "el SU-flă" vs "el su-FLĂ"). **Check the stress of every word with a native speaker or a dictionary that marks it**; the svs voice has no stress marks and the notes make it.
- **Rhythm is mixed:** Romanian keeps full vowels (a syllable-timed trait) but allows complex consonant clusters (a stress-timed trait) (as summarised from Renwick and Nespor et al. in [Niculescu & Vasileanu, Interspeech 2025, doi:10.21437/Interspeech.2025-2087](https://doi.org/10.21437/Interspeech.2025-2087)). For lines: runs of 8th-note syllables work as in Spanish; heavy onsets ("str-", "spl-", "ștr-", "pl-") need time before the beat, so don't put them on fast notes.
- **Phrase ends:** most words end in a vowel and take penultimate stress, so lines usually end on a strong long note followed by a short unstressed syllable ("... pri-mă-VA-ră", "... de MÂ-nă"), like Spanish *llana* endings; a consonant-final word ends on its stressed note ("în-CET"). Write the long note on the stressed syllable (GENERAL.md "Phrase-final lengthening").
- **Hesitation lengthening** is common in spontaneous Romanian speech (11 per 100 words, mostly on word-final vowels of function words; Niculescu & Vasileanu 2025): not a singing cue, but a reason not to stretch function words in a sung line, where it sounds like hesitation.

## Linking
- Vowels meeting across words are often elided, and the spelling marks it with a hyphen: "într-o", "s-a", "m-am", "dă-mi", "ține-mă", "nu-i". Sing the hyphenated form as written: the elided group is one syllable ("s-a" is one note), the hyphen does not split syllables there. Without a written elision, adjacent vowels across words are two syllables (hiatus) in careful singing.

## Syllables (for hyphenating lyrics)
- The orthographic norm (DOOM2, Academia Română 2005; the rule as commonly taught, not checked against the text here): one consonant between vowels starts the next syllable ("ca-să", "mâ-nă"); of two, the second starts the next syllable ("noap-te", "ar-ta"), except a stop or f/v plus l or r, which start a syllable together ("ca-pră", "a-cru"); of three or more, the first stays, the rest start the next syllable, with a few fixed exceptions. A diphthong or triphthong is one syllable ("noap-tea", "iau"); the final non-syllabic i adds no syllable ("pomi" is one).

## Writing Romanian lines for Spectre (practical; `hanami-ro`)
- Stress first: look up each word's stress, then put it on a strong beat or a longer note.
- Long notes on a, o, e and ă; î/â short and low; rising diphthongs (ea, oa) on stressed long notes with the glide at the start.
- Never a note for the final palatal i; hyphenated elisions ("într-o", "s-a") are one note.
- Avoid lines that depend on a plural or a 2nd-person -i the listener might miss in a mix.
- No political subjects with the Lotte V voices.

## Native references and `hanami-ro2` (2026-11-29; proposed, waiting for the owner's ear)

**Why:** on track 021 the owner, a native speaker, heard "a foreigner singing in Romanian": wrong vowels stretched on held notes, ă (and î) butchered, a very acute voice. Three fixes, all opt-in (`hanami-ro` and every earlier render stay bit-identical: the 021 audition lines rendered with this engine and with the previous commit are sample-identical):

1. **Held notes sustain the vowel.** The cause was measured, not guessed: the duration model (as in OpenUtau) stretches every phoneme between two note onsets by one ratio, so on track 021 the offglide of "bo-ieri" lasted 330 ms (`I1`), "mari" 240 ms, "zău" 194 ms (`U1`), the ț of "lați" 224 ms. With `"hold": "nucleus"` (engine/svs.py, `HOLD_CAP_MS`) every non-vowel between two onsets keeps at most its native length and the vowel takes the rest: "ieri" now e 1.47 s, rx 60, `I1` 80 ms; "zău" e 0.94 s, `U1` 80 ms; "lați" a 0.89 s, ț 110, `I1` 80 ms.
2. **ă = `eo`, î/â = `i0`** (`ro_vowels`, engine/lang_ro.py), picked by formants from every candidate vowel in Hanami's dictionaries (Praat Burg, the vowel held 1.5 s on G3, C4 and F4; the median of G3/C4 used, F4 is too sparse in harmonics to read):

   | Hanami phoneme (dictionary) | F1 / F2 Hz | target |
   |---|---|---|
   | `ax` (German schwa; the old ă) | 568-658 / 1857-1864 | ă about 570 / 1410 (Recasens & Sánchez-Miret 2025) |
   | **`eo`** (Korean ㅓ) | 606-728 / 1359-1380 | ă: F2 within 50 Hz |
   | `ao`, `ah`, `e1`, `e2`, `er`, `ex`, `oe` | 520-736 / 1248-1840 | |
   | `eu` (Korean ㅡ; the old î/â) | 369-511 / 1822-1854 | î about 415 / 1490 |
   | **`i0`** (Vietnamese ư) | 392-498 / 1570-1682 | î: within 30-100 Hz |
   | `uh`, `ir`, `ih`, `yy`, `eu1` | 344-577 / 1149-2237 | |

   Against Hanami's own corner vowels (G3: a 770/1789, e 598/2231, i 382/2542, o 405/1138, u 288/1009) the old `ax` and `eu` sit at 53-56 % of the way from u to i on F2, i.e. front vowels like e and i: that is the "foreign" ă and î. `eo` sits at 24 % (ă: 29 % in the cross-study averages) and `i0` at 37 % with F1 near i (î: 34 %, and 33 % in the native male reader below).
3. **A darker colour:** `hanami-ro2-dark` (Root and Nectar 50/50, gender -0.15) and `hanami-male-ro` (hanami-male with these fixes, an octave down). Gender alone was worse for words (below).

**Native references (analysis only).** Registered in engine/third_party.json as `refs-romanian` (optional; `~/.cache/spectre/refs/romanian/`), measured only: never in the repo or a track, never training data, never voice conversion; Hanami's model is not retrained (Lotte V's terms allow derivative voices only through synth settings, and training on another singer would import that voice):

| reference | what | licence |
|---|---|---|
| [1977 Crăciun în satul Lucăcești, jud. Maramureș](https://archive.org/details/1977CraciunInSatulLucacestiJudetulMaramuresTransilvaniaRomania) (archive.org, uploaded by George Motoc) | 7 home recordings of colinde and songs, Christmas Eve 1977, women's voices solo and in a group, 13 min | CC0 1.0 |
| [LibriVox: Macedonski, *Cartea de aur*, ch. 4](https://archive.org/details/carteadeaur_2110_librivox) | read by a female reader, first 5 min | Public Domain Mark 1.0 |
| [LibriVox: Coșbuc, *Balade și idile*, 1](https://archive.org/details/balade_si_idile_1908_librivox) | read by a male reader, 2:44 | Public Domain Mark 1.0 |

Tried and not used: Wikimedia Commons (a 2017 colind de casă, CC BY-SA 4.0, and the Lingua Libre word recordings) refused this sandbox's downloads (HTTP 429); Common Voice needs a login; a "PD" church-choir item on archive.org has a doubtful licence.

**What was measured** (Whisper medium for word times, Praat for formants; scripts in the session scratch, not kept):
- **Held diphthongs in the colinde** (52 diphthongs on held notes of at least 180 ms, pitch steady within 0.6 st): the singers hold the nucleus; in about 70 % of them F2 shows no glide inside the held part at all (it happens in the move to the next note), and where it shows it takes 20-125 ms (median 82 ms), about 3-15 % of a note of 280 ms or longer ("eu" 61 ms of 490, "ei" 40 of 280, "ia" 20 of 775); only short notes (about 200 ms) give it 40-67 %. Hence the glide cap: 80 ms.
- **Consonants in the speech** (high-band runs for s ș ț, the energy dip for r between vowels): s 70 / 105 ms (female / male reader, medians; upper quartiles 98 / 135), ș 60 / 53, ț 50 / 90, r 65 / 45 ms (a tap, not a trill, between vowels: 30 taps). Hence the caps: tap 60, fricatives and affricates 110; stops 90 and nasals 110 are hand-tuned.
- **Misses, honestly:** the 1977 recordings are reverberant, noisy and in the Maramureș dialect, and Whisper's word labels on them are often wrong; their vowel formants did not separate (i and e read with F2 near 1100-1250 Hz), so they were used for timing only. The LibriVox vowels were read from one-syllable words, mostly reduced function words, and Whisper's word times are about ±0.1 s, so only the male reader's î (F1 277 / F2 1585, 6 words) was clean enough to use; the ă/î targets rest on the published averages above. No measurement here judges ă/î at the song's pitch (G4-B♭4: too few harmonics); the owner's ear does.

**Whisper on the two audition lines** (medium, Romanian, characters right with diacritics and spaces ignored; Whisper drops diacritics, so this says nothing about ă/î; one take each, so a few points are noise):

| render | characters | tilt (2-5 kHz vs 0.2-1 kHz) |
|---|---|---|
| A `hanami-ro` (track 021 as is) | 0.84 | -11.5 dB |
| vowels only (`ro_vowels`, old timing) | 0.93 | -11.0 dB |
| **B `hanami-ro2`** (vowels and held nucleus) | 0.85 | -11.1 dB |
| gender -0.1 / -0.2 / -0.3 | 0.77 / 0.84 / 0.71 | -12.7 / -16.9 / -20.8 dB |
| **C `hanami-ro2-dark`** (Root+Nectar, gender -0.15) | 0.90 | -19.0 dB |
| **D `hanami-male-ro`** (an octave down) | 0.94 | -20.4 dB |

B hears "Și vă duc pe Dumnezeu" where A heard "v-a dupt", and "boieri mari" as "poi e rimar" (the final i of "mari" is now a short palatal release, [marʲ], as in native speech). **Proposed:** `hanami-ro2` as the Romanian default (or `hanami-ro2-dark` if the owner wants it less acute in the same octave), once the owner approves by ear; until then `hanami-ro` stays the approved voice.

## ș and the fricatives (2026-11-29; proposed, waiting for the owner's ear)
The owner heard "Și" sung as "Si" and z and ș "not very sharp as in Romanian" (track 021 v037, the A-D audition). Measured on the two LibriVox readers (words with one sibilant, Whisper word times, frames where the band above 2 kHz is twice the band below 1.5 kHz; level against the word's loudest 50 ms; female / male reader) and on Hanami (the `hanami-male-ro` configuration, notes an octave down; a vowel-fricative-vowel probe and the audition lines):

| | ms | centroid | peak | level |
|---|---|---|---|---|
| native s | 60 / 112 | 7.1 / 5.0 kHz | 6.9 / 4.6 kHz | -13 / -16 dB |
| native ș | 75 / 90 | 5.0 / 3.0 kHz | 4.0 / 2.8 kHz | -10 / -15 dB |
| native z | 50 / 50 | 5.8 / 6.1 kHz | 5.4 / 5.3 kHz | -16 / -20 dB |
| Hanami `s` | 180 | 7.2 kHz | 7.4-8.1 kHz | -11 dB |
| Hanami `sh` (the old ș, "Și" at a phrase start) | 186 | 5.6 kHz | 5.2-5.5 kHz | -11 dB |
| **Hanami `sh1`** (Mandarin sh, retroflex) | 190 | 4.3 kHz | 2.6-3.4 kHz | -9 dB |
| Hanami `z` | 94-110 | 4.7-5.1 kHz | 1.7 kHz (voicing) | frication -18 to -21 dB |

- **ș is `sh1`** (`ro_consonants` {"ș": "sh1"}): the only Hanami phoneme whose frication peak lands in the native ș range (2.5-4 kHz). `sh` (Japanese し, French ch) peaks at 5.2-5.5 kHz, close to Hanami's own s, which is why "Și" was heard as "Si". The ș/s peak ratio is 0.57-0.60 native, 0.75 with `sh`, 0.46 with `sh1`. Japanese `x1` (Mandarin xi) is higher still (6.3 kHz). ș was never dropped: the "Și" onset lasted 186 ms before and 190 ms after.
- **j stays `zh`**: `zh1` is an affricate in Hanami's dictionary.
- **Durations were not the problem.** The `hold: nucleus` cap (110 ms) leaves Hanami's fricatives at 90-190 ms, above the native medians. `fric_min_ms` (s 110, ș 90, ț 100, z 50, j 55: the longer reader's medians) is only a floor so a fricative is never squeezed below native length, at a phrase start too (the onset then starts earlier). The vowel keeps at least 35% of its note (hand-tuned).
- **z had too little frication**: Hanami's z is mostly voicing (peak 1.7 kHz, the band above 2 kHz 11-12 dB under the whole z), where the native z is frication (peak 5.3 kHz). `fric_gain_db` 6 lifts the band above 2.5 kHz over z and j only, by phoneme timing (10 ms ramps): z then peaks at 6.8-8.1 kHz, its frication 12.6 dB under the syllable's peak (-18 to -21 before). The 6 dB is hand-tuned: above the native readers' level (-16 / -21 dB), aimed at the owner's "sharper". The lift is not used on ș: on `sh1` it pulled the peak back up to 5.1 kHz, towards s; `sh1` alone sits at the native ș level (-9 dB).
- Misses: Whisper is no help on these sung lines ("Și v-aduc" is read as "Sima după Dumnezeu" after and as nothing before), so the ș/s check is the spectrum only. The references are speech at 64 kbps; no sung native fricatives were measurable in the colinde (field recordings, too much reverberation). `sh1` is a retroflex ʂ, not the Romanian post-alveolar ʃ: closer by peak, but its colour is darker than ʃ and the owner's ear decides.

## r (2026-11-29; proposed, waiting for the owner's ear)
The owner heard r as barely audible, most of all in "raze" ("Soare-n raze"). Measured on the LibriVox readers with the same envelope (100-4000 Hz, 6 ms windows; a closure is a dip of at least 4 dB; depth is the deepest dip under the lower neighbouring peak; width is the time it stays 3 dB under that peak; female / male reader). Word positions come from Whisper word times, so the intervocalic window is approximate:

| | n | closures (most common) | depth | width |
|---|---|---|---|---|
| native r between vowels | 128 / 15 | 1-3 / 2-3 | 21 / 15 dB | 84 / 38 ms |
| native word-initial r after a vowel | 21 / 4 | 1 / 1 | 19 / 12 dB | 66 / 28 ms |
| native word-initial r after a consonant | 7 / 2 | 2 / 2 | 21 / 19 dB | 106 / 116 ms |

Hanami's r-like phonemes in the `hanami-male-ro` configuration, a-r-a and a-n r-a probes (three pitches):

| phoneme | between vowels: ms, depth | after n: ms, closures, depth |
|---|---|---|
| `rx` (Spanish r, Japanese r: a tap) | 38, 18 dB | 35, 0-1, 4 dB |
| `rr` (Spanish rr: the bank's only trill) | 90, 18 dB | 68, 1-2, 11 dB |
| `ry` (Japanese palatal r) | 60, 20 dB | 56, 1, 9 dB |
| `r` (English and Vietnamese r) | 90, 7 dB | 50, 0-1, 7 dB |
| `rh` (French uvular r) | 66, 28 dB | 51, 1, 14 dB (the wrong place: uvular) |

- **After n the tap disappears**: the n and the tap are both voiced, and `rx` breaks the sound by 4 dB where a native r breaks it by about 20. Between vowels `rx` behaves like a native tap. In the lines it lasted 25-31 ms ("ren", "ra"): the model's own length, not the 60 ms `hold: nucleus` cap.
- **The trill is `rr`** (`ro_consonants` "r-": "rr"). It is used at a word start after a pause or a consonant, and after n, l and s inside a word. A word-initial r after a vowel stays a tap. The native readers mostly give it one closure, and 021's lyrics split words into syllables ("a de vă _ rat"), so a syllable can't be told from a word. Write lyrics hyphenated where a word allows it ("Soa-ren").
- **Floors** (`fric_min_ms`): `rx` 45 ms (the male reader's tap) and `rr` 100 ms (the native width after a consonant, 106-116).
- **Level**: `r_gain_db` -10 over rr and rx by phoneme timing deepens the break. The value is hand-tuned; -14 measured the same after the voice chain's levelling.
- **Result** in "Soare-n raze" (021's notes, the full voice chain): the r of "raze" went from a 25 ms tap with no break (6.6 dB) to a 100 ms trill with 2 closures, 12.5 dB deep and 110 ms wide. The taps in "ren", "de rău" and "adevărat" went to 8-13 dB.
- **Misses**: these depths are still under the native 15-21 dB. `rr` comes from Spanish data and is not a Romanian trill. The intervocalic native numbers rest on approximate positions. The owner's ear decides.

## Still open
- Done 2026-11-26: the owner's ear approved the experiment ("good enough") and the mapping is wired as `"lang": "ro"` (`engine/lang_ro.py`, voice `hanami-ro`). Still open there: phrase-level elision across words, a stress-aware warning, and a native speaker's check of a full line in a mix.
- Romanian intonation and phrase-final lengthening (measured studies not read in this pass), Romanian sung diction in the classical and lăutar traditions (no peer-reviewed source found), and the regional pronunciation of oa as [ɒ].
