# Measurement for open-4d8b5f2c0810 (2026-12-01, akiendelllinux)

Question: ticket a76fac6b650a orders standing readers after the seals they read inside the commit
reseal; outline 9.4.2.3.7.1 bounds the commit tier to the proofs of the component the ticket
changed, and 9.4.2.3.7.2 gives dependents to the hourly tier. Which stands?

Read: cairn/devices/tester/reseal.py at cairn 6a575f6df. `reseal_all(proofs, ...)` (line 1009)
runs `for proof in proofs:` over the list its caller hands it; the commit tier's caller builds that
list from `proofs_touching` (line 340), which picks the proofs of the components the staged change
touches. The ticket's outcome 2 and its constraint change only the ORDER of that list: a proof runs
after every proof in the same list whose seal it read. A seal read that belongs to a proof outside
the list adds no proof to the run; it is simply not an edge.

Measured cases: n=7 (ef6112b13) and n=8 (1c0a2cbb7 -> 7d5827b58). In both, the two readers
(test_the_hollow_anchor_ignores_instrument_commits, test_the_hollow_skips_only_the_instrument) and
every proof they read (test_hollow, test_hollow_anchors_before_the_build_that_stands,
test_the_hollow_measures_the_repaired_build) are in cairn/devices/tester/proofs/ — the component the
commit changed. Nothing crossed a component boundary.

Outcome 1 (a newly staged proof with no validations file seals in the same reseal) also stays
inside the changed component: the staged proof is in the commit.

So the ticket and the outline do not conflict: the commit tier's set is unchanged; within it, the
order follows measured reads instead of the alphabet. Dependents in other components stay the
hourly tier's (9.4.2.3.7.2).

Answer: both stand; the ticket orders only within the commit tier's set and adds no proof from
another component.
