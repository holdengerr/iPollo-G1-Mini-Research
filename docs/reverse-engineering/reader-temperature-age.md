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

## What the displayed temperature represents

The original G22 routine at `0x234c4` packs the last four decimal digits of its adjusted ADC result into four nibbles. The status path at `0x21316` sends this sensor 0 word high byte first in CMD03. It then samples sensor 1 through `0x23674` for the separate protection comparisons at `0x1951` and `0x1650`. A host status receipt cannot establish the sensor 1 reading or the physical effect of a trip.

Three retained June and August support snapshots held twelve sampled status frames each. All 36 had valid CRCs, chip zero and decimal nibbles. Their 30 distinct packed words ranged from `1567` to `1727` in hex. These are bounded diagnostic samples, not a continuous trace. For example, `ff5503001572398f` carries digits 1572. The legacy reader interprets the word as binary 5490 and displays 54.90 °C. All 36 displayed sample values matched binary division by 100. This agreement identifies the display calculation, not a calibration.

To check a saved eight-byte frame, require header `ff55`, compute CRC-CCITT with initial zero over bytes 2 through 5 (zero-based), and compare with the final big-endian pair. Separate the chip-zero A4 A4 control reply first. Check each remaining payload nibble against 9 before treating the word as packed decimal. The legacy scaling heuristic alone accepts every unsigned 16-bit input. In a two-position software example, zero at the second position can refresh the timestamp while the first position still supplies the displayed maximum. None of the 36 samples showed this failure. Keep the raw word, index, decode time and displayed value separate. Neither the units of the packed digits nor an independent physical temperature follow from this check.
