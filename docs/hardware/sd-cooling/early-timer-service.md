# When timer progress first becomes observable in the original startup

The November 29 Phase B capture supports Timer0 progress during original application startup before the outer clock settings were applied. This narrows the timing question to a specific startup interval. It does not establish a working timer at power-on or in the SD environment.

## Archived observations

The receiver was armed before the logical reset pulse. Times below are host monotonic collection times relative to the recorded logical release. The host had not transferred a new image. The later scratch transaction failed.

| Observation | Byte offset | Relative time |
|---|---:|---:|
| Intersil family message | 32 | 106 ms |
| Memory voltage message | 131 | 108 ms |
| Core voltage message | 239 | 112 ms |
| DDR clock message | 266 | 112 ms |
| Startup speed message | 315 | 113 ms |

The saved marker index and 22-chunk receiver journal agree on these collection times. The 4 ms difference between the voltage messages includes other operations and receiver latency. It cannot be used as a two-tick duration. Printed settings do not establish actual rail voltages.

## Instruction evidence

In both the archived Mini G2.54 binary and its 2100 MHz derivative the application calls timer initialization at loaded PC 0x103d2, enters supply setup through 0x10416 and calls outer clock setup at 0x1041a. The original timer setup clears the software counter at 0x3de4 and the interrupt handler increments it.

On the Intersil path, normal flow from 0x114f4 to the print call at 0x11930 requires passing 0x117b4. That instruction calls 0x107b4 with argument two. The routine latches a target two counts above the current word and compares subsequent reads against that target. One apparent bypass in a conservative control-flow graph is infeasible. At 0x1187a the code loads one immediately before branching if the register is greater than zero. No other direct branch inside the checked body targets that branch.

The core message alone is ambiguous because other paths print similar text. The inference assumes a single invocation consistent with the ordered family and setup messages, normal call returns and intact counter storage. The unsigned comparison can exit early at wrap. The archive does not independently identify the exact running binary.

## What changed on SD

A sorted comparison of the retained factory and experimental board device trees found five changes involving software fan control, fixed cooling, SPI, flash and a partition label. No clock or reset property changed. Both describe reset1 as an active-high logical LED on PD3 with default on. No dedicated G22 clock output was identified. Bootloader behavior, external oscillators and electrical reset history remain unknown.

The original application enables timers before the observed wait. The guarded custom application parks before that enable sequence. The loader's earlier scalar value of 200 alone therefore cannot justify treating the timer as live. A measurement after timer enable and before outer clock setup would distinguish early timer progress from subsequent configuration effects. That measurement would still need an independent elapsed-time reference and evidence of missed services.
