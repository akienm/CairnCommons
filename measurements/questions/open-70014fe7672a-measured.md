# open-70014fe7672a — measured 2026-12-03 (akiendelllinux_cc_0)

The outline stands; the ticket's `fixes` field was the tester-red template's default (the red proof
only), written before the cause was known. Measured: the code is wrong, not the tooth.

- `_ensure_holders` (store.py:322) only CREATEs cairn_holders; `_ensure_scratch_registry` (store.py:791)
  also INSERTs its table into cairn_owned. The tooth `_registry_agrees` reds "only in pg: ['cairn_holders']".
- Fix in store.py: the create registers cairn_holders, and `_ensure_registry` names an existing one on
  connect. Worktree run: 2/2 PASS (red before: 1 FAIL with the line above).
- The proof's only change is a PROVES key for 30e17358614e; no tooth changed.

The ticket's `fixes` now names store.py first, the proof second (PROVES key only).
