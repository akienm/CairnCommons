2026-12-08 akienlivingroom (Windows 11), measured by cc_0 — answer to open-4c3637557ec5 (ticket 8a4914c8d4a1 vs outline 9.4.11)
9.4.11's by-line is CC: a CC mechanism, CC's to settle (memory: don't make him adjudicate CC mechanisms).
Measured: cairn/devices/tester/device.py:1387 refuses --exec before running ("the command was not run", exit 2) when the instance seal is not confirmed (bwrap missing on Windows).
Measured: verdict.py _observed_entries already holds a third outcome beside write/fail for the same reason: every_instrument_finished_inside_its_bound (TIMEOUT, not disagreement), per outline 9.4.2.3.4 "A timed-out run is its own outcome, not red."
Measured: commit a9207bde0 — cda2dec497f1 sent to FIXME on that refusal with an unchanged green build.
Call: the ticket stands. A stage whose instrument never ran has no reading to write a packet from or to fail the ticket on; 9.4.11 gains 9.4.11.1 recording that, by-line CC.
