# Chamber score: voice (opt-in)

**Sung words: read when the brief's `lead_mode` is `voice`** (V2 section 9: the vocal work is experimental, and sung words are used only if the user's prompt asks for them); the sung voice is then usually the lead. **A wordless voice** (an "ooh", a "la", a hum) is an instrument (`vox: "instrument"` on the singer track): allowed in every mode like any other instrument, never the lead (owner decision 2026-12-01).

Carried whole from the v1 brief [docs/CHAMBER_SCORE.md](../../CHAMBER_SCORE.md), "Voices". General voice research: [docs/voice/](../../voice/).

**What changed from v1.** v1 wrote for a voice as an optional instrument (a wordless line, a hum) inside an instrumental. In v2 a wordless line stays an instrument in every mode; sung words are `voice` mode, where the voice usually replaces the lead. The limits below on which voices exist and what not to fake still hold.

**From session 015** [R: LESSONS.md]: no voice was used in the end: "a soft hum over slow piano in 3 read as a lullaby", the genre's nearest wrong feeling.

### Voices
- **Wordless, as an instrument** (`vox: "instrument"`, optional, any mode, never the lead): an "ooh" or "la" doubling the theme once, a hum, a child-like colour in the swell. Session 015's warning holds: a hum over slow piano in 3 reads as a lullaby.
- **Sung words, in `voice` mode only** (`vox: "vocal"`, the default; usually the lead): v1 ruled out a song with words in this genre; when the prompt asks for one, the voice takes the theme and the instruments answer between phrases.
- The engine has only adult female svs voices: `hanami-soft` (soft, airy: a hum), `leona` and `leona-soft` (brighter, younger character voices: the closest to a child-like colour; `leona` is wrong for "mature, serious or sad lines", docs/voice/VOICES.md). No real children's voice exists; don't fake a children's choir with pitch-shifting (formant tricks past ±0.5 hurt diction and sound processed). Range A3-D5. If English words are used at all, a few, Spectre's own, no names (docs/voice/languages/en.md).
- Mix: the voice inside the room with the theme's instruments, behind a 60 ms reverb pre-delay (docs/MANUAL.md "Voices").
