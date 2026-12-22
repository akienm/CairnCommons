# 52c245af0adc vs outline 2.3.7: measured 2026-12-22 06:5x on akiendelllinux

- `grep -n _presence cairn/devices/system_rackmount/rackmount.py` → line 263: `_presence` imports
  `cairn.devices.system_rackmount.tools.presence` — the device's OWN tool. No `cairn.devices.cairn` import.
- `grep -n "^from cairn.devices\|^import cairn.devices" rackmount.py` → no module-level device import.
- cairn/devices/cairn/machines/sleep_cycle/token.py: SLEEP_VERB = "sleep" (line 45); the rotation hands the
  token over the bus to rack devices whose announced verb menu carries it (line 63-79); answers come back
  through receive_answer (line 146), the cairn device's bus verb.
- So the ticket reads nothing of cairn's code: it declares a bus verb and answers over the bus. The ticket's
  bounds.out wording ("the token and idle.pulse are read") was loose; rewritten (commons b445ea8a2).
