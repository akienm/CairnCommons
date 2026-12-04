# Does house.py put the commons machine in a reader's import closure? (open-dd6323a70f5e)

Measured 2026-12-04 by akiendelllinux_cc_0 on akiendelllinux.

- house.py's module-level imports are `os`, `threading`, `pathlib` (`grep -n "^import\|^from"`:
  lines 28-32, `__future__` included). `CommonsGate` is imported inside `Answerer.__init__`, so
  `import ...commons_client.house` adds nothing that reaches a bus to an importer's closure.
- house is a proof's face, not a reader: its only callers are proofs (the 12 importers today build the
  same answerer by importing `codemother.machines.commons.gate` at call time). No verdict path or sieve
  imports it; fire_path_unreachable reads verdict paths, and a proof is not one.
- client.py, where 9.4.15.4 names `reach` entering (commons_client:122), is unchanged by this ticket.

The ticket stands and 9.4.15.4 stands with it: house.py is neither a reader nor on a verdict path, and its
import closure holds no commons_client and no bus.
