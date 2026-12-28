# Open questions

Each question says what would answer it. Answered questions are at the end.

## Most useful next

| Question | What would answer it | Hardware needed |
|---|---|---|
| Can project-written code on both chips mine continuously? | Clear the three conditions of the [R40/R41 source](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/tree/main/experimental/custom-g22-r41), then an attended run | Yes |
| Does the G22 miss the same proofs every time? | Send work again whose missed proofs are known. 80 such graphs are recorded. [Why it matters](graph-normalized-proof-yield.md) | Yes |
| Does a lower second clock save power at equal speed? | 315 against 300, in the [recommended order](operating-points.md#recommended-tests) | Yes |
| Is 1848 MHz more efficient? | Wall power below 94.8 W at equal voltages | Yes |
| Does the G22 controller keep running without the core voltage? | The [attended output test](../hardware/regulator-shutdown-proposal.md) | Yes, and it may need a power cycle |
| Does the corrected watchdog raise the working time of custom firmware? | Part of the first question | Yes |

## Chip and board

- How many engines, memory dies and memory channels are in the package, and how large is the graph memory?
- What are the 16 paired A/B register positions physically? No documented field reads back a state for each position.
- Which circuits do the clock groups at `0x400001xx` feed? The third group at 315 is a candidate for the compute clock, not proven.
- What does step 13 of the work cycle do, and why does it hang?
- What is the conversion from sensor code to degrees, and where are the two sensors?
- Which parts make up the last 9.9 W in standby?
- Would imaging a spare package show separate dies? Even then it would not say which position is which.
- Which connectors are used in other revisions, and which hardware differences are real G1 Mini variants?

## Firmware and protocol

- What do the remaining fields of the result frame mean?
- Does the READY bit hold a stable result until it is cleared?
- Does the controller treat every NACK the same way?
- Which step of the factory Timer 3 service keeps a custom application running, and what does bit 11 of `0x4f000004` do? [What is known](timer3-control-retention.md)
- Do more algorithm codes exist?

## Protection

- Can anything stop the engine if Linux hangs?
- Do the guard's fan, hung-miner and temperature stops work on the miner? They have not been triggered.

## Answered

| Earlier question | Answer |
|---|---|
| Can software stop the ASIC? | Yes, and bring it back without a reboot. [Stopping compute](../hardware/physical-standby.md) |
| Can the regulator be controlled? | Yes, the core voltage. [Regulator](../hardware/physical-standby.md#regulator) |
| Which PWM drives which fan? | Same number. [Fans](../hardware/physical-standby.md#fans) |
| Can the G22 run other firmware? | Yes. [First runs](async-two-work-first-run.md) |
| Can custom code find a proof for a new job? | Yes, and the pool accepted it. [First share](first-custom-pool-accepted-share.md) |
| Has a native ARM program earned shares? | Yes. [Native ARM](../hardware/native-arm-delivery.md) |
| What do the rate registers mean? | Total graphs, and graphs in 120 seconds. [Counters](g22-performance-controls.md#2-graph-counter-as-the-score) |
| What is the number near the end of a result frame? | Graphs finished in the last 120 seconds |
| What does `0x41000030` report? | A step within one graph |
| Does the chip lose more proofs at 1848 MHz? | Not shown. Two tests on new graphs failed. [Larger check](graph-normalized-proof-yield.md#update-december-28-2026-a-larger-check) |
