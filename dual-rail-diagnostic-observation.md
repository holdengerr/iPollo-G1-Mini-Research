# Stock DDR reports and host status on one boot

December 27, 2026, 01:36:00.087–01:36:38.687 UTC controller bracket. Original Lua service and matched 2100 MHz G22 profile. Passive observation only. The operator checked an 8192-byte overlap at each append with the same collector process. The opening 169072 bytes are history. They include six complete core reports at 1060 mV, 738 complete DDR reports and two incomplete DDR records.

| Target seconds since opening metadata | New bytes | New DDR reports in mV | Host status total | Host sensor age in seconds | Core cache age in seconds |
|---:|---:|---|---:|---:|---:|
| 0 | — | — | 580 | 8 | 24 |
| 8.17 | 464 | 1478, 1478 | 582 | 0 | 1 |
| 17.13 | 342 | 1478, 1480 | 583 | 4 | 10 |
| 26.96 | 375 | 1478, 1478 | 584 | 9 | 20 |
| 34.72 | 262 | 1478 | 585 | 7 | 28 |

Metadata times use target uptime at the start of each file check. Integer ages use target epoch minus the corresponding cached timestamp. The snapshots and file reads are sequential. Sensor age uses the last host status timestamp, without an ADC acquisition timestamp.

**The two voltage sources have different freshness.** In 1443 new bytes there were seven complete DDR prints and zero core prints. The separate core-labeled monitor cache timestamp advanced once with core still reporting 1060 mV. File modification time cannot refresh both readings. Track each source and rail separately. No independent voltage measurement, new bus transaction by the observer, enable test or proof of rail isolation.

**Every sampled interval advanced host status.** Seven prints and five status increments cannot establish two missing frames. Independent scheduling, buffering and interval boundaries prevent pairing. The earlier long interruption did not recur in this window. Host result frames rose from 212 to 215, accepts from 133 to 135, rejects stayed at two and the resynchronization counter rose from 298 to 300. These counters do not link individual results to accepts or establish difficulty-weighted performance.

The four indicated speeds spanned 2525–2675 RPM. The host displayed 57.28–57.85 °C under its legacy conversion. These are display values without independent calibration. The fan error counter stayed at one. Wall readings were 100.6–109.3 W before and 100.4–106.8 W after, insufficient for integrated energy or a change in efficiency.

## What the recovered firmware can distinguish

In the recovered foreground path, sensor 0 supplies the status payload. Sensor 1 then reuses the same scratch word for the local thermal decision. A scratch sample without execution context cannot identify the channel. The reconstructed high comparison is at or above packed 0x1951 and release is below 0x1650. These are encoded comparisons, not calibrated degrees.

The watchdog's over-temperature message occurs on the stalled-progress branch with protection already asserted. Its absence cannot exclude a thermal event. The flag suppresses this watchdog restart while the high-temperature path sets a rebuild request. This does not establish that all work starts are inhibited. Neither continued DDR reporting nor fan rotation verifies ASIC temperature or selective load shutdown.
