# open-299175a9a83d — measured

**Question.** The outline check on c030df7fdba8 (outline_checks/c030df7fdba8-20261230T022450.json) asked which stands. c030's constraint gave every re-ask a testing marker. Outline 4.3.1.5.1.5.1 says what a test writes is marked as a testing artifact that the rest of the system ignores, yet the compile (e889b197a3f6) must learn from these runs.

**Answer: the outline stands.** c030 is not a test. Its runs are the librarian's real records, so it carries no testing marker (orchestrator ruling 2026-12-29). The existing runs carry no marker either (measured below), so they are real records too. The system does not ignore them, and they are 16.1.3's teacher in kind: carries_his_answer killed 5, 6 and 5 of 6 of their candidates. They cannot teach for one reason only: no candidate record carries provides, so e889's outcome 3 refuses them by name. c030's fresh runs become the first teacher a compile can read. Whether the questions read like probes does not matter; what matters is carries_his_answer kills (orchestrator).

## Measured (2026-12-29)

- read_trace('librarian-ask', holder='librarian/0') (cairn/machines/learning_block/learning_block.py:275): 7 training records. **0 of 7 hold a testing key anywhere in the record.** Their data.input keys are exactly backfills, floor, question, reason, tree, verdict. engine.py records data["input"] = the payload verbatim (engine.py:301), and ask.py adds payload["testing"] only when testing is set (ask.py:156–157), so an absent key means the asks ran unmarked.
- Dates: fa06351b4916, 65a6cf8211ef, 9919716363ce on 2026-09-29; b68564b72917, 6cd8d29deab4, dfa38726dcc6, f9c5283d6df2 on 2026-10-14. (This corrects "all seven from 2026-09-29", written earlier the same day in c030 and e889.)
- The teacher runs (input.backfills = 3): 65a6cf8211ef, 6cd8d29deab4, f9c5283d6df2. In them, carries_his_answer killed 5, 6 and 5 of 6 candidates. None has a winner.
- The repeat runs (backfills = 0, the same question): carries_his_answer killed 1 of 6 (nothing_on_record), and the winner is 0:5a34fcee46b7 (question:open-fede931db299, similarity 0.7860) every time.
