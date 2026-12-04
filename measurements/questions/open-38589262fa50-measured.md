# open-38589262fa50 — measured

**Question.** Ticket eb58a0fdac09 touches outline section 4.3.1.5.1.5.2, where Q#176 stands open
("does seq mean a snapshot of live as it stood at the run's start, or a sequence number live rows
carry?"). What is the answer?

**Answer: Q#176 stays Akien's and stays open. This ticket does not depend on it.**

## What was measured (2026-12-04)

- 4.3.1.5.1.5.2 is how the TESTING database works. Q#176 sits in clause (4), the read overlay:
  testing rows first, live underneath, live pinned at the seq the run started at.
- eb58a0fdac09's only build write is cairn/tools/scratch/proofs/test_scratch.py (build commit
  e9f859b01; its other three paths are seal records and the journal).
- `grep -c -i -E '\bseq\b|database|db_domain|5432|snapshot'` over that file at e9f859b01: 0.
  The proof opens no db session. It reads fixture trees it writes under scratch_dir and runs
  dead interpreters over them.
- So neither reading of seq changes what the ticket builds or what its teeth measure. The outline
  check matched the section by area (proofs and the test runner), not by the seq clause.

## Disposition

The ticket goes forward. Q#176 is not answered here and stays open in the outline for Akien.
