# Measurement for open-3f898775a2f9 (2026-12-03, akiendelllinux)

Question: under outline 9.4.2.3.2.1, does ticket 43111da4cc6a's tooth test_the_tool_floor_stands_on_no_device retire,
or keep its name and PROVES 67b78ae59c1d '3'?

Read: cairn/devices/cairn/requirements/09-codemother-device.md:169, "A tooth whose live subject was deleted retires
with it, when fixture teeth still cover the behaviour."

Read: cairn/devices/tester/proofs/test_the_tester_is_reached_only_through_its_interface.py, the tooth. Its subject is
cairn/tools/base/validation.py: the tooth checks that it imports no device code and calls validation.discover over a
scratch tree. Both stay. Only the tooth's third half changes: the whole-repo rglob for the old address
cairn.devices.tester.discovery becomes an importlib.util.find_spec(...) is None check. That half's subject was
deleted long ago (the module moved), and it was never the tooth's whole subject.

So nothing the tooth measures is deleted.

Answer: the ticket stands. The tooth keeps its subject, so it keeps its name and PROVES.
