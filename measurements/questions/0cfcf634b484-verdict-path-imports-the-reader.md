# 0cfcf634b484: a verdict path imports the reader module itself

This answers open-8722a49da09c (the outline check on 0cfcf634b484 against 9.4.15.4). It is CC's reading, measured; Akien has not ruled on it.

**Measured 2026-12-02 on akiendelllinux, cairn c7a83f7a3.** A static AST import BFS (`~/.akien/temp/fp-bfs.py`) parses each module and imports nothing:

- `cairn.tools.chain.verdict_contract -> cairn.tools.chain.chain -> cairn.devices.codemother.tools.commons_client`
- `cairn.tools.chain.chain -> cairn.devices.codemother.tools.commons_client`

The writer module chain.py keeps commons_client in its import closure, and that stays true after the split, because chain.py keeps the writes. A caller that keeps importing chain.py therefore still reaches commons_client:122 and the bus. "So callers do not change" holds for callers that may reach, which means callers outside the component. It cannot hold for a verdict path or a sieve.

**The ticket and the outline agree once the line is tightened.** At cairn, outline 9.4.15.4 now reads: "callers outside the component do not change; a verdict path or a sieve imports the reader module itself, because the writer's closure still reaches." verdict_contract.py importing BERTHS_ROOT from reader.py is that clause. The build is unchanged.
