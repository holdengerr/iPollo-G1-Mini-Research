# Native ARM delivery on the installed tuned G22

**In short.** A native ARM program replaced the Lua miner in short, attended runs and earned pool-accepted shares. The best single proof of this is session R36: four accepted proofs for four different jobs in 182 seconds. The G22 kept its installed firmware, which is derived from the factory image. No speed or efficiency gain has been shown.

## Later sessions

All on one miner at the installed setting (2100 MHz DDR, 1060 mV core). Every accepted proof was checked again from the saved record. No session had a rejected share or a damaged frame. MEASURED.

| Session | Seconds | Jobs sent | Accepted | What it was for |
|---|---:|---:|---:|---|
| R24 | 122.3 | 6 | 3 | Sampled progress |
| R30 | 122.7 | 6 | 6 | Job replacement timing |
| R31b | 121.8 | 5 | 5, on 3 jobs | Control run |
| R32 | 122.4 | 6 | 3 | Watchdog and governor timing |
| **R36** | 182.4 | 9 | **4, on 4 jobs** | Different jobs in one session. About 101 W and 779 accepted difficulty per kWh |
| R44C | 181.9 | 9 | 6, on 4 jobs | First run that records every job. Five jobs gave no accepted proof |
| R45C | about 30 before the test | 3 | 4, on 1 job | Loss of supervision, below |

These runs earned 3 to 6 shares each, which is far too few to compare speed or efficiency between them.

**Loss of supervision (R45C, December 28).** The operator stopped renewing a time-limited permission while the engine was mining. The miner itself noticed after 15 seconds and asked for a stop, and the clocks were confirmed held 2.65 seconds later. Wall power fell to 24 W and the miner reached standby. This needs a working Linux. It says nothing about a hung Linux or a stuck G22. MEASURED once.

The rest of this page is the detailed record of sessions R9 to R22.

## First sessions

The [experimental native host](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/60) replaced the Lua miner temporarily via the S29 owner interface. All runs used the installed tuned image, original frequency and voltage configuration, and full monitored cooling on one Linux boot. Restoration ended in supervised standby under the original owner. The MCU is still the installed firmware. These short runs test functionality and instrumentation.

| Run | First dispatch to exit (s) | Dispatches | Verified and accepted | Distinct accepted headers | Accepted difficulty/h | Mean W | Estimated Wh |
|---|---:|---:|---:|---:|---:|---:|---:|
| R9 | 90.981 | 4 | 4 | 2 | 158.3 | — | — |
| R10 | 130.002 | 6 | 2 | 1 | 55.4 | 99.8 | 3.604 |
| R11B | 130.000 | 6 | 4 | 2 | 110.8 | 100.9 | 3.645 |

R9 ended on the second accepted header, so exclude it from fixed-time comparisons. Each accepted proof carried difficulty one. Each of the three sessions had zero reported rejects, stale replies, duplicates, CRC errors or uncertain replies. The ARM audit reverified each proof against its ledger header and joined responses by request and submission. The two fixed windows together gave 83.1 difficulty/h and about 828 difficulty/kWh. A simple stationary Poisson model gives a 95% interval of about 30–181 difficulty/h from six events. This interval excludes operating-condition uncertainty. There is no matched Lua control or measured improvement here.

Wall energy uses adjacent wall-meter samples up to three seconds apart, the mean power of each pair, and overlap with the dispatch window. Controller UTC was aligned by bracketing Linux uptime. Offset uncertainty spans 0.61 and 0.63 seconds respectively, excluding meter latency. Startup, cooldown and standby are excluded.

## Graph observations

Use the full 32-bit running count at 0x41000040. Keep only read brackets within the dispatch window, reject decreasing counters, gaps over three seconds, brackets over 50 ms and discontinuous G22 time. Use bracket midpoints. The sample just after exit is excluded.

| Run | Counter delta | Covered seconds | Coverage | Inferred graphs/s |
|---|---:|---:|---:|---:|
| R10 | 204 | 128.4065 | 98.77% | 1.589 |
| R11B | 209 | 128.608 | 98.93% | 1.625 |

A separate calculation over archived July work-counter data at primary 175 and secondary 315 yielded 16,740 increments in 9,746.462 s (1.718/s). Break segments on clock setting changes, changed reset count, gaps over 12 seconds, nonpositive time or counter deltas outside 0–32. Keep segments of at least 60 seconds. This selects 98 historical segments. A stable reset count does not prove continuous productive execution. The 95% screening value is 1.632/s. Both new windows fall below it. They cannot establish a long-run limit or isolate a watchdog effect.

The register at 0x41000044 changed from zero to 152 in both runs. Before the change the two-byte big-endian result field at offsets 182–183 was 196 in R10 and 198, 198, 196 in R11B. After the change each run returned 152 once while the bracketing register values were both 152. This supports conditional use of the field. Neither run measured two complete nonzero periods.

## Where the observation ends

R11B emitted 91 event rows and one terminal row, with zero buffer drops. Durations below use the host monotonic clock. Receive time means the batch containing the final frame byte was read. ACK write means local acceptance of bytes.

| Boundary | Range across four verified results |
|---|---:|
| Receive to ACK write | 27.5–54.8 µs |
| Receive to verified | 0.239–1.048 ms |
| Receive to complete socket write | 0.809–1.968 ms |
| Socket write to matching accept | 116.4–119.1 ms |

Three results belonged to generation two. Relative to that job seed, their high 16-bit nonce deltas were 0, 1, 1 and the aligned low nonce deltas divided by 16 were 20, 11, 17. A change of nonce epoch makes a single linear fit misleading. The last two results differ by six nonce steps and the nearest running-counter readings were 72 and 78. A sampled phase of 13 alone does not establish a hang.

READY events, extraction, queue insertion, first transmission, MCU acknowledgment processing and retirement were unobserved. No exact hang duration or recovery count is assigned from a one-second observer. All six received results in the fixed windows reached acceptance. That does not test the proposed upstream proof deficit with useful precision.

## R12 second counter update

A separate 230.002 s active run used the same tuned G22 with the R12 ARM build. Eight dispatches produced six distinct independently verified proofs accepted on four distinct headers (generations 2, 4, 4, 5, 6, 6). Receipt replay confirmed six difficulty units, zero rejects, stale or uncertain replies. The host logged 139 events plus the trailer, zero drops, zero CRC failures and zero discarded bytes. There were 46 status frames, maximum gap 5.106 s.

The cumulative word advanced 368 in 228.1795 s of valid intervals (99.21% coverage, 1.6128/s). The window word changed from zero to 161 at 95.239-96.301 s after dispatch and to 189 at 215.216-216.291 s. Cumulative samples straddled these transitions at 160/161 and 349/351. Under monotonic production, the intervening count lies in [188,191] over a transition spacing of 118.916-121.051 s. This supports a roughly 120 s count. It cannot establish exact boundary semantics. The first proof carried 205 with window zero. All five subsequent fields matched 161. No proof sampled the 189 interval.

Estimated active power was 100.91 W (6.447 Wh, alignment span 0.560 s excluding meter latency), yielding 93.91 difficulty/h and 931 difficulty/kWh. Multiple low wall readings occurred. Around the 62.1 W sample the cumulative word continued through 126, 127 and 129. These readings alone cannot identify a recovery. Six accepts provide no evidence of a performance improvement against a matched control.

The wrapper deadline preceded host completion by about 30 ms. The fallback stop and service stop contended, with one busy return. Clock inhibition was confirmed within 3.1 s of host completion, followed by monitored cooldown, G22 reset and original-owner standby. Separate normal completion from the hard cutoff in subsequent runs. Preserve a single stop owner and verify inhibition even on a busy return.

## Original Lua startup on the same boot

R18 used the original owner with the installed Lua application (SHA-256 5908f0639cdc238981d08419ae08f1957d96ba04cf6c380143aa72753941efca). A launch hook confirmed reuse of the sole live tach reader, which ignored SIGTERM. The original service inherited a temporary 100 percent fan floor. The first statistics cache stayed at zero jobs. Fifteen hardware samples showed no cumulative production. The controller stopped when the cache reached age 21 s. Clock inhibition was stamped 4.46 s after the request, followed by supervised standby.

A read-only check found no /usr/bin/cgminer-api and no running cgminer. The pool output file had a modification time three seconds after the initial cache and contained two sets of job fields. That does not prove when Lua parsed a valid assignment. In the exact installed source, capture_stock_sensors (lines 175-194) attempts the absent utility ten times and sleeps two seconds after every failure. It runs after obtaining the initial job and before the second startup cache write and UART open (lines 1556-1580). This introduces 20 s of requested sleeps on that path. Separate startup latency from active throughput. Service state alone cannot identify first productive work. The ARM host has no dependency on this legacy snapshot.

The stock cache age during this pre-work interval is distinct from thermal age. Qualification uses live guard state, a reloading G22 sensor countdown, valid raw codes and fresh individual tach readings. Do not extend active sensor deadlines to accommodate startup.

### Wake to first work

| Same Linux boot | Service start request (uptime s) | Start returned | First work evidence | Elapsed | Estimated wall energy |
|---|---:|---:|---:|---:|---:|
| R12 native | 21208.06 | 21232.99 | 21233.548 dispatch | 25.49 s | 0.158 Wh |
| R19 Lua | 22848.99 | 22871.42 | 22895.71 positive jobs cache | 46.72 s | 0.297 Wh |

Lua still published zero jobs at 22894.45. The guard sampled idle at 22892 and had not refreshed by the positive cache. The operator stopped at 22895.79 and clock inhibition was stamped at 22900.2. A brief 103.9 W peak was observed. No sustained measurement follows from R19.

The native timestamp is local dispatch and Lua is observed publication. Neither is a timestamp of the first completed graph. Wall estimates use the same paired-sample integration as active energy. This single pair shows a roughly 21 s difference to first work evidence. It includes different host startup paths and pool latency. It does not isolate the contribution of the absent utility or demonstrate a steady-state gain.

## R20 original Lua versus R12 native

R20 completed a supervised Lua run with the installed tuned G22, the same boot and configured operating profile, and all four fan channels at the full floor. First positive job publication came 48.03 s after the service start request. From first credited work to the stop boundary was 180.71 s, about 102.72 W and 5.156 Wh. The last published top-level counters showed 10 jobs sent, six UART results, six accepts, zero rejects and zero status CRC errors. Every observed positive assignment reported difficulty one. These are cached Lua counts with no independent receipt ledger.

The comparison uses 150 s from 10 s after the first dispatch (native) or first observed positive job cache (Lua), excluding both handoffs. The rule was fixed before the control finished. Native uptime [21243.54769, 21393.54769), Lua [23093.32, 23243.32). Both use cumulative counter deltas and paired wall readings. Each contributing graph interval has increasing coherent G22 ticks, overall tick agreement within 50 ticks of 999 Hz, reads at most 50 ms wide, no decreasing cumulative count and at most 3 s spacing.

| Measurement | Native R12 | Lua R20 |
|---|---:|---:|
| Observed production / covered seconds | 240 / 148.572 | 238 / 147.377 |
| Coverage | 99.05% | 98.25% |
| Candidate graphs/s | 1.61538 | 1.61491 |
| Fan range, RPM | 4425-4700 | 4450-4700 |
| Mean wall W | 101.14 | 102.85 |
| Integrated Wh | 4.2143 | 4.2855 |
| Dispatches or cache increments | 5 | 6 |
| Accepted receipts or cache increments | 5 | 4 |
| Difficulty/h at unit difficulty | 120 | 96 |
| Difficulty/kWh at unit difficulty | 1186 | 933 |

Lua cached accepts were 1 and 5 on both sides of the respective boundaries. Cache publication can lag actual acceptance. Under a stationary independent Poisson model the exact conditional 95% rate-ratio interval from 5 versus 4 counts is 0.27-6.30. It omits publication uncertainty and time-varying conditions. The apparent +25% work and +27% efficiency cannot establish a gain. Both production rates were about 94% of the archival reference. Host replacement alone did not measurably close the gap here. Scheduling was not identical, the jobs differed and the control did not verify individual proof identities.

During short Lua wall-power dips the cumulative counter advanced 133 to 135 near uptime 23167 and 195 to 199 around 23205-23206. This cannot resolve shorter hangs or measure recovery duration. A direct watchdog event with elapsed timing and confirmed motion is needed for causal attribution.

## R22 scheduled stop with live cooling observations

The R22 ARM variant ran six assignments on the installed tuned G22 over 123.645 s of active time on the same boot. Offline replay verified four accepted proofs on four distinct challenge headers (generations 2, 3, 5, 6). Difficulty was four in total with zero rejects, stale or uncertain responses. The host counted 24 status frames, maximum gap 5.056 s. The trace retained 89 rows with zero reported drops. The cumulative word advanced 201 at 98.77 percent coverage (1.646/s). Estimated active use was 3.463 Wh at 100.82 W. This was a stop experiment, not a performance trial.

The foreground operator requested a normal S29 stop at uptime 24172.70 s, before the engine deadline. Elapsed times below refer to that request. The target recorded the command spawn by +0.01 s. The host loop ended at +0.113 s with exit 71 and signal zero. Permission withdrawal, a receipt failure and a ledger collection error share this exit code. Although the release hook withdraws permission before signalling and the audit passed, the exact cause is unresolved.

| Evidence | Seconds after request |
|---|---:|
| Service clock-hold timestamp (0.1 s resolution) | 2.5 |
| Status query reporting held clocks began | 2.93 |
| Last high HTTP exchange, 101.5 W | 3.18-3.82 |
| First low HTTP exchange, 26.5 W | 4.18-4.81 |
| Next exchange, 25.6 W | 5.18-5.81 |

Controller request and response timestamps bracket each meter read. The intersection of 47 status brackets places UTC minus target uptime between 1798398890.276 and 1798398890.854 s under constant offset, allowing 10 ms uptime quantization. The table rounds outward. These bounds date the exchanges and do not bound meter averaging or conversion latency.

The same tach reader continued publishing. Distinct fresh publications at +1.36, +2.52, +3.69 and +4.85 s had minimum channel readings of 4425, 4600, 4500 and 4500 RPM respectively. At +4.85 s individual readings were 4650, 4500, 4550 and 4525 RPM. These samples support cooling continuity at the observed resolution during a commanded stop. The service completed cooldown and original-owner standby was confirmed at uptime 24244.4 with G22 reset.

This run observed low indicated power and fresh fan speeds inside six seconds of a deliberate request. It does not measure fault detection, establish electrical rail shutdown, or qualify protection during a frozen MCU, failed bridge or lost Linux host. No custom G22 image was loaded.
