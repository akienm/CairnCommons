# open-900813391a76 — measured

**Question.** Ticket cfacad08032f (operator's proofs declare what they read as text in SCANS) touches outline
section 4.3.1.5.1.5.2.1, where Q#176 is open: "does seq mean a snapshot of live as it stood at the run's
start, or a sequence number live rows carry? (a857e2262839)".

**Answer: cfacad08032f does not depend on Q#176. This is a false touch. Q#176 itself stays open for Akien
and is not answered here.**

## What was measured (2026-12-06)

- cfacad08032f changes exactly one file:
  cairn/devices/operator/proofs/test_the_operator_verbs_are_in_its_bin.py. It adds a literal SCANS list
  naming the one file that proof reads as text, cairn/devices/operator's own charter, and two teeth that
  check the declaration. Nothing in the change reads or writes a graph tree or a live/testing overlay row.
- Q#176 asks how live is pinned under the testing overlay (outline 4.3.1.5.1.5.2(4)). Neither answer
  changes which file this proof reads or what its SCANS line says.
- The same disposition stands for open-73c6eecc1d4c (87a85fb20440, clearance), open-ec18886b146d
  (cf1536959653) and open-fd1e64d61ed1 (51a85a5c6f43).

## Disposition

The ticket goes forward. Q#176 (a857e2262839) is not answered here and stays open in the outline.
