# Chamber score: voice (opt-in)

**Read only when the brief's `lead_mode` is `voice`** (V2 section 9: the vocal work is experimental and is used only if the user's prompt asks for it). In `instrument` and `vocal_ready` modes no voice sounds at all, a wordless hum included.

Carried whole from the v1 brief [docs/CHAMBER_SCORE.md](../../CHAMBER_SCORE.md), "Voices". General voice research: [docs/voice/](../../voice/).

**What changed from v1.** v1 wrote for a voice as an optional instrument (a wordless line, a hum) inside an instrumental. In v2 `voice` mode the voice replaces the lead. The limits below on which voices exist and what not to fake still hold.

**From session 015** [R: LESSONS.md]: no voice was used in the end: "a soft hum over slow piano in 3 read as a lullaby", the genre's nearest wrong feeling.

### Voices (standing rule 15: voices are instruments)
- Optional. What a voice may do here: a wordless "ooh" or "la" doubling the theme once, a hum, a child-like colour in the swell. Never a song with words carried by a voice.
- The engine has only adult female svs voices: `hanami-soft` (soft, airy: a hum), `leona` and `leona-soft` (brighter, younger character voices: the closest to a child-like colour; `leona` is wrong for "mature, serious or sad lines", docs/voice/VOICES.md). No real children's voice exists; don't fake a children's choir with pitch-shifting (formant tricks past ±0.5 hurt diction and sound processed). Range A3-D5. If English words are used at all, a few, Spectre's own, no names (docs/voice/languages/en.md).
- Mix: the voice inside the room with the theme's instruments, behind a 60 ms reverb pre-delay (docs/MANUAL.md "Voices").
