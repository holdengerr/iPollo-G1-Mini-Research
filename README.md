# iPollo G1 Mini research

How the iPollo G1 Mini works: its boards, its G22 mining chip, its protocols, its power use, and what limits its speed.

[Overview](docs/overview.md) · [Confirmed findings](docs/reverse-engineering/confirmed-findings.md) · [Open questions](docs/reverse-engineering/open-questions.md) · [All pages](docs/README.md) · [Custom firmware](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware)

| Controller board | Hash board |
|---|---|
| <img src="assets/photos/host-board-front-small.jpg" alt="Black controller board with the Allwinner H3" width="380"> | <img src="assets/photos/hash-board-g22-front-small.jpg" alt="Green hash board with the large G22 package" width="260"> |

## What we know

- **The chip.** One G22 package holds a small RISC-V controller and a Cuckatoo32 engine. It finishes about 1.67 graphs a second. [Architecture](docs/reverse-engineering/asic-architecture.md)
- **It can be reprogrammed.** Project-written controller code has mined for an hour, after the factory startup. [Hybrid hour](docs/reverse-engineering/one-hour-asic-work-result.md)
- **It can be put to sleep.** About 102 W while mining falls to about 9.9 W in standby, and mining resumes without a reboot. 100 of 100 cycles worked. [Power](docs/hardware/physical-standby.md)
- **It hangs, and recovers.** About 1.5 times a minute, always at the same step. [Performance](docs/reverse-engineering/g22-performance-controls.md)
- **It loses proofs.** About one in six expected proofs never becomes a share, and only part of the cause is known. [Missing proofs](docs/reverse-engineering/graph-normalized-proof-yield.md)
- **A native ARM program has mined with it.** Short runs, with the installed G22 firmware. [Native ARM](docs/hardware/native-arm-delivery.md)

Almost all measurements come from **one miner**. Pages say what was measured, calculated or guessed. [Evidence words](docs/reverse-engineering/methodology.md#evidence-words)

**Not done yet:** continuous mining with only project-written code on both chips, and any proven gain over the installed setting.

## Find your way

| Subject | Start here |
|---|---|
| Boards, chips, connectors | [Controller board](docs/hardware/host-board.md), [hash board](docs/hardware/hash-board.md), [connectors](docs/hardware/connectors-and-headers.md), [parts](docs/hardware/bill-of-materials.md) |
| The G22 | [Package and memory](docs/hardware/asic-package-and-memory.md), [architecture](docs/reverse-engineering/asic-architecture.md), [register atlas](docs/reverse-engineering/asic-register-atlas.md) |
| Protocols | [Serial link](docs/protocols/uart-protocol.md), [frame types](docs/protocols/frame-types.md) |
| Power, fans, temperature | [Stopping, regulator, fans, standby](docs/hardware/physical-standby.md), [protection limits](docs/reverse-engineering/protection-boundaries.md) |
| Speed and efficiency | [Operating points](docs/reverse-engineering/operating-points.md), [performance controls](docs/reverse-engineering/g22-performance-controls.md) |
| Factory software | [Linux side](docs/firmware/stock-software-overview.md), [G22 controller](docs/firmware/mcu-firmware.md) |
| Is this already solved? | [Knowledge index](docs/knowledge-index.md) |

## Timeline

| Date (2026) | Event |
|---|---|
| June | Boards, parts and serial protocol documented |
| July | 19 clock runs with the graph counter |
| December 4 | Project code gets its first verified proof and first accepted share, then mines for an hour |
| December 26 | [Cooling-only SD boot](docs/hardware/attended-sd-boot.md) |
| December 27 | Computing stopped and resumed on command. Core voltage changed live. 100 standby cycles. Native ARM program earns shares. Size of the proof loss worked out |
| December 28 | Stop on lost supervision shown once |

## Contribute

Photos of other board revisions, captures and corrections are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Automated agents also read [AGENTS.md](AGENTS.md).

No license has been chosen for this repository yet.
