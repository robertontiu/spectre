# Review: Brief (ukrainian)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 shared goals; 9 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `brief.ukrainian.R3` **The folk material's place is named.**
  - Evidence: the brief's `references`, `constraints` and `strand`; the user's prompt.
  - Fail when: neither a region nor a genre layer is named and the brief does not say that the default is taken; or the brief names one that contradicts the prompt.

- `brief.ukrainian.R4` **A folk-side drift is among the wrong feelings.**
  - Evidence: `wrong_feelings`; the drift list in the genre config.
  - Fail when: no entry of `wrong_feelings` is a folk-side drift (postcard or tourist folklore, or one of the genre's listed drifts).

- `brief.ukrainian.R5` **Neutrality holds.**
  - Evidence: the brief's `feeling`, `wrong_feelings`, `constraints`; the user's prompt.
  - Fail when: the brief names an enemy, a party or a nation as the target of the track's anger; or it frames martial or Cossack imagery as glory; or it adds a political stance the prompt does not contain; or the subject is political and `constraints` does not exclude the Lotte V voices for words.
