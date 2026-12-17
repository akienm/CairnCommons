# open-16617befd234, open-d3004f7b17ee — measured

**Questions.** The outline check held 3ecc37cfc29a (open-16617befd234) and eea6630cd0aa
(open-d3004f7b17ee) on Q#342 at 9.4.2.3.7.2. Q#342 asks what the hourly tier should reach.

**Answer: neither ticket changes the reach, so neither has anything to answer.** Both leave the
hourly's reach as 9.4.2.3.7.2 says it is. They change only what reading the yellow set costs.

## The set is unchanged

- `yellow_set()` returns exactly `inspect()['yellow']`.
- The proof asserts that equality over a scratch census that carries both yellow kinds and a red
  component: `cairn/devices/codemother/machines/build_inspector/proofs/test_the_yellow_set_reads_without_a_whole_repo_inspect.py`,
  tooth 1. It is green in wt-3ecc (branch 3ecc-build).
- eea6 swaps the judge the hourly tier asks, from `inspect` to `yellow_set`.
  - `yellow_proofs()` reads the same list.
  - The reseal-yellow fixture reseals the same proofs:
    `cairn/devices/tester/proofs/test_reseal_yellow_reseals_yellow_and_its_dependents.py`,
    tooth 1.

So whatever Akien answers on Q#342 (direct dependents, all of them, or capped by the hour), it
composes with these tickets unchanged. Q#342 stays open with him.

## What changes is the cost (akiendelllinux, 2026-12-17)

- **Whole-repo inspect:** ~854 s CPU (853.6 s wall, 861.5 s CPU).
  - Instrument: `~/.akien/temp/fpx/f2c/timeInspect.py`.
  - Live: envelope f556b3784b78 (21:00:02 UTC) held codemother's ask thread at 593 s CPU at 21:10.
- **yellow_set alone:** 57.7 s wall over the same 92 rows.
  - Census 3.1 s, component_color 2.3 s, a_reached_component_moved 51.7 s, dependents 0.6 s.
  - The result was 2606 yellow and 8 red.
