# Latin pop: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs merged with Groove ([workflow.md](workflow.md)); the chart must still stand alone. Where Melody ran first, read the melody layer and harmonise under its strong beats.

## Targets

| Item | Value | Source |
|---|---|---|
| Mode | major in `bachata`, `bolero`, `ballad`, `acoustic` (15-27% of tracks read minor); mostly minor in reggaetón at large (73%) but major in the romantic pop strand | [R: reference.md "Configuration", Keys; the key detector is unreliable on modal and borrowed-chord harmony] |
| Section form length | 8 bars; an intro of 4 or 8 | [R: reference.md "Configuration", Form] |
| Changes per bar | 1, at most 2 | hand-tuned (the shared default) |
| `urbano` | a loop of two to four chords | [R: "Harmony" below] |
| Allowed tensions for `melody.chord_fit` and `parts.chart_fidelity` | on major: 6, maj7, 9; on minor: 7, 9; on dominants: 7, 9, ♭9 | the bolero and filin colours [R: below]; the list is hand-tuned |

## Rules

- **harmony.latin_pop.R1** [judge] The mode follows the strand: in `bachata`, `bolero`, `ballad` and `acoustic` the main section form is in a major key, or the ledger names the reason for minor (a bitter or haunted subject; a minor verse that opens into the relative or parallel major in the chorus counts as major). *Source:* measured key shares [R: reference.md "Configuration", Keys; "The shared core" 6]; "minor is a choice for a bitter or haunted letter, not the default" [R: below].
- **harmony.latin_pop.R2** [guide] The bachata and bolero vocabulary: diatonic I-IV-V with the V always a dominant seventh, secondary dominants into IV and V, the minor iv borrowed in a major key for the ache, a diminished passing chord between I and ii. The bolero and filin add sevenths and ninths (maj7, m7, 9, a dominant 7♭9 leading home). *Source:* craft from the repertoire; **no musicological source was found** [R: below]. Hand-tuned.
- **harmony.latin_pop.R3** [guide] A key lift before the last chorus is a habit of the ballad: use it only if it means something. The same lift played for applause is the wedding-band neighbour. *Source:* [R: below; brief.md "Nearest wrong feelings"]. Shared harmony.general.R11 already asks that it be prepared or named.
- **harmony.latin_pop.R4** [guide] Keep the progression short enough that the cell and the line carry the section; write the bass notes the chart needs (inversions, the pickup into beat 3) as chart bass notes, since the bass line itself belongs to Groove. *Source:* [I]; [R: groove.md].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 (`harmony.rhythm`) | strong positions: beats 1 and 3; at most 2 changes per bar | shared default |
| harmony.general.R5 (`harmony.phrase_grid`) | 4 bars (8-bar sections, 4-bar intros) | [R] |
| harmony.general.R6 (`melody.chord_fit`) | tensions as in "Targets" | hand-tuned |

## Carried from v1

### Harmony
- **Major keys dominate** these strands by measurement (see Keys above); minor is a choice for a bitter or haunted letter, not the default.
- **Bachata and bolero vocabulary** (craft, from the repertoire; no musicological source was found in this pass): diatonic I-IV-V with the V always a dominant seventh, secondary dominants into IV and V, the minor iv borrowed in a major key for the ache, a diminished passing chord between I and ii, minor verses that open into the relative or parallel major in the chorus; the bolero and filin add the crooner's sevenths and ninths (maj7, m7, 9, dominant 7b9 leading home). The requinto arpeggiates these chords and fills phrase ends with runs in thirds or sixths.
- **Latin pop ballad:** pop progressions (I-V-vi-IV and its rotations), a key lift before the last chorus as a habit to question.
- **Reggaetón-pop:** two- to four-chord loops, often minor in reggaetón at large (73% minor, Mixgraph) but major in the romantic pop strand (catalogue).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.rhythm` | shared | beats 1 and 3; at most 2 per bar; error and warn | hand-tuned | shared R4 |
| `harmony.phrase_grid` | shared | multiple of 4; warn | [R] | shared R5 |
| `melody.chord_fit` | shared | 70%, with the tensions above; warn | hand-tuned | shared R6 |
