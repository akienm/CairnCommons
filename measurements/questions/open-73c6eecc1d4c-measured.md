# open-73c6eecc1d4c — measured

**Question.** Ticket 87a85fb20440 (clearance's proofs declare what they read as text in SCANS) touches
outline section 4.3.1.5.1.5.2, where Q#176 is open: "does seq mean a snapshot of live as it stood at the
run's start, or a sequence number live rows carry? (a857e2262839)".

**Answer: 87a85fb20440 does not depend on Q#176. This is a false touch. Q#176 itself stays open for Akien
and is not answered here.**

## What was measured (2026-12-06)

- 87a85fb20440 changes exactly one file:
  cairn/devices/codemother/machines/clearance/proofs/test_clearance_reaches_trouble_through_its_tool.py. It
  adds a literal SCANS list naming the one file that proof reads as text,
  cairn/devices/codemother/machines/clearance/proofs/test_clearance.py, and two teeth that check the
  declaration. No tooth reads the graph trees, and nothing in the change reads or writes a live/testing
  overlay row. Its outcomes are "d6b28bb73a08's sieve reads 0 red proofs over the component" and "every
  touched proof runs green twice, its teeth unchanged".
- Q#176 asks how live is pinned under the testing overlay (outline 4.3.1.5.1.5.2(4)). Neither answer
  changes which file this proof reads or what its SCANS line says.
- The same disposition stands for open-ec18886b146d (cf1536959653) and open-fd1e64d61ed1 (51a85a5c6f43).
  Of the 14 sibling SCANS backfills cast the same day, one more touched Q#176 the same way:
  open-900813391a76 (cfacad08032f, operator). It was answered the same way. (Corrected 2026-12-06: the
  first version of this record said none did. It was written before the last ten were cast.)

## Disposition

The ticket goes forward. Q#176 (a857e2262839) is not answered here and stays open in the outline.
