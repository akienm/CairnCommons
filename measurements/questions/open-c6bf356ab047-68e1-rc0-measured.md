# open-c6bf356ab047 (68e133b509f8, outline 5.6.4.2): the tooth asserts rc 0; rc 1 reds it

Measured 2026-12-27 by cc (akiendelllinux_cc_0).

The outline check read the ticket as "the ticket accepts the Windows loop exiting with rc=1".
The ticket's words were: "hollow loops red: ignoring the flag (still running at 120 s), exiting 1
on the flag (rc=1), ignoring the fixture cadence (58.74 s)". Those are the MUTANTS the new tooth
reds, not an accepted behaviour.

What the proof says (livingroom's f9ef75e10, cairn/devices/cairn/machines/ground_loop/proofs/test_stop_is_prompt.py,
function `_windows_flag_stop`):

    ok("the flag stop was clean, exit code 0 (outline 5.6.4.2)",
       proc.returncode == 0, f"rc={proc.returncode}")

So on Windows the tooth requires COMMAND_EXIT to stop the loop with exit code 0 — 5.6.4.2 verbatim.
The orchestrator's "no loop change" (option D, 2026-12-24) is consistent with it: the live loop
already exits 0 on COMMAND_EXIT; the old tooth reded on Windows only because Popen.send_signal(SIGTERM)
there is TerminateProcess(handle, 1), a kill whose rc 1 is set by the OS, never by the loop.
Measured on akienlivingroom 2026-12-24 (f9ef75e10 body): green 3/3, 1.75 s vs a 6.5 s bound; a loop
that exits 1 on the flag reds (rc=1).

No conflict with 5.6.4.2; the ticket's measured line now states the rc 0 assertion explicitly.
