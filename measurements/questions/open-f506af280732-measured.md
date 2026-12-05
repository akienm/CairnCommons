# open-f506af280732 — measured

**Question (Q#222).** Ticket 4b537fca8c64 said "a cross-component read is declared, never fixed,
here", but outline 19.6 says a ticket's proofs measure only its own component.

**Answer: the outline stands. The read is fixed, not declared.** It moves into a proof owned by
the component whose file it reads.

## Outline 19.6, as it stands

> RULE 1, ENCAPSULATION: every component talks to every other only through that component's
> public interface: a device's is the bus plus any client tool it publishes; a machine's or
> tool's is what its entry declares. Nothing outside a device reaches into its code, skills
> included. A ticket builds inside its own component, and its proofs measure only that
> component. WHY: it limits a change to the component that made it.

## What was measured (2026-12-05)

- `skills/challenge/proofs/test_challenge_wiring.py` reads `skills/intent/SKILL.md` (`INTENT_MD`).
  Its drift tooth asserts that each challenge answer key is named there. The d6b2 backfill
  would only have declared that read in SCANS.
- `skills/intent/door.py` line 62 names the five `_CHALLENGE_FIELDS`. Each appears once as
  `**key**` in `skills/intent/SKILL.md`. Both files belong to skills/intent.

## Where the read moves

- **To skills/intent.** `skills/intent/proofs/test_intent_skill.py` gains the tooth
  `test_the_five_challenge_keys_are_named_where_the_packet_is_filled`. It loads the door's own
  key set by path and finds each key in SKILL.md. The tooth is outcome 3 of e19de769db1b, the
  skills/intent SCANS backfill.
- **Out of skills/challenge.** 4b537fca8c64 is replanned. `test_challenge_wiring.py` drops
  `INTENT_MD` and its assertion, and its SCANS names only `skills/challenge/SKILL.md`. It lands
  after e19de769db1b is PROVED, so the check is never left with no proof holding it. The
  constraint "declared, never fixed" is gone from the ticket.
- Both edited proofs ran green in a scratch worktree under `bin/cairn test`. The d6b2 census
  over that tree read no red proof in skills/intent or skills/challenge.
