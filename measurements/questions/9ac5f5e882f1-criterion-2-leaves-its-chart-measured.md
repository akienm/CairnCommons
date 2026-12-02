# 9ac5f5e882f1: validate criterion 2 leaves its chart (measured 2026-12-01, akiendelllinux)

## What was measured

1. `sail.py verdict 9ac5f5e882f1` re-ran validate criterion 2, `bin/cairn test cairn/tools/proof_coverage/proofs/test_proof_coverage.py`. It exited 1, and the verdict gate refused. Log: `~/.akien/temp/sweep/v-9ac5.log`.
   - The red tooth was `test_the_live_corpus_reds_every_ticket_at_proveme`, feeb4c786b14 clause 4.
   - It raised `InspectRefused: inspect 'proof_covers_the_ticket' refused: no answer from codemother over the bus: TimeoutError: no reply ... within 300s`.
2. Rerun alone with `bin/cairn test` on that proof: 1 red, 354 s, at load average 2.47. The commons holds 1492 tickets.
3. 9ac5's own proof, `test_a_green_proofs_data_row_mints_no_label_tooth.py` (criterion 1), is green.
   - Hollow at cairn 9604209e6: 1 file measured, 0 hollow.
   - With proof_coverage.py reverted to pre-build, clauses 1 and 3 go red.
   - Clause 2 covers what criterion 2 claimed for this build: no green seal's data row parses to a red tooth. It compares `teeth_printed` against the pre-build parser over eight fixture tails.

## Why the criterion leaves

- **Akien's 12-01 contract ruling:** a proof validates its own contract against stand-ins and never re-tests a neighbour. Criterion 2 re-ran proof_coverage's whole suite, including a tooth that asks build_inspector's sieve over the live corpus. That is not 9ac5's contract.
- **The red is not dropped; it moves to its own address.** Ticket a6410c9364dc ("proof_coverage's corpus tooth reads a fixture corpus, not the live one") was cast 2026-12-01 and carries it.
- **What covers criterion 2's claim for this build:** 9ac5's clause 2 fixtures, in `cairn/tools/proof_coverage/proofs/test_a_green_proofs_data_row_mints_no_label_tooth.py`.
