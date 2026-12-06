# open-091cd85e23c1 — measured

**Question.** Ticket c22a58dc3a7a (operator's proofs declare what they read as text in SCANS) adds
cairn/devices/operator/0/bin/{answer,operator,show} to SCANS in
cairn/devices/operator/proofs/test_the_operator_verbs_are_in_its_bin.py. The check says this conflicts with
outline 2.3.4.2, "Nothing in a device's code differs by instance."

**Answer: this is not a conflict. The SCANS line declares a read the proof already makes. It makes no code
differ by instance.**

## What was measured (2026-12-06)

- The proof already reads those three files at main 6cabfef5d. Line 46 sets `_BIN = _DEV / "0" / "bin"`,
  and clause 4, around line 217, opens `_BIN / verb` with read_text for each verb in VERBS.
  cairn/tools/proof_reads uncovered_reads returns {answer: 217, operator: 217, show: 217} for it. The
  instance-0 path was in the proof before this ticket. Adding SCANS only lets the seal see those bytes.
- cairn/devices/operator/0/bin/ holds exactly answer, operator and show. That is instance 0's declared
  assembly, which CLAUDE.md places in class-space ("here it carries the class, the instance's declared
  config and assembly"). Outline 2.3.4.2 is about the device's code, cairn/devices/operator/*.py. Neither
  the proof nor its SCANS line branches on an instance number.
- Whether the proof should name instance 0 at all is a separate question about clause 4's tooth. This
  ticket does not touch that tooth, and its constraint is "no tooth changes".
