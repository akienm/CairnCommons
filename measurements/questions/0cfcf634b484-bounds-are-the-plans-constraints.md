# 0cfcf634b484 — bounds.in / bounds.out are the plan's Constraints, not a fourth part

Answers open-ee25f557d1b8 (Q#190, outline check on 0cfcf634b484 against 9.3.5.1.2.1). CC's
reading of the outline's own words, not Akien's ruling.

- Outline 9.3.5.1.2.1, as it stands at cairn c7a83f7a3: "A plan is three parts. Constraints:
  the bounds, plus every how Akien is attached to, carried verbatim ... Then outcomes. Then
  resources." The bounds are named inside Constraints.
- The sorted door's shape for bounds is `{"in": [...], "out": [...]}` (skills/sorted SKILL
  shaped example, ticket e4f02a1ceef5): `in` holds every outcome's writes_to, `out` names
  what the build must not touch. 0cfcf634b484 carries exactly that shape.
- So "bounds.in and bounds.out listing files in and out of scope" is the Constraints part
  9.3.5.1.2.1 names, written in the field the cast door reads. Ticket and outline agree;
  nothing changes in the build.
