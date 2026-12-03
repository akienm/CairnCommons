# Measurement for open-515bcee60b35 (2026-12-03, akiendelllinux)

Question: ticket 03b4391f809b says the code was wrong, not the tooth, yet its proof file
cairn/devices/tester/proofs/test_a_sieve_seal_covers_the_folder_it_scans.py is modified. Is
that a tooth change without a recorded decision (outline 9.4.2.3.7.6)?

Run: `git diff -U0` of the proof against HEAD db9e64ff3, on the working tree of 03b4's build.

Saw:
- the whole diff is three added lines inside the PROVES map, keying this ticket's clause 1 to
  the existing tooth test_the_time_limit_proof_declares_the_hollow_proofs_it_reads:
      +    "03b4391f809b": {
      +        "1": "test_the_time_limit_proof_declares_the_hollow_proofs_it_reads",
      +    },
- no tooth function, assertion or fixture line changed; the proof's last change before this is
  e60b1c5c6.
- the tooth went green with the proof file untouched: the seal committed in db9e64ff3
  (2026-12-03T05:52:40, verdict green) was taken after the code fix alone,
  df5bc66e8afa's 38ffb74e2 (SCANS = ["cairn/devices/tester/proofs/*.py"] on the time-limit proof).
- the key is required by the chart's validate door (proves_keys_match_the_falsifier_clauses),
  which refused 03b4's first chart with "declare [] for 03b4391f809b"; ticket 26acdb2bcf27 added
  its key to its proof the same way.

So no tooth changed: the code was wrong, and the PROVES key only names which existing tooth
proves this ticket's clause. The ticket and the outline agree; the ticket's measured row
(commons 0d0d49d8e) records the code-or-tooth decision.
