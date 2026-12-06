# open-2cdc4637ab39 — measured (2026-12-06, akiendelllinux)

**Question.** Ticket 5f23134d0c19 (question's proof declares what it reads as text in SCANS) against outline 19.6
(RULE 1): the ticket drops the proof's read of skills/sorted/SKILL.md, while its cast constraint said "a
cross-component read is declared, never fixed, here".

**Answer: the outline stands.** 19.6 says a ticket's proofs measure only that component. The constraint dated
from the cast, before the orchestrator ruled (2026-12-06) that a read outside the component is relocated or
dropped, never declared in SCANS. The replan replaces both cast constraints ("no tooth changes" too) with ones
that agree with 19.6. The build already does what 19.6 says.

## What was measured

- The proof at main 111f36876 read 31 files as text that it did not declare, 12 of them outside
  cairn/tools/question (skills/sorted/*, bin/cmd/question). Measured with
  cairn.tools.proof_reads.uncovered_reads over the proof in the worktree ~/.akien/temp/q5f/cairn.
- Each surface the wording tooth walked outside the component already has a proof at its own address:
  skills/sorted/proofs/test_sorted_never_says_follow_up.py, bin/proofs/test_the_question_verb_never_says_follow_up.py,
  cairn/tools/operator_inbox/proofs/test_the_inbox_never_says_follow_up.py (ls, 2026-12-06).
- The SKILL.md assertion (`cairn question rebind`, `--spawned`) is wording outline 0.6.2 deprecates
  (cairn/devices/cairn/requirements/00-how-to-read-this.md), so nothing re-homes it; the same disposition
  52c31c6aa876 took for its skills/sail read (open-15bf06192959).
- After the build the proof read green twice under bin/cairn test; uncovered_reads returns {} and every SCANS
  entry lies under cairn/tools/question/.

## Disposition

The outline stands; the ticket's constraints are replanned to agree with it, and the build goes forward.
