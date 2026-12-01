# Measurement for open-75b245bd93b7 (2026-12-01, akiendelllinux)

Question: does Q#176 (outline 4.3.1.5.1.5.2: does "seq" mean a snapshot of live at the run's start,
or a sequence number live rows carry?) bear on ticket e36513d126cf?

Read: bin/cairn.py at cairn 4d7057d77, lines 183-262 (_wire_link, _superclaude_stale, _wiring_gap,
_wire_instances), the only code the ticket writes besides its proof. `grep -cE
"db_domain|psycopg|5432|testing|store|sql"` over those lines returned 0. The planned proof,
bin/proofs/test_a_worktree_run_leaves_the_live_links_alone.py (the ticket's constraint), works on
scratch git checkouts and a scratch CAIRN_INSTANCE_ROOT of symlinks, and opens no db session.

So the build reads and writes no database row in live or testing context, and holds under either
answer to Q#176. The outline check's touch of 4.3.1.5.1.5.2 came through the proof's "scratch
instance root, never live" constraint, which is about the filesystem, not the TESTING database.

Answer: Q#176 does not bear on this build; Q#176 itself stays open for Akien.
