# Serial activity near six low meter indications

A retrospective calculation on the incomplete M22 trace finds **fewer mining UART interrupts around the six low indications under a shared clock offset**. The direction becomes ambiguous with 250 ms of additional independent timing uncertainty. This narrows the next measurement to the ordering of work dispatch, status receipt and power changes. The evidence cannot identify ASIC pauses or justify changing work replacement.

The original run failed its health check with a 37-second-old temperature report and stopped before the meter's closing identity check. It remains excluded from clean scoring. No hardware action was repeated.

## Why the bounds changed

Keep the original six four-second windows centered on groups of readings below 80 W, including two overlapping windows, and the same 33 disjoint four-second reference windows. The 361 Linux polls recorded 307 interrupt increments. Each increment is bracketed from the start of the earlier poll through the end of the later one. Use the full 3.355-second alignment range from controller monotonic time and target uptime, with one offset for the trace and equal clock rates. No target wall-time assumption is needed.

Evaluate every offset where a bracket endpoint crosses a window boundary and each intervening open interval. For a lower count include only brackets contained in the window. For an upper count include every bracket overlapping it. For the reference mean, combine adjacent windows into four contiguous blocks and divide the total by 33. An increment straddling an internal boundary inside a block must count once somewhere in the block. Scoring each window separately loses that information.

| Calculation | Upper bound on low minus reference interrupts per four seconds |
|---|---:|
| Shared offset, reference windows scored separately | +0.727 |
| Shared offset, adjacent reference windows combined | −0.379 |
| Combined, expand each interrupt bracket by 100 ms on both sides | −0.379 |
| Combined, expand by 250 ms on both sides | +0.121 |
| Combined, expand by one second on both sides | +0.712 |

With no extra margin the low count is at most 33 across six windows (5.500 per window). Reference intervals contain at least 192 across 33 (5.818 per window). Those extreme counts occur at different offsets. At the offset yielding the least separation, the counts used for the upper difference are 33 and 194.

These are deterministic observation bounds, not confidence intervals. Removing one low episode at a time while retaining the same references loses separation in four of six cases. The comparison is sensitive to burst timing, overlapping windows and the small sample. The meter's conversion and publication lag is unknown. Interrupts combine directions and buffering. The next discriminating record needs timestamps for actual work changes and successful decoding, alongside the power trace. An aggregate IRQ counter alone cannot establish which operation occurred.
