# 5f010cd07eae outline check — measured

**Questions.** The outline check over ticket 5f010cd07eae (`outline_checks/5f010cd07eae-20261216T010953.json`)
opened four:
- open-39f0639bd373: 9.4.2.3.7 reads "commit, hourly, daily and weekly"; the ticket removes the hourly.
- open-83a5749fca89: 9.4.2.3.7.2 reads "Hourly: an entry on Cairn's scheduled list ..."; the ticket removes it.
- open-c1cede2b9806: 9.4.2.3.7.3 reads "Daily, in sleep (5.3.3): every proof."; the ticket moves the daily out of sleep.
- open-ba626007c028: [Q#342] stands open in 9.4.2.3.7.2 ("What should the hourly reach?").

**Answer: the ticket stands. Akien ruled the hourly into a daily at 23:00 on 2026-12-15, over his own
2026-12-14 Q#342 answer, and the outline is folded to match in the same landing.** The three conflicts
are the outline still reading as it stood before his ruling; Q#342 is answered by the 12-14 entry and
its reach question has no hourly left to ask about after 12-15.

## His words — copied verbatim from his design desk (~/.akien/design/answered.md, lines 88–111)

```
- **2026-12-14, ~15:4x MST: Q#342 answered — the hourly is a job, and the house is always green.**
  Akien, verbatim: "Q#342 sounds like we're not doing what I meant there... hourly tests 1) have to be
  able to be completed in under an hour. and you shoudln't be managing it. it should be a job, like
  github actions, or jenkins, but run in our system. you should just get a result. second, why would
  anything be returning a yellow? everything must always be green. because then the urgency goes away.
  then all you as the orchestror or me as the operator don't have details to worry about. it's either
  broke or it's not. and in fact somewhere along the way, we can start opting out specific
  tools/machines and even devices if they're unchanged. not becuase it'll be perfect, but because as
  soon as something does break, we have an immediate fixable repoirt"
  So: the hourly finishes in under an hour by contract; it is a job the system runs (CI-like), and the
  orchestrator only receives its result; the state is binary, green or broken, never yellow; unchanged
  tools, machines and devices may later be opted out, because a break gives an immediate, fixable report.
  And, verbatim: "one last thing to add. i come from a test automation world. nothing in my world is ever
  done. i'm building a lab, i expect it to always be changing as we learn new things. that's ok. that
  green light tells us both we're still good and can keep exploring. when it's not green, we fix it
  before moving on. it's all good. else agree with everything."
  So: the system is a lab and never "done"; green means "still good, keep exploring"; not green means
  fix it before moving on (a red halts new work until it's fixed). Everything else in this entry is agreed.
- **2026-12-15, ~18:3x MST: the hourly becomes a daily, starting at 11pm.**
  Akien, verbatim: "i think this hourly thing is not working. we should perhaps do dailies not hourlies"
  and "we can start those at 11pm"
  Measured before he said it (~/.cairn/reseal-yellow.jsonl, 10 runs 12-13..12-15): no run finished
  in under an hour — 1.75 h to 5.62 h, run back to back, so the job never idled and lands queued
  behind it. So: the scheduled full run is daily, starting 23:00; the rest of the Q#342 entry stands
  (a job, binary green/broken, fixes first, unchanged components may opt out).
```

## What was measured (2026-12-15)

- `~/.cairn/reseal-yellow.jsonl`: the hourly ran back to back, 6301–6303 s per run on 12-15
  (15:55:28 and 17:49:33 ends); no run finished inside its hour.
- No `run-every-proof` record exists anywhere under `~/.cairn`: the daily that rode sleep's mint never fired.
- The fold (`fold342.py`, applied with 5f010cd07eae) renames 9.4.2.3.7 to "commit, daily and weekly",
  rewrites 9.4.2.3.7.2 as "Daily, at 23:00", quoting both entries above, and retires 9.4.2.3.7.3 into it.
