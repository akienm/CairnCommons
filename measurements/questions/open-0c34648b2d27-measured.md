# open-0c34648b2d27: measured, 2026-12-10 (akienasus_cc_0)

Question: ticket de8daab5ae1f (re-scoped) keeps the bus client's socket fallback `_TIMEOUT_S` = 900 s for a request that names no timeout. The outline check read that as breaking outline 5.3.5.4, "A wake waits until the part answers, at most 60 s (5.5.3.9)".

What I read, at cairn main on akiendelllinux, 2026-12-10:
- cairn/tools/bus_client/remote.py:67 `_TIMEOUT_S = 900.0`. This is the existing transport fallback. de8d leaves that line unchanged.
- The de8d build diff changes only `RemoteBus._call`. Its new `_socket_wait(request)` returns `max(_TIMEOUT_S, timeout + 60)` when a call's kwargs carry a `timeout`. Every other request gets `_TIMEOUT_S`, exactly as before. Every other `exchange(...)` caller passes an explicit timeout and is untouched: remote.py:266, :273, :597, :718; cycle.py:68, :108; bus/__main__.py:29; bin/cairn.py:131.
- Where the 60 s wake bound is enforced today:
  - cairn/devices/cairn/cycle.py:46 `LOOP_UP_WAIT_S = 60  # a wake waits at most 60 s (5.3.5.4)`, read at :125.
  - cairn/devices/db_domain/tools/client/store.py:154 `_WAKE_SECONDS = 60.0`, the db proxy wake.
- The bus's shim wake (cairn/devices/cairn/machines/bus/server.py:469, `hold_name(to, wire=True)`) carries no 60 s bound of its own. Nothing de8d writes adds one or takes one away.

Disposition: the ticket stands, and so does the outline; they do not disagree. A wake is bounded where a wake happens: cycle.py:46 and store.py:154. `_TIMEOUT_S` bounds a socket waiting for a bus reply, which is not a wake. de8d neither changes nor relies on it for wakes.

Not raised by this ticket: the bus shim wake at server.py:469 has no 60 s cap.

open-0c34648b2d27: measured, no conflict. The wake bound lives at cycle.py:46 and store.py:154; de8d leaves remote.py:67 unchanged.
