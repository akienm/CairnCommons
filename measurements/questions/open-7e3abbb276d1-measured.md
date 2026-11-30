# Measurement for open-7e3abbb276d1 (2026-11-24, akiendell, Windows; answer text from akienasus_cc_0)

Two reads of origin/main:

1. `git show origin/main:cairn/devices/cairn/requirements/06-recovery-device.md | grep -n "A machine, not a tool"`
   -> line 59: `- 6.3.8.2 A machine, not a tool: it keeps the audit records (state it must ...`

2. `git ls-tree --name-only origin/main cairn/devices/sudo_relay/ cairn/devices/recovery/machines/`
   -> cairn/devices/recovery/machines/install_inspector
      cairn/devices/recovery/machines/installer
      cairn/devices/sudo_relay/{__init__,daemon,relay}.py, history.json, intention+why.json, proofs, state.json, validations

So the component is at cairn/devices/sudo_relay/ while the outline calls it a machine inside Recovery's
boundary, beside recovery/machines/{install_inspector,installer}. That placement disagrees with the outline.

Ticket affe403487b0 adds windowless_kwargs at the two spawn sites (daemon.py, relay.py) where they
stand. A later move carries those lines and the proof unchanged, so neither answer to placement
changes what affe builds or proves. The move is its own ticket.
