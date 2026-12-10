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
- An A4-only control using custom MCU code sent no work or ASIC RUN: its host-readable phase marker advanced through +8 seconds but the original loader-CRC word reappeared by +12 seconds. A separate A4-only candidate that serviced timer 3 in the stock instruction order retained advancing custom markers at +12, +16, +20 and +24 seconds. The +24-second marker recorded 35 accepted timer-service events. This establishes that ASIC work launch is unnecessary for the earlier loss of custom marker visibility and supports a causal role for the timer-service **sequence** in retaining custom execution. It does not identify the electrical role of the toggled control bit, prove a watchdog reset, or establish a working continuous miner.
- In a first timer-serviced asynchronous run, the custom MCU accepted two distinct live pool work frames in one session. Each produced a CRC-valid sensor-status frame and positive work-acceptance frame after the custom staging/RUN path. No proof or pool submission was observed before the candidate's intentional 64-event timer limit parked it. This demonstrates work replacement across two distinct challenges, **not** sustained or accepted custom mining. See the [two-work run](async-two-work-first-run.md).
- A later asynchronous image accepted eight distinct live pool work frames during a 180-second host window and reported changed values from the stock-used progress word on some work, but emitted no captured CMD04 in that window. The *same* image then returned a full 186-byte CMD04 for the earlier proof-positive Stage E work frame in a separate pool-free control. An independent verifier accepted its 42-edge cycle for the exact work and returned nonce, and a host-readable ARM2 witness confirmed ACK consumption. This reproduces the known work/result path under the asynchronous runtime; it does **not** establish a proof for a new challenge or a pool-accepted custom share. See the [asynchronous proof control](async-known-vector-proof.md).
- A subsequent lane-1 run using that same asynchronous MCU image processed eight distinct live pool work frames. Generation 3 produced a mathematically valid 42-edge proof for a new challenge and returned nonce; the custom host ACKed and submitted it, and the captured pool response accepted request ID 1000 at difficulty 1. This is the first pool-accepted share observed from the custom host/MCU path. One accepted share over a bounded three-minute run does not establish sustained performance or a lane advantage. See the [accepted-share experiment](first-custom-pool-accepted-share.md).
- In a later bounded ten-minute lane-1 run, the custom v7 MCU reported flat-progress rescue on six work generations and returned 14 independently valid, uniquely attributed proofs. The host ACKed all 14, submitted seven current-work proofs from distinct generations, and captured seven difficulty-1 pool acceptances with no rejects. Seven valid proofs were quarantined under the host's work-age policy. Two preceding v6 ten-minute runs at 12- and 20-second dwell captured no proof. Different live challenges and missing same-generation rescue/proof witness pairs prevent a per-proof causal claim. The stock-compatible startup prefix remains a dependency. See the [bounded rescue results](sustained-custom-rescue-results.md).
- A subsequent ten-minute run with the same v7 MCU and a host policy permitting eligible prior-generation proofs captured ten difficulty-1 pool acceptances, all from work active when its proof arrived. Three older valid proofs remained ineligible by height or age. Thus the policy change has no measured accepted-work benefit; the differing share count cannot be attributed to it. Same-generation rescued-state observations preceded accepted proof ACKs in three cases, establishing temporal order without proving rescue necessity. See the [bounded rescue results](sustained-custom-rescue-results.md).
- A later one-hour hybrid run dispatched 149 distinct live work frames and returned 57 full proof frames. Independent checks found each proof valid for exactly one saved work generation and its returned nonce. The host ACKed all 57 and captured 37 difficulty-1 pool acceptances, with no rejects; 20 other valid proofs were quarantined before submission. This establishes sustained work/result behavior in the **stock-startup-assisted** fixture, not a source-owned cold boot or a measured efficiency gain. See the [one-hour observation](one-hour-asic-work-result.md).
- A separate 20-minute hybrid continuation test kept ASIC result polling active after ACK on the same committed work. Independent checks found a distinct, valid second proof on each of three committed work generations after a first exact ACK, confirming the continuing result path operated. Across 49 committed work frames it returned 15 exact-work proof/ACK pairs and 13 accepted difficulty-1 pool responses, about 0.650 accepts/minute. This did **not** demonstrate a material rate gain over the prior custom hour (0.617/minute) and remains below the historical stock A1 checkpoint's accepted-share count rate. An internal watchdog restrobe is not excluded. The original stock service was restored and verified. See the [continuation screen](continuation-after-ack-screen.md).
- Nano Labs identifies the G1 Mini's accelerator family as Cuckoo 1.0 and describes a proprietary high-bandwidth memory design. This is a **manufacturer statement**, not a measured Mini memory geometry. [Nano Labs Form 20-F](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62).

## Current continuous-pipeline qualification (December 10, 2026)

The physical Stage E result remains **one** independently verified ASIC-produced nonce and 42-edge proof for one pinned work frame under a custom A4-phase initializer. It reused the earlier Stage D work, and stock-compatible G22 startup ran before the custom handoff. See the [ASIC architecture evidence](asic-architecture.md) and [source-evidence register](../appendices/source-evidence.md). Later hybrid runs did produce distinct-work proofs and pool-accepted shares: the [one-hour observation](one-hour-asic-work-result.md) captured 37 accepted difficulty-1 units over 3,600.09 seconds (0.617/minute). Those observations belong to the earlier stock-startup-assisted hybrid fixture.

The newer [long-run MCU ACK-marker source](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/21) and [paired host source](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/22) have passed offline source and synthetic multi-work checks. A [versioned host successor](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/24) adds an aggregate limit for retained stale pool reply lines and a startup hold for reused per-ID reply files. In a local 20-distinct-work regression, that host reached the final ARM(21) and settled its fake ledger; two archived, mathematically valid proof vectors were checked against their exact work through a fake MCU, UART and pool. The other 18 works were synthetic and supplied no asserted proof. The fake-pool replies are **not** production pool acceptances. No live accepted-work rate, throughput improvement or wall-power result has been measured for the current PR21/PR24 source pairing.

The [four-file loader snapshot](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/28) and [ARM file-cap helper](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/29) are experimental source additions. The helper fixes the inert Short20 wrapper's previous cap-argument mismatch in local ARM/QEMU tests; an offline archive with the helper still exits before device access. Short20 remains held on run-wide storage and boot/owner/off-device custody, target behavior and recovery. Neither source addition demonstrates a physical load or retires stock-compatible early startup. A fully custom continuous miner, current-pair sustained pool acceptance and measured operating efficiency remain unestablished.

