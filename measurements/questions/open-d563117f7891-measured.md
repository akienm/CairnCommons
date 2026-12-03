# Measurement for open-d563117f7891 (2026-12-03, akiendelllinux)

Question: does ticket 7d2c7178ee9f's `retire --restored` (outcome 2) contradict outline 1.3.7.1.1's "Nothing checks afterwards"?

Read: outline 1.3.7.1.1 and 1.3.7.1.1.1 (cairn/devices/cairn/requirements/01-the-rungs.md), outline 9.4.2.3.2.3 (cairn/devices/cairn/requirements/09-codemother-device.md, CC's decision, commit 0a28d51f6), and the ticket's D2/D3.

- 1.3.7.1.1 places the caller check "in the same act as the deletion", and "nothing checks afterwards" rules out a STANDING check: "a standing proof that a thing stays gone is history kept as code."
- `--restored` runs once, at the deletion's own crossing (hollow.measure reads its record at PROVEME for the build that deleted). It runs exactly 1.3.7.1.1.1's before/after proof run for a deletion that was made by hand inside a file (27f5's e891ed5cd removes a branch inside sieve.py, which the path form cannot move aside). It writes one record and nothing reruns it.
- No tooth, sieve or proof that the thing stays gone is added. Outline 9.4.2.3.2.3 drops the reversion tooth for exactly that reason.

Answer: the ticket stands. `--restored` is the same-act caller check of 1.3.7.1.1.1, applied to a deletion that retire did not perform. It is not a later check, and no standing check is introduced. Decided by CC at 9.4.2.3.2.3; the whys are already in the outline (dont-ask-him-to-adjudicate-cc-mechanisms).
