# fire_path: every verdict-path caller of question.py and ticket_log has a sibling

This answers open-f522b87f805c (af66095efcff) and open-65d88d818ac1 (f50ed64d6cdf). Both are outline checks against 9.4.15.4. It is CC's reading, measured; Akien has not ruled on it.

**Measured 2026-12-02 on akiendelllinux, cairn 8738480ac**, read-only. The walk used fire_path_unreachable's own graph and start (`import_sieve.import_graph` over the repo, from `_FIRE_PATH["start"]` = inspector.py). Scripts: `~/.akien/temp/fp-fpwalk.py` and `fp-fpwalk2.py`.

- The verdict path's closure is 82 modules. The modules in it that import question.py or ticket_log directly, each mapped to the sibling that switches it:

| On-path importer | Imports | Switched by |
|---|---|---|
| build_inspector/inspector.py | question.py | e9ccd629cead |
| rehearsal/rehearsal.py | question.py, ticket_log | 9f219f88d5a2 |
| skill_block/skill_block.py | ticket_log | cc1fdc59e5e1 |
| base/transitions.py | ticket_log | no sibling needed (see below) |

- transitions.py is on the path only through `inspector -> question.py -> base/cross.py -> base/transitions.py`, which is `question._fold`'s import of `base.cross`. af66095efcff moves `_fold` into records.py with a local slash fold and no `base.cross` import, so that route goes away.
- The second walk cuts the four writer modules (question.py, rehearsal.py, chain.py, ticket_log.py), because after the siblings build, the on-path callers import the readers instead. The closure drops to 46 modules, and transitions.py, cross.py and commons_client are all unreached. This model assumes each reader module (records.py, standing.py, reader.py, ticket_file.py) reaches none of them, and each sibling's proof tests exactly that.
- **Conclusion:** every verdict-path caller is covered, so no eighth sibling is needed. Each ticket's outcome 2, "so its callers are unchanged", promised more than holds. It is recast to name the callers off the path as unchanged and the callers on it as switched by their siblings. The tooth is unchanged, because the re-export still holds.
