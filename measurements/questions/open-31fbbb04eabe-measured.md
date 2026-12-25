# open-31fbbb04eabe, open-20f0a6b48a99: measured

**Questions.** Ticket 446698ddf0ee's loop guard raises at once when a wake finds itself inside
the chain it started. The outline check read that as contradicting 11.3.9 ("retries for up to
60 s") and 5.3.5.4 ("a wake waits until the part answers, at most 60 s").

**Answer: no contradiction. The ticket stands as cast.**

- **11.3.9** has two clauses. The 60 s retry follows a wake that was *sent*. The other clause
  covers this case: "Any other failure, **or a wake that fails, is raised at once** and names
  why." A wake that finds `CAIRN_DB_WAKE_FROM` in its own environment is a failed wake: it is
  the chain waking itself. It sends nothing, so there is nothing to wait 60 s for. The ticket
  raises it at once, naming why, as 11.3.9 says.
- **5.3.5.4**'s 60 s is the wait for a part that is *starting*. Its second sentence is the why
  of this ticket: "Repeated failures back off ... so a crash loop cannot spin." Measured on
  akienlivingroom 2026-12-24 21:03 (orchestrator): the current code is exactly that spin. A
  scratch bus woke the proxy through its own bus home and spawned 7 detached buses in 14 s,
  none of which wrote bus.port. The guard stops the spin at depth one.

## The reading (akiendelllinux, 2026-12-24 21:40)

- `sed -n 56,60p cairn/devices/cairn/requirements/11-proxy-devices.md` → 11.3.9 as quoted above.
- `sed -n 107,109p cairn/devices/cairn/requirements/05-cairn-device.md` → 5.3.5.4 as quoted above.
- `python3 /tmp/claude-1000/s/566862833287/scratchpad/wake_linux.py` (ensure_bus and
  psycopg2.connect replaced by recorders, no bus spawned). With `CAIRN_BUS_HOME` set to a scratch
  dir and no PG socket, `store._dial`'s wake asked `ensure_bus` for that same scratch home
  (`same: True`). That is the loop on Linux as well as on Windows.

Residue (not a contradiction): 5.3.5.4 also says repeated failures "file a trouble". The guard
raises in the spawned bus's own log and stops the chain. Whether a looped wake should also file
a trouble is open. If it should, that is a follow-up to 446698ddf0ee, not a change to it.
