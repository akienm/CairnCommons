# open-2d8f18a6c515 — measured

**Question (Q#223).** Ticket bfbac037938b said "a cross-component read is declared, never fixed,
here", but outline 19.6 says a ticket's proofs measure only its own component.

**Answer: the outline stands. The read is fixed, not declared.** It moves into a proof owned by
cc, the device whose file it reads.

## Outline 19.6, as it stands

> RULE 1, ENCAPSULATION: every component talks to every other only through that component's
> public interface: a device's is the bus plus any client tool it publishes; a machine's or
> tool's is what its entry declares. Nothing outside a device reaches into its code, skills
> included. A ticket builds inside its own component, and its proofs measure only that
> component. WHY: it limits a change to the component that made it.

## What was measured (2026-12-05)

Three places in skills/restart's proofs read cc's probe,
`cairn/devices/cc/probes/a_restart_leaves_a_slate_behind_it.py`:

- `test_restart_proof_reaches_no_device.py` teeth 2 and 3 (e9c29538b7fb clauses 2 and 3) copy
  the probe's text into a scratch berth.
- Check (i) in `test_restart_selector.py` imports the probe through
  `cairn.tools.base.watchme_spec.armed_error`. The question did not name this read; it is the
  same read.
- No proof under `cairn/devices/cc/proofs` named the probe: grep found 0 files.

## Where the read moves

- **To cc.** d43799d274d0 adds `cairn/devices/cc/proofs/test_the_restart_probe_is_armed.py`.
  - Tooth 1: `armed_error` passes the real berth.
  - Tooth 2: `armed_error` refuses a copy whose `enough` is stripped, naming `enough`.
- **Out of skills/restart.** bfbac037938b is replanned.
  - Teeth 2 and 3 of `test_restart_proof_reaches_no_device.py` retire through `cairn codemother
    retire --tooth … --to cairn/devices/cc/proofs/test_the_restart_probe_is_armed.py`, so
    e9c29538b7fb's clauses 2 and 3 stand on that proof's seal.
  - `test_restart_selector.py` drops check (i).
  - The proof's SCANS names only skills/restart's own files.
  - It lands after d43799d274d0 is PROVED. The constraint "declared, never fixed" is gone from
    the ticket.
- Every edited proof and the new cc proof ran green in a scratch worktree under
  `bin/cairn test`. The d6b2 census over that tree read no red proof in skills/restart.
