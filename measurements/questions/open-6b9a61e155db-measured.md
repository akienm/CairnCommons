# Measurement for open-6b9a61e155db (Q#189, 2026-12-01, akiendelllinux)

Question: does 557e115bdff5's commons_clean move the commons machine's refusal (outline 9.4.15.2) into the
voyage scripts?

Read: cairn/devices/cc/scripts/prove.sh and close.sh at wt-557e 739c32891. commons_clean runs
`git -C $CC status --porcelain -uall` up to three times and, when a path is dirty in every read, prints
"COMMONS DIRTY: ..." and returns 1, so the script exits 5. It runs no git add, commit, pull or push in the
commons and asks the machine nothing: the proof test_the_voyage_scripts_leave_the_commons_to_its_writer.py
tooth 1 logs every git call by directory and finds no write subcommand in the commons (green 4/4 at the build,
red 3/4 on main). Every write and commit into the commons still goes through the machine's door, which alone
judges and refuses an ask (9.4.15.2 unchanged; gate.py not in the ticket's bounds).

So the script refuses nothing the machine would land: it observes a tree it no longer writes and fails its own
step when another writer left dirt there (Law 7). The two do not contradict; the outline now says so at
9.4.15.3 (CC's decision: the mechanism is CC's, not a picture in Akien's head).

Answer: both stand; the ticket's dirt check is a read, recorded at outline 9.4.15.3.
