# Hash Board

This page summarizes the green hash board and ASIC-adjacent observations.

## Confirmed

- The mining subsystem communicates with the host over framed UART traffic.
- The board exposes status, result, and work-response behavior consistent with a dedicated mining-side MCU and ASIC workflow.
- At least one observed regulator on the mining side is an **ISL68127**.
- A small device on the hash board is marked `FT24C16A`.
- A small local flash device on the hash board is marked `MX25U4033E`.

## Inferred

- The mining-side design supports more than one regulator implementation under a common firmware layout.
- The firmware appears to support multiple rail-controller families, including paths labeled like `ISL` and `IS6608A`.

## Unknown

- Exact mapping of the photographed `G22` package to a silicon revision within the manufacturer-disclosed Cuckoo 1.0 family
- Internal die, compute-engine, memory-die and channel counts; graph-memory capacity and A/B position mapping
- Whether all apparent connector positions are used in every hardware variant
- Exact stock role of the `FT24C16A` EEPROM and `MX25U4033E` flash
- Identity of still-unread support ICs on the green board

## Regulator-variant evidence

The MCU firmware contains separate PMBus-like configuration/readback paths for:

| Device address | Observed role |
| --- | --- |
| `0xc0` | ISL Vddr path |
| `0xb4` | ISL Vcore or second ISL rail path |
| `0x62` | IS6608A-style Vddr path |
| `0x60` | IS6608A-style Vcore path |

This strongly suggests a shared firmware base that can operate across more than one regulator population.

## Additional identified devices

| Marking | Likely identity | Likely role |
| --- | --- | --- |
| `ISL68127 IRZ` | Renesas / Intersil ISL68127 | digital PMBus PWM controller |
| `FT24C16A` | serial I2C EEPROM | board-local configuration or calibration storage |
| `MX25U4033E` | 1.8 V SPI NOR flash | local non-volatile storage |

## Candidate two-wire translator at the regulator end

In the [board overview](../../assets/photos/hash-board-g22-front.jpg), the small eight-lead device immediately to the right of the six regulator contacts lies between CU32 and the RU2/CU33 group, near TP11. The partly obscured designator appears to be U313. Two closer views show an apparent `7BD` over `1AY`. The overview locates the part but does not resolve the marking by itself.

The [TI PCA9306 data sheet](https://www.ti.com/lit/ds/symlink/pca9306.pdf) lists `7BD` with a G, S or Y marking variant for the eight-lead DCT package. This supports a bidirectional two-wire level translator as a candidate. The [TI LM75A data sheet](https://www.ti.com/lit/ds/symlink/lm75a.pdf) lists different markings for its eight-lead packages. The short code alone cannot establish the manufacturer or exclude all compatible sensors.

If the DCT identification holds, the data sheet pairs pins 3 and 6 for clock and 4 and 5 for data. Pin 8 enables the translator. It must not be confused with the neighboring header's EN0 or EN1 labels. Disabled translation could isolate two bus segments. No enable state, voltage or route has been measured.

The useful next distinction is which side, if either, connects to the header SDA/SCL pair and whether the other side reaches the G22, EEPROM or either host-facing two-wire pair. A photograph of adjacent traces cannot establish these connections. The device would not itself supply a temperature reading or evidence of regulator shutdown. See [SD temperature availability](sd-cooling/thermal-availability.md).

The six CON1 pad centers in the 1500 by 2000 previews place the apparent U313 center from IMG_5277 near (671, 1507) on IMG_5269 by a local affine fit. A separate projection from four mounting holes gives (672, 1489). The 18-pixel vertical disagreement limits precision. Both place the center near the gap between the left and middle projecting posts. The spacer, posts and shadows obscure part of the surrounding area. Visible tracks near EN1 and above the rear pads cannot be followed continuously to U313. This view cannot establish SDA or SCL continuity, sensor access or an independent protection path.

## Evidence

- Board photography identified `ISL68127` on the mining-side board.
- Microscope photos identified `FT24C16A` and `MX25U4033E` package markings directly on the green board.
- MCU firmware decompilation shows separate register-write and readback logic for multiple PMBus device addresses.

## Photos

![ISL68127 microscope shot](../../assets/crops/isl68127-microscope.jpg)
![FT24C16A microscope shot](../../assets/crops/ft24c16a-microscope.jpg)
![MX25U4033E microscope shot](../../assets/crops/mx25u4033e-microscope.jpg)

## ASIC package and memory boundary

One large lidded `G22` package is visible at U204 on the photographed hashboard. Nano Labs describes the G1 Mini as a Cuckoo 1.0 product and states that Cuckoo 1.0 includes a proprietary high-bandwidth memory chip. The package exterior does not show how many dies are inside or how the firmware's 16 A/B positions map to silicon. The host board's DDR3 belongs to the H3 and is separate from the accelerator's disclosed memory. See the [package assessment](asic-package-and-memory.md), [architecture assessment](../reverse-engineering/asic-architecture.md), and [Nano Labs Form 20-F](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62).

