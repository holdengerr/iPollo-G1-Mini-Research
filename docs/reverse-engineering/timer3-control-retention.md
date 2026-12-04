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
