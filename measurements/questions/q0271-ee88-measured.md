# open-02717352f3f6 — measured

**Question.** The outline check on ee88c2126abc (outline_checks/ee88c2126abc-20261230T012021.json) asked which stands. ee88's outcomes 1–3 have a request "receipted given up and its handler never runs" when its asker's deadline passed, when the previous bus handed it over before a restart, or when its socket closed before delivery. Outline 19.8 says a busy gate queues and does the ask in turn.

**Answer: 19.8 stands.** It is Akien's answer (open-a7512c680eee, 2026-12-14): "a component asked for work while it is doing other work takes the ask, says it is queued, and does it in turn. A refusal is for an ask that is wrong, never for one that came at a busy moment." A deadline can pass just because the bus was busy, so skipping the handler at that point is the busy refusal 19.8 forbids. ee88's plan is re-cast: the handler always runs when its turn comes, whatever the client's deadline. Only a reply that cannot be delivered (its socket is closed) is dropped, and logged. The handler is never skipped. ee88 stays at TICKETME for re-planning (orchestrator ruling, 2026-12-29: the outline stands, and his own words settle it).

## Measured (2026-12-29)

- cairn/devices/cairn/requirements/19-the-roots.md line 62, 19.8, quoted above (the by-line cites Akien's answer open-a7512c680eee, 2026-12-14).
- The code on main since 2026-11-13 (cairn/devices/cairn/machines/bus/{bus.py,server.py}): proof cairn/devices/cairn/machines/bus/proofs/test_a_gone_clients_request_is_not_run.py, 3/3 green when run on main 2026-12-29. Its teeth assert the handler does NOT run, so the code matches the old plan, not 19.8.
