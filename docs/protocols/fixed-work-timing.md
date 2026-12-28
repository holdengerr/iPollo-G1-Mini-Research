# Can a fixed assignment measure G1 Mini execution speed?

**One assignment is worth testing for repeatability.** The available measurements establish two closely spaced end-to-end latencies across different applications. They do not identify a faster clock or a change in ASIC work rate.

## December 21, 2026 archive analysis

Compare the full 260-byte assignment frames, including seed, range and trailer. Exclude the designated recovery fixture and verify frame CRCs. Among 413 saved assignment frames from physical attempts, 409 byte patterns were distinct. One pattern occurred five times. The five attempts shared a boot, a displayed DDR setting of 2100 MHz and the same loader and application-data CRCs. There were four application-code CRCs. The nominal profile specified 1480 mV Vddr and 1060 mV core. The archive lacks simultaneous independent rail and clock measurements for these attempts.

| Attempt | Evidence available |
| --- | --- |
| D manual | Timeout without confirmed RUN. Execution start is unknown. |
| D postwork | Complete result with the original A4 initialization. |
| E v2 | Complete result with the project A4 initialization. |
| Async v3 control 1 | Work accepted, then capture interrupted. A later witness showed an acknowledgment pending. |
| Async v3 control 2 | Complete result before acknowledgment. The interval from the host work write and flush to the host ACK write and flush measured 700 ms on a coarse clock. |

The three complete results had matching returned nonce and edge bytes. The only same-application pair was the two async controls, with one incomplete capture. It supplies no estimate of same-build dispersion. Neither incomplete attempt establishes a search that produced no result.

## What the timestamps measure

Take zero immediately before the host work write. The post-RUN reader independently sampled the work witness once. Its retirement preceded the first result read by over 577 ms in both cases. Times below are in milliseconds. The digits reflect recorded timestamps. They do not describe instrument accuracy.

| Attempt | Upper bound on elapsed time to RUN | Reader retired | First result read | Complete result read |
| --- | ---: | ---: | ---: | ---: |
| D postwork | 52.311250 | 52.642541 | 630.536583 | 630.836417 |
| E v2 | 51.962042 | 52.222542 | 630.501959 | 630.823292 |

The pre-write to complete-read difference was âˆ’0.013125 ms for E minus D. Subtract the upper bound on RUN time from each final read for a lower bound on RUN-to-host latency. For an upper bound, use the full pre-write interval. This gives 578.525167 to 630.836417 ms for D and 578.861250 to 630.823292 ms for E. The corresponding difference could lie anywhere from **âˆ’51.975167 to +52.298125 ms**. These are ordering bounds. They do not estimate sampling variability or separate execution from firmware and transport delays.

## Reproduction and next experiment

The original captures remain private. The table permits independent reproduction of the arithmetic. To repeat the experiment on an owned unit, use an isolated fixed workload without pool submission. Establish the same build, starting state, cooling and verified telemetry on each attempt. Verify the previous queue and result latch are clear. Keep the exact assignment bytes constant. Record the following observations on a common monotonic time base.

1. Bracket the host write with pre-write and return timestamps.
2. Capture a launch witness and the first positive READY after a verified low where available. Count copies separately from polls.
3. Timestamp the read batches containing the first and last bytes of each result. Check complete framing, CRC and work binding. Compare returned nonce and edges independently of varying telemetry.
4. Preserve all starts, timeouts, incomplete captures and unexpected results. Check for contamination from a previous attempt. Withhold measurements lacking a clean boundary.

First measure dispersion without changing any setting. Then compare one setting at a time in balanced, randomized pairs. Even a reproducible latency improvement on this assignment would need separate confirmation on distinct jobs using difficulty-weighted pool acceptance over elapsed time.
