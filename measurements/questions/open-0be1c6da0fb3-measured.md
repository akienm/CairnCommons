# open-0be1c6da0fb3 — measured

**Question.** Ticket 4a43b322742f says 'only a Windows run can reseal it', but outline 9.4.2.3.3.1
reads "A seal is host independent: one record per proof, whichever box asks. ... A box that is not
cairn's home asks the sealer instead of writing its own seal." Which stands, the ticket or the outline?

**Answer: the outline stands. The seal stays host independent; the ticket's words were about the
run, and they are corrected to say so.**

## What was measured (2026-12-04)

- The seal is one record per proof, made by the one sealer; a box that is not cairn's home asks
  the sealer (outline 9.4.2.3.3.1). Nothing in 4a43b322742f changes that.
- What needs Windows is the RUN behind the seal. Off its host, bin's cmd proof
  (`bin/proofs/test_cairn_runs_from_cmd_with_no_bash.py`) prints FAIL ... UNRAN on every tooth, and
  the tester's `unran_only` writes no seal for an all-UNRAN run (`cairn/devices/tester/device.py`,
  ticket 64ae0df3f1f3; measured 2026-11-22 on dc945eb1f072). On akiendelllinux every tooth reads
  UNRAN ('cairn.cmd is Windows-only'), so a Linux run leaves the seal where it stands.
- The seal moves only when akiendell runs the proof and asks the sealer with that result.

## Disposition

The ticket's sentence is corrected in the same act, through the commons machine: "only a run on
Windows (akiendell, asking the sealer) can produce the result that reseals it." The outline is
unchanged. 4a43b322742f still waits at BUILDME for akiendell.
