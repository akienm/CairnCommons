# cc1fdc59e5e1: skill_block imports the reader module itself

This answers open-c65ee63e56a3 (the outline check on cc1fdc59e5e1 against 9.4.15.4). It is CC's reading, measured; Akien has not ruled on it.

**Measured 2026-12-02 on akiendelllinux, cairn c7a83f7a3.** A static AST import BFS (`~/.akien/temp/fp-bfs.py`) parses each module and imports nothing:

- `cairn.machines.skill_block.skill_block -> cairn.tools.base.ticket_log -> cairn.devices.codemother.tools.commons_client`
- `cairn.tools.base.ticket_log -> cairn.devices.codemother.tools.commons_client`

skill_block.py:498 imports field_value from ticket_log, the writer module, and ticket_log keeps commons_client in its closure because it keeps the writes. A re-export through ticket_log would leave skill_block reaching the bus. "So callers do not change" holds for callers outside the component, not for a verdict path or a sieve.

**The ticket and the outline agree once the line is tightened.** At cairn, outline 9.4.15.4 now reads: "callers outside the component do not change; a verdict path or a sieve imports the reader module itself, because the writer's closure still reaches." skill_block importing field_value from ticket_file is that clause. The build is unchanged.
