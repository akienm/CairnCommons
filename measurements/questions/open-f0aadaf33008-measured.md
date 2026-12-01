# Measurement for open-f0aadaf33008 (2026-12-01, akiendelllinux)

Question: test_red_tickets_asks_the_commons_git_not_the_hooks.py (b0bb9743a5f4): tooth 1 called _staged and tooth 2 counted the tester's own commit, both gone in bf21d1522d1c. Is the code wrong or the tooth: rewrite or retire?

Measured 2026-12-01 on akiendelllinux, wt-bf21: bin/cairn test over the proof with cairn/devices/tester/red_tickets.py at main (git show HEAD:) and again at the build (~/.akien/temp/bf21_hollow.txt, ~/.akien/temp/bf21_t.txt).

Old teeth on the build: tooth 1 red (no _staged), tooth 2 red (0 commits). Rewritten: tooth 1 green at main and the build (main also staged nothing: a standing contract, not this build's), tooth 2 red at main and green at the build, tooth 3 unchanged and green.

So: The tooth, rewritten, not retired: the subject (a hook's GIT_* environment does not misdirect the tester's writes) still stands. Tooth 1 becomes a run under a foreign GIT_INDEX_FILE that lands the cast in the commons' own commit and stages nothing in either index; tooth 2 holds that the one new commit is the ask's and holds the plan, and the hook repo's HEAD and index are untouched.
