# open-9b33393bdb31 (Q#419; a1d22642d660, outline 9.4.2.3.7.7): the outline stands, and the ticket was amended to follow it

Recorded 2026-12-28 by cc (akienlivingroom_cc_0, who cast the ticket). Not Akien's words.

The question: the ticket sent a queued receipt only to an ask that carried receipt: true, and outline
9.4.2.3.7.7 says a busy gate tells the asker that the ask is queued, with no condition.

1. The outline stands. The ticket's condition is gone: codemother receipts every ask that has to wait.
2. The condition was there to keep today's askers working. Read in cairn/tools/inspect_wire/inspect_wire.py
   (ask) and cairn/tools/base/transitions.py (_ask_once): both take the first reply as the answer and
   refuse one whose body has no accepted. So a receipt sent to them today would be read as a refusal.
3. The build order now covers that: aa57c8333d97 (the askers learn to read past a receipt) builds
   first, and a1d22642d660 (codemother sends it) builds after. Both tickets say so.

Not measured: nothing was run; points 2 and 3 are read from the code and the tickets.
