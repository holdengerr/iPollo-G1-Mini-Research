# Confirmed findings

The strongest results, with how each is known. The words in the last column are defined under [evidence words](methodology.md#evidence-words). Everything measured was measured on **one G1 Mini**. Other units and board revisions may differ.

## Hardware

| Finding | Evidence |
|---|---|
| Controller board: Allwinner H3, 256 MB DDR3, 16 MB SPI flash. [Host board](../hardware/host-board.md) | DIRECTLY OBSERVED |
| Hash board: one package marked G22, ISL68127 regulator controller, small EEPROM and flash. [Hash board](../hardware/hash-board.md) | DIRECTLY OBSERVED |
| The regulator identifies itself as ISL68127 and accepts live voltage changes. [Regulator](../hardware/physical-standby.md#regulator) | MEASURED |
| PWM output 1, 2, 3 or 4 drives the fan read by speed input 1, 2, 3 or 4. The lowest speed is about 1,300 to 1,550 RPM and PWM alone cannot stop them. [Fans](../hardware/physical-standby.md#fans) | MEASURED |

## Link and G22 controller

| Finding | Evidence |
|---|---|
| Work and results use a serial link at 4,000,000 baud, 8N1, with frame types 0 to 5. [Protocol](../protocols/uart-protocol.md) | DIRECTLY OBSERVED |
| Linux can read and write G22 memory and registers over I2C while mining runs. [Access](../hardware/physical-standby.md#linux-can-reach-g22-memory-and-registers-while-the-application-runs) | MEASURED |
| The G22 has a RISC-V controller that runs replaceable firmware. Project-written code has run on it, exchanged data with Linux and started the engine. [First runs](async-two-work-first-run.md) | MEASURED |
| The factory firmware adjusts its own clock from the number of recent resets. [Controller firmware](../firmware/mcu-firmware.md) | RECONSTRUCTED FROM FIRMWARE |

## Mining engine

| Finding | Evidence |
|---|---|
| Work is written to registers, started with one write, and returned as a nonce and a 42-edge proof. [Architecture](asic-architecture.md) | RECONSTRUCTED FROM FIRMWARE, and used successfully by project code |
| Register `0x41000040` counts finished graphs. `0x41000044` holds the count of the last 120 seconds. [Counters](g22-performance-controls.md#2-graph-counter-as-the-score) | MEASURED |
| `0x41000030` is a step code. Hangs happen at step 13, about 1.5 times a minute at the installed setting. Only a gate reset clears them. [Hangs](g22-performance-controls.md) | MEASURED, with the step's purpose UNKNOWN |
| Setup writes to 16 paired register positions. | RECONSTRUCTED FROM FIRMWARE. What they are physically is UNKNOWN. They are **not** shown to be memory channels or engines |

## Mining results

| Finding | Evidence |
|---|---|
| Stage E: project code started the engine and returned one proof for one known job. A separate checker accepted it. [Details](async-known-vector-proof.md) | INDEPENDENTLY VERIFIED |
| Hybrid hour, December 4: 149 jobs, 57 valid proofs, 37 accepted shares. The factory startup ran first. [Details](one-hour-asic-work-result.md) | MEASURED, INDEPENDENTLY VERIFIED |
| Native ARM program with the installed G22 firmware, December 27: four accepted proofs for four different jobs in 182 seconds. [Details](../hardware/native-arm-delivery.md#later-sessions) | MEASURED, INDEPENDENTLY VERIFIED |
| The installed setting gives 1.665 ± 0.002 graphs per second, at about 102 W. [Operating points](operating-points.md) | MEASURED |
| About 84 % of the expected proofs become accepted shares. [Where the rest go](graph-normalized-proof-yield.md) | MEASURED in the July runs. The cause is only partly known |
| Some valid proofs were never returned. Solving saved work again on a graphics card found them. [Details](graph-normalized-proof-yield.md) | INDEPENDENTLY VERIFIED |

## Power

| Finding | Evidence |
|---|---|
| Stopping the mining program does **not** stop the engine. It drew about 100 W for half an hour. [Details](../hardware/physical-standby.md#stopping-the-mining-program-does-not-stop-the-asic) | MEASURED |
| Computing can be stopped on command from Linux, and mining resumes without a reboot. [Method](../hardware/physical-standby.md) | MEASURED |
| Standby draws about 9.93 W. 100 of 100 cycles completed. [Cycles](../hardware/physical-standby.md#100-cycle-run) | MEASURED |
| A service on the miner stopped an engine that no program was supervising. [Guard](../hardware/physical-standby.md#automatic-guard) | MEASURED once |

## Not established

- Continuous mining with only project-written code on **both** chips. The native program above used G22 firmware derived from the factory image.
- Any setting that beats the installed one, or any gain from the native program.
- A real temperature in degrees for the G22.
- Protection that works if Linux hangs.
- Switching off a regulator output, and recovering from it.

[Open questions](open-questions.md) · [How custom mining developed](custom-mining-history.md)
