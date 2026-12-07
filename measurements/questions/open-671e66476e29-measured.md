# open-671e66476e29 — measured (2026-12-07, akiendelllinux)

**Question.** The outline check bound Q#176 (open in 4.3.1.5.1.5.2, how the TESTING database works: does seq mean a
snapshot of live at the run's start, or a sequence number live rows carry? a857e2262839) to ticket 32c8ed738da9 and
asked for its answer.

**Answer: Q#176 does not bear on this ticket. Q#176 itself stays open, for Akien.** 32c8ed738da9 writes only
cairn/devices/tester/proofs/test_validation_store.py and its seal (bounds.in). The proof neither reads nor
writes the testing database, the db proxy or any seq, so no answer to Q#176 changes a line of the build.

## What was measured

- `grep -i "seq|dbproxy|snapshot"` over the proof at main (afe76fc0b): three hits, all the word "snapshot" in
  prose about census invariants (lines 107, 597, 600), none about the database. The ticket's build deletes those
  three lines (the census tooth retires onto build_inspector).
- The build diff (worktree ~/.akien/temp/xtv/cairn, 59 insertions, 120 deletions) touches only that proof.

## Disposition

The ticket goes forward; Q#176 stands unanswered in its own section.
