# open-0d2c68c38eaa — measured 2026-11-24 by akienasus_cc_0 on akiendelllinux, cairn dde12e2d0

Q: does 1515f3b2ee29's ruling make a seal a judgement rather than a validation (9.4.2.3.3)?

1. A ruling never sets a verdict. reseal() (cairn/devices/tester/reseal.py:638) asks rung4_refusal(proof, ruling_id)
   first (:662); a refusal stops before anything runs. An admitted id only lets the proof RUN over bytes that moved
   under an open ladder; the seal then carries what the run measured, green or red (carry_ladder, :566, records the
   id beside the run's verdict as reseal_ruling).
2. The ticket changes only who carries the id: the hook passes CAIRN_RESEAL_RULING to the same `--ruling` the cli
   already takes (cli.py:585). A hand typing `bin/cairn test --reseal <proof> --ruling <id>` today gets exactly this
   (b563bf636e5d, 11-24: the seal is the run's green over the new bytes).
3. So the seal still holds while the code it measured is unchanged, as 9.4.2.3.3 reads.
