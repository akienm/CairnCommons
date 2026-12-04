# open-fd1e64d61ed1 — measured

**Question.** Ticket 51a85a5c6f43 touches outline section 4.3.1.5.1.5.2, where Q#176 is open:
"does seq mean a snapshot of live as it stood at the run's start, or a sequence number live
rows carry?" What is the answer?

**Answer: 51a85a5c6f43 does not depend on Q#176. Q#176 stays open, and it is Akien's to answer.**

## What was measured (2026-12-03)

- 51a85a5c6f43 makes `store.owner_of` and the registry reads beside it take the route that
  `store._read_connection` (b7b90c36cb37) already uses for table reads: cairn_testing for a
  table this run created, live read-only otherwise (`cairn/devices/db_domain/tools/client/store.py:226`).
- That route reads live as it stands now. It pins nothing at a run-start seq. Grep shows no
  seq or snapshot in `_read_connection`. Pinning, under either reading of Q#176, is unbuilt in
  `read` and `query` today. The ticket gives owner reads the same live read that table reads
  already get, and builds no pin.
- Whichever way Akien answers Q#176, the pin will land on the shared read route. owner_of
  would then inherit it from that one address, so this ticket's outcomes would stay true.
  Clause 1 asks "gets live's owner", which holds under either reading.

## Disposition

The ticket goes forward. Q#176 (a857e2262839) is not answered here and stays open in the
outline.
