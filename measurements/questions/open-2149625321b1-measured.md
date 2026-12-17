# open-2149625321b1 — measured

**Question.** Ticket 3ecc37cfc29a says "yellow_set fires no sieve but component_color", and
outline 9.4.3.3.3 reads "Built with the nest machine (16.2)". Does a yellow_set that fires only
component_color go around the nest?

**Answer: the ticket stands, and it agrees with 9.4.3.3.3.** yellow_set reads its reds through
the nest machine. It takes `the_nest()`, narrows it to component_color, and shakes it with
`base_nest.shake`, the same shake `_inspect` uses. Narrowing the nest is a nest operation, not a
bypass: the nest is assembled from SIEVES, and a shake runs whatever nest it is handed. "Fires no
sieve but component_color" describes which sieves are in that nest, not a path around it.

## Measured on akiendelllinux, 2026-12-17

- `the_nest()` over the live SIEVES is one band (band 1) of 56 sieves, component_color among
  them. There is no preprocess band, so no subject is filtered before component_color fires, and
  the narrowed shake's reds are inspect()'s reds by construction.
- The build is in `wt-3ecc` (branch 3ecc-build). Its proof is
  `cairn/devices/codemother/machines/build_inspector/proofs/test_the_yellow_set_reads_without_a_whole_repo_inspect.py`.
  - Tooth 2 replaces every sieve but component_color with one that raises.
  - It spies on `base_nest.shake` and requires exactly one shake, whose nest names only
    component_color.
  - Result: 2 passed.
- Tooth 1 checks that yellow_set equals inspect()['yellow'] over a scratch census that carries
  both yellow kinds and a red component. It passed.
