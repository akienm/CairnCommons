# open-96f92cb3a322 — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn dde12e2d0

Q: df6d835d2cb3 put sudo_relay's shortcut in Recovery's device bin/ because bin/cairn.py lacks 5.4.3.2's machine walk.

1. The outline stands; the device-bin placement was a workaround. Measured: bin/cairn.py has no machine lookup, and
   three cast launcher tickets (30366e99655a, 211facd306d7, ba777080011b) bound the walk out with none casting it
   (~/.cairn/devices/cc/0/measurements/launcher-machine-walk-2026-11-24.md).
2. The walk is now cast as 1e62c1529f4c. df6d835d2cb3 is revised in the same act: it waits on 1e62c1529f4c, the
   shortcut lives at cairn/devices/recovery/machines/sudo_relay/bin/start, cairn/devices/cairn/bin/sudorelay calls the
   long form `cairn recovery sudo_relay start`, and the recovery/bin workaround is gone from its bounds.
