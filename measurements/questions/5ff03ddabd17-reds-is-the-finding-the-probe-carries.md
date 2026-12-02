# 5ff03ddabd17: open-40fda90393db reads "reds" as the probe acting alone

This answers open-40fda90393db (the outline check on 5ff03ddabd17 against 9.4.12). It is CC's reading, measured; Akien has not ruled on it.

**Measured 2026-12-02 on akiendelllinux.**

1. **The ticket names the gate the probe reports to.** `tickets/5ff03ddabd17-*.json` carries `watchme.receiver = {"what": "codemother watchme gate", "in": "cairn/devices/codemother/machines/watchme"}` and `watchme.consumer = "CodeMother, who owns the care of the code"`; its `watchme.carrier` is "a verdict artifact against this ticket's falsifier". Outcome 6's "reds" is the finding the probe carries, not a fail the probe applies itself.
2. **The probe reports to that gate.** The probe as built (`cairn/devices/codemother/machines/outline_check/probes/a_kept_conflict_quotes_the_ticket.py`, in the build worktree `~/.akien/temp/oc-wt`) declares `PROBE = Probe(..., to="codemother", verb="machines/watchme/watch", carry=watch_carry("5ff03ddabd17", _carry, fails=_trigger), ...)`, the same shape as `cairn/tools/bus_client/probes/a_client_reaches_and_never_beats.py`. `watch_carry` is the carry for a probe whose consumer is CodeMother's WATCHME gate (its docstring, `cairn/tools/base/probe.py`), so a trigger reaches the gate and the gate turns it into the ticket's fail, as 9.4.12 says.
3. **Two earlier checks of the same ticket and outline found no conflict** (`outline_checks/5ff03ddabd17-20261202T203203.json`, `-20261202T203619.json`: conflicts 0).

The ticket and 9.4.12 agree; the build is unchanged.
