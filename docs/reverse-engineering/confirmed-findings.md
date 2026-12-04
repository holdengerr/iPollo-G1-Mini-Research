# Confirmed Findings

This page collects the highest-confidence results only.

## Hardware

- The host board uses an **Allwinner H3** SoC.
- The host board uses external **DDR3 DRAM**.
- The host board boots from **16 MB SPI NOR** flash.
- The board exposes Linux-visible LEDs for `green:pwr` and `red:status`.

## Stock software

- The device runs an OpenWrt-derived Linux environment.
- Stock userspace includes `cgminer`, `cgminer-api`, and `cgminer-monitor`.
- Stock Linux exposes MTD partitions, serial ports, and I2C buses.

## UART protocol

- The mining link runs at **4,000,000 baud 8N1**.
- Observed frame types are `0x00` through `0x05` as documented in the protocol pages.
- Stock `cgminer` sends `0x05` ACK/NACK in response to `cmd04` result-frame CRC decisions.

## MCU and power control

- MCU firmware writes regulator targets through register `0x21`.
- MCU firmware reads voltage through register `0x8b`.
- Probe firmware confirmed current and power reads through `0x8c` and `0x96`.
- The MCU firmware contains an autonomous up/hold/down frequency adjustment loop based on runtime reset behavior.

## ASIC controller and execution

- Stock G-2.54 MCU instructions configure 16 paired **logical register positions** during A4 setup. Their physical meaning and active resource count are unverified.
- The firmware stages 64 work words, writes the global RUN register, waits on a result-ready bit, and reads two nonce words plus 42 proof words. See the [ASIC architecture](asic-architecture.md) and [register atlas](asic-register-atlas.md).
- In one controlled Stage E hardware run, the custom A4-phase path returned a complete 186-byte result that an independent Cuckatoo32 verifier accepted for the exact submitted work. The earlier stock-compatible startup still ran; this does not establish a cold ASIC boot or individual bus-cycle capture.
- In a later distinct live-work diagnostic, independent witnesses established that the custom MCU's ASIC RUN store returned, then its software reported `FULL_WORK_RUN_FAILED` before any proof frame. This does not identify the ASIC failure mode or establish accepted custom mining.
- Nano Labs identifies the G1 Mini's accelerator family as Cuckoo 1.0 and describes a proprietary high-bandwidth memory design. This is a **manufacturer statement**, not a measured Mini memory geometry. [Nano Labs Form 20-F](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62).

