# 9319e731c0b7 — the outline already settles both conflicts (measured 2026-12-24)

Questions: open-83842b3868c9 (9.4.2.3.3.1) and open-f1d12829c302 (9.4.2.3.3).

## What was read

`cairn/devices/cairn/requirements/09-codemother-device.md` lines 218-225 and 384-398. Read together:

- **9.4.2.3.3**, "one current validation per proof, beside the proof". One record that carries one entry per platform is still one validation, and it sits in the same file. The ticket keeps `persist_validation` writing a one-element list, and every reader takes `trail[-1]`.
- **9.4.2.3.3.1**, "A seal is host independent: one record per proof, whichever box asks ... so there is one sealer. A box that is not cairn's home asks the sealer instead of writing its own seal." Two claims: the record does not depend on which *box* asks, and there is one *writer*. Neither one says a verdict is blind to the OS the run happened on.
- **9.4.8.1.4.1**, "each platform gets its own clean room, and it belongs to the system device ... A proof of Windows behavior runs on Windows." A Windows verdict is a fact about the code on that OS, not about a host. A seal that drops it breaks this line.

## Measured

- On branch 78804e3a2, the source_fingerprint recorded in each of the three Windows-written ground_loop seals (test_heartbeat, test_stop_is_prompt, test_the_beat_calls_nothing) equals the fingerprint recomputed on akiendelllinux from git's LF blobs. So platform entries for the same code do meet.
- No proof seal records os_id or host today (validation_store.persist_validation; host_facts() is used only by host-seam seals).
- The livingroom reseal of 2026-12-24 wrote seals from a box that is not cairn's home, which 9.4.2.3.3.1 already forbids.

## Disposition

The outline stands, and nothing in it is edited. Ticket 9319e731c0b7 is **amended**, not reshaped:
- it keeps the per-platform entries and the rule that a linux green over a windows red at the same fingerprint lands red and names windows;
- it adds the constraint that only the sealer (cairn's home) writes the record, and a platform's verdict reaches the record through the sealer.

The measured violation, a non-home box writing its own seal, is fixed by a **separate ticket**, "a non-home box asks the sealer instead of writing its own seal". It is not 9319's.

Ruled by the orchestrator, which speaks for Akien, 2026-12-24, by reading the same three lines.
