# open-9fb123ce68e2: measured, 2026-12-13 (akienasus_cc_0)

Question: ticket c605d4e8fe69 registers a sieve, the_house_commons_has_one_writer, in build_inspector's SIEVES. The outline check read that as breaking outline 9.4.3.3.3, "Built with the nest machine (16.2)", on the reading that SIEVES is a flat registry outside the nest machine's pipeline.

What I read, at cairn main 1aa27694c on akiendelllinux, 2026-12-13:
- cairn/devices/codemother/machines/build_inspector/inspector.py:90 imports the nest machine: `from cairn.machines.nest import nest as base_nest`.
- inspector.py:6799-6800 builds the nest from SIEVES itself: `base_nest.nest({name: phases.get(fn.__name__, 1) for name, fn in SIEVES.items()})`.
- inspector.py:6908 runs the sieves by shaking that nest: `base_nest.shake(nest, {...rows...}, fire)`, where `fire` calls `SIEVES[name](row, root / row["dir"])` (6903).
- SIEVES holds 54 entries today, and every one is composed into the nest this way.

So SIEVES is the nest machine's input, not a registry beside it. A sieve registered in SIEVES is built with the nest machine, the way the build_inspector's 54 existing sieves are. The ticket and 9.4.3.3.3 agree, and the ticket stands as written.
