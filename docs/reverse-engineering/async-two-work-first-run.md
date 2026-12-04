# First asynchronous two-work run

The first physical pairing of a timer-serviced custom G22 application and project-owned Stratum/UART host accepted two different live pool work challenges in one run. The candidate remains dependent on the earlier stock-compatible startup and A4 handoff.

| Event | Saved observation |
| --- | --- |
| First work | Height 4135042, difficulty 1; exact 260-byte CRC-valid CMD00. The MCU returned raw sensor CMD03 and positive CMD01 about 0.12 seconds after dispatch. |
| Replacement | Height 4135043 with a different 238-byte prepow, dispatched 5.70 seconds after first work. A second raw CMD03 and positive CMD01 followed about 0.20 seconds later. |
| Runtime | Independently read timer-event words showed RUNNING generation 1 counts 2 and 8, then RUNNING generation 2 counts 16, 24, 40 and 60 through the +30-second sample. |
| Limit | The terminal word was `0x4dd4fffd`, the candidate's intentional 64-event timer cap. Its event cadence suggests it reached the cap around +32 seconds; that timing is an inference from discrete reads. |
| Result | The raw UART capture contained exactly the A4 reply and two CMD03/CMD01 pairs. No CMD04 proof, CMD05 ACK, pool submission or pool response was observed. |

The frozen MCU application SHA-256 is `32fee68cbc9968bb3ecde9c42063e8a1d56074b6da869062bcdee0e31e30b4e8`; the host Lua SHA-256 is `7eb5380fcc3ea55b8c0b7d6ee880d72e15a2d679d91a6c13d4a0532d06c54ef8`. Both work frames matched the known stock difficulty-1 CMD00 layout: node 0, 238-byte pool prepow, lane-2 seed transform and trailing eight-byte value 1. The source publishes CMD01 only after its work staging and ASIC RUN store return. That supports two accepted custom launch paths. A positive CMD01 is not a proof, and no independent ASIC bus-cycle trace was captured.

The host window was 40 seconds, but the timer cap likely parked the MCU before it ended. The first work was replaced after about 5.70 seconds, leaving the second challenge a shorter uninterrupted interval than the nominal host window. The absence of a proof cannot distinguish ordinary no-result work from a stalled ASIC, a mismatch in an unobserved state, or another execution issue. The saved RUNNING timer markers do not report ASIC READY or progress. A longer bounded run with sparse reads of the already used progress word `0x41000030` can test whether its value changes during READY-low operation; a changing value would not by itself establish what it counts.

After the experiment, original mining was restored on the same host boot. Two authenticated stock-health observations 49.11 seconds apart showed jobs 8→10, result ACKs 4→8 and pool-accepted shares 4→7, with the original MCU CRC quartet and one stock UART owner. These accepted shares belong to **restored stock mining**, not the custom test.
