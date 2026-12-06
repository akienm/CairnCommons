# open-4e5513758a35 — measured

**Question.** Ticket 0b0e12ba2521's clause 2 holds every file a bin proof declares it reads
inside bin/. Four bin proofs read .claude/settings.json, which lies outside bin/. May bin's
clause-2 tooth admit that one path?

**Answer: yes, by name only.** .claude/settings.json is not a component. It is the host-seam
where bin's hooks are registered with Claude Code. A proof that a gate is wired has to read it.
Clause 1 holds because the path is declared in SCANS. Clause 2 becomes "reads only bin/ and
the host-seam bin's hooks register into". The tooth admits exactly `.claude/settings.json`, as
the named constant BIN_HOOK_SEAM carrying this why, and never as a pattern.

## What was measured (2026-12-06, on 149690c29)

- cairn/tools/proof_reads.uncovered_reads finds .claude/settings.json read as text, and
  declared nowhere, by exactly these four bin proofs:
  - bin/proofs/test_a_bash_write_around_the_door_is_named_after_it_runs.py
  - bin/proofs/test_artifact_gate.py
  - bin/proofs/test_delete_gate.py
  - bin/proofs/test_proof_gate.py
- The other four proofs in the ticket's bounds read only under bin/:
  - test_no_bin_proof_spawns_a_bare_bash.py reads bin/proofs/*.
  - test_retention_window_probe.py reads bin/probes/retention_window.py.
  - test_the_instance_address_proof_compares_posix.py reads bin/proofs/test_cairn_instance_address.py.
  - test_the_linux_launcher_execs_the_python_dispatcher.py reads bin/cairn.
- CLAUDE.md, under "Standing approval": "A hook registration in `.claude/settings.json` that a
  cast ticket's decisions name is approved by this line". That file is the system's own named
  home for hook registrations, and bin's gates are registered there.
- The run was mkbf.py over the eight proofs in ~/.akien/temp/bf/cairn. Red-first results are
  in the build commit:
  - an outside path reds the tooth;
  - .claude/settings.local.json also reds it, so the tooth admits one name and no pattern.

## Disposition

BIN_HOOK_SEAM = ".claude/settings.json" sits above the clause-2 tooth in each of the eight
proofs, so that one clause reads the same everywhere. The ruling is the orchestrator's,
2026-12-05.
