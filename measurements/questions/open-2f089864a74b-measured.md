# open-2f089864a74b — measured (ticket 0319b5806020)

Question: does outline 4.3.2.3 put a read certification outside ~/.cairn/devices/?

Measured 2026-12-16 on akiendelllinux:

- Outline 4.3.2.3, first clause: "Cairn owns all of ~/.cairn/ and delegates each ~/.cairn/devices/
  subtree to its device." The transient files the line places outside devices/ are Cairn's own
  (logs and trouble tickets, "every log is Cairn's"). It does not move a device's records out of
  the subtree delegated to it.
- CC's mailbox already berths at ~/.cairn/devices/cc/0/mail (cairn/devices/cc/shim.py `_MAIL_DIR`,
  ticket 078476729bca), with its ledger at ~/.cairn/devices/cc/0/mail_ledger.jsonl. On the Dell it
  holds 3,234 msg-*.json, 3,232 with verb `certified` (ticket 32f500e517d7).
- The read berth `mail_read/` sits beside `mail/` in the same delegated subtree. A read moves a
  file there; nothing new is written to Cairn's space.

Answer: the ticket stands, and it is consistent with the outline. A device's mail is that device's
state, in its delegated subtree. 4.3.2.3's "transient things are files there" names Cairn's own
transient things.

Residue: 4.3.2.2 asks each kind of thing to declare its lifetime. This ticket does not declare one
for mail/ or mail_read/; neither does the mailbox today. That is a separate gap, not this
ticket's conflict.
