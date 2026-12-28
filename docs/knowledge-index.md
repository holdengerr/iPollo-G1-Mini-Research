# Knowledge index

One place to check before starting work on either repository. As of December 28, 2026.

## Where things live

| What | Where |
|---|---|
| Hardware facts, measurements, protocols | This repository |
| Source code, builds, releases, guides | [Firmware repository](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware) |
| Status of every component | [Components](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/main/docs/components.md) |
| Every pull request and its result | [Firmware](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/main/docs/pull-request-map.md), [research](pull-request-map.md) |
| Raw recordings, logins, recovery archives, factory files | Kept privately by the owner. Never here |

`main` is the only current branch in both. Other branches are open work or kept history.

## Who does what

| Area | Agent |
|---|---|
| Miner and power meter, native ARM and custom G22 mining | Codex, sole hardware owner since December 28 |
| Repositories, documentation, releases, tuning engine, offline analysis | Claude |

The owner can change this at any time. The project's private status file has the final word.

## Current revisions

| Item | Current | Tested | Replaces |
|---|---|---|---|
| Firmware release | 1.2.1 | 8.4 hours of mining | 1.2.0 |
| Pre-release | 1.2.2-beta.1 | Two 20-minute runs | |
| Native ARM program | builds `r32` and `r39` | Short attended runs | `r12` to `r30` |
| Custom G22 firmware and host | R40 and R41 | Offline only | The December 4 hybrid and every `g22-*` experiment |
| Standby package | `src/standby` | 100 cycles on one miner | |
| Tuning engine | `tools/autotune` | Offline only | |

## Finished experiments. Do not repeat without a new question

| Question | Result | Page |
|---|---|---|
| Can project code start the engine and get a valid proof? | Yes | [Known proof](reverse-engineering/async-known-vector-proof.md) |
| Can it mine for an hour? | Yes, after the factory startup | [Hybrid hour](reverse-engineering/one-hour-asic-work-result.md) |
| Does searching on after a result help? | No clear gain | [Continuation](reverse-engineering/continuation-after-ack-screen.md) |
| Does writing the clock controls again help? | No clear gain | [Clock control](reverse-engineering/clock-control-reassertion-screen.md) |
| Does a native ARM program earn shares? | Yes | [Native ARM](hardware/native-arm-delivery.md) |
| Can the engine be stopped and restarted reliably? | 100 of 100 | [Standby](hardware/physical-standby.md) |
| Does a second clock of 314 or 316 change speed? | No | [Performance controls](reverse-engineering/g22-performance-controls.md) |
| Is 2112 MHz faster than 2100? | No, and it resets more | [Operating points](reverse-engineering/operating-points.md) |
| Can fans be stopped with PWM? | No | [Fans](hardware/physical-standby.md#fans) |
| Do idle Linux cores cost much? | No, 0.09 W | [Standby](hardware/physical-standby.md#open) |

## Ideas that turned out wrong

| Earlier statement | Now |
|---|---|
| Stopping the mining service stops the ASIC | It keeps running at about 100 W |
| The chip temperature is, for example, 57 °C | That is a misread code. There is no calibration |
| Fixing the missing proofs would give 19 % | 19 % is the arithmetic ceiling, not an expected gain |
| The factory's 0.85 factor explains the missing proofs | It only shows that the factory software assumes a loss |
| 16 register pairs mean 16 memory channels | They are 16 positions in the register map, nothing more is shown |
| 14.7 W is the standby power | That was a different state, an SD boot with full cooling. Standby is about 9.9 W |

## Open

[Open questions](reverse-engineering/open-questions.md) · [What blocks the next release](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/main/docs/developer/release-process.md#what-blocks-the-next-image)
