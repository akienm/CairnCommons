# open-811f7cc9658c — measured

**Question.** Ticket 1017c085f6a3 says "every proof touched under cairn/devices/inferenceproxy/proofs runs green twice
under bin/cairn test, its teeth unchanged". Outline 9.4.2.3.3 reads "Seals: one current validation per proof,
beside the proof. A seal holds while the code it measured is unchanged." The reader asked whether
adding SCANS to a proof file contradicts this.

**Answer: no conflict. The edit changes the proof, so its old seal stops holding. That is 9.4.2.3.3 working
as written. "Runs green twice" is the build's run that writes the one new current seal. It does not claim
the old seal survives the edit.**

## What was measured (2026-12-06)

- e7f08bb80800 has the same clause word for word ("every proof touched under
  cairn/machines/learning_block/proofs runs green twice under bin/cairn test, its teeth unchanged"). Its build
  commit aa0b837a3 added SCANS to test_a_trace_file_name_is_legal_on_every_box.py. The next commit,
  0a6c72084 "e7f08bb80800: proof sealed", wrote the new seal. The ticket crossed to PROVED at b56a6de0a. Old
  seal stale, new seal written, one current validation per proof: that is the 9.4.2.3.3 order.
- The same clause passed `cairn outlinecheck` with conflicts [] on e7f08bb80800, fd6e0bcecee4, 67e4fe740c19,
  6073b659113b (press_office), b845985caddb (ground_loop) and 8f4e9f16f3e4 (sleep_cycle), all 2026-12-06.
  open-f24dddca76fb (28763189eb28, cc) and this question are the only two runs that read it as a conflict.
  open-f24dddca76fb was answered the same way, from the same measurement.
- 76a5e369f7b6 made SCANS count in the seal fingerprint. So a SCANS edit stales the seal by construction,
  which is the outcome 9.4.2.3.3 asks for.

## Disposition

The ticket goes forward unchanged. No outline line changes.
