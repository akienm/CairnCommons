# Measurement for open-eea723f44e7b (2026-12-03, akiendelllinux)

Question: does Q#176 (outline 4.3.1.5.1.5.2: does "seq" mean a snapshot of live at the run's start,
or a sequence number live rows carry?) bear on ticket d388aa882d62?

Read: the build's two files in the house tree over cairn aee5389f1 —
cairn/devices/tester/isolation.py (one tuple `_EMPTY_ON_ARRIVAL` and one address check in
`_snapshot_ignore`, the instance-space copy's ignore hook) and the new proof
cairn/devices/tester/proofs/test_a_snapshot_leaves_the_bulk_folders_behind.py.
`grep -nE "db_domain|psycopg|connect\(|dbproxy|5432|cairn_testing|seq"` over the changed lines
returns 0; the proof's only store import is validation_store.standing, which reads git-JSON seal
files. The proof's fixtures write under a scratch_dir root, never a database.

So the build reads and writes no database row in live or testing context, and holds under either
answer to Q#176. The outline check bound it by section, as it did for 9c2e51d7a0b4
(open-a1728693b014) and e36513d126cf (open-75b245bd93b7).

Answer: Q#176 does not bear on this build; Q#176 itself stays open for Akien.
