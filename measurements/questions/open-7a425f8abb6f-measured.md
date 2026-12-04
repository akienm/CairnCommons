# open-7a425f8abb6f — measured

**Question.** Ticket f2e25a7663a5 says "an order whose to does not stand, whose why is blank,
or whose from still stands maps nothing", but outline 9.4.10.2 left out the blank why. Which
stands, the ticket or the outline?

**Answer: the ticket. 9.4.10.2 now says the same thing (cairn 64f7e812e).**

## What was measured (2026-12-03)

- 9.4.10.2 is CC's decision line for this ticket (by-line akienasus_cc_0, written by the cast
  of f2e25a7663a5 that day). It is not Akien's words, so the two sides are one author's two
  translations of the same decision, and the line left a clause out.
- The build reads a why. `_forward_orders` in `cairn/tools/base/crossings.py` (the f2e2 build)
  skips an entry unless both `to` and `why` are non-blank strings:
  `if not all(isinstance(v, str) and v.strip() for v in (to, why))`.
- The forwarding orders this ticket exists for carry a why: 93fa3e3a6199's forward for
  ee4e874a2d61's proof is written with one (`~/.akien/temp/cast4/ee4e_fwd.py`).
- Cairn commit 64f7e812e amends 9.4.10.2 to read "an exact-path order that says why, whose
  from is gone and whose to stands, with no other order disagreeing". The line and the
  ticket now agree.

## Disposition

The ticket goes forward unchanged, and the outline line was corrected to match it.
