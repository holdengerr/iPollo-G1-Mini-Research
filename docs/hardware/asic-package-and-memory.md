# G22 package and memory topology

## What is visible

The photographed G1 Mini green hashboard has one large lidded package at U204 marked `G22`. Its lid is the only visible accelerator package in this board view. U203 is a `MX25U4033E` 4-Mbit serial NOR; U314 is a `FT24C16A` 16-Kbit EEPROM. Y1 is marked `27.000 MHz`. The regulator area includes an `ISL68127` controller and `ISL99360` power stages. These observations identify exterior parts, **not** internal G22 dies, graph-memory devices or clock-domain destinations.

![Original full-board photograph with the G22 package](../../assets/photos/hash-board-g22-front.jpg)

The separate black H3 host board has an SK hynix DDR3 device. It is Linux host RAM. Neither it nor the hashboard NOR/EEPROM establishes G22 graph-memory capacity. The exterior photo cannot reveal whether memory is stacked, adjacent under the lid, integrated in one die, or organized into any specific number of channels.

## What the manufacturer says

Nano Labs identifies the G1 Mini as a Cuckoo 1.0 product. Its [2025 Form 20-F](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62) calls Cuckoo 1.0 a 22 nm Nano FPU 1.0 design equipped with a proprietary high-bandwidth memory chip and quotes bandwidth **up to** 2.27 Tbps. A [manufacturer-posted account of the December 2020 G1 Mini launch](https://ipolloglobal.medium.com/ipollo-new-product-launch-event-jack-cui-talked-about-cuckoo-chips-strong-hashrate-wide-c25da7d44cbb) calls the then-current Cuckoo technology **FPU-2D**, with FPU-3D described as future. Nano Labs' [2022 SEC filing](https://www.sec.gov/Archives/edgar/data/1872302/000119312522180222/d33263df1a.htm) also names FPU-2D for Cuckoo 1.0. These are technology-generation names, not measured package geometry or proof against stacked memory. The broader Nano FPU description depicts FPU cores, a Smart-NoC, an HBM 3D controller and HBM 3D memory ([2022 filing](https://ir.nano.cn/static-files/5e815ac6-17d1-46c2-a609-4ba01e4dd15b#page=120)). That general illustration is not a register-to-die map or G22 package drawing. The filing does not give Mini-specific memory capacity, channel count, engine count or physical placement.

## Firmware connection and unresolved mapping

The stock MCU configures 16 paired A/B logical address positions with identical layouts before global work launch. That pattern is compatible with repeated memory-facing controllers or timing slices, but also with logical contexts of fewer shared blocks, compute-datapath timing, or a mixed wrapper. No per-position readback, diagnostic result, package-ball map, or direct matching vendor register definition has assigned an index to physical silicon. See the [architecture analysis](../reverse-engineering/asic-architecture.md) and [register atlas](../reverse-engineering/asic-register-atlas.md).

The best next non-destructive evidence would be an original G22 register description or factory diagnostic that identifies a per-index status, plus a package or board connectivity document. A package drawing could constrain die placement but would not alone assign an MMIO index; a register table could assign function but would not alone prove die count.

## Evidence provenance

The image above is an unmodified full-resolution board photo saved in the local project as `outputs/g1mini-physical-asic-topology-consolidated/photos/4-Photo-4.jpg`. Its SHA-256 is recorded in that output's manifest. The component readings and connector alignment are detailed in the local `CONSOLIDATED_TOPOLOGY.md`.
