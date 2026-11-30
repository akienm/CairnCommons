# open-6d493bcba02a — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn dde12e2d0

Q: 1e62c1529f4c exits 127 at a machine level where 5.4.3.2 says "Neither? It is a bus verb: send it to this level".

1. The outline stands; the 127 was wrong. The three lines agree once read together: 5.4.3.2 sends a miss to "this
   level over the bus"; 5.5.3.10 addresses a message to a device instance; 2.3.2.1 puts a device's other processes
   (its machines) inside its boundary. So a machine level's bus is its device's, and the words go to the device
   with the machine words kept first.
2. bin/cairn.py `_bus(bus_name, args)` (:152) already hands [bus_name, *args] to the bus mouth; today a machine word
   reaches it exactly so (no walk exists). The ticket is revised in the same act: clause 3 now asserts the words reach
   the bus mouth as ['<device>', 'm', 'nope', 'x'] and no machine script runs.
