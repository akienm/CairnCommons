# Measurement for open-a1728693b014 (2026-12-02, akiendelllinux)

Question: does Q#176 (outline 4.3.1.5.1.5.2: does "seq" mean a snapshot of live at the run's start,
or a sequence number live rows carry?) bear on ticket 9c2e51d7a0b4?

Read: the build's diff in ~/.akien/temp/wt-unseal against cairn 50c17a971 (8 files:
cairn/tools/validation_store/validation_store.py, cairn/devices/tester/device.py, and six tester
proofs). `grep -nE "db_domain|psycopg|connect\(|dbproxy|5432|context="` over validation_store.py
and the guard proof finds only two comments saying the validations table left the database
(validation_store.py:8, :1082). The changed lines of device.py name no db or session (count 0).
Validations are git-JSON files beside each proof; persist_validation writes a file, never a row.
The guard proof's fixtures write under a tempfile.TemporaryDirectory.

So the build reads and writes no database row in live or testing context, and holds under either
answer to Q#176. The outline check's touch reached all of section 4 (it listed "4" as touched),
which is how 4.3.1.5.1.5.2's open question was bound.

Answer: Q#176 does not bear on this build; Q#176 itself stays open for Akien.
