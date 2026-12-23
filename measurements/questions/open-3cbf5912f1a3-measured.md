# open-3cbf5912f1a3 — measured

**Question.** Ticket 98800db32c9c writes `cairn/devices/tester/device.py`. Outline 9.4.2 says the
tester is a machine under CodeMother, not a device. Which stands?

**Answer: the outline stands, and the ticket builds where the code is today.** It is the same
claim answered at open-f677faf28bf4 (ticket b38c34806116, 2026-12-16), which rested on
open-50ab3ffd39a5 (Akien 2026-10-29). Tester is a machine under CodeMother. The move under
CodeMother is its own ticket. Until that ticket lands, every build that touches the tester writes
to `cairn/devices/tester/`.

## The reading (akiendelllinux, 2026-12-22 18:45)

- `ls -d cairn/devices/tester/device.py` → present.
- `ls -d cairn/devices/codemother/machines/tester cairn/machines/tester` → neither exists.

So `cairn/devices/tester/device.py` is the only address the tester's closure code has today. A
ticket naming any other address would write a file nobody runs. Outcome 2 of 98800db32c9c may not
need the tester at all: if outcome 1's measurement picks fix B, only inspector.py changes.
