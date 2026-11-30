# open-173fc582ea64 — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn dde12e2d0

Q: 1e62c1529f4c restricts the machine walk to instance 0; 5.4.3.2 has no such limit and 2.3.4.2 says nothing in a
device's code differs by instance.

1. The outline stands. The restriction was copied from the class_word branch (bin/cairn.py, `instance == "0"`), which
   30366e99655a built for a device's class bin; a machine is class code under cairn/devices/<device>/machines/, the
   same for every instance.
2. Revised in the same act: the walk runs for every instance (how, D1), "machine walks for an instance other than 0"
   leaves bounds.out, and clause 5 asserts `cairn <device>.1 m go a` runs the machine script.
