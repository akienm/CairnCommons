# open-c8a02ab743fb (Q#215) — measured

**Question.** Ticket 52e84d87b9c9 says "record code-or-tooth, and why, as a measured row on it;
then fix it", and outline 9.4.2.3.7.6 says a tooth change carries that decision "in the same act".
Which one stands?

**Answer: both stand. The conflict is in the wording, not in what the ticket asks for.**

## What was measured

- The sentence is not the ticket author's. It is the standing-red template at
  `cairn/devices/tester/red_tickets.py:250-251`, which every cast red ticket quotes word for word:
  `record code-or-tooth, and why, as a measured row on it; then fix it so that {falsifier}`.
  So every red the tester casts reads the same way, and the checker will raise this same
  question on each one (read 2026-12-03).
- The template gives an order (decide, then fix). It does not say the row and the fix go in
  separate commits. 30e17358614e (PROVED 2026-12-03) shows the practice. Its tooth change
  (8fe5d46d0) and the ticket's corrected measured row landed together, and the question record
  carried that correction. The decision sat in the same act as the tooth change, as
  9.4.2.3.7.6 requires.

## Disposition

- The ticket stands as cast. When 52e84d87b9c9 is built, if the fix is a tooth change, its
  code-or-tooth row lands in the same commit as that change.
- The template is the source of the misreading, and it gets fixed next. `red_tickets.py` will
  say "record code-or-tooth, and why, as a measured row in the same act as the fix". That
  edit rides the tester SCANS reseal (d6b28bb73a08 sweep), so no new red ticket raises this
  question again.
