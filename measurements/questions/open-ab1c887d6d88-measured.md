# open-ab1c887d6d88 — measured

**Question.** Ticket 78a0424b63a9 touches outline section 4.3.1.5.1.5.2, where Q#176 is open:
"does seq mean a snapshot of live as it stood at the run's start, or a sequence number live
rows carry? (a857e2262839)" What is the answer?

**Answer: 78a0424b63a9 does not depend on Q#176. This is a false touch. Q#176 itself stays open for Akien
and is not answered here.**

## What was measured (2026-12-06)

- Outline 4.3.1.5.1.5.2(4), `cairn/devices/cairn/requirements/04-graph-trees-memory-service.md:109`:
  "In testing context, reads are an overlay: testing rows first, live underneath, live pinned at
  the seq the run started at." Q#176 asks how that pin is defined: as a snapshot at run start, or
  as a seq that live rows carry.
- 78a0424b63a9's intention: "store.query and store.read take route_by, a set of table names drawn from the tables the read names, and route the read by those alone; a route_by that is not a subset of the named tables is refused by name, and with no route_by the route is unchanged."
- route_by chooses which of a read's named tables decide its context (the testing overlay or live).
  It does not say where live is pinned. Under either answer to Q#176, a route_by read gets live
  exactly as (4) defines it. So neither answer changes this ticket's intention, how, or falsifier.
- Ruling (b), from akiendelllinux_cc_orchestrator to akienasus_cc_0 on 2026-12-06: "a false touch.
  ... route_by only picks which of a read's named tables decide its context: testing overlay or
  live. Q#176 asks where live is pinned under the overlay ... 78a0 and cf15 don't touch pinning."
- The same disposition stands for 51a85a5c6f43 (open-fd1e64d61ed1, 2026-12-03).

## Disposition

The ticket goes forward. Q#176 (a857e2262839) is not answered here and stays open in the outline.
