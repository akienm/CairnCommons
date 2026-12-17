# Measured answers for ticket aafeb3a4fafa's outline check (2026-12-16, akiendelllinux)

## open-8ebc845c0ec7 (5.4.3.3.1) and open-6218fe29f065 (10.3.9.2): the ticket stands

- `cairn/devices/cc/0/bin/` IS cc's class bin. It sits in class-space under `cairn/devices/cc/`, so it is where 10.3.9.2 puts CC's scripts. `git ls-files -s cairn/devices/cc/0/bin` lists brief, cc, restart and reviewed, each 100755.
- `cairn/devices/cc/bin` does not exist (`ls`: No such file or directory).
- bin/cairn.py `_wire_addressed_instance` reads `CLASS_ROOT/<device>/0/bin` first and falls back to `CLASS_ROOT/<device>/bin`.
- Instance-space `~/.cairn/devices/cc/0/bin` is a symlink to `~/dev/src/cairn/cairn/devices/cc/0/bin` (`ls -l`, Aug 31). That is 5.4.3.3.1's "instance bins are links to their class bin": a regular 100755 file landed in the class bin is reachable the moment it lands.
- Over a scratch CAIRN_INSTANCE_ROOT, the floor linked each class-bin script one by one into the instance bin.
- So a regular file with mode 100755 in the class bin, and a link in instance-space, coexist by design.

## open-daa703caf345 (10.5 VERBS: none yet): the ticket stands

- The outline separates VERBS (10.5, bus verbs) from COMMANDS (10.6, e.g. `cairn cc -> pending mail count`).
- `cairn cc read` is a command: a bin script run in-process. It is not a bus verb, and bin/cairn.py runs it without reaching the bus resolver.
- 10.5 is unchanged by this ticket.
- Residue for the outline's owner: 10.6 does not yet list `cairn cc brief`, `cairn cc reviewed` or `cairn cc read`, which stand in the class bin.
