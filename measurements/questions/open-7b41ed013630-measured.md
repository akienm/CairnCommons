# open-7b41ed013630 — measured (2026-12-06, akiendelllinux)

**Question.** Ticket f3e97490a04e (base's proofs declare what they read as text in SCANS) carried the constraint
"a cross-component read is declared, never fixed, here", against outline 19.6 (RULE 1: a ticket's proofs measure
only its own component). (Q#233)

**Answer: the outline stands; the ticket's constraint was wrong, and is rewritten.** The sentence came from the
backfill template and is true only of a one-clause backfill. base's ticket keys two clauses, and its second tooth,
test_it_reads_only_its_own_component, asserts every SCANS entry lies under cairn/tools/base/.

## What was measured

- All three proofs (test_base_reaches_no_device, test_help_answers_as_list_with_shortcuts,
  test_shim_starts_the_loop) print PASS for test_it_reads_only_its_own_component, and each reds when a path
  outside base (CLAUDE.md) is added to SCANS on a scratch copy (~/.akien/temp/bfic3 run, 2026-12-06).
- The constraint is rewritten through the commons machine to: "no cross-component read: every SCANS entry
  lies under cairn/tools/base/, and test_it_reads_only_its_own_component holds it (RULE 1, outline 19.6)".
  The same rewrite goes on press_office (6073b659113b) and recovery (56238c58ae9d) before their checks.
- One-clause backfills that do declare an outside read (rehearsal 52c31c6aa876, question 5f23134d0c19,
  sleep_cycle 8f4e9f16f3e4 already PROVED) get the Q#222/223 ruling: the read relocates into a proof in the
  component that owns it, each its own cast.
