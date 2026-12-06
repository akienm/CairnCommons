# open-98a650d5e654 — measured

**Question.** intention_fidelity pairs a charter with every ticket that names it. Should a
proofs-only build, one whose every writes_to entry lies under proofs/ or validations/, leave
the charter's pairs?

**Answer: yes.** A proofs-only build changes how the component is measured, not what it does.
Its falsifier is not one the charter translates. Ticket bc50868b53ac skips such a ticket. A ticket that
names no writes at all stays paired. The thresholds and the measure are unchanged.

## What was measured (2026-12-05)

- 4c338c755b0a is a SCANS backfill whose writes_to is one proof,
  skills/whatslefttodo/proofs/test_whatslefttodo.py. It is the only ticket naming
  skills/whatslefttodo/intention+why.json. At PROVED, intention_fidelity paired the two
  (pairs 1). It red over-hedging (coverage 0.031 against the 0.07 floor) and over-claiming
  (invented 0.978 against the 0.95 ceiling). Source: ~/.akien/temp/fpx/4c338c755b0a/land.out.
- The two falsifiers share almost no words, because they are about different things.
  - The charter's falsifier: "WRONG-INTENT if Akien has to re-order the gathers more than
    about twice more ... DEAD if the /reorient parameterized gather lands and Akien stops
    reaching for this name ... RED, always, on: a gather reported without running its
    instrument; a truncated census presented as a population; more than one question asked
    per turn; the overview offered as a menu instead of a recommendation."
  - The ticket's clauses: each proof under skills/whatslefttodo/proofs declares every file
    it reads as text in SCANS, and reads only its own component.
- 192419604286 (design) is the same backfill on skills/design. It passed this sieve only
  because design's charter has more ticket pairs, and the sieve judges the best pair. Pair
  count decided it, not fidelity.
- The sieve over every charter in the tree, on d38c9d578:
  - before the skip: exactly one red, skills/whatslefttodo (over-claiming 0.978,
    over-hedging 0.031);
  - after the skip: none, and no new red appeared.
  Run with ~/.akien/temp/reloc/src/fid_census.py.
- intention_fidelity is not in cairn/machines/corrosion/constraint_set.json (grep count 0).
  constraint_enforcement_holds therefore does not see this narrowing. This answer records it
  as a ruling anyway, at the orchestrator's direction.
- Red-first: with only the skip removed, the new tooth
  test_a_proofs_only_ticket_leaves_the_pairs fails with pairs 1, over-hedging and
  over-claiming. test_a_code_ticket_with_the_same_drift_still_reds passes both with and
  without the skip.

## Disposition

The sieve skips measuring-only tickets (bc50868b53ac). whatslefttodo's charter is not rewritten to fit
the sieve. The ruling is the orchestrator's, 2026-12-05: "Fix the sieve, and don't touch the
charter. Rewriting the falsifier to fit the sieve is the plaster."
