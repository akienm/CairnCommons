# f0e7f3a6fe28 — the outline already settles the code-or-tooth conflict (measured 2026-12-27)

Question: open-f75f08ff34ac (Q#409), outline 9.4.2.3.7.6.

## What was read

`cairn/devices/cairn/requirements/09-codemother-device.md` line 259 on, 9.4.2.3.7.6: "A red is
first a question: is the code wrong, or is the tooth measuring the wrong thing? ... Either the
code or the tooth changes, and a tooth change carries that decision in the same act."

The ticket's how names the two dispositions the outline allows, one sentence for each: a code
fix widens writes_to to the code it changes; a tooth change is written in the proof, whose why
names this ticket. It does not prescribe both. It says how each one is written, and the build
takes exactly one. So the ticket and the line agree, and there is no conflict to rule.

## Measured

- The code-or-tooth question for this red was adjudicated by the orchestrator on 2026-12-27
  (the orchestrator speaks for the operator on code-or-tooth, which is CC's adjudication by
  outline 9.4.2.3.7.6, not a spec choice): "the TOOTH is wrong, the code is right. The fixture
  leans on a live house ticket's state, and our own sweep changed that state."
- The build changes the tooth only. cairn/devices/tester/proofs/test_a_healed_red_ticket_retires_itself.py:
  `_store()` re-renders its copy of 05912c132e46 to an open cursor through transitions.render,
  and drops `superseded_by`. No code under red_tickets.py, cli.py or reseal.py moves; no
  assertion moves; no tooth is removed. +24/-2 lines.
- The decision rides in the same act: the `_store()` docstring names f0e7f3a6fe28, the ruling,
  the sweep that moved the house ticket (commons 4df12d476) and the land whose reseal reded it
  (4d2d153a8), and says no assertion moved and no tooth was removed.
- Hollow against 5df8's red_tickets.py revert (reverse of 438226f66^..62dbb6ac4): 4/4 teeth red
  (retire_healed and open_index absent), so the tooth still measures 5df8's behaviour.

The outline stands, and the ticket already matches it.
