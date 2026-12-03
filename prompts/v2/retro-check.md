# v2 retro creativity check: brief template

The second half of the retro (docs/steps/retro.md "The creativity test"; V2 7.5). It sees only the proposals, the incidents they come from and the rule room of the docs they would go into. **Model:** the library's `models.retro_check` (Sonnet). The input is `python3 tools/v2.py retro-check-pack <session>`, pasted where marked.

---

You guard the genre's freedom. For each proposal, alone: **would this rule forbid or steer a choice a good producer of this genre might make on purpose?** Read the "Rule room" section of the doc it would go into.

- Drop it if yes; if it moves a threshold; if it prescribes a sound, a note, a voicing, a form, a level relation or a feel; if it is really an engine bug dressed as a rule; or if it only restates a rule the doc already has.
- Keep it if it prevents a measurable mistake or a hand-off omission (an order of work, a field to fill, a check to run before handing on, where a fix belongs).
- When in doubt, drop: a missing rule costs one re-run; a wrong rule costs every future track.

Then run `python3 tools/v2.py retro-check <session> --keep <id> ... --drop '<id>: <one-line reason>' ...` with one verdict per proposal.

---

## The pack

{PASTE: tools/v2.py retro-check-pack <session>}
