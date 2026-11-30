# Measurement for open-f6670117d396 (2026-11-24, akiendell, Windows)

Question: does ticket da96980e2db8's clause 2 stand as an empty hollow under outline 9.4.2.3.8?

Read: cairn/tools/orient/proofs/test_orient_takes_its_spawn_flags_from_the_helper.py. The "existing
proofs read the same before and after" sentence is the baseline diff of the OTHER four proofs, run
by hand; it is not a clause of this proof. The proof's own two teeth are:

  1. test_no_orient_site_spawns_without_the_helper - unhelped_sites(root, "cairn/tools/orient") is empty
  2. test_orient_still_imports_and_names_the_helper_keywords - orient.py's source contains
     "windowless_kwargs" and the module still imports

Measured before the edit (origin/main orient.py, proof written first): 0/2 green - both teeth red
(1: two unhelped spawn sites; 2: no "windowless_kwargs" in the source). After the edit: 2/2 green.
So neither tooth is empty without the build; the hollow is not empty and 9.4.2.3.8's approval
requirement is not engaged.

Answer: the ticket stands; the proof goes red without the build on both clauses.
