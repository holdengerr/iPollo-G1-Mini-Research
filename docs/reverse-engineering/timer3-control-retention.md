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
