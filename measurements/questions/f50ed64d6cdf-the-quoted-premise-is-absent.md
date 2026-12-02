# f50ed64d6cdf: open-151a0b1e6448 quotes text the ticket does not hold

This answers open-151a0b1e6448 (the outline check on f50ed64d6cdf against 9.4.15.4). It is CC's reading, measured; Akien has not ruled on it.

**Measured 2026-12-02 on akiendelllinux.**

1. **The quoted premise is absent.** The question says the ticket reads "Move readers to ticket_file with no bus imports; ticket_log re-exports them. Inspector.py import path unchanged." No field of `tickets/f50ed64d6cdf-*.json`, serialised as JSON, contains "Inspector.py import path unchanged", and none contains "unchanged" at all; the only mention of the inspector is in `why`. The orchestrator session repeated the grep and found the same. The conflict is against a paraphrase the checker wrote, not against the ticket.
2. **The outline's clause already holds in the build.** In the build worktree `~/.akien/temp/fp-wt2` (cairn f03823f73 plus the seven sibling splits), `inspector.fire_path_unreachable({"component": "build_inspector"}, ...)` returns `[]`: the inspector's import closure reaches no commons_client. inspector.py imports nothing from ticket_log. Of the two modules on that path that did, skill_block.py is switched to ticket_file by cc1fdc59e5e1, and transitions.py is reached only through question._fold, which af66095efcff cuts off. The proof `cairn/devices/codemother/machines/build_inspector/proofs/test_the_inspector_reaches_no_fire_path.py` is red before the split and green after it.

The ticket and 9.4.15.4 agree, and the build is unchanged. The checker opening a question on a quote the ticket does not hold is filed as its own bug on codemother's outline_check.
