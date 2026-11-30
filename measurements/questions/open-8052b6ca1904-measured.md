# open-8052b6ca1904 — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn e0c2b62ac

Question: ticket 0d98f7325181 places clearance under cairn/devices/codemother/machines/clearance, but outline 9.4 does not list clearance. Which stands?

1. On disk, `ls cairn/devices/codemother/machines/` shows clearance with clearance.py, gate.py, intention+why.json, state.json, history.json and proofs/. Its charter role is "the gate a ticket's crossing asks: grant the move, or refuse it by name on the ticket's behalf". It was added at fd62e3126 (2026-11-11) under ticket 0be964512fb0.
2. Outline 9.4 (09-codemother-device.md, from "- 9.4 MACHINES:" up to "- 9.5") names each directory under machines/ as a whole word, except these five:
   - chart_gate
   - outline_check
   - retire
   - watchme
   - clearance, which appears only as a verb at 9.4 line 84 ("re-read at clearance")

   So 9.4 lags the disk for five machines, not only this one.
3. The ticket's writes are its bounds.in: one existing proof, test_the_gated_crossing_tooth_crosses_in_its_fixture_world.py:63, and one new tooth beside it. It creates no machine and does not depend on clearance's place in the outline. If clearance were ever retired, its proofs, these two included, would go with it.
