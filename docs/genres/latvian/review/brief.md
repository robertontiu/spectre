# Review: Brief (latvian)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 shared goals; 9 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `brief.latvian.R3` **The folk material's place is named.**
  - Evidence: the brief's `references`, `constraints` and `strand`; the user's prompt.
  - Fail when: neither a region nor a style is named and the brief does not say that the default is taken; or the brief names one that contradicts the prompt.

- `brief.latvian.R4` **A folk-side drift is among the wrong feelings.**
  - Evidence: `wrong_feelings`; the drift list in the genre config.
  - Fail when: no entry of `wrong_feelings` is a folk-side drift (postcard or tourist folklore, or one of the genre's listed drifts).

- `brief.latvian.R5` **Neutrality holds.**
  - Evidence: the brief's `feeling`, `wrong_feelings`, `constraints`; the user's prompt.
  - Fail when: the brief names an enemy nation or party as the target; or it frames the subject as violent triumph where the prompt did not; or it adds a political stance the prompt does not contain; or the subject is political and `constraints` does not exclude the Lotte V voices for words.
