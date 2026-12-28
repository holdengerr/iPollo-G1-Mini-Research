# Original startup appeared before the host transferred an image

The November 29, 2026 Phase B capture came from the original system. It predates the cooling-only SD boot. The diagnostic UART receiver was armed before the logical reset pulse. The event times below share the target's monotonic clock and are relative to the host's logical release of reset.

| Elapsed | Recorded event |
|---:|---|
| 0 ms | Host requested the high logical state and read it back |
| 106 ms | Receiver collected the regulator family and DDR limit messages |
| 108 ms | Receiver collected the memory voltage setup message |
| 112 ms | Core voltage and DDR configuration messages appeared |
| 113 ms | The original startup text I2C Speed at 00 appeared |
| 220 ms | The first host scratch write failed with ENXIO |
| 221 ms | The worker exited with status 1 |

No loader or application segment transferred in this attempt. The original startup sequence could run before the host supplied any replacement code. These are host receive times subject to buffering. They cannot establish an enable edge, actual voltage, ASIC load, where the executable came from or the behavior of a later SD boot.

The private diagnostic receiver recognized the startup text in a local pseudo-terminal replay of the verified 332-byte capture. The 15-byte text begins at zero-based offset 317. A separate split-input check covered a read boundary. This is archived hardware evidence plus offline detection testing. No new reset was performed.

The marker followed the earlier configuration messages. Detection can flag conflicting startup for an observer, but it arrives too late to exclude earlier activity. Silence is inconclusive.
