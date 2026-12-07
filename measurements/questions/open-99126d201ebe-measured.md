# open-99126d201ebe — measured (2026-12-07, akiendelllinux)

**Question.** Ticket eadc004b7aef (one writer and one record per validation) against outline 1.3.7.1: "a retired
path named by a record of what passed through (history, state, validations, verdicts, a measured fixture) is not"
a defect. (Q#245)

**Answer: both stand; the reader took "a seal whose proof is gone included" to mean an orphan seal reds. It does
not.** The check reds a seal file by its SHAPE (two records, a bare record, an empty list): a write that came
around the store's door. It reads every file so that a malformed one cannot hide behind a retired proof, but a
one-record seal whose proof is gone reads green, which is exactly 1.3.7.1's "naming is history".

## What was measured

- The shape check's code (~/.akien/temp/reloc/src/eds2.py) appends a finding only when the file is not a one-element
  list; nothing in it asks whether the proof stands.
- The proof's tooth test_a_seal_file_of_any_other_shape_reds now plants a one-record test_gone.json with no proof
  beside it and asserts no finding; it runs at the ticket's build.

## Disposition

The ticket goes forward with outcome 3 reworded so it cannot be read the other way: "...naming the file, whether
or not its proof still stands; a one-record seal reads green, one whose proof is gone included, because a retired
proof's seal is history (outline 1.3.7.1)".
