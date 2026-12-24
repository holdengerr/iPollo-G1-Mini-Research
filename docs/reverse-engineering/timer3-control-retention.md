# A4-only custom control retention

Two bounded tests compared custom G22 execution after the existing A4 handoff. Neither sent CMD00 work or asserted ASIC RUN after A4. They therefore isolate the loss of custom execution evidence from the work/result loop.

| Candidate | Changed behavior after A4 | Host-readable result |
| --- | --- | --- |
| No-service dwell | Register-only delay and phase witnesses; no timer-3 service | Custom phase witness at +1, +4 and +8 s; original loader-CRC word `0x5f3eb671` at +12, +16 and +20 s |
| Timer-3 dwell v4 | Poll pending bit 8, perform stock-ordered pending/ACK and foreground notice work, write timer control 0→3, and toggle bit 11 of `0x4f000004`; rate-limit and require pending-low before another event | Advancing event witnesses through +24.0095 s, reporting phase 9 and 35 accepted events |

The v4 reads after A4 returned `0x4dd38101` at +1.0981 s, `0x4dd38502` at +4.0101 s, `0x4dd38b03` at +8.0113 s, `0x4dd39105` at +12.0122 s, `0x4dd39706` at +16.0071 s, `0x4dd39d08` at +20.0084 s and `0x4dd3a309` at +24.0095 s. These are successive firmware publications, so the custom path remained active and completed repeated service sequences across the earlier +12-second boundary. The frozen v4 image SHA-256 is `7a1e771f1a8eec61a79bf75f0dd23d962863990c572dc1e335c834547d17baba`; its application-code CRC is `0xd75ce2b5`.

The test supports a causal role for **the service sequence as a whole** in retaining custom execution. It does not tell us whether the crucial part is the timer ACK, notice handling, timer-control restart, GPIO-like bit toggle, or their timing. It does not independently observe a reset edge or identify a watchdog input. The original CRC reappearance is evidence of lost custom marker visibility and startup-like behavior, not a measured reset cause. The v4 program still used the earlier stock-compatible startup and A4 handoff. No custom pool share was submitted or accepted in these tests.

The uninformative intermediate v3 attempt loaded and accepted A4, but its wrapper did not trigger the scheduled witness collector because process-population snapshots changed. A single late CRC read cannot assess whether v3 serviced timer 3 across the boundary. V4 corrected the collection path and extended the active loop; the v3 result is not used as evidence for the comparison.

The original service sequence was reconstructed from the stock G-2.54 timer-3 IRQ and foreground paths. The pending flag and notice are software-visible, but the board-level endpoint of bit 11 at `0x4f000004` has not been traced. A future work/result run must retain the bounded service while proving work-to-proof attribution on a distinct challenge.

## What the seven V4 dwell samples can resolve

The archived A4 dwell returned event counts 1, 5, 11, 17, 23, 29 and 35 in phases 1, 2, 3, 5, 6, 8 and 9. Even a perfect GPIO toggle per service would give the same parity at all seven observations. The code also returns success if the notice reads back zero and skips the toggle. Neither the physical pad nor its waveform was observed.

The software gap requires at least 34 × 16,777,216 loop iterations from event 1 to event 35. Phase 9 ends at 9 × 67,108,864 iterations from loop entry. Thus mandatory spacing accounts for over 94.4% of the available iteration span between those events. This fraction concerns loop iterations only. It says nothing about ASIC utilization or time spent pending.

One possible schedule reproduces every count and phase at the recorded read returns. Assume phase one starts at A4, a uniform 680 ms per gap, the first service at 637.5 ms and negligible read delay. Each predicted last service falls within its observed phase, so no later phase marker would have replaced it. These assumptions illustrate ambiguity. The physical timer period and worst-case response remain unknown.

For a future authorized dwell, distinguish first pending observation from actual service while retaining the gap. Record whether pending arrived before the gap opened and whether the notice branch executed. Sparse GPIO levels alone cannot answer either question.

## Distinguishing dwell completion from slot replacement

The three archived A4 exchanges share a Linux boot ID. That establishes a common host timebase, with no corresponding MCU boot identifier. In V1 the read starting at +8.004119753 s saw phase 8. The read ending at +12.005843464 s saw the original loader CRC. V3 had no scheduled witnesses and only a late CRC at +102.348511507 s. V4 still showed service 35 at +24.009536 s. Each offset uses that run's A4 write return.

V1's linked instructions at 0x17f38 through 0x17f44 write 0x4dd0ffff and park indefinitely. Natural completion alone cannot explain the CRC. A reset, another writer or a changed read path remains possible.

Assuming coherent sampling within each read and one uninterrupted V1 sequence, phases 1 through 8 allowed at most eight full loops over at least 6.911648461 s. Each loop contains 2 × 67,108,864 decrement and branch instructions. Finishing before the CRC observation would require at least 24 more full loops in at most 4.001723711 s. That requires at least 804.95 million loop instructions/s, over 5.18 times the earlier upper average of 155.36 million/s. These are conditional bounds, not a clock measurement. Without a verified execution ceiling we cannot exclude a missed terminal followed by replacement.

Preserve the last valid marker and the first incompatible receipt separately. Stop counting at that boundary. A CRC observation cannot establish successful completion, reset cause or load removal.

## Unexpected status after a single work request

Two guarded single-work captures each contained an A4 reply, a sensor status at +0.73 s from A4 enqueue, then five extra status frames. The first extras occurred at +9.91 and +10.21 s. Subsequent intervals were 5.00–5.01 s. The latter first extra falls inside the guarded V3 RUN-to-CRC observation window. Neither stream contained a startup banner. These work runs are separate from the A4-only dwells, which lack continuous post-sender UART evidence.

Across seven asynchronous Timer3 captures, all 7,248 saved RX bytes reconcile to seven A4 replies, 124 status frames, 124 work acknowledgments and 28 proof frames. Every dispatch had one status followed by a matching generation acknowledgment. Of 117 acknowledgment-to-next-dispatch intervals, 99 lasted at least 15 seconds and 51 at least 25 seconds, with a maximum of 30.16 seconds. No extra status was recorded. Proof traffic can still occur. Final intervals to process exit are excluded because serial capture can end earlier.

Offline Cortex-A7 emulation fed the saved guarded bytes and original work payloads to the thermal-span receiver with a synthetic session, first-job envelope and the observed event times. The first extra status failed at byte 24 in both cases with no confirmed start or status age renewal. The legacy captures do not supply the modern start acknowledgment. This tests the pending-launch path only.

Use a repeated status without a matching start as a protocol failure. Do not wait for a second five-second interval, infer MCU reentry, or rely on this signal for shutdown. It first appeared well after six seconds from A4, and the actual fault onset is unknown.

## Host observation intervals across historical hardware variants

Eleven distinct archived hybrid runs contain 405 work attempts. These include seven asynchronous Timer3 runs, the 149-assignment hour, clock reassertion, continuation V9 and the truncated half-interval watchdog run. The copied recovery fixture is excluded. This is a timing comparison across variants, not a pooled throughput estimate.

For all 404 confirmed attempts the saved sensor reply and work acknowledgment were adjacent in the captured UART stream and logged in that order at identical host timestamps. The scripts used /proc/uptime with 10 ms steps and could parse both frames from one buffered read. The observed gap cannot resolve their physical separation. The archived sensor frame does not establish the age of the current native runtime's separate tagged thermal sample.

From the host's recorded dispatch to its work acknowledgment, the median was 120 ms and the observed range was 110–200 ms. There were 362 intervals at 110–140 ms and 42 at 170–200 ms. The cause of the two groups is unresolved. The unmatched attempt was generation 34 of the [half-interval watchdog run](watchdog-half-interval-timeout.md), with 3040 ms from dispatch to the host end record. It had no recognized status or acknowledgment and is excluded from the confirmed interval distribution.

The evidence favors measuring the selected thermal sample's age at both status and launch, including tied observations and pending launches. Subtracting the historical dispatch delay from the one-second freshness limit would assume a sample timestamp the captures do not contain.

## Can an occasional long Timer3 gap hide in the V7 captures?

The two physical V7 archives have 263 and 121 valid reads, respectively. A near-500 ms average does not exclude a long delay followed by faster service. The relevant question for commissioning is what the captured observations alone can exclude.

Assume uninterrupted count identity, ordered coherent reads, and that a visible count is replaced before the next count advances. A read of count c gives an upper bound on event c from the return time and a lower bound on event c+1 from the read start. Allowing publication and service to coincide, the reads enclose transitions from count 3 through 1080 in each run. No minimum spacing is imposed in the first two numeric columns.

| V7 run | Transitions bounded below 1 s | Transitions bounded below 6 s | Maximum upper bound with 500 ms minimum spacing |
|---|---:|---:|---:|
| Rescue | 117 / 1077 | 162 / 1077 | 852.340 ms |
| Late proof | 41 / 1077 | 83 / 1077 | 796.612 ms |

Only 245 of 2154 intervals have upper bounds below six seconds without the spacing assumption. The remainder are unresolved. The six-second comparison illustrates observation coverage only. It excludes detection and actuation costs. V7 counts during IDLE while suppressing event publication, so apparent gaps do not establish interruptions.

A narrower check uses only same-generation reads 220–280 ms apart whose counts differ by one. They bracket 124 and 50 publications. For a candidate minimum spacing P, event time minus count times P cannot decrease. At each transition take the tightest earlier lower bound and later upper bound on that residual. Their difference plus P bounds the individual gap. The calculation permits unequal intervals and propagates across unobserved counts.

| Run | Counts enclosed | Largest allowed gap at P = 500 ms | At P = 499.5 ms |
|---|---|---:|---:|
| Rescue | 163–1051 | 707.698 ms | 924.968 ms |
| Late proof | 42–1049 | 680.883 ms | 1021.956 ms |

The late-proof result crosses one second when the assumed minimum changes by only 0.5 ms. Neither the cooldown nor the two timer-control writes establish that minimum. A notice read can skip the control writes even when the count advances. Delayed publication or catch-up can further weaken these bounds.

For the next permitted measurement, retain the maximum elapsed interval across **all** phases using an independently characterized timebase, including idle periods and the final incomplete interval. A separate observer must cover a stalled MCU. A cumulative count alone cannot establish the longest gap or a shutdown deadline.
