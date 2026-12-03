# Measurement for open-01bdcf8fe50d (2026-12-03, akiendelllinux)

Question: under outline 9.4.2.3.2.1, does ticket eb58a0fdac09's tooth test_every_with_scratch_dir_site_in_the_repo_enters
retire, or keep its name and PROVES e038544a9b60 '4'?

Read: cairn/devices/cairn/requirements/09-codemother-device.md:169, "A tooth whose live subject was deleted retires
with it, when fixture teeth still cover the behaviour." This is the case where the code under test is deleted
(ticket 7d2c7178ee9f).

Read: cairn/tools/scratch/scratch.py:147. scratch_dir, the subject the tooth enters, is present and stays. The live rule,
that every with-site enters, moves to ticket 0f970c223920's build_inspector sieve every_with_scratch_dir_site_enters, which
lands before this cut.

So nothing under test is deleted. Only the tooth's read scope moves, from the whole tree to a scratch fixture tree.

Answer: the ticket stands. The tooth keeps its subject, so it keeps its name and PROVES.
