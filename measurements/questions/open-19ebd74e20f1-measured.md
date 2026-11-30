# open-19ebd74e20f1 — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn dde12e2d0

Q: df6d835d2cb3 keeps bin/cmd/sudorelay at repo-root bin/; outline 5.4.3.7 says repo-root bin/ holds only the launcher.

1. The outline stands; the ticket was wrong and is revised in the same act (D2, clause 3, bounds).
2. bin/cairn.py runs `cairn <device> <word>` from cairn/devices/<device>/bin/<word> (`class_word`, near :322) and
   top-level words from cairn/devices/cairn/bin/ (`cairn_bin`, :313). It has no machine walk: `grep machine
   bin/cairn.py` returns nothing, so a machine's own bin/ (5.4.3.2) is unreachable today.
3. So the shortcut goes to cairn/devices/recovery/bin/sudorelay (`cairn recovery sudorelay`), with
   cairn/devices/cairn/bin/sudorelay calling the long form (5.4.3.3), and bin/cmd/sudorelay deleted. It moves into
   the machine's bin/ once the launcher walks machines, recorded in bounds.out.
