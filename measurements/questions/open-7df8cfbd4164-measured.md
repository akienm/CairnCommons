# open-7df8cfbd4164 — measured

**Question.** Ticket a6b76e4621d9 touches outline section 4.3.1.5.1.5.2, where Q#176 is open:
"does seq mean a snapshot of live as it stood at the run's start, or a sequence number live
rows carry?" What is the answer?

**Answer: a6b76e4621d9 does not depend on Q#176. Q#176 stays open, and it is Akien's to answer.**

## What was measured (2026-12-03)

- a6b76e4621d9 makes `trees.find` (`cairn/devices/librarian/tools/trees/trees.py:439`) and its
  sibling reads stop opening `store.connect()` for a table this run did not create. They take
  the store's own read route instead: live read-only for a table the run did not create, the
  run's testing copy for one it did. That route is `store._read_connection`
  (`cairn/devices/db_domain/tools/client/store.py:226`), and A (51a85a5c6f43) routes
  `owner_of` through it too.
- That route reads live as it stands now and pins nothing at a run-start seq. Grep shows no seq
  or snapshot in `_read_connection`. B adds no pin either. It only changes which door the
  trees tool asks.
- Whichever way Akien answers Q#176, the pin will land on the store's shared read route, and B
  inherits it through that one door. Clause 1 asks for "returns its live rows", which holds under
  either reading. This is the same measurement as open-fd1e64d61ed1 for A.

## Disposition

The ticket goes forward. Q#176 (a857e2262839) is not answered here and stays open in the
outline.
