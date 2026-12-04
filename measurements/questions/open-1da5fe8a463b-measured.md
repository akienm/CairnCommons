# Does 3b3c3be53161 depend on Q#176? (open-1da5fe8a463b)

Measured 2026-12-04 by akienasus_cc_0 on akiendelllinux.

- The build is the diff ~/.akien/temp/s1/rep_client.diff (66 changed lines) over two proofs:
  cairn/devices/db_domain/tools/client/proofs/test_a_test_run_asks_the_owner_where_it_reads.py and
  cairn/devices/db_domain/tools/client/proofs/test_a_test_run_reads_only_the_testing_tables_it_created.py.
- What it changes: the cleanup path only. Each `_drop_testing` drops its testing copy through
  `store.drop_table(name, owner, conn=conn)` in place of a hand `DROP TABLE` + `DELETE FROM cairn_owned`,
  keeping its `SELECT current_database()` assertion; one tooth (test_the_cleanup_drops_through_the_owner_gate)
  asks that a wrong owner is refused.
- `grep -ciE "seq|nextval|setval" rep_client.diff`: 0 hits. The build reads and writes no sequence,
  and no row's position in live; which reading of seq Q#176 settles (a snapshot of live at the run's start,
  or a sequence number live rows carry) changes neither what it builds nor what its proofs measure.

Q#176 stays Akien's and stays open.
