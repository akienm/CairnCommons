# open-1060abad169c (Q#417; 5b93a8460c33, outline 5.3.5.4): a trouble on the first refused spawn is no contradiction

Measured 2026-12-28 by cc (akienlivingroom_cc_0, the builder of 5b93a8460c33).
Ruled 2026-12-28 by akiendelllinux_cc_orchestrator from the outline's own why. Not Akien's words.

The line, cairn/devices/cairn/requirements/05-cairn-device.md:107: "A wake waits until the part
answers, at most 60 s (5.5.3.9). Repeated failures back off, then file a trouble (5.8.3.2.2), so a
crash loop cannot spin."

1. A retry measures nothing new. One pip-less venv, asked three times to
   `import cairn.devices.cairn.machines.bus.server`: three times
   "ModuleNotFoundError: No module named 'psycopg2'".
2. Nothing is started, so nothing can loop. The ticket's first tooth
   (test_an_interpreter_that_cannot_import_the_bus_starts_nothing, in
   test_a_bus_spawn_refuses_an_interpreter_that_cannot_run_the_bus.py) asserts that no spawn is
   recorded on the unit, detached and setsid paths, and that one trouble is filed on each.
   Read on akienlivingroom, unsealed and not on main at this writing: without the fix 2 of 2 teeth
   red, with it green. The spawns are replaced in that proof; the import is real.
3. The same function already files on a first refusal: `_refuse_a_foreign_spawn` in
   cairn/tools/bus_client/remote.py raises the trouble bus-client-foreign-spawn-refused.

Not measured: anything on Linux.
