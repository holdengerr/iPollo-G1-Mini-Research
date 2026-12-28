# iPollo G1 Mini Research

Research, documentation, and reverse-engineering notes for the stock iPollo G1 Mini device.

## Scope

This repository documents:

- the physical device and PCB hardware
- stock firmware, boot flow, and software layout
- observed UART protocol behavior between the host board and the mining hardware
- reverse-engineered findings from captures, firmware inspection, and board photos

This repository does not publish custom miners, live patches, tuning images, or release engineering for replacement software. Controlled custom-firmware results are cited only when they establish stock hardware behavior.

## Current high-confidence findings

- The controller board uses an **Allwinner H3** SoC.
- The controller board appears to use **256 MB DDR3** through a single SK hynix x16 DRAM device.
- The board boots from **16 MB SPI NOR** flash.
- The mining path uses a **4,000,000 baud 8N1 UART** between the host board and the mining side.
- The stock software stack is OpenWrt-based and integrates `cgminer` with an external MCU firmware path.
- PMBus-like regulator control and telemetry behavior is present in the MCU firmware.
- The mining-side MCU exposes a global ASIC work/RUN/READY/result interface and 16 paired logical setup positions.
- A controlled custom A4-phase path staged one Grin work frame and returned an independently verified 42-edge proof through that interface. Earlier stock-compatible startup had already run, so this does not establish cold-boot independence.

## Provisional findings

Nano Labs identifies the G1 Mini accelerator family as Cuckoo 1.0 and describes a proprietary high-bandwidth memory design. The Mini's physical engine count, memory-channel count, graph-memory capacity, die arrangement, and mapping of the 16 setup positions remain unresolved. Pages separate **physical observations**, **instruction evidence**, **manufacturer statements**, **interpretations**, and **unknowns**.

## Documentation map

- [Overview](docs/overview.md)
- [Hardware](docs/hardware/host-board.md)
- [Firmware and stock software](docs/firmware/stock-software-overview.md)
- [Protocols](docs/protocols/uart-protocol.md)
- [Reverse-engineering notes](docs/reverse-engineering/methodology.md)
- [Appendices](docs/appendices/terminology.md)

## Hardware

- [Host board](docs/hardware/host-board.md)
- [Hash board](docs/hardware/hash-board.md)
- [G22 package and memory topology](docs/hardware/asic-package-and-memory.md)
- [Power delivery](docs/hardware/power-delivery.md)
- [Stopping compute, regulator access, fans and standby power](docs/hardware/physical-standby.md)
- [Switching off the core and memory rails: evidence and proposed test](docs/hardware/regulator-shutdown-proposal.md)
- [Connectors and headers](docs/hardware/connectors-and-headers.md)
- [Bill of materials](docs/hardware/bill-of-materials.md)

## Firmware and stock software

- [Stock software overview](docs/firmware/stock-software-overview.md)
- [Boot and storage](docs/firmware/boot-and-storage.md)
- [OpenWrt layout](docs/firmware/openwrt-layout.md)
- [cgminer integration](docs/firmware/cgminer-integration.md)
- [MCU firmware](docs/firmware/mcu-firmware.md)
- [G22 loader tail comparator](docs/firmware/loader-tail-comparator.md)

## Protocols

- [UART protocol](docs/protocols/uart-protocol.md)
- [Frame types](docs/protocols/frame-types.md)
- [ACK/NACK behavior](docs/protocols/ack-nack-behavior.md)
- [Algorithm select](docs/protocols/algorithm-select.md)

## Reverse engineering

- [Methodology](docs/reverse-engineering/methodology.md)
- [Confirmed findings](docs/reverse-engineering/confirmed-findings.md)
- [ASIC architecture and dataflow](docs/reverse-engineering/asic-architecture.md)
- [Internal topology hypotheses](docs/reverse-engineering/internal-topology.md)
- [Topology experiment priorities](docs/reverse-engineering/topology-experiments.md)
- [ASIC register atlas](docs/reverse-engineering/asic-register-atlas.md)
- [Custom proof-delivery ledger](docs/reverse-engineering/custom-proof-delivery-ledger.md)
- [Hybrid results and direct pipeline comparison](docs/reverse-engineering/hybrid-to-direct.md)
- [G22 and Linux timing responsibilities](docs/reverse-engineering/g22-deadlines.md)
- [Protection and recovery boundaries](docs/reverse-engineering/protection-boundaries.md)
- [Operating points and tuning evidence](docs/reverse-engineering/operating-points.md)
- [Same-height job and submission replies](docs/reverse-engineering/same-height-job-replies.md)
- [Performance controls and ranked tests](docs/reverse-engineering/g22-performance-controls.md)
- [Where the missing 16 % of proofs go](docs/reverse-engineering/graph-normalized-proof-yield.md)
- [Open questions](docs/reverse-engineering/open-questions.md)

## Appendices

- [Terminology](docs/appendices/terminology.md)
- [Source evidence](docs/appendices/source-evidence.md)
