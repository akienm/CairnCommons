# Measurement for open-3b4d07d3d2de (2026-12-03, akiendelllinux)

Question: under outline 9.4.2.3.2.1, does ticket c5a11d080b13's tooth test_every_third_party_import_is_declared
retire, or keep its name?

Read: cairn/devices/cairn/requirements/09-codemother-device.md:169, "A tooth whose live subject was deleted retires
with it, when fixture teeth still cover the behaviour." This line covers the case where the code under test is
deleted (ticket 7d2c7178ee9f).

Read: cairn/devices/recovery/proofs/test_bootstrap.py:283. The tooth's subject is the rule that every third-party
import is declared in pyproject. pyproject and the rule both stay live, and ticket 03a17226540c casts the
build_inspector sieve every_third_party_import_is_declared, which lands before this cut and carries the whole-tree
reading.

Nothing under test is deleted. The only change is the tooth's read scope, which moves from the whole tree to a
scratch fixture tree. The whole-tree read is a scope, not the tooth's live subject.

Answer: the ticket stands. The tooth keeps its subject, so it keeps its name.
