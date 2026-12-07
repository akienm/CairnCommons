# open-e15fa5855008 — measured

**Question.** Ticket df67dc4d0e0b says a client at the live home "raises BusStale naming both roots
and CAIRN_BUS_HOME=, and sends no shutdown", but outline 5.3.5.2.1 reads "The second copy exits
SILENTLY; refusing loudly has no reason behind it ... CC's reading is that it holds for every host
singleton (bus, rack, a device name)." Which stands?

**Answer: both stand; they govern different acts. The ticket goes forward unchanged.**

## What was measured (2026-12-07)

- 5.3.5.2.1 sits under 5.3.5.2, "Two callers waking the same part at once start only one: the part
  that binds its socket first is the only one; a second copy finds it taken and exits quietly (as
  the ground loop does, 5.6.4.3)" (`cairn/devices/cairn/requirements/05-cairn-device.md:61-63`).
  Its subject is a second *copy of the singleton* (a second bus process) finding the socket bound.
- df67dc4d0e0b changes `cairn/tools/bus_client/remote.py` `_refuse_a_foreign_replace`: a *client*
  that found the live bus answering stale, from a root other than the house root, refuses to send
  that bus shutdown. No second bus process is started in that path, so nothing there is a second
  copy of the singleton; the guard stops a shutdown of the running one.
- The silent exit of a second bus copy is untouched: the bus server's bind path is outside this
  ticket's bounds (`writes_to` holds only remote.py and bus_client proofs).
- The refusal is an error a caller must act on (run against its own bus: CAIRN_BUS_HOME=<scratch
  home>). Law 7 puts that at a diagnostic surface, loud. The same reading is in the check's own
  reasoning on the question record.

## Disposition

The ticket stands; the outline line stands. No outline change: 5.3.5.2.1 already names its subject
as the second copy of a host singleton.
