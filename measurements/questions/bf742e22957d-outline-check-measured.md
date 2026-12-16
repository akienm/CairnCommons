# bf742e22957d outline check — measured

**Questions.** The outline check over ticket bf742e22957d (`outline_checks/bf742e22957d-20261216T011310.json`)
opened four:
- open-be665ae76bfa: 9.3.2 reads the chart chain as eight machines "each answering one question before a build begins".
- open-e379900ce058: 9.4.8 lists the chart chain machines.
- open-000f4b736513: 9.4.11 reads chart_gate as "the gates a charting ticket asks ... the ticket queues itself to each stage in turn".
- open-6872ab49b6b6: 9.6 reads "the ticket class queues itself to each in turn ... so there is no chart or verdict verb".

**Answer: the ticket stands; Akien scrapped the prebuild chart steps on 2026-12-14.**
- 9.3.2 is the real conflict: "before a build begins" read as a requirement. It is folded in the same
  landing: a new 9.3.2.2 says the chain is off the build path since 2026-12-14, quoting him.
- 9.4.8, 9.4.11 and 9.6 are not contradicted. They describe the machines and how a ticket that charts
  queues at them; the ticket keeps every machine, gate and sieve, and removes only the two lanes
  that REQUIRED a chart at BUILDME and PROVED. A ticket may still chart by hand.

## His words — copied verbatim from his design desk (~/.akien/design/answered.md, lines 23–32 and 113–121)

```
- **2026-12-14, ~11:xx MST: the prebuild chart steps are scrapped.** CC proposed: (1) take the
  chart steps between ticket and build out of the build path now, since the "trains the graph
  trees" reason is unmeasured and their packets are CC performing for the tree, not CC's real
  behaviour; (2) keep the prediction experiment separate from builds, reading the record of what
  CC did (transcripts, diffs, reds, corrections); (3) redesign it starting from how it operates,
  choosing storage last. Akien, verbatim: "1. agreed. 2. for now, agreed. 3. yes. so we scrap the
  pieces of process we currently have for those prebuild steps." The deterministic
  orient/constrain/survey that gave the 90% token cut is not part of what's scrapped. The
  replacement is still at the hypothesis stage (a habit engine that prefetches what CC will read)
  and is not being built.
- **2026-12-15, ~18:4x MST: open-onewriter-6cac answered (option a), and fixes that cut workflow friction go first.**
  Asked: may the one-writer cutover in the commons charter move to 6cac52e0c, exempting exactly that one
  hand commit (option a)? Akien, verbatim, replying to the message that put that question to him:
  "i mostly like all of that. the except is: i think you need to prioritize not only the open tickets,
  but the fixes, because some of our things, like removing the prebuild steps, change our workflow in a
  way that makes everything else 'less frictionful' more in accord."
  So: option (a) is approved (general assent covers the pending ask). And priority is set across tickets
  AND fixes together: work that changes the workflow so everything after it has less friction (e.g.
  removing the prebuild chart steps) goes ahead of work that merely clears the queue.
```

## What was measured (2026-12-15)

- `cairn/tools/base/transitions.py`: `inspect_entry` carries `a_berthed_chart_chain_claims_the_ticket`
  and `inspect_exit` carries `the_claiming_chart_is_answered`; these are the only places the build
  path asks for a chart.
- `foldchart.py --dry` over `cairn/devices/cairn/requirements/09-codemother-device.md` printed FOLD_APPLIES
  (one anchor, no 9.3.2.2 yet).
