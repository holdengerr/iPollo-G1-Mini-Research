# Fresh decisions can coexist with old UART temperatures

Two December 23 observations of the installed pre-beta Lua reader failed the same freshness check for different reasons. Neither reached its measurement loop.

| UTC | Temperature age at stats publication | Decision age at publication | Temperature age at inspection | Decision age at inspection |
|---|---:|---:|---:|---:|
| [18:09](reader-decision-age.md) | 3 s | 30 s | 7 s | 34 s |
| 18:28 | 33 s | 4 s | 40 s | 11 s |

These are whole target seconds. In both observations the stale field exceeded 29 seconds **already at statistics publication**. Reading that publication faster would not have fixed either case.

The later decision timestamp followed the latest reported UART temperature by 29 seconds. The installed reader can reuse a UART sample through age 30 s. This is consistent with a decision near expiry. It does not prove which input was used, whether a PWM write occurred, or when the next valid temperature arrived. The displayed 57.68 °C was historical. The four channels reported 2550, 2575, 2525 and 2500 RPM, with a cached 50% request. Core telemetry reported 1060 mV at 2100 MHz DDR.

Between the snapshots, in 1,094 reader seconds, counters advanced by 155 status frames with zero additional status CRC errors, 45 work writes, 40 decoded results, seven duplicates, 40 good replies, 47 bad replies, 40 resynchronizations, 7,440 discarded bytes and 33 difficulty-one accepts. Rejects, stale suppressions and reconnects did not advance. A mean of roughly one status per seven seconds provides no upper bound on individual gaps. No matched performance or energy comparison was made.

For handoff, carry the acquisition deadline separately from the decision deadline and the publication time. Verify a subsequent acquisition before extending coverage. No full process-table scan timing was obtained in the later attempt.

## What the displayed temperature represents

The original G22 routine at `0x234c4` packs the last four decimal digits of its adjusted ADC result into four nibbles. The status path at `0x21316` sends this sensor 0 word high byte first in CMD03. It then samples sensor 1 through `0x23674` for the separate protection comparisons at `0x1951` and `0x1650`. A host status receipt cannot establish the sensor 1 reading or the physical effect of a trip.

Three retained June and August support snapshots held twelve sampled status frames each. All 36 had valid CRCs, chip zero and decimal nibbles. Their 30 distinct packed words ranged from `1567` to `1727` in hex. These are bounded diagnostic samples, not a continuous trace. For example, `ff5503001572398f` carries digits 1572. The legacy reader interprets the word as binary 5490 and displays 54.90 °C. All 36 displayed sample values matched binary division by 100. This agreement identifies the display calculation, not a calibration.

To check a saved eight-byte frame, require header `ff55`, compute CRC-CCITT with initial zero over bytes 2 through 5 (zero-based), and compare with the final big-endian pair. Separate the chip-zero A4 A4 control reply first. Check each remaining payload nibble against 9 before treating the word as packed decimal. The legacy scaling heuristic alone accepts every unsigned 16-bit input. In a two-position software example, zero at the second position can refresh the timestamp while the first position still supplies the displayed maximum. None of the 36 samples showed this failure. Keep the raw word, index, decode time and displayed value separate. Neither the units of the packed digits nor an independent physical temperature follow from this check.

## What the five C08 restarts actually recovered

These historical runs used forced original MCU loading and A4 initialization. Times below are seconds from the target uptime immediately before stop on each boot. Positive means the first sample with a nonzero accepted counter. Rise requires a later value above the first sample. Sampling gives upper endpoints for observed events. The service command returning successfully does not date the first valid status or share.

| Trial | Stop returned | Launch began | Service returned | First sample | Positive | Rise |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a01 | 2.01 | 7.60 | 15.78 | 57.92 | 90.51 | 90.51 |
| a02 | 2.02 | 9.65 | 17.90 | 61.13 | 61.13 | 141.58 |
| a03 | 2.02 | 8.70 | 16.85 | 59.99 | 59.99 | 91.81 |
| a04 | 2.01 | 9.95 | 18.13 | 61.43 | 61.43 | 77.92 |
| a05 | 2.02 | 7.65 | 15.80 | 57.88 | 57.88 | 89.76 |

With zero reported UART owners before launch, the four fan readings at full-speed checks spanned 4,450–4,600 RPM. The first a04 sample had a minimum of 3,300 RPM. These discrete readings cannot establish continuous high cooling, a fan failure or a reduction in ASIC load.

Even the stop command alone exceeded the 500 ms warning used in the host fixture in every trial. The recorded full restart procedure cannot justify that recovery budget. A warm reader transfer needs its own measured time to resume fresh supervision, including failure handling. None of these trials measured warm transfer or isolated buffering.

## C08 startup overlap and within-run delivery

Across five archived runs, only four of 352 cache observations showed all four fans at or above 4,025 RPM. Each was the first observation of its run. The recorded PWM requests in those four were 0, 50, 50 and 50 percent. None included a rail row. The capture allowed missing rail data below 225 seconds of reader uptime. The other 307 observations with a rail row never met the four-fan threshold. No sample saved a fan decision timestamp. These records cannot establish a joint handoff window. Missing telemetry does not establish a rail failure.

The table uses differences between the first and last cache samples within each run, excluding startup and gaps between runs. Elapsed time uses target uptime at the start of each cache read. Reader and supervisor identities stayed constant within each run. All observations reported difficulty one.

| Run | Reader | Samples | Rail rows | Max sampled status age (s) | Seconds | Status frames | Resyncs | Duplicates | Accepts | D1/min |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a01 | beta | 71 | 62 | 12 | 1107.37 | 220 | 28 | 0 | 30 | 1.6255 |
| a02 | refresh | 70 | 61 | 7 | 1098.77 | 219 | 0 | 17 | 36 | 1.9658 |
| a03 | refresh | 71 | 62 | 8 | 1105.86 | 221 | 0 | 8 | 37 | 2.0075 |
| a04 | beta | 70 | 61 | 16 | 1099.69 | 214 | 51 | 3 | 47 | 2.5644 |
| a05 | refresh | 70 | 61 | 7 | 1102.26 | 220 | 0 | 4 | 28 | 1.5241 |

No reject or reconnect increments appeared. Status age subtracts the latest decoded status epoch from the cache read's ending whole second. Sampling and the capture's 25-second age check limit what these maxima can establish.

The refresh reader used unbuffered frame-oriented reads and changed work handling. Its 101 accepts in 3,306.89 seconds yielded 1.8325 D1/min versus 77 in 2,207.06 seconds or 2.0933 for beta. The rate ratio was 0.875 with an approximate 95% interval of 0.651–1.178 under independent constant-rate Poisson counts, using log standard error sqrt(1/101 + 1/77). The interval omits run-to-run variation and selection effects. Zero resyncs alongside 29 duplicates did not demonstrate higher accepted work. These bundled changes cannot isolate buffering or establish a general performance ceiling. No matched wall energy was captured here.

## When rail telemetry returned

Every C08 arm first recorded a rail row in sample 009. Times are target uptime differences in seconds. Last absent uses the start of the cache read and first present uses its end, both relative to service return.

| Run | Last absent | First present | First present from stop marker | Published age at read end (whole s) |
|---|---:|---:|---:|---:|
| a01 | 169.84 | 186.20 | 201.98 | 5 |
| a02 | 170.88 | 187.71 | 205.61 | 6 |
| a03 | 169.84 | 186.44 | 203.29 | 5 |
| a04 | 171.80 | 188.26 | 206.39 | 6 |
| a05 | 170.45 | 187.97 | 203.77 | 6 |

These are sampling brackets. The first visible row was already five or six seconds old. Each arm subsequently showed 31 distinct rail publication epochs including that first one, with 31–32 seconds between successive distinct epochs. Publication age does not establish the acquisition age of every register.

The staged service waits 180 seconds and checks the original supervisor generation before starting the monitor. Its stop path terminates the monitor and removes the cache. The [reference monitor source](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/miner/native/g1-railmon.c) loops without a Lua dependency and sleeps after each pass. It still relies on Linux, the shared bus lock and the G22 bridge. The [reference init script](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/openwrt/init/custom-miner.init) also manages the monitor's lifetime.

A service restart cannot preserve a 61-second cache deadline with this schedule. A reader-only transfer should retain the existing producer and verify continued publications on both sides. These runs did not demonstrate that transfer or independently measure DDR voltage.

## What selective retirement established on December 4

The Stage B stop receipt recorded the original supervisor and Lua reader retiring before the remaining Stratum process. The operator separately retired that process and the rail monitor. The independent tachometer producer survived. The two tach rows in the initial stop receipt shared one timestamp, so they provide only one sample. The initial command ended with exit 2 before its positive stop receipt. Later independent observations established quiescence.

| Census | Processes enumerated / inspected | Scan duration (ms) | End relative to first scan start (s) |
|---|---:|---:|---:|
| Initial | 69 / 68 | 13.98 | 0.014 |
| Reconciled | 74 / 73 | 15.48 | 50.560 |
| Isolated | 69 / 68 | 13.91 | 99.712 |
| Diagnostic | 69 / 69 | 12.44 | 114.375 |
| Confirmation | 69 / 69 | 12.57 | 142.294 |

The same-boot intervals include gaps between operator actions. They establish neither continuous churn nor a minimum release duration. The complete inventories were obtained with the old rail monitor absent. A reader-only transfer must separately confirm pool retirement, UART release and retained monitoring before admitting work. The [reference supervisor](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/openwrt/bin/g1m-miner-supervisor) waits for its direct child during a controlled stop and otherwise has a restart loop. The [boot-health monitor](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/openwrt/bin/v028-g1m-boot-health.sh) logs missing acceptance or telemetry after its grace period. It provides no automatic reader restoration in those branches.

## Installed Lua TCP table access, December 23

At 20:16 UTC the miner's Lua runtime opened both `/proc/self/net/tcp` and `/proc/self/net/tcp6` on the expected boot. Each first line began with the slot and local-address fields and included the inode label. The check read only headers at the Lua interface and retained no connection data. Both target uptime readings were 52,644.65 seconds. Equal centisecond readings do not establish a scan duration. This resolves header availability for the proposed reader handoff. Row parsing, complete descriptor visibility and transfer timing require separate evidence.

## Installed Lua row parsing, December 23

At 20:18 UTC on the same miner boot, two consecutive passes read both TCP tables and checked the endpoint, state and inode field formats. Each pass saw at least one row across the two tables combined. Neither pass nor their combined interval crossed a 10 ms uptime tick. This single sample supports using the installed parser for these fields. It gives no worst-case bound. The check omitted tuple matching, task and descriptor enumeration, supervisor retirement and serial transfer. It cannot establish margin for a 50 ms handoff. No connection details were retained.

## Installed restart paths, December 23

At 20:33 UTC a read-only comparison on the expected miner boot matched both installed scripts byte for byte by SHA-256 against firmware revision 907462c. Neither script was invoked by the comparison.

* [Boot health](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/openwrt/bin/v028-g1m-boot-health.sh#L9-L31) checks once after a configurable delay. It exits on a missing PID, can mark a profile good from cached accepts and logs failures. It cannot restore a stopped reader or establish fresh cooling coverage.
* [Admin controls](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/openwrt/cgi/g1-admin#L416-L424) can queue start, stop, restart and reboot independently of the old supervisor. [Service start](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/907462c/src/openwrt/init/custom-miner.init#L160-L195) clears published state and can initialize the MCU before a replacement supervisor is visible.

A handoff must exclude competing service actions before initialization. The comparison cannot establish whether a request was pending, whether a monitor was running or what other scheduled actions existed. No service change or mining comparison occurred.

## Installed service lock runtime, December 23

At 20:37 UTC a read-only comparison on the expected boot matched the installed shell and executable flock against the extracted v022 BusyBox binary, and rc.common against the extracted dispatch script. No service or lock action ran on the target.

[The proposed start and restart change](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/48) was tested separately under ARM emulation. A function-level temporary descriptor close in an earlier version left a saved lock reference in a delayed background shell. Closing the descriptor in that shell before sleep and at daemon launch sites allowed the next start while the shell remained alive. The local test uses inert service bodies. This does not establish physical lock behavior, monitor continuity or protection against an already queued delayed rail launch.

## When recovery counters advanced together

The five archived C08 cold starts used the former asynchronous rail launch. For each run, take the first sample containing a rail row as the baseline. Find the first subsequent sample where the rail epoch exceeds the baseline observation wall second by more than one second and both the UART status count and accepted count exceed baseline. Times below use the end of the target uptime sampling bracket. The boot, reader and supervisor generations remained fixed within each run. Input files were checked against the local trial manifests.

| Trial | First rail row after service return (s) | All three advances after service return (s) | Additional wait (s) |
|---|---:|---:|---:|
| a01 | 186.20 | 217.95 | 31.75 |
| a02 | 187.71 | 219.12 | 31.41 |
| a03 | 186.44 | 218.20 | 31.76 |
| a04 | 188.26 | 220.85 | 32.59 |
| a05 | 187.97 | 220.48 | 32.51 |

The second observation cost about one publication interval in these runs. A positive cached acceptance count alone can precede the first rail row. Use the delay to budget follow-up observation separately from immediate fault response. The samples do not prove uninterrupted protection, bound future pool response time or identify register acquisition times. The archive lacks the complete decision and producer evidence required for a live recovery verdict. [PR48](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/48) changes when recovery start returns, so its elapsed times must be measured separately.

## Installed statistics cache cost, December 23

Two read-only measurements used the same miner boot and 10 ms uptime clock. At 20:55 UTC the file read crossed no tick boundary and a full luci.json decode took 2,940 ms. At 20:57 UTC one native jsonfilter process selected 24 required fields plus the last acceptance time when available. Starting the process, selecting typed fields and decoding the bounded result in Lua took 30 ms. Module loading was outside both timings. Both checks confirmed the accepted and successful submission counters agreed and the expected date, automatic fan profile and error-list formats were present. No raw statistics left the device.

The full decode alone exceeded the proposed 800 ms watcher lease. The native selection sample was 2,910 ms shorter. These were different snapshots and different amounts of parsing, one sample per path. Neither establishes worst-case latency, the complete observer cost, an actual PWM write or a mining performance change. The installed statistics observer now has a practical alternative to a full Lua decode. A separate supervisor still needs to enforce expiry if the parser stalls. No service or firmware changes were made on the target.

## Deadline-aware cache selection

At 21:02 UTC on December 23 the same miner boot completed one direct jsonfilter child execution, nonblocking output collection, child exit check and selected field decode in 40 ms at 10 ms clock resolution. All four structural checks passed. The observer had a 200 ms cutoff. This is one successful physical sample, not a worst-case bound. The earlier 30 ms result used a different launch path and cache snapshot. The difference cannot establish overhead.

Separate ARM emulation tests rejected a stalled child at a 90 ms test cutoff and refused output exceeding 8 KiB. Neither left an unreaped child. No fault was injected on the miner. Fork, scheduling and final decoding can overrun a deadline, so an independent protection owner is still required. This observation changed no mining service and measured no pool throughput.

## Reader statistics encoding, December 23

At 21:06 UTC a low-priority Lua process on the G1 Mini decoded one installed statistics snapshot, then compared the original and [single-encode implementation](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/49) on the same table. The diagnostic ran each path once in that order, with a full garbage collection before each timed section. The initial read and decode, file write, rename and serial service were outside the timed sections.

| Path | Elapsed (10 ms resolution) | Process CPU | Full encodes |
|---|---:|---:|---:|
| Original | 220 ms | 215.162 ms | 2 |
| Candidate | 100 ms | 108.070 ms | 1 |

The payloads matched byte for byte. The numeric payload length retains the old convention of counting bytes with the field set to zero, excluding the trailing newline. The candidate replaces one complete token and falls back to a second encode on ambiguity.

This sample saved 120 ms elapsed and 107.092 ms CPU time. Both timings are long enough to justify measuring UART service gaps around actual publication. The test used a reconstructed table and a fixed order. It cannot establish a typical saving, how many frames arrived during publication, whether buffers overflowed or whether accepted work changed. No live reader was replaced.

## Live statistics publication during normal operation (AR)

On December 23 the installed reader and its parent remained on the matched boot. A passive observer sampled temporary file identity at nominal 25 ms intervals and matched it to the published inode after rename. The file opens before both encodes. Over 40.010 s, 14 observed publications linked successfully, with zero incomplete observations and a maximum recorded poll gap of 40 ms. Individual lower bounds were 170–220 ms and outer brackets 250–300 ms, allowing 10 ms for clock resolution. Summed lower bounds were 2.700 s (6.75% of elapsed time). Outer brackets summed to 3.830 s.

Between first and last samples of the same temporary inode, the reader accumulated 279 of 365 process CPU ticks (76.4%). This includes work other than encoding. The UART interrupt counter advanced 14 times overall and zero times in those sampled interiors. Short publications and edge events can escape observation. Interrupts mix directions and do not identify frames. The CPU cost supports the single-encode change, but this capture establishes neither proof loss nor a throughput gain. Keep the encoder identical in both arms of a buffering comparison.

## Recovery executable identity (AS, December 23)

On the same boot as AR, a passive check matched the active supervisor, reader and PID-file rail process executable identities against /bin/sh, /usr/bin/lua and /usr/bin/g1-railmon. The shell and /usr/bin/nc both matched the extracted BusyBox digest. The Lua file matched the extracted interpreter. The tach and rail file hashes matched earlier recovery pins. The process start tick of the newly launched observer converted at 100 ticks/s lay 30 ms below its upper uptime reading, consistent with that conversion on this boot.

An executable digest alone cannot distinguish the supervisor from the pool helper. Bind the first reader to its supervisor and the reader's Stratum FIFO to the pool socket and endpoint. AS did not inspect UART holders, identify the active pool or tach processes, or qualify a service change. Rail startup still requires a fresh publication after the new daemon starts. A previous cache can survive the delay.

## Can the recovery launcher verify an inherited lock? (December 23)

The operator used disposable anonymous pipes only. No mining lock, service or serial port was opened. All observations matched the previous boot. The same ARM BusyBox and Lua code under QEMU on WSL showed a complete advisory write lock after a short-lived acquiring command exited.

On the G1 Mini the strict parser failed (AT). A diagnostic isolated the problem to the number of fields in the lock record (AU). A paired observation (AV) found no lock line before acquisition and only whitespace after the lock prefix afterward. The lock command succeeded. The empty line cannot establish lock mode or ownership, and a parser error does not show that exclusion was lost.

With the acquiring BusyBox process alive while Lua checked the inherited description (AW), the same strict field parser returned both success flags. The script checked that the inherited descriptor and original pipe referred to the same pipe. The invocation and descriptor also changed, so this is evidence for the live-owner design, not a causal isolation of process lifetime. AW checked a numeric owner field without recording its value. The revised launcher additionally requires a positive owner number.

Keep the original acquiring process alive, verify an exclusive whole-file record and matching lock-file identity, and fail on missing evidence. Reacquisition could hide an ownership gap. These pipe tests do not establish continuous exclusion on the actual service lock or readiness to restart mining.
