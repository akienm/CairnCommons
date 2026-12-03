# open-25c6c43f5f63 — measured 2026-12-03

Question: ticket d388aa882d62 touches outline 4.3.1.5.1.5.2, where Q#176 stands open (what 'seq' pins in the TESTING database's overlay).

Measurement: `grep -nE "db|psycopg|5432|sql"` over cairn/devices/tester/proofs/test_a_snapshot_leaves_the_bulk_folders_behind.py returns no database use. The planned isolation.py change touches only _snapshot_ignore, the instance-space copy hook. The ticket reads and writes no database row.

Same finding as open-eea723f44e7b on this ticket, re-asked by the re-chart.
