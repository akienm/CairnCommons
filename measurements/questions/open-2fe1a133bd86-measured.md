9ac5f5e882f1: code or tooth? (measured 2026-12-01 on akiendelllinux, akienasus_cc_0)

1. The red: at HEAD ce9be34ef, test_clause_1_the_cc_data_row_mints_no_red read cc's live seal
   cairn/devices/cc/validations/test_a_close_over_a_diverged_repo_rebases_or_stops.json and
   compared it to four hard-coded tooth names. 557e115bdff5 (1d9413dee) renamed
   test_a_diverged_commons_is_rebased_and_pushed_or_named to ..._diverged_house_..., so the
   clause went red with this ticket's code (proof_coverage.py) unchanged. The data-row
   behaviour the clause guards still held: red stayed [].
2. Clause 2 read every **/validations/*.json tail in the repo (n >= 500): the same shape,
   a re-test of every neighbour's seal.
3. The fix is to the tooth, not the code. Clauses 1 and 2 now run against stand-ins the proof
   builds: clause 1 writes and runs a fixture proof that prints four PASS teeth around the
   seal-shaped data row '    failed pull: rc 5, named, no crossing, 1 ahead, no rebase left
   open'; clause 2 compares teeth_printed against the copied baseline over eight fixture tails
   (marker-first, marker-last, report-word labels, path rows, duplicates, plain data rows,
   empty). The __main__ became the house runner (per-tooth try/except).
4. Not hollow: the rewritten proof was run with proof_coverage.py swapped for its pre-build
   bytes (git show 9dbc5a675^:cairn/tools/proof_coverage/proof_coverage.py): clause 1 FAIL
   (red ['pull: rc 5, named, ...']), clause 3 FAIL, clause 2 PASS (it is the no-regression
   clause). At HEAD all three PASS; bin/cairn test over it: 1 green.

Grounds: outline 9.4.2.3.7.6 (a red is first a question: code or tooth; a tooth change carries
that decision in the same act); Akien's 2026-12-01 contract ruling (a proof validates its own
contract against stand-ins and never re-tests a neighbour).
