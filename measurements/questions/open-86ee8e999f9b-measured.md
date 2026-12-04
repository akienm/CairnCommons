# Does 51ce796a806b's "on origin/main" leave the proof's scratch world? (open-86ee8e999f9b)

Measured 2026-12-04 by akiendelllinux_cc_0 on akiendelllinux.

- `origin/main` in outcome 1 is the scratch commons's own bare origin, never the house's. The proof's
  `_World` (cairn/devices/codemother/tools/commons_client/proofs/test_a_scratch_house_is_answered_by_the_real_machine.py,
  landed d19bb1976) runs `git init --bare` at `<scratch_dir>/origin.git`, makes it the scratch commons's
  `origin`, and the machine pushes there: `CommonsGate(roots={"commons": <scratch>})`.
- `house.answerer(commons)` hands the machine only the commons the caller names; nothing in
  house.py reads the house CairnCommons or the live bus (grep house.py for CairnCommons/reach: 0 code hits).
- The proof ran under the tester's seal (`bin/cairn test`) green twice on 2026-12-04, and its scratch
  world sits under `cairn.tools.scratch.scratch_dir`.

The ticket stands; the outline line (seals, test isolation) is kept: the commit lands on the scratch origin.
