# Measurement for open-52782daf0c0c (2026-12-03, akiendelllinux)

Question: ticket 06116b679dd4's how says "a tooth change records its decision in the same act, as a
measured row on this ticket"; outline 17.11.6 says a refusing sieve found wrong "is fixed through its
own ticket and proof". Which stands?

Read:
- The words come from the red-cast template, cairn/devices/tester/red_tickets.py:236-241
  (builder_check), which cites outline 9.4.2.3.7.6 by number.
- Outline 9.4.2.3.7.6 (cairn/devices/cairn/requirements/09-codemother-device.md:217-223): "Either the
  code or the tooth changes, and a tooth change carries that decision in the same act (corrosion,
  17.11.6)." The template is a translation of this line, not of 17.11.6.
- Outline 17.11.6 (cairn/devices/cairn/requirements/17-tools.md:111-120) governs an inspector's
  refusing sieve after a gate refuses: the sieve is judged against the ticket the gate refused, and a
  wrong sieve gets its own ticket so the refused ticket is not the vehicle for changing the gate.
- 06116b679dd4's bounds.in is the red proof and its validation only. A proof tooth is not an
  inspector sieve, and for a red proof the cast ticket IS the tooth's own ticket and proof: the tooth
  lives in the file the ticket is bounded to. So 17.11.6's "its own ticket" is satisfied by this ticket.
- Prior answers to the same template clause: open-1378d8f9f404 (f837990f849c) and
  open-520438862467 (78bdddf8cafc), both "the ticket stands"; open-fe55d1e984f3 moot on the same
  reading.

Answer: the ticket stands, and it agrees with the outline. 9.4.2.3.7.6 is the governing line; its
parenthetical points to 17.11.6 for corrosion's "a decision rides the act", not for routing a tooth
fix to another ticket. The builder of 06116b679dd4 records code-or-tooth and why as a measured row in
the build's act.

Template note: this is the 4th question the template's decision clause has drawn
(1378, 5204, fe55, 5278), plus 5 open ones on 9.4.2.3.7.6's "find why ... and fix it" clause
(16886, 9aee, baaa, d9b4, f279). Every red cast hits the outline check with it.
