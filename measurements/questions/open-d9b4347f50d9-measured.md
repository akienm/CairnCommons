# Measurement for open-d9b4347f50d9 (2026-12-03, akiendelllinux)

Question: ticket d61908745347's how ("find why ... and fix it so that the proof reseals green", the tester's
red-cast template) set against outline 9.4.2.3.7.6, which asks code-or-tooth first and has a tooth
change carry its decision in the same act.

Read:
- d61908745347's how is the red-cast template's text (cairn/devices/tester/red_tickets.py:236-241), which
  paraphrases 9.4.2.3.7.6 (cairn/devices/cairn/requirements/09-codemother-device.md:217-223).
- The same template has drawn 9 outline-check questions on this line: 4 answered "the ticket
  stands" (open-1378d8f9f404, open-520438862467, open-fe55d1e984f3, open-52782daf0c0c) and 5 open
  (open-16886f27ab0e, open-9aee4b8039d8, open-baaa63b0e553, open-d9b4347f50d9, open-f2794ada12d0).
- 9.4.2.3.7.6 governs every red ticket whatever its wording: the builder asks code-or-tooth first,
  reads against the component's why, the tooth's why and CP1-CP6, and a tooth change records its
  decision in the build's act.

Answer: the ticket stands; 9.4.2.3.7.6 governs its build as written in the outline, and its builder
records code-or-tooth and why as a measured row on d61908745347 in the build's act. The conflict is the
template's paraphrase, not the ticket's intent: ticket 50cb1869ad65 (cast 2026-12-03) makes the
template quote 9.4.2.3.7.6 verbatim, with a proof that reds when the two drift, so later red casts
carry the outline's own words.
