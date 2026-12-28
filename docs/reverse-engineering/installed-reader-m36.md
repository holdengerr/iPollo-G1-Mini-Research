# Installed reader after the December 23 telemetry gap

Two passive endpoints on the same boot, with unchanged process birth records and installed reader pins, bracket 17,113 reader seconds. The later observation ended at 17:30:51 UTC on December 23, 2026. The last sensor report was eight seconds old and the fan decision 23 seconds old. The miner reported 57.60 °C, 50% duty request, 2575/2575/2550/2525 RPM, 2100 MHz DDR, 1060 mV core, one mining UART holder and no active fault. Neither endpoint measures continuous cooling or actual DDR voltage.

| Counter change | Value |
|---|---:|
| Work writes / status frames | 727 / 2213 |
| Decoded result frames / good result replies | 684 / 684 |
| Reader-classified duplicate frames | 131 |
| Bad result replies / resynchronizations with a bad reply | 1242 / 1112 |
| Result resynchronizations / silent tail drops | 1129 / 17 |
| Embedded tails / recovered frames | 24 / 0 |
| Discarded bytes / drain bytes | 209994 / 0 |
| Accepted difficulty / rejects / stale suppressions | 551 / 1 / 1 |
| Difficulty changes / reconnects | 0 / 0 |

Within this interval 684 − 131 = 551 + 1 + 1. That balance is for decoded frames only. The 553 nonduplicate frames give 1.939 per minute. The 209,994 discarded bytes equal 1129 times 186, consistent with fixed discard accounting. They cannot establish the number of valid embedded results, missing ASIC proofs or MCU receipt of replies. No synchronized energy endpoints are available.

At difficulty one the observed rate was **1.932 accepted difficulty per minute**. Relative to the two historical beta.1 hours (249 in 7211.59 seconds), the ratio was 0.933 with a conditional 95% interval of 0.801–1.087 under independent constant-rate Poisson sampling. The windows were not matched. The 20%, 50% and 100% targets would have required 159, 336 and 631 additional difficulty units over this duration. No efficiency comparison follows.

## How the physical Lua comparisons differ

At 2100 MHz the December 13 beta.1 control saw 130 resynchronizations and 123 accepts in 3611.34 s. A temporary host reader combining unbuffered I/O and frame-boundary reads saw zero and 111 in 3616.83 s. Adding a 5 ms delay before good replies saw zero and 147 in 3601.46 s. Versus the one-hour control the rate ratios were 0.901 (0.691–1.174) and 1.198 (0.937–1.535). These are sequential observations. The tests do not isolate buffering or show a sustained gain.

The [reader investigation](installed-reader-timing.md) reproduced buffered read-ahead loss locally. A comparison isolating buffering must hold read size, ACK scheduling, job policy and cooling implementation constant. The present interval observes the installed reader only.
