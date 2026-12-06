# open-23e9be9f8fbe — measured (2026-12-06, akiendelllinux)

**Question.** Ticket d2e3a92e6b2d (exemptions' proof declares what it reads as text in SCANS) against outline
9.4.2.3.8: "A proof that cannot go red without its build (its hollow is empty) stands only on Akien's answered
approval, recorded as the hollow reading and re-read at clearance; any other empty hollow is red." (Q#231)

**Answer: both stand; it is a distinction, not a conflict.** The ticket is a proofs-only build: its two teeth
are the build, so with the build reverted they do not exist and the hollow is empty. 9.4.2.3.8 does not forbid
that; it says such a proof stands on an approval recorded as the hollow reading and re-read at clearance. The
proofs-only build records exactly that reading: the tester seals {<proof>: {"approved": "plan"}} and clearance
re-reads it (the same mechanism answered in open-5b5dd17748cd, ticket f4d289446dba).

## What was measured

- The five sibling SCANS backfills landed today by the same script crossed PROVED with that reading. Example,
  934c49138048 (trouble), commit a727be7c0, cairn/devices/trouble/validations/test_trouble_never_rides_the_bus.json:
  "hollow": {"934c49138048": {"cairn/devices/trouble/proofs/test_trouble_never_rides_the_bus.py":
  {"approved": "plan"}}}, then 66a1f8a19 "passed into PROVED".
- The other four (b845985caddb, 8f4e9f16f3e4, b50c8bba3585, 1017c085f6a3) carry the same ticket sentence the
  reader quoted here and checked clean (conflicts []). This touch is the reader's, not the ticket's.
- The ticket's red-first is the teeth's own falsifiability (each reds on a scratch copy under its mutation),
  measured in ~/.akien/temp/bfic3 output; it is not offered as the hollow.

## Disposition

The ticket goes forward; its hollow reading is the plan approval, re-read at clearance.
