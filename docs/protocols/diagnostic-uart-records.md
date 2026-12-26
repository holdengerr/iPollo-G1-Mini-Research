# Diagnostic UART voltage records and setup order

A diagnostic file can contain a recent DDR message alongside a much older core message. Its modification time applies to the file. Neither field has a device measurement timestamp in these records.

## Physical observations

One G1 Mini with retained diagnostic output was observed through its existing Linux collector. This is separate from the [mining UART](uart-protocol.md). The observation does not establish that an unmodified board provides the same diagnostic connection.

A single read of the 262,144-byte rolling file on December 26, 2026 found the following. The file identity, length and modification time were stable across the read. No serial device was opened by the observer.

| MCU label | Complete reports | Incomplete after full prefix | Last complete value in final 128 KiB | Bytes following that value and scale |
|---|---:|---:|---:|---:|
| Vddr | 950 | 1 | 1478 mV | 815 |
| Vcore | 18 | 0 | 1060 mV | 2283 |

The core report ended 1468 bytes before the DDR report. The retained file contained none of the four setup markers below. Ordering relative to the last setup is therefore unknown. These are printed values. They do not establish current rail voltage, bus acknowledgement, calibration or a physical measurement of ripple.

Two earlier mining captures from November 29 had 15 and 11 complete DDR reports after their last complete core reports in the final 128 KiB. Four November 30 startup captures each contained an INTERSIL banner and a DDR setting. In two, a 1478/1060 pair preceded the banner. A consumer selecting the last values independently could carry these readings across initialization.

## How to check a capture

1. Scan the original bytes in order for the exact ASCII prefixes `ISL Vddr out ` and `ISL Vcore out `. Accept eight decimal digits followed by ` / 1000`. Preserve missing or incomplete fields separately from numeric zero.
2. Mark observed configuration boundaries using `INTERSIL`, `Set Vddr `, `Set Vcore ` or `Set DDR at `. These are text markers. Multiple markers can belong to one setup. They cannot distinguish a normal startup from automatic recovery.
3. Invalidate earlier values on a boundary. A subsequent full prefix without a complete value and scale invalidates only its channel. Keep the last complete record and its byte offset for historical inspection.
4. Report collection times for each field only where indexed receiver chunks exist. Raw byte distances do not measure elapsed time. A rolling file may omit earlier events, and the collector may miss bytes.

The counts describe retained messages. They cannot establish a channel sample rate, a loss percentage or how often the controller reprogrammed the regulator.
