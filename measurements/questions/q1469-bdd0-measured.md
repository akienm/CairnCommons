# open-146995a46e5f — measured

**Question.** The outline check on bdd0ed77930f (outline_checks/bdd0ed77930f-20261230T024909.json) asked which stands. The ticket's constraint said the cairn-home and box-identity steps never prompt, but outline 6.3.7.4 makes "Is this a cairn home?" a setup question.

**Answer: the ticket no longer takes a side.** The wording was CC's error: it silently picked 6.3.7.5 over 6.3.7.4, and both are Akien's lines that truly conflict (orchestrator, 2026-12-29). The constraint now reads that the box-identity step never prompts (6.3.7.5, open-d5262e03713b), and that whether the cairn-home step asks is for Q#429 at 6.3.7.4 (open-f47e9182213f) to settle. That question stays open against the ticket and holds its BUILDME until he answers. This answer settles nothing about the home question.

## Measured (2026-12-29)

- bdd0ed77930f's constraints [2] and [3], rewritten through the artifact door: "The box-identity step never prompts (re-plan 2026-12-29); whether the cairn-home step asks is Q#429's to settle, open-f47e9182213f." No line in the ticket now claims the home step does not prompt.
- cairn/devices/cairn/requirements/06-recovery-device.md, 6.3.7.4, carries [Q#429], committed 1a91bb10c.
- inspect_entry('bdd0ed77930f') reds the_ticket_has_every_answer_it_needs while open-f47e9182213f stands.
