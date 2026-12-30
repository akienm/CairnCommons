# open-8b0bad35ac41, open-39bca136ae62, open-9a08d8716409 — measured

**Questions.** The outline check on 2a208067d036 (2026-12-29, outline_checks/2a208067d036-20261230T010802.json) opened three conflicts: 9.4.2.3.7.5, 9.4.2.3.7.6 and 9.4.8.1.4. Each one opens "Ticket <other id> says '...'" and quotes another ticket, never 2a208067d036.

**Answer: misbound, so nothing for 2a208067d036 to answer.** Its ticket carries none of the quoted phrases. Its plan covers test_artifact_door.py running every tooth to the end on Windows, the two hook teeth on Windows, and posix results unchanged. It says nothing about resealing, writes_to widening, or the Windows python as a sealing instrument.

| question | names ticket | quoted phrase | in 2a208067d036? | in the named ticket? |
|---|---|---|---|---|
| open-8b0bad35ac41 | 198c8d4a4c85 | "the proof reseals green" | 0 | not verbatim (paraphrase of its red-proof template; the phrase is verbatim in other red-proof tickets, e.g. 0179eb1e4d36) |
| open-39bca136ae62 | ee1de970bf83 | "a code fix widens writes_to" | 0 | yes, verbatim |
| open-9a08d8716409 | 8f2d0095bb43 | "the instrument it seals is the Windows python" | 0 | not verbatim (paraphrase; ticket title "a windows host proof gets a verdict path") |

## Measured (2026-12-29, CairnCommons at the time of the check)

    f=tickets/2a208067d036-*.json (not .state/.log)
    grep -c "reseals green" $f                                   -> 0
    grep -c "widens writes_to" $f                                -> 0
    grep -c "the instrument it seals is the Windows python" $f   -> 0
    grep -l -F "a code fix widens writes_to" tickets/ee1de970bf83*.json -> the ticket file
    grep -l -F "the proof reseals green" tickets/198c8d4a4c85*.json     -> none
    grep -c -F "the instrument it seals" tickets/8f2d0095bb43*.json     -> 0
