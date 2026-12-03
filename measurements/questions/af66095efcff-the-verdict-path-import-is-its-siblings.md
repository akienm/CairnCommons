# open-5244df2fc704 — af66095efcff against outline 9.4.15.4

Measured 2026-12-03 on akiendelllinux, house tree at the 9c2e51d7a0b4 close (e5fe24957), fire_path build worktree ~/.akien/temp/fp-wt2.

**What the conflict says.** The outline says "anything on a verdict path or a sieve imports the reader module directly"; af66095efcff says "question.py keeps every writer and re-exports the readers, so no caller changes".

**What the code shows.**

- The verdict path the outline line is about is build_inspector's (its WHY names `fire_path_unreachable`, and it is CC's decision under ticket e9ccd629cead). That ticket is the seventh sibling of this same cast. Its build in fp-wt2 switches both of the inspector's question imports to the reader module directly:
  - inspector.py:2396 → `from cairn.tools.question import records as Q`
  - inspector.py:3772 → `from cairn.tools.question import records as Q`
- `grep -rn "tools.question import"` over cairn/, bin/ and skills/ finds the other importers of question.py: rehearsal.py:672 and :904, operator_inbox/inbox.py:1325, tester/reseal.py:255, outline_check.py:30, outline_check/joined.py:19, clearance.py:681, librarian/ask.py:48. None of them is on the inspector's verdict path. The outline's third sentence covers them: "callers off those paths need not change".
- RULE 1 puts a ticket's build inside its own component. af66095efcff's bounds hold only cairn/tools/question/, so a change to the inspector's imports cannot be af66's. It is e9ccd629cead's, and that ticket carries it.

**Disposition.** The ticket and the outline agree, and the outline stands as written. The direct import the outline requires on the verdict path is built by sibling e9ccd629cead. af66's "no caller changes" is true for every caller off that path. Nothing changes on af66095efcff.

The reader raised this conflict in 1 of 3 runs. The other two runs, af66095efcff-20261203T030249 and T030900, read 0 conflicts.
