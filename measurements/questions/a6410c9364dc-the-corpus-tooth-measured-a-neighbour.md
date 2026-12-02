# a6410c9364dc — the corpus tooth measured a neighbour over the live corpus

Answers open-6ea5d2ee365a (is the code wrong, or the tooth?). CC's measurement, not Akien's ruling.

- 2026-12-01, Dell: `test_proof_coverage.py`'s corpus tooth asked build_inspector's
  `proof_covers_the_ticket` over the bus across the live corpus — 1492 tickets, 354 s,
  `InspectRefused` at the 300 s bound. The code under test, `lacks()`, named an uncovered
  ticket and cleared a covered one in the same run's other teeth.
- The 12-01 contract ruling (a proof validates its own contract against stand-ins, never
  re-tests a neighbour) puts the fault in the tooth. feeb4c786b14 clause 4 was a one-time
  before/after measurement, recorded 2026-09-07.
- 2026-12-02, Dell: the rewritten tooth over a four-ticket fixture corpus — 35/35 green in
  7 s (`bin/cairn`-free run, scratch CAIRN_INSTANCE_ROOT, venv python), and it still reds a
  `lacks()` that clears everything.
