# open-299f5f33a50e — measured

**Question.** The outline check held cd50dd3435f2 against 9.4.2.3.2.3. That line says a build whose measured changes are only deletions is judged on its retire record, not on a reversion tooth.

**Answer: 9.4.2.3.2.3 does not apply. cd50 reads only files the build ADDED or CHANGED, never a deletion.** An import death only happens when reverting the file makes the module ABSENT, or drops a name from it.

## Why the two cannot meet

- In a build that only deletes, the revert RESTORES the deleted file. `cairn/devices/tester/hollow.py`, the revert function at roughly lines 760-800, writes the anchor's blob back. Afterwards the module exists, so no proof can die with "No module named" or "cannot import name" naming it. Those builds still go through `_judged_as_retirement` (hollow.py:1298) on the retire record, unchanged by cd50.
- cd50's case is the revert branch that returns "removed (absent before the build)" (hollow.py:787): a file the build CREATED is taken away. The other import spelling, `cannot import name 'NEW' from 'pkg.kept'`, is a CHANGED file losing a name the build added. Neither is a deletion.
- The tooth cd50 counts is therefore not "the thing stays gone" (history kept as code, 1.3.7.1.1). It is a proof that USES what the build added, and it dies once that is taken away. That is an ordinary reversion tooth, which the outline line leaves standing for non-deletion builds.

## Measured

- 2026-12-29: read hollow.py's revert function (line 787 returns "removed (absent before the build)" for a file missing at the anchor) and `_judged_as_retirement` (line 1298). Read on main at b71d35e73.
- 2026-12-29: the live instance, 03daad62ef1b's first hollow (c18003c69). The build ADDED unseen_patches.py (+497). Reverting it removed the file, and the proof died with "cannot import name 'unseen_patches' from 'cairn.devices.codemother.machines.build_inspector'". It was not a deletion build.
