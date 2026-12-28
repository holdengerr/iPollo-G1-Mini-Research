# Methodology

This repository is based on a combination of direct observation and reverse engineering of stock hardware and stock software.

## Methods used

- board photography and package-marking identification
- live Linux inventory from stock or stock-like boot environments
- passive UART capture
- stock `cgminer` decompilation and control-flow tracing
- MCU firmware decompilation and targeted recon
- temporary read-only probe firmware for regulator telemetry confirmation
- controlled runs of project-written software, with wall power and pool replies recorded
- offline replay of firmware instructions, and solving saved work again on a graphics card

## Evidence words

New and updated pages use these words. Older pages use *confirmed*, *inferred* and *unknown*, or explain their own terms.

| Word | Meaning |
|---|---|
| MEASURED | A number or event recorded from the hardware, with the method and its limits |
| DIRECTLY OBSERVED | Seen in a photo, a marking or a capture |
| RECONSTRUCTED FROM FIRMWARE | Read from the instructions. It says what the program does, not what the chip does with it |
| INDEPENDENTLY VERIFIED | Checked again by a separate method or program |
| MODELED | Calculated from other values. Never a result by itself |
| INFERRED | The best explanation, not tested |
| UNVERIFIED | Claimed, by a maker or an old note, and not checked |
| UNKNOWN | No useful evidence |

State which unit a result comes from. A result from one miner is not a fact about every revision. A build or simulation that works is not a hardware result.

## Principles

- Prefer direct evidence over assumption.
- Separate confirmed observations from inferences.
- Document uncertainty explicitly when a field, component, or behavior is unresolved.
- Keep replacement software in the [firmware repository](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware). Report here what it shows about the hardware.

## Limits

- Some findings depend on partial decompilation and may improve with better symbols or more captures.
- Not all raw artifacts are published in this repository.

## Evidence

- The source-evidence appendix maps major claims to photos, captures, stock files, or unpublished internal recon notes.
