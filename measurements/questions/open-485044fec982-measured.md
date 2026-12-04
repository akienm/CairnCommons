# Does 56de9244c0df depend on Q#176? (open-485044fec982)

Measured 2026-12-04 by akienasus_cc_0 on akiendelllinux.

- The build is the diff ~/.akien/temp/s1/rep_trees.diff (36 changed lines) over one proof:
  cairn/devices/librarian/tools/trees/proofs/test_a_test_run_reads_a_tree_where_its_rows_are.py.
- What it changes: the cleanup path only. `_drop_testing(name, owner)` drops its testing copy through
  `store.drop_table(name, owner, conn=conn)` in place of a hand `DROP TABLE` + `DELETE FROM cairn_owned`,
  keeping its `SELECT current_database()` assertion; one tooth (test_the_cleanup_drops_through_the_owner_gate)
  asks that a wrong owner is refused.
- `grep -ciE "seq|nextval|setval" rep_trees.diff`: 0 hits. The build reads and writes no sequence,
  and no row's position in live; which reading of seq Q#176 settles (a snapshot of live at the run's start,
  or a sequence number live rows carry) changes neither what it builds nor what its proofs measure.

Q#176 stays Akien's and stays open.
