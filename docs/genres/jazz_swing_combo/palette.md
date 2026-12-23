# jazz_swing_combo: Palette

Genre config for [docs/steps/palette.md](../../steps/palette.md). A **light** step here: the band is cast, not designed. Read the shared doc whole first.

## Casting the band

The reference arrangement [R S1]:
- 4 instruments: the lead, one comping instrument, upright bass, drums (an 18-20" kick, a snare played with brushes, hi-hat, a 20-22" ride, sometimes a second ride or a crash);
- no overdubs, no doubles on the lead, no backing parts;
- one reverb (a room or a plate).

| Role | What it is | Instruments (first choice first) | Notes |
|---|---|---|---|
| `lead` | carries the head; takes or shares the solos | tenor sax, alto sax, trumpet, piano, archtop guitar, vibraphone | default tenor sax "in the voice's role" [R S12] |
| `comp` | chords under the lead, fills between its phrases, a solo chorus | piano or archtop guitar | one comper at a time: two at once clash [R S1] |
| `bass` | the low end and the time, with the ride | upright bass, pizzicato | the only low source |
| `kick` | a feathered pulse, not a low-end source | 18" jazz kick, tuned high | |
| `snare` / `brush` | brushes (sweep and tap) in the head, sticks later | brushes; snare | |
| `hat` | the foot on 2 and 4 | hi-hat, pedal | |
| `ride` | the time, from the solos on | 20-22" ride, bow and bell | |
| `room` | the one shared space | room impulse or the engine's room | a return, not a track |

`clarity.role_empty` core roles for this genre: `lead`, `comp`, `bass`, and one of `ride` or `brush` (the time). `kick` is not a core role.

**Why a guitar trio or a piano trio.** A guitar trio leaves the most room for one lead: there is no piano left hand under the lead's register. Add a piano to a guitar group only if the guitar's comping is too thin, and then one of them lays out in each chorus [R S1].

## The pool: ranked candidates [R S66]

The candidates were measured against reference recordings and compared blind by measurement (V2 8.4; librarian; the numbers are each library's `bank.ratings` in `engine/third_party.json`). A role whose candidate was rated positive plays it, with the own synth as the fallback; the others stay own synths, the measured reason under `wanted` in `engine/genres/jazz_swing_combo/pool.json`. A track names its instrument by pool role (`{"type": "bank", "role": "piano"}`, a kit piece `{"type": "bankkit", "role": "kit", "piece": "ride"}`) or names the own synth.

| Role (pool) | Plays | Fallback, or why the own synth stays |
|---|---|---|
| `piano` | `piano.grand.headroom` (Headroom Piano, CC BY 4.0) | `jazzpiano`. The Salamander was rated weak (a tie; the blind phrase went to the own synth) |
| `upright_bass` | `bass.upright.meatbass.pizz` (Meatbass, CC0), range C1-F4 | `upright` |
| `kit` (sticks) | `kit.jazz.virtuosity` (Virtuosity Drums, CC0): kick, snare, xstick (a stickshot, not a cross-stick), rimshot, ride (`art` bell, flat), hat, hatstick, tom, crash | `jazzkick`, `jazzsnare`, `jazzride`, `jazzhat`, `jazztom`. Rated on the ride and the hi-hat only (the pieces with reference recordings) |
| `kit_brushes` | own `brushes` (sweep, tap, slap) | Swirly Drums (`kit.brushes.swirly`) rated weak: taps positive, stirs closer in spectrum but failing the rise-time measure against two reference stirs |
| `archtop_guitar` | `guitar.archtop.shinyguitar` (Shinyguitar, CC0; articulations pickup, blend, mic) | `archtop`. The reference was an acoustic guitar, so this rating is the least certain |
| room reverb | engine `room` | the Aachen AIR rooms are bank `ir` definitions [R S67], rated weak for the role: measured T20 0.24-0.84 s, none the "empty club" of about 3 s in [mix.md](mix.md); `voxengo_ir` is a custom licence, not on the bank's allowed list |
| `lead_tenor_sax` | own `sax` (`voice` tenor or alto) | the librarian's ranking, below |
| `lead_trumpet` | own `brass` (`trumpets`), a section sound | VSCO 2 CE trumpet rated weak (the blind phrase went to the own synth; no jazz articulations) |
| `vibraphone` | own `vibraphone` | VCSL vibraphone rated weak (attack; F3-G#3 dead) |

Sampled instruments have their own levels and no synth parameters: the cymbals of the stick kit are about 15 dB under its snare (raise them with `gain_db`), the piano takes the preset key `pedal`. The static guard below is a preset of the own-synth brushes, hat and ride.

The lead sax stays a synth for now: the free sampled saxes have two velocity layers and no legato, scoops, falls, subtone or growl; `sax` is fitted to the same recordings and models slurs and subtone [R S68]. Its limits: tenor sounding A♭2-E5, alto D♭3-A♭5, **no altissimo** [R S60, S24].

## Nearest wrong sounds (palette.general.R10 reads this list)

Nearest wrong sounds [R S1, S7]:
- an electric bass sound, or a sustained bass synth;
- a loud, pop-compressed kick, or any kick with a sub;
- a snare backbeat on 2 and 4 (rock or shuffle; in swing, 2 and 4 are the hi-hat). A brush tap played as loud as the comping reads as one [R S12];
- a bright modern pop lead chain;
- a big hall as the reverb: a combo is a room;
- brushes as a constant hiss [R S69];
- a guitar with chorus (`cleanguitar` needs chorus 0 if it stands in for the archtop).

## The static guard

A listener once heard "weird static in the background". The cause was measured: the brush sweep is a continuous noise, it carried about half of the mix's energy above 3 kHz, and it was the loudest thing above 3 kHz in 57% of all 100 ms frames; the brush tap was the loudest stem in one section, above the sax [R S12]. The control brief then fixed a guard, and all four control runs held it with no static reported [R S70]:

| Track | Guard (own-synth instruments) |
|---|---|
| brush sweep | low-pass 2800 Hz at 24 dB/oct, high-pass 300 Hz, `tone` -1; at least 12 dB under the lead by stem level |
| brush tap | high-pass 350 Hz, low-pass 6000 Hz |
| hi-hat foot | high-pass 600 Hz, low-pass 6500 Hz [R S71] |
| ride | low-pass 9000 Hz |

The filter values are hand-tuned on two tracks. They are a preset of the **own-synth** brushes, hat and ride. A sampled brush kit from the pool does not get them by default; it is held to the measured check (`clarity.noise_bed`) instead. Session 025 found the first-order filters still let bright lines through at 2 and 4, so the measurement decides, not the filter list.

## Settings that worked (starting points, not rules)

Settings that worked [R S7, hand-tuned]: sax `breath` 1.5, `vib_depth` 26, `vib_delay` 0.3, `bright` 0, `scoop` 0.5; upright `sustain` 0.9, `thump` 0.6, `finger` 0.8; piano `close` voicings at C4, velocity 0.6, `bright` +3; ride `ping` 1.5, `pitched` 0.75, `decay` 0.85. Tried and rejected: sax `bright` -1 (dull); piano velocities of 0.5 and under (no hammer).

## Rules

- **palette.jazz_swing_combo.R1** [tool] The cast is 3 to 5 instruments: exactly one `bass`, one drum kit, at least one of `lead` and `comp`, at most two leads and at most two compers. *Check:* `palette.ensemble_size`. *Source:* [R S72]; bounds hand-tuned.
- **palette.jazz_swing_combo.R2** [tool] No role is a stack: every instrument is one source, with no layers and no doubles. *Check:* `palette.no_stacks`. *Source:* [R S10]; [R S73]
- **palette.jazz_swing_combo.R3** [tool] Own-synth brushes, hi-hat foot and ride carry the static-guard filters of the table above, or tighter ones. The filters are track `fx`, which the Mix layer owns (own synths take no instrument fx): Palette names them in a ledger lock, Mix applies them, and the check runs at both steps (a warn at Palette until Mix has applied them). *Check:* `palette.static_guard`. *Source:* [R S12]; the control brief [R]; values hand-tuned.
- **palette.jazz_swing_combo.R4** [tool] In the audition loop the noise bed stays under the lead: the brush sweep is at least 12 dB under the lead by stem level, and no noise source (sweep, tap, hat) is the loudest stem above 3 kHz in more than 30% of frames. *Check:* `clarity.noise_bed`. *Source:* [R S74]; the 30% line is hand-tuned.
- **palette.jazz_swing_combo.R5** [tool] The bass is the only low source: below 100 Hz the kick stem is at least 6 dB under the bass stem, and no other stem has energy there. *Check:* `clarity.kick_under_bass` (the kick margin in the peak section), `clarity.low_end_owner` (the other stems). *Source:* [R S1]; the 6 dB is hand-tuned.
- **palette.jazz_swing_combo.R6** [judge] If two comping instruments are cast, the palette states a lay-out plan: which one comps in which kind of section. *Source:* [R S1]
- **palette.jazz_swing_combo.R7** [judge] There is one shared room, and at most one further space (a plate for the lead). The palette names them. *Source:* [R S1]
- **palette.jazz_swing_combo.R8** [guide] Choose the lead for the feeling and its register, then the comper that leaves that register free. *Source:* [R S1]
- **palette.jazz_swing_combo.R9** [guide] Set the lead's soft end first (breath, subtone, late vibrato): the head lives there, and the loud end is used once. *Source:* [R S7]
- **palette.jazz_swing_combo.R10** [guide] A piano that comps needs a hammer: do not solve a loud comp by lowering velocities under about 0.5; move the level. *Source:* [R S7]
- **palette.jazz_swing_combo.R11** [guide] Prefer the dry, dark, short sound for the comping guitar (Freddie Green); dark flatwound strings, no chorus. *Source:* [R S1]

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the pool, the roles, the ensemble bounds, the static guard as caps. Free: which lead, which comper, and every tone parameter. In the control only one of four runs shaped its sounds, and it ranked first [R S13]; the tone parameters are where this step's free quarter is.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| palette.general.R3 | core roles: `lead`, `comp`, `bass`, and `ride` or `brush` | above |
| palette.general.R5 | low-end roles `bass` and `kick`; sub line 100 Hz | [R S75]; hand-tuned |
| palette.general.R6 | lead bite: default threshold; a dark archtop lead (rolled off above 2.6 kHz) may sit 15 dB under | [R S58]; hand-tuned |
| palette.general.R8 | curve `jazz_combo`; the brush and hat sources are the ones to watch | [R S12]|

## Shared rules, overridden

- palette.general.R4: off. Reason: the genre has no stacks (R2 of this file), so there is nothing to overlap. `clarity.stack_overlap` is `"off"`.
- palette.general.R9: off. Reason: as above; no stack exists whose layers could state what they supply.

## Ledger block, additions

- **Decisions:** the cast by role; the lead instrument and why; the spaces.
- **Locked:** the cast; the static-guard preset.
- **Open items:** any role where a pool candidate was skipped for the synth, with the reason.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.ensemble_size` (new) | instruments by role in the palette layer | 3-5; one bass, one kit; at most 2 leads, 2 compers; error | [R S1]; hand-tuned | R1 |
| `palette.no_stacks` (new) | no track has layers or a declared double | none; error | [R S10]| R2 |
| `palette.static_guard` (new) | filter settings on own-synth brush, hat and ride definitions | sweep LP at most 3000 Hz at 24 dB/oct and HP at least 250 Hz; tap LP at most 6500; hat LP at most 7000; ride LP at most 10000; warn | [R S12]; hand-tuned | R3 |
| `clarity.noise_bed` (new; also Groove, Mix, Holistic) | sweep stem level against the lead stem; per noise stem, the share of 100 ms frames in which it is the loudest stem above 3 kHz, measured in the section where the brushes stand nearest the lead; not applicable to a kit without brushes | at least 12 dB under; error; at most 30%: warn (three tracks approved by ear measure 38-79%) | [R S76]; line hand-tuned | R4 |
| `clarity.low_end_owner` | energy below the sub line per stem | sub line 100 Hz; others at least 12 dB down; warn | [R S1]; hand-tuned | R5 |
| `clarity.kick_under_bass` | kick stem against bass stem below 100 Hz, peak section | at least 6 dB under; warn | [R S1]; hand-tuned | R5 |
| `clarity.role_empty` | core roles in the audition loop | `lead`, `comp`, `bass`, `ride` or `brush`; error | [R S1]| shared R3 |
| `phone.top_end` | top end and hiss against `jazz_combo` | existing thresholds | [R S60]| shared R8 |
| `ring.tone` | existing | existing thresholds | [R S25]| shared R7 |
| `clarity.stack_overlap` | n/a | off | this file | (shared R4, off) |
