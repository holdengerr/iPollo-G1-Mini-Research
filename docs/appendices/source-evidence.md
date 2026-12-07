# Source Evidence

This appendix maps major claims to the kind of evidence behind them.

## Hardware identification

| Claim | Evidence |
| --- | --- |
| Allwinner H3 host SoC | board photo with package marking |
| DDR3 host DRAM | closeup board photo with SK hynix marking |
| 16 MB SPI NOR flash | flash package identification and stock-system observations |
| Host-board silkscreen and board type | board photography |
| ISL68127 mining-side regulator | mining-board photo |
| FT24C16A device on hash board | microscope photo with package marking |
| MX25U4033E device on hash board | microscope photo with package marking |

## Stock software

| Claim | Evidence |
| --- | --- |
| OpenWrt-derived rootfs | extracted stock filesystem layout |
| `cgminer` presence and integration | extracted binaries and init/UI files |
| MTD partition names | live Linux `/proc/mtd` inventory |

## UART protocol

| Claim | Evidence |
| --- | --- |
| 4,000,000 baud 8N1 | passive capture setup and successful decode behavior |
| frame types `0x00..0x05` | captures plus stock parser analysis |
| ACK/NACK byte patterns | captures plus stock transmit path |
| `cmd01`/`cmd04` stock behavior | decompiled stock `cgminer` receive and submit paths |

## MCU and regulator behavior

| Claim | Evidence |
| --- | --- |
| regulator target writes at `0x21` | MCU firmware decompilation |
| voltage readback at `0x8b` | MCU firmware decompilation |
| Configured 1480 mV Vddr target versus current measured output | The stock regulator path distinguishes `0x21` target writes from page-selected `0x8b` telemetry. The reviewed current-profile rail cache had no valid Vddr output value; older 1280/1300 mV captures are from different profiles. Neither is a package-terminal measurement. |
| current/power probing via `0x8c`/`0x96` | temporary probe firmware and debug output |
| autonomous frequency control loop | MCU firmware decompilation |

## Notes

- Not every raw artifact used during investigation is published in this repo.
- Where unpublished intermediate material was used, the claim is still limited to what could be verified directly from a stock file, capture, or board observation.

## ASIC architecture evidence (December 2026)

| Claim | Evidence and boundary |
| --- | --- |
| Sixteen paired A/B setup positions | Original G-2.54 instruction inventory and 817-store initializer reproduction in local `outputs/g1mini-asic-bank-investigation-20261129/`; this is a logical register count. |
| Global work/RUN/READY/result path | Original G-2.54 reconstruction in local `outputs/g1mini-mcu-reconstruction-05-runtime/`, Stage E exact candidate and saved run receipts in `outputs/parallel-engineering/`. Individual ASIC bus cycles were not externally probed. |
| Valid proof through custom A4-phase path | Saved Stage E work frame, full result frame, independent Cuckatoo32 verification and witness receipts in `outputs/parallel-engineering/hardware/analysis/stage-e-v2-proof/`; one pinned work vector, with stock-compatible early startup. |
| Cuckoo 1.0 high-bandwidth memory family | [Nano Labs Form 20-F](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62), a manufacturer disclosure; no Mini capacity or physical channel count is supplied. |
| One visible G22 package and separate host DDR3 | Board photographs and local `outputs/g1mini-physical-asic-topology-consolidated/`. Exterior package photography does not reveal internal dies. |


## Further topology assessment

| Claim | Evidence and boundary |
| --- | --- |
| Six A/B offsets change values during one initializer call | Reproducible last-write projection of the original 52 store sites in local `outputs/g22-internal-organization/ab-registers/`. It is software order, not physical register readback. |
| Cuckoo 1.0 named FPU-2D generation | [iPollo's December 2020 launch account](https://ipolloglobal.medium.com/ipollo-new-product-launch-event-jack-cui-talked-about-cuckoo-chips-strong-hashrate-wide-c25da7d44cbb) and [Nano Labs' SEC filing](https://www.sec.gov/Archives/edgar/data/1872302/000119312522180222/d33263df1a.htm). Neither source defines G22 package construction. |
| No recovered position-indexed factory diagnostic | Bounded seven-bundle, older-retail and tool screen in local `outputs/g1mini-g22-factory-diagnostic-search-20261129/SEARCH_RESULTS.md`. The negative result is corpus-limited. |
| Distinct work can reject the Stage E proof | Offline cross-verification of saved frames in local `outputs/g22-internal-organization/execution-experiments/`. This early vector is a negative cross-work control; later runs produced separately attributed proofs. |
| Second distinct live work reached RUN but returned a generic software failure | Two operator-owned bounded attempts on 2026-12-04, with the second preserving exact A4/ARM receipts, one 260-byte CMD00, raw UART bytes, independently timestamped +1/+4/+8-second I²C result-slot reads and a terminal read. Local verified archive: `outputs/custom-pipeline-overnight/hardware/runs/guarded-diagnostic-v2-20261204-075346z/`. The witness proves RUN-store return, not proof readiness or a reset cause. |
| Later distinct work produced repeated verified proofs | The subsequent [one-hour run](../reverse-engineering/one-hour-asic-work-result.md) independently matched 57 full result frames to saved work and returned nonces, with 37 captured pool acceptances. The four-window [phase ledger](../reverse-engineering/custom-proof-delivery-ledger.md) extends the host-observed accounting. These later observations supersede the early no-second-proof window as a statement about whether distinct work can produce proofs, but do not identify the internal source of lower cadence. |
