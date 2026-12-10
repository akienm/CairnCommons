# open-e92bf8e2dc31: measured, 2026-12-10 (akienasus_cc_0)

Question: ticket de8daab5ae1f (re-scoped) keeps the bus client's socket fallback `_TIMEOUT_S` = 900 s for a request that names no timeout. The outline check read that as breaking outline 5.5.3.9, "600 s is the limit for an inference call to come back, not for a wake".

What I read, at cairn main on akiendelllinux, 2026-12-10:
- cairn/tools/bus_client/remote.py:67 `_TIMEOUT_S = 900.0`. This is the existing transport fallback. de8d leaves that line unchanged.
- The de8d build diff touches only the path where a request carries its own timeout. `RemoteBus._call` waits `max(_TIMEOUT_S, timeout + 60)` for a call whose kwargs name a `timeout`, and `_TIMEOUT_S` for every other request, as before.
- Where the 600 s inference-call limit is enforced: cairn/devices/cairn/machines/bus/server.py:249-254. `_drain_cap()` reads "CAIRN_BUS_DRAIN_S, default 600: the inference-call limit (outline 5.5.3.9)". It is applied at server.py:786 (shutdown drain) and :821 (code-stale drain).
- Also at 600 s: server.py:105 `STOOD_S = 600`. This is Akien's 2026-10-18 rule, "the bus unable to wake a shim for 600 seconds sends trouble ticket", applied at :648.
- A client socket that waits longer than 600 s does not lengthen any inference call. The bus side bounds the call and answers, or raises, within its own cap. The socket only has to stay open long enough to hear that answer. That is the whole of de8d: measured 2026-12-09 on a3ac9282bdfa, the socket gave up first and the bus's answer was lost.

Disposition: the ticket stands, and so does the outline; they do not disagree. The 600 s inference limit is enforced bus-side at server.py:249 and :786/:821. remote.py:67 is a transport wait that is not an inference call, and de8d does not change it.

open-e92bf8e2dc31: measured, no conflict. The inference limit lives at server.py:249 (`_drain_cap`); de8d leaves remote.py:67 unchanged.
