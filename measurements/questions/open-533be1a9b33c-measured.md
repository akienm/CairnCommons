# open-533be1a9b33c — measured

**Question.** Ticket eb58a0fdac09 deletes the tooth test_no_proof_in_this_repo_calls_mkdtemp_bare.
Outline 1.3.7.1.1.1 says a retirement runs the proofs of the files that name the target, before and
after. Which stands, the ticket or the outline?

**Answer: both. The ticket now carries the caller check that 1.3.7.1.1 asks for, run by hand.**

## What was measured (2026-12-03)

- The target is a function inside a proof, not a path. `cairn codemother retire <path>` moves
  whole files aside, so it cannot take one tooth out of a file. 1.3.7.1.1 (check the callers in the
  same act) applies. Its tool, 1.3.7.1.1.1, does not fit a sub-file target, so the check was run by hand.
- Every file naming the tooth (`git grep -n calls_mkdtemp_bare` at main 882f983a2, records excluded):
  - cairn/tools/scratch/proofs/test_scratch.py:288 and :364. This is its definition and its own
    runner list, and both leave in the same commit.
  - cairn/tools/base/proofs/test_settled.py:58. This is a comment, which is a mention, not a caller
    (1.3.7.1.1: "a file that only names it is not a caller").
  - cairn/tools/scratch/validations/test_scratch.json. This is a seal record, and it reseals in the
    same commit.
- The proof that runs test_scratch.py is cairn/tools/scratch/proofs/test_scratch_is_a_tool.py
  (the_tool_stands). It was run after the deletion, in the C2 worktree at e9f859b01, and read 3 passed,
  0 failed. test_scratch.py itself read green twice (10 teeth).
- The tooth's live rule is held per component by build_inspector's no_proof_reaches_temp_bare
  (0f970c223920, landing before C2). Its scan is proved on fixtures by test_scratch.py's
  b4d39f3610f3 and b563bf636e5d teeth.

## Disposition

The ticket goes forward, and the outline stands unchanged.
