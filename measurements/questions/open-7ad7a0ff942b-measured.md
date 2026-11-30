# Measurement for open-7ad7a0ff942b (2026-11-23, akiendell, Windows)

Question: may verdict.py's tree-free allowlist admit cairn.tools.windowless_spawn.windowless_spawn?

Measured with the tooth's own instrument, `cairn.tools.orient.orient.import_map`, over
cairn/tools/windowless_spawn/windowless_spawn.py:

    ['__future__', 'os', 'pathlib', 'subprocess', 'sys']

That is stdlib only: no db_domain, no tree, no embed host, no inference module. It is the same
shape as cairn.tools.base.script_argv (['__future__','os','pathlib','shutil','sys']), which the
allowlist already admits under ticket 0d38d0f5a4e3 on the same ground. So the claim the tooth
protects ("the one validator stays tree-free; the deposit face lives on the tree side") is
untouched. The tooth change: add the module to `allow`, and pin its measured import set beside
script_argv's so the admission is measured, not asserted (a new import in the helper reds it).

Answer: yes, admit it, by measurement.
