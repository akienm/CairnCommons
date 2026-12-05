# open-b1e87f52e672 — measured answer (ticket a0648e1d1477 against outline 9.3.5.1.3)

**Question.** Ticket a0648e1d1477 reuses an answered conflict question instead of opening a new one;
outline 9.3.5.1.3 reads "every conflict any read names becomes a question; none is dropped for failing
to recur." Which stands?

**Answer: both; the ticket implements the line.** Measured 2026-12-05 against the outline and the code:

1. The line's aim, in its own first sentence: "The check's aim is answered questions, not a repeatable
   read." A conflict whose question is already answered has reached that aim; a second question on the
   same line asks Akien (or CC) the answered thing again — Law 1's defect.
2. "Becomes a question" is satisfied by the existing question. The same reading already stands in the
   code for OPEN questions: `_open_what_stands` (cairn/devices/codemother/machines/outline_check/
   outline_check.py) has reused an open conflict question by its marker since D10, and an open Q#n
   question whoever opened it since ticket e1d3fd0f2aab (PROVED). The ticket extends that reuse from
   open to answered; nothing else changes.
3. Nothing is dropped. The re-found conflict stays in the record's `conflicts`, its answered question id
   goes to `questions_already_answered` and to the returned ids, and the CLI prints
   `conflict <n>: <qid>` for it. "Dropped for failing to recur" names conflicts a later read does NOT
   name; this ticket touches only conflicts a later read DOES name.
4. Measured cost of the alternative, 2026-12-04: Q#225 (open-282b16f0fab4) re-opened on 4a43b322742f
   the 9.4.2.3.3.1 line Q#221 (open-0be1c6da0fb3) had answered by measurement, holding BUILDME again
   (record CairnCommons/outline_checks/4a43b322742f-20261204T212502.json).

**Disposition.** The outline stands as written; the ticket stands as written. If the reader misfires
the same way again, that is its own reader ticket.
