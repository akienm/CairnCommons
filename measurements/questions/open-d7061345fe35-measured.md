# open-d7061345fe35 — measured

**Question.** Ticket 68327f31404b is a proofs-only build: it changes only
`cairn/devices/codemother/machines/build_inspector/proofs/test_address_sieve.py`. Its hollow
reads UNMEASURED (8c1999f78ca5), because PROVES names only 68327f31404b and that ticket
never touched a subject the proof imports, so no subject can be reverted. What measures
its teeth?

**Answer: timing measures them, not a revert.** 68327f31404b changes what the proof costs, not
what it catches. The counterfactual is the proof before and after the change, under the
budget it declares, and both sides were measured on akiendelllinux on 2026-12-17.

## Before 68327f31404b (proof at 8f83dde96)

- Tooth 9 called a whole-repo `inspect()`. One run took **853.6 s wall and 861.5 s CPU**
  (self plus children). Loadavg was 4.11 at the start and 3.06 at the end, so the run was
  CPU-bound, not slowed by load. It covered 92 components and returned 17 findings.
  - Instrument: `~/.akien/temp/fpx/f2c/timeInspect.py`
  - Output: `~/.akien/temp/fpx/f2c/ti.log`
- The proof declared `PROOF_TIMEOUT_S = 900`. Its reseal timed out and sealed nothing, so
  the stale seal refused e4b145028ce4 at PROVED through `component_color`.
- So the old proof under the new budget of 300 s reads **red** (tooth 9 alone is 854 s).

## After 68327f31404b (proof at cee9c5cff, sealed at cb588a447)

- Tooth 9 calls `address_is_resolved_never_spelled` over every live `device_census` row,
  exactly as `_inspect`'s `fire()` calls it.
  - Census: 1.9 s, 92 rows.
  - Sieve over all rows: 7.7 s, 0 findings.
  - Instrument: `~/.akien/temp/fpx/f2c/protoTooth9.py`
  - Output: `~/.akien/temp/fpx/f2c/pt9.log` (2026-12-17 13:27)
- Sealed run: `bin/cairn test --seal` gave returncode 0, **wall_s 22.605**, and teeth 1–9
  all `ok`. The record is
  `cairn/devices/codemother/machines/build_inspector/validations/test_address_sieve.json`
  at commit cb588a447 (rung 4), dated 2026-12-17T13:23:47.
- `PROOF_TIMEOUT_S = 300`, so the new proof runs well inside its budget.

## What still catches

Teeth 1–8 are unchanged by 68327f31404b. Each plants the defect on a scratch tree and demands
the catch. Tooth 8 proves the sieve is registered in the nest. Tooth 9 keeps both of its
invariants over the live corpus: every real component is shaken, and every finding names a
file on disk. It never asserts a count.

## Disposition

The hollow reading for 68327f31404b is this timing pair. The tool cannot take it yet: a
hollow for a proofs-only change would revert the proof to its old version under the new
budget. That gap is cast as its own ticket (orchestrator, 2026-12-17).
