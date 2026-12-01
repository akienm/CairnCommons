# Measurement for open-e2f65f5cc593 (2026-12-01, akiendelllinux)

Question: test_each_run_tickets_its_new_reds_and_orphans.py (207c4074b3d5): tooth 5 counted the tester's commit per call and tooth 6 held the casts behind another's staged change (D7), both gone in bf21d1522d1c. Rewrite or retire?

Measured 2026-12-01 on akiendelllinux, wt-bf21: bin/cairn test over the proof with cairn/devices/tester/red_tickets.py at main (git show HEAD:) and again at the build (~/.akien/temp/bf21_hollow.txt, ~/.akien/temp/bf21_t.txt).

Rewritten teeth 5 and 6: red at main, green at the build; the whole proof green at the build (9 teeth).

So: The tooth, rewritten: tooth 5's subject (what a run casts lands in the same act and the tester pushes nothing) stands, measured now as one ask, and so one commit, per cast. Tooth 6's hold is gone with the N-writer tree, but its subject (another writer's staged change and the run's casts stay apart) stands: the run casts all three, the staged change is still staged and in none of their commits, and nothing is held.
