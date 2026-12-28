# When a repeated controller word can hide a fault

## Physical evidence

The [SD observation](duplicate-response.md) returned the previous response at a different address. The [loader comparison](../../firmware/loader-tail-comparator.md) provides a useful boundary. In two earlier staged tests the same loader data address (0x1f000) tracked different expected words, d6682b17 and 0001f094, before release. Both tests had already transferred the image. Neither establishes RAM visibility before staging on the cooling-only SD boot.

## Host correction tested offline

In the project telemetry layout, phase and command count can both legitimately be 3. The old host read phase immediately before command count in both passes. A redirected test set the true command word to 0x80000003 (fault set) and returned the previous word at both command reads. The old host accepted count 3 as ready.

The revised second pass reads packed temperature, command count, then phase. A valid temperature carries the complemented decimal sensor word in its upper half. Its top bit is always set within the accepted range. Repeating that temperature at the command read therefore trips the command fault check. The same injection now fails closed. A genuine phase 3 and count 3 still pass. Both sequence brackets, session checks, and age limits remain intact. A successful sample still requires 14 reads. The injected fault stops at read 12.

This test covers immediate predecessor substitution at both command reads. An independently cached old command word could still pass. The physical SD result does not identify the cause of the duplication or show that a real command fault was hidden. No revised reader was deployed in this experiment.
