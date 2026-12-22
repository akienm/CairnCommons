# Measurement: Akien's test regime, 2026-12-21 (his words, verbatim)

Source: the orchestrator's Claude Code session on akiendelllinux (akiendelllinux_cc_orchestrator), transcript
`~/.claude/projects/-home-akien-dev-src-cairn/2d941424-93e7-4991-82ea-fe6fb6f2eae4.jsonl`, user turns by timestamp (UTC).
Copied verbatim by the orchestrator, 2026-12-22. Spelling is his.

**2026-12-21T20:15:45Z** (on Q#336): "we said no refusals, we'd do queuing, and anything over an hour we need to talk about. the point behind daily runs is not to produce seals, it's to do an integration test. to make sure the tests of changed files and implemented intentions hadn't missed anything."

**2026-12-21T20:18:03Z**: "and we said no more hourly runs if my memory is correct"

**2026-12-21T20:59:12Z**: "let me restate the intention: When we change code, we run that code's tests. and it's intention's tests. but not evertyhing else that code depends on, because it's already been tested. why: that's the benefit of encapsulation. we CAN run an hourly test set that excercises the broader important application paths. but that test set, IF it exists, must complete in under an hour. So it's not an exhanustive test set. We can also have a weekly test set that runs longer end to end tests. you'll notice there is no comprehensive test set. why? because cairn is a lab, not a product intended for release. [...] It does not have to have the kind of stablity that say our own weather app must have."

**2026-12-21T21:07:32Z**: "i don't know of any paths that i'm currently worred about to add aditional testing to. a daily 'cleanup, system update and reboot if needed, health check (issues a Trouble Ticket on failure)' as part of the sleep cycle for a device is not unreasonable, but it's almost more 'montoring' rather than testing. [...] so in all honestly: hourly, daily or weekly testing is up to you given the parameters i've described. now, do YOU think we need them [...] or do we just add them back if their absence shows up as a need?"

**2026-12-21T21:14:04Z**: "i'd say anything that that has to do with hourly, we just close. but it's up to you."

CC's answer to the question he left with CC: a change runs its own proofs and its intention's proofs and trusts the rest. There are no scheduled test tiers until a missed break shows the need (n>=3), and the nightly becomes a health check. **2026-12-21T21:16:36Z**, Akien: "LGTM"

## The measurement that confirmed it
The 23:00 daily on 2026-12-21 ran ONCE as a measurement, from 23:00 to 05:24 MST: 1162 proofs, 1152 green, 9 red, 1 owed, and zero real misses. Of the 9: 6 are Windows host-bound UNRAN on Linux (their standing seals untouched), 2 are inferenceproxy reds already known (607be82223f4 / a9c0383eaee0), and 1 was an artifact of running inside the tier (sealed red at 299d39f02, green standalone, resealed b8570c677). Read from ~/.cairn/logs/tester/0/*.run_proof.json for 2026-12-22T06:00Z onward.
