# Fresh decisions can coexist with old UART temperatures

Two December 23 observations of the installed pre-beta Lua reader failed the same freshness check for different reasons. Neither reached its measurement loop.

| UTC | Temperature age at stats publication | Decision age at publication | Temperature age at inspection | Decision age at inspection |
|---|---:|---:|---:|---:|
| [18:09](reader-decision-age.md) | 3 s | 30 s | 7 s | 34 s |
| 18:28 | 33 s | 4 s | 40 s | 11 s |

These are whole target seconds. In both observations the stale field exceeded 29 seconds **already at statistics publication**. Reading that publication faster would not have fixed either case.

The later decision timestamp followed the latest reported UART temperature by 29 seconds. The installed reader can reuse a UART sample through age 30 s. This is consistent with a decision near expiry. It does not prove which input was used, whether a PWM write occurred, or when the next valid temperature arrived. The displayed 57.68 °C was historical. The four channels reported 2550, 2575, 2525 and 2500 RPM, with a cached 50% request. Core telemetry reported 1060 mV at 2100 MHz DDR.

Between the snapshots, in 1,094 reader seconds, counters advanced by 155 status frames with zero additional status CRC errors, 45 work writes, 40 decoded results, seven duplicates, 40 good replies, 47 bad replies, 40 resynchronizations, 7,440 discarded bytes and 33 difficulty-one accepts. Rejects, stale suppressions and reconnects did not advance. A mean of roughly one status per seven seconds provides no upper bound on individual gaps. No matched performance or energy comparison was made.

For handoff, carry the acquisition deadline separately from the decision deadline and the publication time. Verify a subsequent acquisition before extending coverage. No full process-table scan timing was obtained in the later attempt.
