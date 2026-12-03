# f9a4c17044c8: the 2700 s budget is a hypothesis, and nothing fed it back

This answers open-5189b727c5e2 (the outline check on f9a4c17044c8 against 0.6.1). It is CC's reading, measured; Akien has not ruled on it.

**Measured 2026-12-02 on akiendelllinux.**

1. **The reader joined two caps.** The words "the cap is an idea, captured beside this cast" in the ticket's `how` are about capping the reader's *thinking* (idea 2026-12-02-cap-or-turn-off-the-outline-check, commons 894d778c5). The 2700 s is a different number: 3f544e08a783's `PROOF_TIMEOUT_S`.
2. **The substance stands.** The 2700 s is CC's choice: 6 checks × 3 reads × the measured p90 of 134 s gives 2412 s, plus about 12%. Under outline 0.6.1 that makes it a hypothesis, and a hypothesis needs a WATCHME to feed it back.
3. **The tester does not feed it back.** In `cairn/devices/tester/device.py` a proof that runs out of budget gets `verdict = TIMEOUT`, not RED (the branch near line 1041). A TIMEOUT is never persisted (comment near line 1156, ticket 3dfceaa272ec). The red-ticket path near line 1201 runs only when `verdict == RED`. So a reseal that overruns 2700 s casts nothing. The 1842 s overrun on 2026-12-02 was seen only because CC ran the proof by hand.

**Disposition:** the outline stands. f9a4c17044c8 gains outcome 4 and a WATCHME, `the-live-reader-proof-fits-its-budget`. Its probe is `cairn/devices/codemother/machines/outline_check/probes/the_live_reader_proof_fits_its_budget.py`. On every beat, behind settled(), it reads the p90 read time over live outline_checks records whose meta carries `duration_api_ms` (the field D1 adds). It reds when 18 × p90 exceeds the budget it reads from the proof. The workflow becomes `... PROVEME -> WATCHME(the-live-reader-proof-fits-its-budget) -> PROVED`.

**Correction (2026-12-02), point 3 overstated.** "A reseal that overruns 2700 s casts nothing" is
true of the tester's seal and red-ticket path, and false of the record as a whole: the reseal door
raises a tester trouble on a TIMEOUT (`cairn/devices/tester/reseal.py`, near lines 809-826), and
the next green seal clears it (`_clear_a_raise_a_green_settles`). Measured on 3f54's proof: troubles
raised at 00:04 and 00:39 UTC and cleared at 01:07, gate logs under
`~/.cairn/logs/tester/0/*raise_trouble*.json` and `*clear_trouble*.json`. So an overrun IS fed
back, as a trouble that stands until a green clears it. What it does not leave is a lasting record
once a later run fits, and it only fires after the budget is already spent. The WATCHME in the
disposition still stands for that reason: it reads the p90 read time of live outline checks against
the budget before a reseal overruns it. "Not sealed" is not "not
recorded"; every sink was not read before point 3 was written.
