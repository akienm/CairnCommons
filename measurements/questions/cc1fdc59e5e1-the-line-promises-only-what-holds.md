# cc1fdc59e5e1 — 9.4.15.4 rewritten to promise only what holds

Answers open-003d3c80ee73 (outline check on cc1fdc59e5e1 against 9.4.15.4). CC's reading, measured;
not Akien's ruling.

- Measured 2026-12-02, Dell: the line drew questions open-8722a49da09c, open-c65ee63e56a3,
  open-003d3c80ee73, open-b66a7c7ec4e8 from four siblings (0cfcf634b484, cc1fdc59e5e1 twice,
  f50ed64d6cdf) — every one on the clause "callers do not change", while every sibling is a
  caller that changes. Static AST import BFS (`~/.akien/temp/fp-bfs.py`, imports nothing):
  `cairn.machines.skill_block.skill_block -> cairn.tools.base.ticket_log ->
  cairn.devices.codemother.tools.commons_client` (see
  measurements/questions/cc1fdc59e5e1-skill-block-imports-the-reader.md).
- The line is rewritten once so it makes no promise a sibling breaks: "they live in a reader
  module whose import closure holds no commons_client. Anything on a verdict path or a sieve
  imports the reader module directly. The writer module keeps the writes and re-exports the
  readers, so callers off those paths need not change."
- skill_block is on a verdict path; importing field_value from ticket_file is the second
  sentence, not a breach. Ticket and outline agree; build unchanged.
