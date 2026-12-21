# open-eeea28df63f6 — measured

**Question.** At PROVED, the hollow for a65c57253113 (cairn 95e2668f4) skipped the ticket's only
write, `cairn/devices/recovery/proofs/test_ground_loop_survives_its_caller.py`, because it is
under proofs/ and reverting an instrument makes no reading. It recorded 0 measured.

**Answer: the revert-and-rerun was already taken, by the red-first pair on main.** The code under
test (`_marked`, which adds `--setenv=CAIRN_TESTER_TEST_ID=<tid>` to the proof's own systemd-run)
and the instrument are one file. So no subject outside proofs/ exists for SCANS to name.

## The two readings (akiendelllinux, 2026-12-21)

- **Without the fix: RED.** `cairn/devices/recovery/validations/test_ground_loop_survives_its_caller.json`
  at cairn `55a312835` (13:16:43, the reseal of the proof commit 36e0cda65, before the build).
  Its last record has verdict red and fails exactly tooth 2 of the a65c PROVES key:
  "inside a tester run, a unit this proof starts with its own systemd-run carries the run's test id".
- **With the fix: GREEN.** The same file at `198c09585` (13:27:36, sealed under rung-4 ruling
  a65c57253113). Between the two, the proof file differs only by the build (20 lines; `_marked`).

The teeth catch a build without the fix: measured once on each side. That is a measurement, not
"cannot be measured" (Law 10).
