# open-26d8c3fdeaf4 — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn dde12e2d0

Q: 3213aed6b00c stages a new proof's first seal; 9.4.2.3.7.5 says every new red gets a ticket unless one is open.

1. Today a newly added proof is never run at commit: census() (reseal.py:299) rows come only from
   validations/*.json, so proofs_touching (:339) cannot return it. Its red is not seen at all, which is the
   "lost red" 9.4.2.3.7.5 forbids. The ticket makes that red seen and sealed.
2. The reds this produces are red-first proofs, and each one carries the open ticket that brought it: a proof
   enters a commit under a ticket whose PROVES key names it (0d98f7325181's and f5859eae9e08's at a92ca9d99,
   f64e95bfe on 11-24). That is the "unless one is already open for it" case of 9.4.2.3.7.5.
3. A sealed red stays red at component_color on every inspector pass (CLAUDE.md, Law 9 physics), so the seal
   does not hide it.
