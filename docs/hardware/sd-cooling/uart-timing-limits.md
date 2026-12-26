# What the diagnostic UART can time

The archived receiver timestamped each successful Linux read after it returned, using CLOCK_MONOTONIC truncated to milliseconds. Its 100 ms poll timeout does not force a 100 ms sample period. Readable bytes can wake poll earlier. The timestamps include buffering and scheduling delays.

## Short prints before the startup banner

Five November 2026 captures contain runs of three-byte fields before the new startup messages. The November 29 series uses the first ten byte records with separately reviewed raw bytes. In the November 30 series each selected payload consists of two uppercase hexadecimal characters and a space.

| Capture | Intervals | First to last read, ms | Constant spacing possible with rounding alone |
|---|---:|---:|---|
| Phase B | 9 | 901 | No |
| Smoke v2 | 10 | 1001 | No |
| Smoke v3 | 10 | 1002 | Yes |
| Smoke v4 | 9 | 901 | No |
| Stock smoke | 10 | 1001 | No |

For each pair of reads separated by n intervals with timestamp difference d milliseconds, a perfectly periodic model requires a period strictly between (d - 1)/n and (d + 1)/n. Four runs have empty intersections even when fitted independently. This variation cannot be assigned to the oscillator, interrupt handling, foreground scheduling or Linux reception separately.

A plausible source is the original progress watchdog print. Timer0 decrements the countdown at 0x6dd8, and the foreground resets it from 1 to 101 before printing. Assuming one print per 100 services, no competing writes or gaps and negligible net endpoint latency difference, 48 intervals in 4.806 seconds give 998.75 services per second. A separate counter observation gave 998.73 to 998.89 services per second. Their agreement is conditional. Job handling can rewrite the countdown, and the short prints do not uniquely identify the source. This is a runtime observation, not a calibration of startup or an idle-time measurement.

## Startup timing

The four November 30 captures contain 97 reads occupying 74 distinct millisecond bins counted separately per run. The reads containing the ends of the core VOVL and VMAX labels were separated by 2, 3, 3 and 3 ms respectively in table order. The corresponding startup path also performs transactions and emits other output. Neither the actual wire-arrival times nor the time spent inside the two-tick wait can be recovered from these gaps.

The updated experimental receiver records three host timestamps per successful chunk. They bracket the successful poll and read calls. Earlier poll timeouts are excluded. The format helps distinguish long read calls from gaps between reads but cannot establish how long a byte waited in the UART or kernel queue. No receiver was deployed for this analysis.
