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

## Collector overhead on the same unit

A separate 20-second physical observation on December 26 measured the installed optional Linux diagnostic collector. Its process identity and script hash matched at both endpoints. This is a property of that collector implementation. It is not an estimate of stock firmware overhead.

The script opens a new reader for each block of up to 256 bytes. Once the rolling file exceeds 262144 bytes, it copies the last 262144 bytes to a temporary file and renames it over the original. This creates intervals without a reader. The test did not measure the duration of those intervals.

At 201 staggered sampling instants the observer checked the file identity, temporary file metadata and file identity again. No UART was opened by the observer. There were 171 observed inode changes. Multiple replacements can occur between samples. At the first check of each instant, 47 sizes exceeded the rolling limit. The temporary file was visible 21 times, including 11 partial copies. Assuming each observed replacement came from this script, at least 42.75 MiB of logical file data was published in the interval. This does not measure storage-device writes.

The four-CPU aggregate from the first eight /proc/stat CPU counters advanced by 7120 ticks. The shell accumulated 49 ticks, its waited-for children 527, and the observer 12. Combined shell and child CPU time was 8.09% of recorded aggregate ticks. Child CPU is charged on reap, so accounting can cross the interval boundaries. It includes all helper work. These measurements do not establish a UART loss rate, a wall-energy saving or a change in accepted mining work.
