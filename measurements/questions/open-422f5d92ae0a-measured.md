# open-422f5d92ae0a — measured

**Question (Q#224).** Ticket bfbac037938b's outcomes each name writes_to, but the plan has no
top-level writes_to. Outline 9.3.5.1.2.1 says "Each outcome's writes_to falls inside" the plan's
top-level writes_to. Which stands, the ticket or the outline?

**Answer: the outline stands. This was not a reader misfire.** The ticket now names its top-level
writes_to.

## Outline 9.3.5.1.2.1, as it stands

> A plan's top-level writes_to is not a fourth part: it is the one list of every file the build
> may write. Each outcome's writes_to falls inside it, and it may name more: a red the tester
> casts names its proof and that proof's validation before any outcome knows the fix's writes.
> The ticket store's plan_fields declares it, and clearance reads it to admit a proofs-only seal
> (bf1cd5d79805).

## What was measured (2026-12-05)

- `CairnCommons/tickets/_charter+why.json` lists `writes_to` in `plan_fields`. It is a declared
  field, not an optional extra.
- `cairn/devices/codemother/machines/clearance/clearance.py:831` reads `ticket["writes_to"]`. A
  file the tester seals `{"approved": "plan"}` is admitted only if it is an element of that list.
  If the list is missing, every such file lands in `hollow_approval_unresolved`.
- bfbac037938b's build changes only proofs, so its hollow seal is `approved: plan`. Without the
  field, its crossing to PROVED would have refused. e19de769db1b and 4b537fca8c64 are proofs-only
  builds with the same gap.
- Across the corpus, 351 of 460 tickets with outcomes carry no top-level writes_to. The gap
  matters only for a proofs-only build reaching clearance, which is why it has not surfaced
  everywhere.
- The reader is inconsistent, but it was right about this. The 12-04 check of bfbac037938b
  raised this conflict, and the 12-05 recheck of the replanned ticket did not, although the field
  was still absent (n=1). A reader that sometimes misses a real conflict is not a reader that
  invents one, so this does not get the reader-misfire ticket.

## Disposition

- Each of bfbac037938b, e19de769db1b and 4b537fca8c64 now names its top-level writes_to: the
  outcomes' writes_to, plus bounds.in, plus each proof's validation file. The writes went through
  the commons writer on 2026-12-05 (commits 75e3d93f, af85a536, c860d9bf).
