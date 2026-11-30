# Review: Brief (romanian)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 shared goals; 9 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `brief.romanian.R3` **The folk material's place is named.**
  - Evidence: the brief's `references`, `constraints` and `strand`; the user's prompt.
  - Fail when: neither a region nor a scene is named and the brief does not say that the default is taken; or the brief names one that contradicts the prompt.

- `brief.romanian.R4` **A folk-side drift is among the wrong feelings.**
  - Evidence: `wrong_feelings`; the drift list in the genre config.
  - Fail when: no entry of `wrong_feelings` is a folk-side drift (postcard or tourist folklore, or one of the genre's listed drifts).

- `brief.romanian.R5` **Neutrality holds.**
  - Evidence: the brief's `feeling`, `constraints` and `references`; the user's prompt; [anthem.md](../anthem.md) if the anthem is named.
  - Fail when: the brief uses nationalist or party imagery the prompt did not ask for; or it does not say what the folk material stands for; or the anthem is to be quoted and `constraints` lacks any of: fragments only, no new words, credit to Anton Pann, no Lotte V voice.
