# open-15bf06192959: measured

Question: ticket 52c31c6aa876 said "that cross-component read is declared, never fixed, here"; outline 19.6 (RULE 1)
says a ticket's proofs measure only their own component. Which stands?

Measured 2026-12-06, ~/.akien/temp/scf/cairn at main 093487f5e:

- cairn/machines/rehearsal/proofs/test_rehearsal.py line 115 declared `SCANS = ["skills/sail/SKILL.md"]`; its one reader of that file was the clause-12
  tooth, test_the_machine_is_a_package_and_the_sail_skill_sends_the_builder_to_rehearse_before_buildme, which
  asserted `cairn rehearse <ticket-id>`, the retired `the_ticket_was_rehearsed` lane, `--decide`,
  `cairn question open`, and the order before `## 1. Journal BUILDME`.
- skills/sail/proofs/test_sail_sends_the_builder_to_rehearse_before_buildme.py (b89085a2f28a, PROVED) holds every one of those except `cairn question open`, and nothing needs to:
  outline 0.6.2 (cairn/devices/cairn/requirements/00-how-to-read-this.md) reads "The questions/ inbox and
  `cairn question` are deprecated for now", so that assertion pinned deprecated spec. It is dropped with the
  read, not re-homed.
- With the skill half removed and SCANS set to the two fixtures, the proof reads green, 15 teeth, twice;
  before the edit the two new teeth red: undeclared reads of live_fire_pass1.json and live_fire_pass4.json,
  and a declared read of skills/sail/SKILL.md outside cairn/machines/rehearsal/.
  Script: ~/.akien/temp/reloc/src/run52c3.sh.

Answer: the outline stands. The read is dropped, not declared.
