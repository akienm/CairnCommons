# Measurement for open-0b516d45488d (2026-12-03, akiendelllinux)

Question: does ticket 64630aa04ad6's tooth change leave a tooth a hollow build could pass
(outline 9.4.2.3.7.6, last sentence)?

The changed tooth is 1bfbc0832d8c/3 in cairn/devices/cairn/machines/bus/proofs/test_the_bus_speaks_tcp.py:
the planted tree's Unix-socket p50 must exceed 1.10 x the pre-build p50 benched beside it. Its subject is
the plant; a hollow reading takes the plant away.

Run: the proof module loaded with plant_seconds replaced by `lambda pre: 0.0`, tooth_c_latency run under
`bin/cairn test --exec` (scratchpad tcp_hollow.py), on the working tree of 64630aa04ad6's build.

Saw:
- plant 0 us; beside it pre-build 17967 us, planted 18102 us (bound 19764 us)
- RED  a planted 2 ms sleep at the top of _Handler.handle reds the 10% bound
- the first phase's pre-build p50 read 15066 us and the second phase's 17967 us: the baseline moved
  between phases, which is why the planted tree is judged against pre rounds benched beside it.

With the sized plant (two runs, same day): plant 5245 us -> planted 21518 us over a 19169 us bound;
plant 5281 us -> 21557 us over 19241 us. Green.

So the tooth reds when its subject is taken away and greens when it is there: a hollow plant cannot
pass it. The ticket and the outline agree; the ticket's measured row records the decision.
