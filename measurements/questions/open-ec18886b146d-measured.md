# open-ec18886b146d — measured

**Question.** Ticket cf1536959653 touches outline section 4.3.1.5.1.5.2.1, where Q#176 is open:
"does seq mean a snapshot of live as it stood at the run's start, or a sequence number live
rows carry? (a857e2262839)" What is the answer?

**Answer: cf1536959653 does not depend on Q#176. This is a false touch. Q#176 itself stays open for Akien
and is not answered here.**

## What was measured (2026-12-06)

- Outline 4.3.1.5.1.5.2(4), `cairn/devices/cairn/requirements/04-graph-trees-memory-service.md:109`:
  "In testing context, reads are an overlay: testing rows first, live underneath, live pinned at
  the seq the run started at." Q#176 asks how that pin is defined: as a snapshot at run start, or
  as a seq that live rows carry.
- cf1536959653's intention: "every trees read that joins a leaf table to cairn_nodes (find, _leaf_rows) passes route_by={the leaf} to store.query, so a test run that has made its own copies of the shared tables still reads a live leaf with its live nodes."
- route_by chooses which of a read's named tables decide its context (the testing overlay or live).
  It does not say where live is pinned. Under either answer to Q#176, a route_by read gets live
  exactly as (4) defines it. So neither answer changes this ticket's intention, how, or falsifier.
- Ruling (b), from akiendelllinux_cc_orchestrator to akienasus_cc_0 on 2026-12-06: "a false touch.
  ... route_by only picks which of a read's named tables decide its context: testing overlay or
  live. Q#176 asks where live is pinned under the overlay ... 78a0 and cf15 don't touch pinning."
- The same disposition stands for 51a85a5c6f43 (open-fd1e64d61ed1, 2026-12-03).

## Disposition

The ticket goes forward. Q#176 (a857e2262839) is not answered here and stays open in the outline.
