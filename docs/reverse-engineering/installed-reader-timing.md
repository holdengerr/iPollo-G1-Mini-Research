# Installed G22 reader cadence and energy

On December 23, 2026 we measured the pre-beta Lua reader and existing G22 firmware without changing mining settings. The endpoint reported 2100 MHz DDR, 1060 mV core, 57.3 °C and four fans at 2500–2575 RPM. The 1480 mV DDR setting was not independently measured.

## Same-boot interval

Subtract cumulative reader counters across 4903 reader seconds. At reported difficulty one, 183 positive pool replies give 2.2394 accepted difficulty units per minute. Two submissions were rejected and the host suppressed two stale results. The conditional exact 95% Poisson interval of 1.9267–2.5885 includes the historical beta.1 rate of 2.0717. This was an unmatched observation without independent pool verification.

Two wall meter observations bracketed each endpoint. Comparing corresponding readings gives 139.102 Wh over approximately 4905 seconds, or 102.1 W and about 1316 positive replies/kWh. Inner and outer energy differences were 138.983 and 139.221 Wh. This range excludes meter calibration and reporting delay. Meter continuity is inferred from the configured mapping, model and advancing counters. The endpoints lack a comparable device identifier.

## What the host can distinguish

Of 245 decoded result frames, the reader classified 56 as duplicates. The host counted 267 result resynchronizations, including 12 silent drops. Their rate fell from 14.88/min in the preceding short observation to 3.27/min. Neither a lost proof count nor a wire error rate follows from these events.

The reader counted 705 status frames, one every 6.95 seconds on average. Applying the recovered countdown values gives (5000 × 705 + 50 × 245) / 4903 = 721.45 nominal decrements per second. Counting each resynchronization as another transmission would give 724.17. Both estimates depend on frame coverage and scheduling. Neither estimate bounds the timer rate. A separate count of serviced Timer0 interrupts over the same interval would help distinguish slow timer service from delays elsewhere in status delivery.

## Direct stock Timer0 observation

On the same Linux boot, two single-word observations of the installed G22's aligned RAM counter at `0x3de4` returned 7,026,776 and 7,153,225. Each used the installed reader under the shared bus lock. Both completed in a single 10 ms Linux uptime bin, at 7054.82 and 7181.42 seconds. The reconstructed stock handler increments this word once per Timer0 service.

The difference of 126,449 divided by 126.60 seconds gives **998.81 serviced interrupts per Linux second**. Allowing 126.59–126.61 seconds for uptime quantization gives 998.73–998.89/s. This assumes coherent words, the reconstructed handler and no counter reinitialization or wrap between reads. The interval covers timestamp granularity only. It does not determine oscillator frequency, worst-case interrupt latency or timing under different firmware.

The nearby reader snapshots span 130 reader seconds, with 16 status frames, nine decoded results, six resynchronizations and three duplicate decisions. Six difficulty-one submissions were accepted with no new rejects or stale suppressions. Corresponding meter endpoints gave 3.692 Wh over 129.45 seconds and 3.572 Wh over 126.60 seconds. Kernel serial byte and overrun counts were unavailable.

The measured service rate is too high for slow average Timer0 service alone to explain this sparse status stream. The reader and counter windows differ, so subtracting their totals cannot establish missing frames. Paired countdown and Timer0 readings inside a single status period could test for extra countdown extensions.

## Consequences for an MCU clock

Using one serviced Timer0 interrupt as exactly one millisecond would give 126.449 seconds over the observed 126.59–126.61 Linux seconds. The resulting 141–161 ms discrepancy exceeds the custom firmware design’s 2 ms cumulative agreement tolerance even after accounting for uptime bins. This rules out that direct conversion for this trace. It does not establish a correction factor for another image or a maximum delay between interrupts.

The original handler increments Timer0 before handling a simultaneously pending Timer3 notice. Foreground code later writes the timer control from 0 to 3. The programmed loads are 200,000 and 100,000,000. Assuming a common clock and exact load periods, their ratio is 500. It is unknown whether restarting control discards fractional Timer0 progress.

Two conditional models fit the observed rate. If each Timer3 restart spans exactly 500 services, its implied mean spacing is about 500.60 ms. If restarts occur exactly every 500 ms, the implied mean is about 499.40 services per restart. To distinguish the models, count actual restarts and Timer0 services over the same interval and compare the service count with 500 times the restart count. A change in their ratio still needs an independent time reference and observations of restart latency to identify the cause. Extending a Timer0-only measurement cannot resolve that ambiguity.

## Why a paired observation stopped

A separate attempt to read Timer0 and the status countdown together exceeded its child-process time limit. No usable pair was returned. A later health check showed a fresh rail reading and no lingering helper. A passive kernel lock-table sampler then failed before saving any rows.

The installed rail monitor uses the same advisory lock as the MCU reader. It normally performs six reads, each with a 250 ms wait inside its own lock acquisition, then publishes and sleeps for 30 seconds. Under a constant-period model, assigning ten historical publication timestamps to the nearest nominal 31.5-second cycles gives a compatible period of 31.5084–31.5124 seconds. This is a fit to whole-second timestamps, not a statistical confidence interval.

We tested that prediction without opening either the bus or the lock. In 401 samples across 40 seconds the rail monitor had both descriptors open at 15 consecutive observations from 24.9 through 26.3 seconds. Both were absent at 24.8 and 26.4 seconds. The telemetry modification time advanced at the latter sample. Both observed publication seconds were compatible with the earlier fit. Assuming a single continuous episode and accounting for timestamp bins, the descriptors were open for 1.39–1.61 seconds.

Assuming the same target clock offset and stable cycle timing, the earlier timeout occurred about 0.78–1.02 seconds before the predicted publication. That makes contention plausible. An open descriptor does not establish continuous lock ownership, and the timeout did not distinguish waiting for the lock from scheduling or transfer delays. A future instrument should report lock acquisition and transfer time separately and skip a busy interval without delaying the monitor.

## UART activity during sparse status reception

A later passive observation counted 55 Linux interrupts on the mining UART in 90.00 seconds, or 0.611/s. In a nearby 93-second reader interval the Lua reader sent four jobs, decoded seven status reports and one result, and reported one difficulty-one acceptance. Two result-candidate resynchronizations discarded 372 bytes in total. No new duplicates, rejects or stale suppressions were recorded.

For context, the December 13 native receiver recorded 6,322 interrupts in 7,220 reader seconds. From 379 distinct archived observations, choosing the closest later observation to 90 seconds within a 10-second tolerance produced 372 overlapping windows. Their rates ranged from 0.550 to 1.396/s with a median of 0.868/s.

The sparse status interval showed no unusual increase in interrupt activity relative to those observations. The boots and reader implementations differ, and the overlapping windows are descriptive. Interrupt counts mix receive and transmit activity and depend on buffering. They cannot establish how many frames arrived, how often the MCU retried or whether any eligible proof was lost. Process byte counts were unavailable. Direct reader byte accounting is the next useful comparison.

## Temperature gap during the extended observation

The installed Lua reader later reported a missing temperature, a zero sentinel for chip temperature and a status age of 63 seconds. Its control record was 52 seconds old and still showed 57.62 °C and 50% PWM. Four fresh tach readings were between 2525 and 2575 RPM. The observation stopped at the cooling check, before the closing meter reading. The next separate health check showed a fresh UART temperature of 58.96 °C and fresh fan control. No intervention occurred. These samples do not establish the peak temperature, exact PWM output or uninterrupted protection between checks.

The extended interval includes the first 4903 seconds reported above. Across 7268 reader seconds there were 278 difficulty-one accepts, two rejects and two stale suppressions. The rate was 2.295/min. Relative to the unmatched historical beta.1 sample of 249 accepts in 7211.59 seconds, the rate ratio was 1.108 with a conditional exact 95% interval of 0.930–1.320, obtained by binomial inversion conditional on the total count under independent stationary Poisson assumptions.

The available pre-observation meter readings differed by 206.151 Wh over 7267.40 seconds, approximately 102.12 W. The missing closing bracket and temperature gap exclude this interval from thermal qualification and matched efficiency comparisons. It does not demonstrate a performance improvement.

## Fan response with the original reader still running

With fresh temperature data, the original automatic controller active and its configured range verified as 50–100%, we issued one 100% request through the installed fan helper. We left all four tachometer inputs and the temperature feed running. The helper returned zero with its exact success line. The existing binary can return zero after a driver error, so the response evidence comes from the tachometer readings.

| Fan | Before | Third new publication | Median of publications 3–16 | After |
|---|---:|---:|---:|---:|
| 1 | 2550 | 4600 | 4600 | 4650 |
| 2 | 2575 | 4600 | 4500 | 4525 |
| 3 | 2525 | 4550 | 4525 | 4575 |
| 4 | 2500 | 4500 | 4500 | 4550 |

Values are reported RPM. In 181 polls at nominal 100 ms spacing over 18 seconds, the tachometer file published 16 new records after the first poll. The third appeared by 3.17 seconds after the start of the request, allowing for uptime granularity. Every later reading through the post-check was at least 4475. The monitor reports rising edges multiplied by 25. This verifies a speed response without calibrating absolute RPM or measuring electrical duty.

The original Lua controller still reported its own 50% request in the post-check. Its cached field cannot confirm the physical fan state. Temperature went from 57.66 to 56.67 °C. The short interval does not establish steady-state cooling performance. No sensor failure was induced, no lower setting was commanded and no candidate firmware was installed. This test does not verify automatic intervention or protection through host loss.

In a separate passive follow-up about three minutes later, the four channels reported 2600, 2650, 2600 and 2550 RPM, with fresh temperature at 56.84 °C. The return to speeds close to the earlier readings is consistent with automatic control. We did not observe the exact transition or which write caused it.

## Fresh temperature with an older control decision

A later passive preflight stopped before the planned 65-second tachometer sample. At the check, reader statistics were seven seconds old and the UART temperature was 11 seconds old at 57.52 °C. The last recorded control decision was 60 seconds old, exceeding the 29-second check. The four reported fan speeds ranged from 2525 to 2625 RPM. No fan request was made. No timing margin can be computed from this attempt.

At publication the decision was already 53 seconds old. The UART status was 49 seconds newer than the decision. In the installed 907462c reader, a decoded status can overwrite the displayed control temperature. The decision timestamp can advance without a new PWM request. A missing decision timestamp update does not establish that the process stopped or that a fan stalled. Compare separate decision and helper counters with fresh tachometer publications when testing a new reader.

## Control decisions during a status gap

A separate two-minute passive observation on December 23 collected 16 snapshots eight seconds apart with unchanged automatic control. The UART status counter stayed at 1447 for three polls, then reached 1448. The two status timestamps were **27 whole target seconds apart**. Statistics advanced during the gap, and a recorded control decision fell 18 seconds after the earlier status, nine seconds before the next. Successive distinct decision timestamps were 20 seconds apart throughout this series. The previous 60-second decision age did not recur.

The 16 polls reported 57.02–57.79 °C and 2550–2850 displayed RPM. Separate endpoint statistics counted four more accepts, one duplicate, six resynchronizations and no new rejections in 127 reader seconds. The observer spent 47.70 elapsed seconds decoding the 16 statistics files. That is not a CPU utilization measurement. Observer interference remains possible. Timestamping events in the producer would avoid relying on frequent full-file decoding. This run cannot locate the cause of the UART status gap or establish a performance gain.

## Where to measure delivery next

Across 18 installed-reader snapshots taken from 6,405 through 10,236 reader seconds, subtract adjacent cumulative counts within the same process. These are 17 disjoint intervals of 26–482 seconds. This series includes failed health preflights and the fan response test. It overlaps other observations on this page and should not be added to them.

| Counter change over 3,831 seconds | Count |
|---|---:|
| Decoded result frames and good reply counter increments | 175 each |
| Host duplicate classifications | 32 |
| Positive pool replies at reported difficulty one | 143 |
| Rejections and stale suppressions | 0 each |
| Resynchronizations | 290 |
| Bad replies attributed to result resynchronization | 289 |
| Silent tail drops | 1 |
| Other bad replies | 32 |

Changing just the final six blank lines of the 907462c reader to CRLF reproduces the installed SHA-256. The reader increments reply counters after write and flush calls without checking their results. These counts do not prove wire delivery or MCU retirement.

In **each interval** the decoded frame count less duplicate classifications equaled the positive reply count. Other bad replies also matched the number of duplicate classifications. Counter differences cannot match individual events across endpoints or verify the duplicate classification. They give no evidence of a growing backlog after decoding. They say nothing about valid proofs lost before decoding. Keep deduplication intact. Prioritize the first transmission, wire receipt and parser boundary in the next direct trial.

The observed rate was 2.2396 difficulty units/minute (stationary Poisson 95% interval 1.8876–2.6382). No difficulty change or reconnect was counted. This is an unmatched observation with no independent proof ledger or paired energy measurement.

## Can a fixed service conversion transfer from stock to V7?

The V7 rescue and late-proof records contain 263 and 121 valid marker reads. Bracket a one-step transition between the earlier read's start and the later read's return for adjacent same-generation samples 220–280 ms apart. For each pair of transitions in a run, divide the shortest and longest permitted separation by the increase in count. Intersect these ranges. A second calculation fitting an independent phase per run to every valid read gave the same bounds.

| V7 record | Single-step brackets | Compatible constant spacing in ms |
|---|---:|---:|
| Rescue | 124 | 499.908838–500.026915 |
| Late proof | 50 | 499.986553–500.084681 |

The common interval includes exactly 500 ms. It assumes constant spacing, continuous count identity and publications tracking service. It does not bound individual jitter. At exactly 500 stock Timer0 services per restart, the earlier stock measurement implies 500.557537–500.636620 ms, outside the common interval. Avoid transferring that fixed conversion to V7. A protected direct run needs simultaneous Timer0 service and Timer3 restart counts bracketed by independent elapsed time to distinguish the two effects.

## Recurring low wall-power readings

A three-minute read-only Shelly observation on December 23 yielded 361 reads at nominal half-second spacing. The only device contacted was the existing meter. No relay command, stop or fault was issued. The first and last device identity checks matched within the run. There was no synchronized miner or fan record.

We chose a split below 80 W before this run because the earlier 20-second record had two lows near 58 W and all other indications at least 99.1 W. This is a descriptive split only.

| Offset from first read, seconds | Consecutive low indications, W | Span between low read midpoints, seconds |
|---:|---|---:|
| 7.496 | 66.0 twice | 0.499 |
| 40.501 | 55.7 twice | 0.487 |
| 121.009 | 79.2 twice, then 63.1 twice | 1.510 |
| 177.990 | 66.9 twice | 0.505 |

The other 351 reads ranged from 99.0 to 108.2 W. The median across all reads was 104.1 W. Each of the 349 overlapping windows of 13 reads included a reading of at least 106.2 W. The window with the lowest peak spanned 6.007 seconds between read midpoints. Read times cannot date the physical transitions. Only 174 adjacent values changed, and successive reads can repeat the same publication.

The cumulative meter advanced 5.121 Wh over approximately 180 seconds, equivalent to 102.42 W. Trapezoidal integration of indicated power gave 5.151 Wh. The difference of 0.030 Wh was smaller than the smallest observed energy step of 0.119 Wh. Both estimates come from the same meter.

A single low reading, or even two different successive low indications, cannot confirm a commanded shutdown. This trace cannot establish a powered-idle band, distinguish a restart from measurement effects or show how long the compute load fell. A controlled transition needs a separate time reference and synchronized evidence of cooling. No accepted-work or efficiency inference follows.

## Interrupt activity during a stale temperature report

A later passive observation on December 23 completed 361 half-second samples of the Linux mining UART interrupt counter over 180 seconds. It **failed the final health check**. The temperature value of 57.53 °C was 37 seconds old at the check, exceeding the 29-second limit. Statistics were nine seconds old and the fan decision was 19 seconds old. The operator left all controls unchanged and did not retry.

The cached statistics publication was 28 whole target seconds later than its last recorded status. Excluding a one-second margin at either end, the interrupt counter still advanced by 3, 3, 3, 1 and 1 in five separate intervals beginning 151.5, 156.5, 161.5, 166.5 and 171.5 seconds after sampling began. The counter advanced 307 times overall. An earlier stretch from 10 through 95 seconds had activity in one half-second bin every five seconds, with seven increments instead of one at offsets 25, 55 and 85 seconds. These are retrospective observations. The counter combines both directions and buffering effects. Its cadence cannot establish transmission of valid status frames, a stopped MCU or a reader fault.

Across endpoint publications 180 reader seconds apart, the host reported 26 additional status frames, 14 decoded results, 10 duplicate classifications, four positive pool replies, six resynchronizations and no new rejected or stale submissions. No individual result was independently verified in this experiment.

The health failure terminated the meter observer after 378 reads and before its closing identity check. Six runs of readings below 80 W appeared. The missing final target uptime left a 3.355-second alignment range using the last available uptime and controller request bounds. Four-second windows centered on those episodes yielded mean interrupt count bounds of 0–6.67 compared with 0–14.03 over 33 disjoint reference windows. Two of the six low windows overlapped. These are conservative timing bounds, not statistical confidence intervals. A secondary alignment using continuous target wall time suggested fewer interrupts near lows, but that separation disappeared with one second of added uncertainty. The partial record cannot establish a power association or a matched energy result.

The next discriminating data are timestamps at byte receipt, successful status decoding and temperature publication on the same producer clock. More aggregate interrupt polls cannot resolve the distinction.

## A stalled refresh with four unsent results

The direct runtime sends an eight-byte status before a new launch. After receiving that status the host expects STARTED before accepting a proof. A refresh that retains old work must collect a pending old result before changing the capture generation.

We reproduced a conflict in a hosted run of the MCU foreground and native receiver. We filled all four slots with unsent synthetic results during receipt of a refresh, allowed one status byte, then raised READY again. With no earlier completed send to acknowledge, the MCU could neither free a slot nor insert a proof between status and STARTED. The original expired at the 1,024-turn job deadline. An ACK from a previously completed send can still free a slot in other cases.

The candidate holds back status byte zero while the retaining refresh has a full queue. This lets the existing sender transmit an older result first. During a partial status it reserves the final slot for the last old-generation latch check. In the same scripted case the receiver got all five old-generation frames, the queue retired all five with deliberately invalid verdicts, and both launches completed. No test result was eligible for submission. The clean replacement control retained its four unsent clears and one canceled full latch. A repeated identical job did not relaunch.

Reserving space also means a full queue can now delay a refresh even with READY low. Without space from an ACK it can reach the same deadline. The change assumes an asserted result stays intact until collection. Physical latch retention, frequency of this overlap and time cost remain unmeasured. During reservation the extra high READY observations are counted in local RAM only. The older lower bound of one exported capture poll per active turn cannot be used with this candidate. Neither READY samples nor test frames count as unique valid proofs.

The isolated RV32I mailbox build grew from 27,744 to 27,820 bytes. Both builds retained the 2,560-byte session partition, 768-byte separation and 480-byte conditional stack bound. This comparison leaves the physical clock unbound. No firmware was deployed.

## Later status and discarded result candidates

A separate read-only welfare check saw a 57.8 °C reading 25 seconds old, a 22-second-old fan decision and all four tachometers at 2500–2600 displayed RPM. The miner had one observed UART owner. Compared with the failed endpoint, 287 reader seconds later the status count had advanced by 37 and the accepted count by 11, with no additional rejects. The recovery time and any intervening gaps remain unknown.

An overlapping same-boot interval from reader seconds 8359 to 12160 recorded 144 positive pool replies at reported difficulty one, 42 duplicates and 186 decoded results. Rejections, stale suppressions, difficulty changes and reconnects did not increase. The rate was 2.2731 difficulty units/minute with a conditional stationary Poisson 95% interval of 1.9170–2.6761. This window includes failed health observations. It cannot qualify a performance improvement.

During that interval 243 resynchronizations discarded 45,198 bytes. Cumulatively the installed reader reported 839 resynchronizations, 823 result candidate bad replies, 16 silent drops and 156,054 discarded bytes. Both byte counts equal 186 times their respective resynchronization counts. In this source each counted discard is at most 186 bytes, so all counted discards used that full length. This says nothing about bytes removed during ordinary header search, whether embedded bytes formed valid frames or whether any eligible work was lost.

The development reader now distinguishes the read returns containing the first and last status bytes from status decoding and statistics publication. A decoded temperature can no longer gain extra lifetime from waiting in the Lua buffer. The host cannot measure time spent upstream of the serial read from these timestamps. ARM Lua regression checks ran under emulation on the privately repacked image. No deployment occurred.

## Comparing retained good and bad result replies

A subsequent passive check compared two independently bounded histories on the running reader. Of the 12 retained bad result replies, 11 shared bytes 1–32 with a retained checksum-valid reply. Eight matched an earlier good prefix, two matched within the same timestamp second and one matched a later prefix. These bins allow overlap. Neither the received nor computed checksum of any matching bad reply equalled the corresponding good checksum. The checksum covers bytes 3–184, so the compared bodies differed somewhere beyond the common prefix. Only 20 of the 168 proof bytes are in that prefix. The difference could be in the remaining proof bytes or the final four covered bytes.

Over 471 reader seconds, 83 resynchronizations discarded 15,438 bytes. The reader also reported 25 more good result replies, seven more duplicates, one more stale suppression, 17 more accepts at difficulty one and no further rejects. That gives 2.166 accepted difficulty per minute (conditional stationary Poisson 95% interval 1.262–3.467). The retained histories omit most events. These counts cannot tell us how many distinct eligible proofs went missing or establish a performance change.

For the next reader experiment, compare each failed candidate with the preceding 12 good replies in processing order. Count the strongest match once per failure, distinguishing an identical 184-byte body, identical bytes 5–180, a common prefix alone, and no match. This can distinguish content changes without logging new payloads. It cannot establish ASIC origin, detect every later retry or resolve frame alignment on its own.

## Embedded frames and a reproducible reader defect

A later read-only snapshot stopped before the planned position histogram. The recorded fan decision was 75 seconds old against a 29-second preflight limit. Statistics and the UART temperature of 57.63 C were five seconds old. The four displayed speeds were 2525 to 2600 RPM. The status decoder also writes the displayed control temperature, so a fresh value does not establish a fresh decision. There was no retry.

Before that hold the reader reported 976 cumulative result resynchronizations, 972 embedded markers and 823 checksum-valid embedded candidates. No alternate shorter outer ending passed the 967 checksum tests. The reader discarded 181536 bytes and reported no embedded recoveries. Candidates can cross the 186-byte discard boundary. These are overlapping diagnostics, not distinct lost proofs. No exact offsets or embedded types were obtained.

The installed reader opens a single buffered Lua update stream and reads 256 bytes at a time. A local pseudo-terminal test with the extracted ARM Lua runtime reproduced a receive gap when the reader wrote and flushed a reply. With 372 bytes queued, the kernel returned 372 to the C library, Lua obtained 256, and the next read after the reply returned zero. Leaving the stream read-only during the test delivered all 372. Disabling buffering before first use preserved all 372 with a reply. Queues of 264 and 512 bytes also lost their excess 8 and 256 bytes respectively with buffered replies and none with the correction.

For two aligned 186-byte replies, the initial read retains 70 bytes of the second reply. Losing the rest puts a subsequent header at position 71 in that partial frame. Eight earlier bytes shift this to 63 if a write occurs at that read boundary. An earlier status alone need not trigger a write. The test isolates a software mechanism. It does not measure coalescing on the actual UART or establish the cause of any particular physical resynchronization.

Reproduce under Linux with QEMU user mode in firmware commit 1af2101 using `python3 -B scripts/test-serial-update.py /path/to/extracted-arm-root`. The native direct reactor uses descriptor reads and writes and has no shared Lua stream. Compare receiver byte continuity, status freshness and pool outcomes separately.

## Decision age after a delayed status

A separate passive observation showed the recorded fan decision had advanced by 300 seconds between snapshots taken 248 target wall seconds apart. Its age fell from 75 to 23 seconds. The temperature was 57.34 C at age 11 seconds and all four tachometers reported 2525 to 2625 RPM. This confirms a later decision. It cannot establish control cadence through the gap or successful physical application. The earlier failed observation remains excluded from qualification.

With no usable sysfs input, the installed reader can clear stale sensor data, advance its internal polling time and return without a new percentage after a previous valid UART temperature. A later UART decode can update the displayed control temperature before another decision. A stalled loop could also leave an old timestamp. The snapshot cannot distinguish these paths.

Firmware candidate 226ed9c preserves the temperature and reason at each command decision before helper execution. A non-temperature fallback uses -999 with an explicit reason. A later sensor read cannot rewrite this pair. ARM Lua checks covered a 70-second gap before a fresh decode, regular control turns during missing input, an urgent hot reading and a failed PWM helper. These are software observations only.

The longer same-boot interval from reader seconds 8359 to 13398 includes the earlier failed observations. At difficulty one, 191 accepts in 5039 seconds give 2.2743 difficulty per minute (conditional stationary Poisson 95% interval 1.9632 to 2.6207). There were 250 good result replies, 57 duplicates, one stale suppression, no new pool rejects, 390 resynchronizations and 200 job writes. The counters do not form a joined proof ledger. No difficulty changes or reconnects were recorded. This overlaps the shorter samples and supplies neither a matched control nor a measured efficiency comparison.

## Send a queued result before the first status byte

This direct G22 candidate leaves normal READY collection in place. Before a retaining refresh starts its status, if at least two slots are occupied and no occupied slot has completed a send, the existing result transmitter gets the opportunity first. Once an occupied slot has a completed send, the host can acknowledge it. Status may start without waiting for that acknowledgment when the original READY check allows it. An acknowledged slot can disappear before the next grant, so further sends remain possible. The original 1024-turn deadline still applies.

In a local run of the MCU foreground and native receiver, starting with three or four unsent results and filling to a fifth READY stopped the baseline before any result transmission. A threshold of three cleared those examples but failed when starting with two results and receiving three more. The threshold of two cleared all three scripted orderings. Each finished with two launches and five invalid-result acknowledgments. These are synthetic transport records with no eligible work. The threshold retains ordinary single-result launch priority. It is an experimental choice without a measured distribution of queue depths.

The test also reproduced a remaining stop with one queued result and four arrivals while status was partial. A full queue with asserted READY and no acknowledgment still stops. With READY low and four unsent slots, launch completed after one transmission without any acknowledgment. A previous send could also be acknowledged after the complete status. Clean replacement preserved four unsent clears. Sending a result first can cost 204 additional byte grants and may itself exhaust the launch deadline. There is no new mid-status wait for a free-slot capture, but the existing hardware behavior when all slots are full remains unverified.

The isolated RV32I link occupies 27812 application bytes, with a 480-byte audited peak stack and a 768-byte gap before the boot stack. Its clock provider remains unavailable. No physical commissioning, queue improvement or mining gain is established.

## Keeping first-send evidence through queue stalls

A retaining status can finish while the queue is full and READY remains asserted. The launch check and the normal foreground check each report an observation and a block in one turn. Export waits behind the unfinished launch. The earlier 32-row journal packs one pair per turn and can evict the first transmission before the acknowledgment that would free a slot.

In a hosted run with the direct G22 foreground and native receiver, 128 blocked turns generated 512 events. The previous journal consumed 129 rows and lost the first handoff. The candidate consumed two rows. With one extra pair before the stall it used three rows for 514 events instead of 129. In both cases the existing host trace reader consumed the complete stream through sequence 539 or 541 without a gap and checked each of the 512 callbacks against its sequence, job, turn, queue depth, event and empty result identifier. Both versions completed five synthetic handoffs, five invalid-result retirements and two launches.

The MCU stores up to 256 callbacks in a row. It distinguishes runs starting on the first or second poll. A change in turn pattern, job, depth, rescue count or intervening event ends a run. Earlier entries keep their original interpretation. These internal forms expand into ordinary events before transmission. The existing wire run encodes a different cadence and must not carry them.

This improves local retention only. Two events per 256-turn grant require roughly 65536 turns to drain 512 events even before competing traffic. An extended stall can still exceed the 106496-turn event lifetime or overflow the log. Censor gaps as before. Foreground turns are not milliseconds and repeated READY samples cannot count unique proofs. No production clock, physical execution or accepted-work gain is established.

## Can a late start explain the Timer0 count?

Two saved readings contained 7,026,776 and 7,153,225 services at Linux uptimes in [7054.82, 7054.83] and [7181.42, 7181.43] seconds. A separate constraint comes from the supervisor birth field of 2393 clock ticks in both receipts. Assuming 100 user ticks/s and truncation, the supervisor started before uptime 23.94 seconds.

The matching init script normally loads the MCU before starting the supervisor. Original startup zeroes Timer0 before publishing the application checksums. The following bounds require a fresh successful load with fresh checksum publication, counter zero after Linux boot and before supervisor launch, coherent reads and no later reset or wrap. The loader's four-second wait follows release. Release and counter initialization are separate events. A standalone status exit alone cannot establish fresh checksums.

| Interval | Mean Timer0 services per Linux second |
|---|---:|
| Counter zero to first observation | 996.0234 to 999.4163 |
| Counter zero to second observation | 996.0725 to 999.4056 |
| First to second observation | 998.7284 to 998.8862 |

The first and last rows cover adjacent intervals. The last row does not depend on boot timing. Dividing the first count by the shortest possible elapsed time, 7054.82 minus 23.94 seconds, gives the first upper bound without assuming a constant rate. Even allowing one service of phase, a perfect 1 ms counter would require initialization after uptime 28.043 seconds at the first reading and after 28.194 seconds at the second. That conflicts with the conditional boot bound. The measured shortfall against 1000/s is not a count of missed interrupts.

Under a separate constant-spacing model with fractional phase at both observations, a conservative outer interval for counter zero is 19.040 to 20.275 seconds after Linux boot. This extrapolation cannot independently establish the start. Neither the stock readings nor earlier hybrid Timer3 markers establish a worst-case latency for custom firmware.

For the next protected timing experiment, collect simultaneous Timer0 and Timer1 service totals across multiple Timer3 restarts, bracketed by Linux monotonic time. With a common periodic input and exact service ratios the prediction is 500 and 5000 per Timer3 period. At a hypothetical 500 ms restart and the measured short-interval average, Timer0 predicts 499.404. Timer1 would give 5000 if unaffected or about 4941 if it paid the same fixed extra time per service. These are comparisons between models. Interrupt handlers differ. Track restart phase and missed or pending interrupts separately before selecting a timebase.

## Longer installed-reader wall-energy comparison

A new read-only observation bracketed one cached miner snapshot with two Shelly readings on December 23. The same pre-beta Lua reader and original tuned G22 were running. No service, firmware, tuning or relay change was made for this endpoint. The later window includes the earlier fan response test and failed health checks. These adjacent windows share a boundary and overlap previously reported samples.

| Window | Reader seconds | Difficulty-one accepts | Work/min | Meter seconds | Wh | Mean W | Work/kWh |
|---|---:|---:|---:|---:|---:|---:|---:|
| Earlier | 5651 | 214 | 2.2722 | 5649.81 | 160.300 | 102.14 | 1335.0 |
| Later | 7265 | 266 | 2.1968 | 7268.20 | 205.675 | 101.87 | 1293.3 |
| Combined | 12916 | 480 | 2.2298 | 12918.00 | 365.975 | 101.99 | 1311.6 |

Both corresponding meter differences in the later interval were 205.675 Wh. Crossing endpoints gave 205.556 and 205.794 Wh. Cached counts were four and seven seconds old and can predate the meter brackets. Using an earlier reading that preceded the opening publication by more than two minutes increases the indicated energy to 209.247 Wh, giving 1271.2 work/kWh for the same count. This is a sensitivity check. Meter accuracy, internal sampling latency and uninterrupted load attribution are unresolved. Device identity matched within the new bracket. Earlier records omitted the device ID. Meter uptime, wall clock and energy were consistent across the intermediate meter trace.

The later conditional stationary Poisson 95% interval is 1.9407 to 2.4773 work/min, or 1142.5 to 1458.4 work/kWh holding indicated energy fixed. Relative to the earlier interval, the work/kWh ratio is 0.969 with an approximate independent Poisson interval of 0.809 to 1.160. Neither window is a matched beta.1 energy control.

There were 334 good result replies, 66 duplicate classifications, one stale suppression, zero new pool rejects and 600 resynchronizations in the later interval. Subtraction leaves 267 candidate frames versus 266 positive pool replies. Asynchronous replies, skips and pending submissions at either endpoint preclude treating that difference as a lost proof. No reconnects or difficulty changes were recorded.

Using the historical 249 accepts in 7211.59 seconds as a fixed planning reference, the later window would require 302, 377 or 502 accepts for 20%, 50% or 100% improvement. The gaps are 36, 111 and 236. These are count targets, not significance tests. The installed system provides a measured reference for a future direct-host comparison. No gain is attributed to an undeployed candidate.

## Accounting for the reader's complete result frames

A separate passive check stopped because the cached temperature was 44 seconds old against a 29-second limit. It was already 37 seconds old at publication. The recorded fan decision was 16 seconds old. Four tachometers reported 2625 to 2700 RPM. The check was not retried. Its partial counters cover the reader's lifetime and overlap the previous observations.

| Classification at 14692 reader seconds | Count |
|---|---:|
| Checksum-valid result replies | 713 |
| Classified duplicates | 163 |
| Skips | 7 |
| Positive pool replies | 541 |
| Negative pool replies | 2 |

Of the duplicates, 157 were adjacent repeats and six used a repeated submission key. Four skips were unknown results and three were current-job mismatches. Both rejects reported job not found. No pending timeouts or reconnects were recorded. The 543 inferred insertions into the pending table equal the number of pool replies in this snapshot. This equation does not identify which earlier interval contained a particular skip, validate duplicate identities or count ASIC-generated proofs.

At fixed difficulty one and the historical 249 in 7211.59 seconds reference, a 20% increase over this exposure would require 609 accepts. Even a hypothetical positive reply for every decoded frame outside the duplicate classification gives only 550, leaving 59. This deliberately optimistic count is conditional on the observed classifications. It is not a reason to submit stale or invalid work. Investigate duplicate classification, losses before successful decoding and production of useful work before investing in post-decode retries.

The experimental reader now checks write and flush return values separately from pool replies and records outstanding and abandoned submissions. The direct host preserves separate diagnostic totals on failed teardown without turning unresolved submissions into credit. No candidate was installed for this observation.

## Two accepted proofs from one hybrid work dispatch

In the December 4 V8 hour, generation 63 earned **two difficulty-one credits**. Both submissions shared the original work digest, pool generation and job ID. They had distinct nonces, proof digests, result digests and submit IDs. Both independently matched only generation 63.

| Host event in seconds from dispatch 63 | First proof | Second proof |
|---|---:|---:|
| ACK enqueued | 2.99 | 20.42 |
| Submission | 3.25 | 20.67 |
| Positive pool reply | 3.48 | 20.85 |

The second ACK enqueue followed dispatch 64 by 150 ms. That dispatch had the same height and pool generation but a different pool job ID and work digest. Equal height alone cannot establish validity. Neither the ACK gap nor the late observation dates extraction or proves that hashing continued after the first ACK.

### Grouping by independently matched origin

For each run join the independently verified result digest to its host candidate, then group by the sole matching generation. Order by observation and join pool responses through the submitted result. Check distinct proof digests within each run. A late first is the first observed proof for its origin seen under a later generation. Additional proofs follow an earlier observation for the same origin.

| Hybrid run | Dispatches | Verified proofs | Origins with proofs | Late first | Additional | Credits on additional |
|---|---:|---:|---:|---:|---:|---:|
| V7 initial | 27 | 14 | 11 | 3 | 3 | 0 |
| V7 later | 25 | 13 | 10 | 0 | 3 | 0 |
| V8 hour | 149 | 57 | 51 | 5 | 6 | 1 |

All 12 additional proofs appeared under later generations. Eight other late observations were the first result seen for their respective origins. Of 20 late matches, two earned credit. The other credited late match was the first observed proof for V8 generation 148. These data provide no basis for submitting quarantined results.

For the direct pair, keep observation generation distinct from verified origin. A one-credit cap per dispatch would have excluded a real acceptance on this historical trace. Preserve clean replacement, session, expiry, uniqueness and final send checks. In a direct trial distinguish a second extraction observed before replacement from an older proof first seen after replacement. The hybrid evidence cannot establish the incidence of either behavior on the direct pair.

## V8 proof tags replayed through direct ARM admission

The recorded hybrid dispatches and replies were replayed offline through the direct admission function under QEMU with the real work verifier. The replay used all 149 work frames and 57 result frames, checked in order against the host digests. Session, start confirmation, eligibility, height and deadlines were synthetic to isolate the choice of tag. The commit sink recorded the selected job in memory only.

| Input | ARM result |
|---|---|
| 46 current matches, observed job tag | 46 admitted |
| 11 prior matches, observed job tag | 11 invalid |
| Same 11, independently verified original job tag | 11 admitted |
| Same 11 original tags behind a clean cutoff | 11 stale |

Two of the 11 received positive pool replies in the hybrid run. No direct loss rate follows. The hybrid log cannot establish the tag a direct MCU would have sent or whether direct clean flags and deadlines would have permitted these proofs.

A separate read-only diagnostic projected each late case into two started jobs. It found the unique older origin in all 11 and returned no candidate for a different session, clean cutoff, expired origin or additional matching job. The projection omits intermediate jobs. This diagnostic never commits or acknowledges a proof.

Keep the original tag for lifecycle, retries and ACKs. Preserve a separate verified origin for eligibility and credit. Changing only the verifier would leave preview, pending storage, durable receipt lookup and scoring inconsistent. Until both identities survive those paths, retain the current rejection behavior.

## Later installed-reader energy and delivery window

At the December 23 10:28 UTC endpoint the same pre-beta reader and original G22 reported 57.37 °C, four fans at 2525–2600 RPM and one observed UART owner. No change to clocks, services, firmware, cooling or relay during this endpoint. The installed host reported difficulty one with unchanged difficulty and reconnect counters.

| Interval | Reader seconds | Accepted D1 | D1/min | Meter seconds | Wh | Mean W | D1/kWh |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z to AC | 2940 | 107 | 2.1837 | 2939.08 | 83.366 | 102.11 | 1283.5 |
| B to AC including earlier windows | 15856 | 587 | 2.2212 | 15857.08 | 449.341 | 102.01 | 1306.4 |

The final 49 minutes included 136 good result replies, 29 duplicate classifications, 107 additional accepts, zero additional rejects and zero additional stale suppressions. The duplicate classification alone does not establish unique lost work. Resynchronizations fell from 600 in 7265 s to 161 in 2940 s, or 4.96 to 3.29 per minute. Accepted difficulty per minute moved from 2.197 to 2.184. These adjacent periods provide no evidence that reducing resynchronizations alone would restore proportional throughput. They do not isolate a causal effect.

For Z to AC the conditional Poisson 95% interval was 1.790–2.639 D1/min, equivalent to 1052–1551 D1/kWh at fixed measured energy. The opening and closing publications were seven and six seconds old. Opposite meter brackets give 83.247–83.485 Wh. This spread excludes unknown meter accuracy and sample latency. The combined window includes earlier diagnostics and a fan intervention. Meter continuity relies on the designated mapping and advancing clocks and cumulative energy. These are reader-reported credits.

Against the historical 249 D1 in 7211.59 s, the combined point estimate was +7.2% with an approximate independent Poisson log-ratio 95% interval of −7.6% to +24.4%. The observed count fell 70, 235 and 508 D1 short of the +20%, +50% and +100% point targets. Conditions were unmatched. No target is established. A provisional +30% efficiency comparison against B to AC would require 1698.3 D1/kWh.

## Can a constant Linux clock error explain Timer0?

Under a constant relative clock rate, the answer is no. The original MCU recorded 126,449 Timer0 services over 126.59–126.61 Linux seconds in the F–G observations. Exactly 1,000 services per controller second would require Linux to run 1,107–1,281 parts per million fast, allowing one service of phase. The longer B–AC observation permits at most 30.14 ppm fast.

| Observation window | Linux seconds per controller second, deviation in ppm |
|---|---:|
| B–C before the timer observations | −104.58 to +94.56 |
| F–G around the timer observations alone | −4022.24 to +4328.76 |
| Z–AC after the timer observations | −192.51 to +203.91 |
| B–AC spanning the full interval | −34.89 to +30.14 |

For each observation use the controller monotonic timestamp after the first meter response and before the second request. These enclose the miner read. Use the first and last Linux uptime stamps inside the sample. For earlier and later samples, divide the outer Linux span minus 10 ms by the outer controller span for a lower bound. Divide the inner Linux gap plus 10 ms by the inner controller gap for an upper bound. The 10 ms allows for uptime truncation. All fifteen pairwise comparisons across B, C, F, G, Z and AC intersect. The combined range implies 998.694–998.916 measured services per controller second. These are timing bounds under a model, not statistical confidence intervals.

Both non-overlapping comparison windows separately exclude the required constant offset. B–AC contains F–G and is not another timer trial. F–G alone allows a transient clock change. The calculation assumes one boot, continuous controller monotonic time comparable across processes and coherent counter reads. Neither device is an absolute calibration reference. No missed-interrupt count follows.

For a future protected run at the same observed count, an independent elapsed-time lower bound above 126.450 seconds would exclude exact 1 ms spacing even without extrapolating clock stability. With a nominal 126.590 seconds this leaves less than 140 ms for all uncertainty in that lower bound. Use closely bracketed counter observations and compare Timer0 and Timer1 across Timer3 restarts. Retain independent protection and existing deadlines.

## Shared restart as a possible amplifier of timer reload semantics

The recovered initialization writes 200000, 20000, 4000000 and 100000000 for channels 0–3. The interrupt handler samples pending flags separately and posts a Timer3 notice. Foreground code later writes control 0 then 3. Whether that sequence discards partial periods is unknown.

Assume for this comparison only a 200 MHz input relative to the controller clock, the constant Linux clock scale bounds above, and exactly one timely service per expiration. Without a phase reset, the minimum Timer0 increments over F–G would be 126586 for period N or 126585 for period N+1, versus 126449 observed. Changing the inclusive counting convention alone cannot explain the difference under these assumptions.

With a common phase origin and period N+1 the nominal last edge of each faster channel trails the first Timer3 expiration by a different amount. For a load ratio k, the offset is k(N+1) minus (100000000+1), or k−1 input clocks.

| Channel | Nominal edge | Offset in clocks | At modeled 200 MHz |
|---|---:|---:|---:|
| Timer2 | 25 | 24 | 0.120 µs |
| Timer0 | 500 | 499 | 2.495 µs |
| Timer1 | 5000 | 4999 | 24.995 µs |

A restricted sensitivity test assumes simultaneous phase cancellation and restart between zero and 4999 clocks after Timer3, no disabled dwell, no pending carry or service lag, and an edge exactly at cancellation counted first. The upper bound is chosen at the last modeled threshold, not measured. At most 254 resets fit across the observation, including partial endpoint periods. Period N could discard at most 6.35 Timer0 periods of fractional progress. For N+1 to fit, **133–166 resets would have to precede the 500th Timer0 edge**. These are necessary model conditions, not measured reset counts.

For the latter bound, let P=200001. Elapsed input clocks minus 126449P equal discarded phase plus the change in endpoint phase, whose magnitude is less than P. Each early reset discards at least P−499 clocks and less than P. Each remaining reset discards at most 4500 clocks. Apply the lower and upper elapsed bounds to these inequalities.

A discriminating trace should identify actual phase cancellation separately from the interrupt notice and control writes. Under the stated model, a complete common period with only 499 Timer0 expirations cannot have 5000 Timer1 expirations. Such an observation with service completeness and boundaries verified would reject the model. Track pending carry, disabled dwell and interrupt delays before interpreting service counts as expirations. Equality ordering, input frequency and reset semantics remain unresolved. No change to runtime timing or protection follows.

## A valid origin does not restore elapsed assignment time

The V8 hour recorded 37 positive pool replies. Join the result digest to the submitted work, proof digest and response ID, then date each submission from the original logged pool notification. Seven submissions occurred at age 28.2 seconds or later, five at 29.7 seconds or later and three at 30 seconds or later. These sets overlap.

| Origin and observation | Dispatch | Next notification | ACK enqueue | Submit | Positive reply |
|---|---:|---:|---:|---:|---:|
| 63 under 63 | 10.17 | 30.29 | 13.16 | 13.42 | 13.65 |
| 63 under 64 | 10.17 | 30.29 | 30.59 | 30.84 | 31.02 |
| 148 under 149 | 0.16 | 29.31 | 29.61 | 29.86 | 29.99 |

All times are seconds from the original notification in the buffered host log. The second generation 63 submission was only 20.67 seconds after dispatch. Using that interval as assignment age would overstate remaining time by 10.17 seconds.

The bounded direct worker sets 30 seconds from registration, enters drain with 1.8 seconds remaining when that assignment controls the deadline and reserves 300 ms for stopping. Drain stops launches and refreshes while servicing pending work. Earlier outer bounds can shorten the window. In both late-credit cases the next logged notification followed the 28.2-second threshold. Holding the logged timings fixed and applying that assignment deadline, neither later launch fits and both submissions pass the 29.7-second supervisory cutoff. The second 63 submission also exceeds the original 30 seconds.

The earlier-origin test establishes correct routing under controlled eligibility. It does not show recoverable credits on this historical timeline. Clean flags were absent from the saved events, and arrival times, dispatch timing and MCU behavior may change under the direct host. The figures are not predicted losses. Measure notification to dispatch, time to first extraction and remaining validity at submission separately. Keep original expiry and protective stop margins.

## Earlier proofs cluster immediately after work acceptance

Three archived hybrid runs separate by proof origin when measured from the host's work acceptance record to ACK enqueue. Each proof was matched independently against dispatched work. Times are rounded to milliseconds.

| Run | Earlier origin | Earlier range (ms) | Current origin | Fastest current (ms) |
|---|---:|---:|---:|---:|
| V7 initial | 6 | 20–40 | 8 | 1740 |
| V7 later | 3 | 40–50 | 10 | 570 |
| V8 hour | 11 | 30–40 | 46 | 1680 |

For each proof, subtract the work_accepted timestamp for its observed generation from the cmd05_enqueued timestamp. Partition by whether the independent match equals that generation. In V8 nine earlier results took about 30 ms and two took 40 ms. Adjacency alone is common in both groups.

The V8 receive stream accounts for 12,994 bytes in order, including an eight-byte initial reply, 149 sensor and acceptance pairs of eight bytes each per frame, and 57 results of 186 bytes. Each result matches its recorded digest. The stream lacks byte timestamps. For jobs 89 and 105 the result frames begin at offsets 7756 and 9314. ACK enqueue at ages 28.88 and 28.92 seconds cannot settle whether the host first saw either frame during a 28.2–28.9 second listening window.

Prioritize observing the replacement boundary. For each earlier match, order MCU extraction, enqueue and first transmit against acceptance of the new work. A pre-replacement enqueue followed by post-replacement transmission would demonstrate queue retention. A later extraction requires checking when the result became visible to the MCU. Preserve observation gaps. Host timing alone cannot distinguish buffered delivery from late extraction. Keep checking proof origin and pool eligibility independently of timing. This selected hybrid sample supplies no latency threshold for rejecting work and no estimate of throughput gain.

## V8 stops polling between results and new work

The hour-v3 candidate MCU image matches V8 (SHA-256 prefix 1941ad3ff204b35d). In the corresponding source, async_poll_once collects a single frame, clears READY, sends it and enters ACK_PENDING. A valid ACK enters IDLE and emits the next ARM marker. Neither phase polls ASIC READY. Only the first staging checks for READY low. Subsequent staging writes work and RUN, replies with work acceptance, then allows polling. There is no MCU software proof queue in this implementation.

Of 57 results, 56 had a subsequent dispatch. Match each successful next ARM witness by generation, then take the interval from its logged observation to the logged pool notification selected for that dispatch. Count zero if the notification was already logged. Both endpoints fall inside the period without READY polling for positive intervals. The dispatch timestamp follows serial flush and would overstate the known interval.

| Next assignment outcome | Transitions | Positive intervals | Logged seconds |
|---|---:|---:|---:|
| Earlier proof origin | 11 | 11 | 232.61 |
| Current proof origin | 19 | 13 | 143.02 |
| No observed proof | 26 | 21 | 245.49 |

The positive spans total 621.12 s of the 3,600.09 s host window (17.25%). Allowing 10 ms per positive span for host uptime quantization gives approximately 620.67 s. This measures a subset of time without MCU proof polling. ASIC activity, result availability and recoverable work during these spans remain unknown. These spans overlap earlier ACK-to-dispatch accounting.

All 11 earlier-origin results followed spans of 1.59–29.65 s. V8 collected them after work replacement. Its software could not have queued those frames before replacement. To distinguish retained READY from later completion, prioritize observing READY before staging and at the first poll after RUN, with generation and extraction order, once qualified. Keep the direct runtime's separate queue analysis independent.

## Fixed Timer0 conversion cannot qualify from the existing pair

Even assuming no drift, no missed services and perfect Linux/controller rate agreement, the two saved Timer0 readings admit both of these periodic clocks. Each sample is half a tick past an edge. For each row use the difference of the sample times divided by 126,449 as the tick period. Subtract 7,026,776.5 periods from the first sample to get the implied zero.

| First uptime (s) | Second uptime (s) | Implied zero (s) | Seconds for 59,800 ticks |
|---:|---:|---:|---:|
| 7054.8260 | 7181.4220 | 19.880704 | 59.869519 |
| 7054.8205 | 7181.4295 | 19.152793 | 59.875667 |

Both fit the recorded 10 ms bins and allow over four seconds before the supervisor birth bin. One common clock offset with unit slope encloses all six saved outer uptime windows inside their controller brackets. These are examples consistent with those timing constraints, not reconstructions of the oscillator or boot sequence.

The same integer count spans durations differing by 6.148 ms within a 60 s trial. Any single conversion of that count therefore errs by at least 3.074 ms in one example. This exceeds the project's 2 ms experimental margin without assuming any clock instability. A fitted correction from this pair cannot qualify the elapsed-time provider.

At the same 126.60 s calibration duration, a symmetric elapsed uncertainty of ±4.22 ms would consume the entire 2 ms allowance over 60 s even with exact tick phases and zero drift. With ±10 ms the corresponding idealized calibration needs at least 300 s. Neither suffices by itself to establish worst-case service gaps. Prioritize tighter independent timestamps and observation across restarts in the next protected measurement. No changes to runtime or protection.

## Can paced retransmissions alone postpone the observed status reports?

The held 180 s observation failed its final health check and remains excluded from qualification. Its 307 UART interrupt increments occupy 51 of 360 sampling intervals. The reconstructed Timer1 handler only decrements an armed reply countdown above one. A result transmission reloads 751, so returning to one by this route requires 750 decrements. A reset and fresh arm can skip that wait. Timer1 has no continuous service total on this path.

Consider seconds 1 through 173 relative to the initial interrupt observation. With stable target wall time this interval lies inside the two saved statistics publications. Assume at least 171,656 Timer0 countdown decrements (998/s over 172 s), at most 26 periodic reloads, no other modifications or races and at most 5,000 ticks of net countdown increase. The reader counted 26 statuses. The reload bound assumes complete timely reception, and the Timer0 rate comes from a different window as a sensitivity choice.

Even granting all 26 reloads, the remaining 171,656 − 26 × 5,000 − 5,000 = 36,656 ticks require at least **734** additions of 50 ticks each.

For each interval with an interrupt increase, take the earlier poll's start through the later poll's upper time bin edge. Expand both ends by the radius below. Allow every positive interval in the entire trace, including transmit activity, and any number of sends per interrupt. Require every modeled send to lie within this union. Place sends at the earliest permitted time at least 74 ms after the previous one. Moving any placement earlier cannot reduce subsequent room.

| Assumed association radius | Maximum sends spaced at least 74 ms apart |
|---:|---:|
| 50 ms | 429 |
| 100 ms | 467 |
| 250 ms | 619 |
| 500 ms | 883 |

At 250 ms the paced-only explanation falls short by 115 sends. The first whole-ms radius admitting 734 is 364 ms. Neither radius is a measured UART latency. The spacing assumes timely Timer1 service near 10 kHz and excludes fresh arms. A missing interrupt association, faster sends, missed status frames, stalled countdown or different Timer0 service can change the conclusion. No loss count follows.

For a protected follow-up distinguish fresh arms from countdown-driven sends, and count periodic reloads and time held at one alongside received bytes. A pair of stock Timer1 countdown reads cannot establish interrupt service totals.

## Timer3 across V7 waits for new work

Two historical marker gaps separate timer service from proof polling. V7 increments its Timer3 service count even in IDLE. It publishes a timer marker only while running or awaiting acknowledgment. Its proof poll requires RUNNING. A quiet marker during IDLE therefore cannot be interpreted as a stopped timer.

| V7 capture | Generations | Counter | Outer seconds | Enclosed waits | Conservative wait seconds | Remaining seconds |
|---|---|---|---:|---:|---:|---:|
| Initial | 6 to 18 | 293 to 840 | 273.793634 | 9 | 200.949999 | 72.843634 |
| Later | 11 to 16 | 519 to 720 | 100.601611 | 4 | 73.609999 | 26.991611 |

Use adjacent valid timer markers. Bound the window from the beginning of the first read through the return of the second. Within that window count only the intervals from a validated next ARM observation to a later host registration of the job actually dispatched. Subtract 10 ms plus 1 ns per interval for host timestamp quantization. Assume comparable advancing Linux clocks without suspend or a time step, coherent cumulative counts and ordered host records. The observed outer rates are about two services per second.

If all N increments happened outside k waits, even granting one immediate edge in each remaining segment, the minimum interservice spacing within segments could be at most remaining time divided by N − (k + 1). This yields 135.65 ms and 137.72 ms upper bounds. A 500 ms periodic model frozen through these waits cannot reproduce either capture. Even with only 250 ms minimum spacing, at least 246 and 89 increments respectively would fall inside waits. The spacing assumptions are sensitivity tests. The captures cannot exclude bursts or determine individual edge times.

For a protected timing experiment retain a cumulative service count across acknowledged idle and active work. Use separate phase observations for proof polling. Suppression of timer markers during idle obscures service timing. Neither marker continuity nor a timer count demonstrates ASIC activity, independent clock accuracy or autonomous shutdown.

## Installed reader reply accounting over two consecutive intervals

December 23, 2026. The same pre-beta Lua reader and original G22 remained in service. These are passive counter differences at unchanged difficulty one. Each endpoint had two read-only meter samples bracketing the miner observation.

| Interval | Reader seconds | Good replies | Duplicates | Accepted | Wall Wh |
|---|---:|---:|---:|---:|---:|
| M27 to M30 | 2940 | 136 | 29 | 107 | 83.366 |
| M30 to M31 | 3654 | 172 | 38 | 134 | 103.612 |

Neither rejects nor stale suppressions increased. Across 6,594 reader seconds, 308 good replies minus 67 duplicates equals 241 accepts. The cumulative discrepancy of four replies after accounting for those categories was unchanged. This is aggregate accounting. It cannot identify individual proof origins, measure unsent clears or establish that eliminating retries would generate more work.

M30 to M31 yielded 2.200 accepted difficulty/minute (conditional Poisson 95% interval 1.844–2.606), approximately 1,293 accepted difficulty/kWh and 102.11 W over 3,652.8 meter seconds. The successive rate ratio was 1.008 (approximate 95% log-rate interval 0.782–1.299 assuming independent Poisson counts). Both periods used the same implementation. No custom performance gain follows from this comparison.

## Three separate host effects measured on December 24

The physical G1 Mini ran these tests using its installed Lua runtime and private pseudo-terminals. The mining reader stayed in place. Synthetic traffic never went to the G22. The measurements distinguish three effects that would otherwise be easy to confound in a mining comparison.

**Where unread data sits.** Queue 372 bytes and read 256. With default buffering, the kernel reported zero bytes via FIONREAD while stdio held 116 unread bytes. With buffering disabled before stream use, the kernel held 116 and stdio held zero. A second read recovered the exact 116 bytes in both cases. There was no intervening write. A zero kernel count alone cannot identify an empty receive path.

**When parsing resumes.** A reduced parser received an eight-byte status and a complete 186-byte result with valid CRC in one read. We imposed three empty reads followed by another status. A single pass left the entire result pending until more data arrived. The elapsed time from the first read returning to flushing the good reply was 470 ms with default buffering and 480 ms unbuffered. Allowing a second pass sent the reply before more data arrived, in 30 ms in both modes. Each combination ran once at 10 ms resolution. The imposed silence determines much of that difference. We have no estimate of how often the real UART delivers this pair together.

**How long a requested 5 ms wait takes.** The host ran 16 blocks in immediate, delayed, delayed, immediate order, each trial on a fresh unbuffered pseudo-terminal. We bracketed the decision and optional nixio.nanosleep(0, 5000000) call with CLOCK_MONOTONIC, then timed hex conversion, write and flush together. The peer verified the exact eight-byte good reply after timing stopped. All 64 replies matched.

| Elapsed microseconds | Minimum | Median | 95th percentile | Maximum |
|---|---:|---:|---:|---:|
| Immediate through flush | 86 | 155.5 | 359 | 501 |
| Delayed wait alone | 5066 | 5095.5 | 5504 | 5846 |
| Delayed through flush | 5222 | 5314.5 | 5755 | 6015 |
| Added time per adjacent pair | 4918 | 5136 | 5601 | 5917 |

To reproduce the table from the [64 timing observations](reader-reply-timing.csv), sum the last two columns for each total. In each consecutive nonoverlapping pair subtract the immediate total from the delayed total. For each 32-value series use the mean of sorted positions 16 and 17 for the median and position 31 for nearest-rank p95.

These times end at the host flush. They cannot date MCU receipt, reconstruct the earlier mining run or establish a gain in accepted work. Compare buffering, parser scheduling and reply delay separately with job policy and hardware settings held constant.

## Nonce lookup across three historical hybrid runs

Keep the middle-four-byte lookup when choosing candidate work for verification. In the two [V7 runs](sustained-custom-rescue-results.md) and the [V8 hour](one-hour-asic-work-result.md) on December 4, **20 of 54 historically accepted results** had no four-byte nonce prefix in common with the original work seed. All 20 matched bytes 3 through 6 instead, counting from one.

| Capture | Assignments | Proofs | Accepts | Middle only, proofs | Middle only, accepts | Earlier origin, proofs | Earlier origin, accepts |
|---|---:|---:|---:|---:|---:|---:|---:|
| V7 initial | 27 | 14 | 7 | 1 | 0 | 6 | 0 |
| V7 later | 25 | 13 | 10 | 7 | 6 | 3 | 0 |
| V8 hour | 149 | 57 | 37 | 20 | 14 | 11 | 2 |
| Total | 201 | 84 | 54 | 28 | 20 | 20 | 2 |

For each returned frame, compare its eight-byte nonce at offset 4 with each work seed at offset 242 issued in that run through the observation generation. The Lua lookup uses the full value, six-byte prefix, four-byte prefix and separately tagged middle four bytes. Independently apply the native lane-aware cycle verifier to each issued challenge and the returned proof. Both methods identified the same single generation for each proof. Compare result frame digests with positive pool replies to count accepts. The middle-only and earlier-origin columns overlap by one proof with no credit.

Of the 84 proofs, 64 matched the generation current at observation. Another 14 matched one dispatch earlier, four matched two earlier and two matched three earlier. Preserve work history across replacement bursts. A verifier restricted to the observation generation cannot establish those 20 earlier origins. Check pool eligibility separately before submission.

This is a retrospective comparison using all issued work up to each observation. It does not reproduce live pruning, deadlines or duplicate suppression. The absence of competing aliases in these captures gives no general uniqueness guarantee. No additional mining credit or speedup is claimed.

## Verification cost on the physical G1 host, December 24

The 30-minute retention setting would have covered a median of 66 work dispatches at the 57 proof observations in the V8 hour. The range was 3 to 76, with 40 observations above 32. This is a count from dispatch timestamps, not measured Lua table occupancy.

We ran two short CPU tests on the same G1 boot with the installed service unchanged. The first used the default compiler settings for the project ARM verifier module. The second added `-O2` to the same GCC 15.2 build. Each ran under installed Lua at nice 10. Both checked the archived generation 83 result against 80 distinct work challenges from generations 83 through 4. Only generation 83 verified in the preliminary check. No mining serial device, pool connection or power control was used by either test.

For each depth, populate the reader's retained table with that many of the most recent entries, using distinct assignment keys. Time the Lua verification function with Linux CLOCK_MONOTONIC. It checks the selected challenge first and checks the remaining entries for competing matches. Timing includes conversion of the result table to bytes and excludes table setup, serial I/O and pool submission. Alternate ascending and descending depth sweeps eight times per build. Each cell reports the minimum / median / maximum across 16 observations, in microseconds.

| Retained entries | Default build | Optimized build |
|---:|---:|---:|
| 1 | 659 / 661 / 771 | 259 / 261 / 313 |
| 4 | 2074 / 2110.5 / 2778 | 682 / 695.5 / 741 |
| 16 | 7739 / 8040.5 / 9319 | 2379 / 2396.5 / 3162 |
| 32 | 15314 / 15529 / 16924 | 4657 / 4740.5 / 6085 |
| 80 | 38054 / 40489.5 / 43358 | 11559 / 11921 / 14420 |

At 80 entries the median fell by 28.57 ms (70.6%). Keep the history checks in the optimized candidate. Even the optimized scan can occupy the reader for more than 10 ms. Measure the interval to the next serial read during real work before choosing a separate verification worker.

The builds ran sequentially with a repeated proof and warmed inputs. Scheduling and cache state may differ. The maximum is an observation, not a deadline guarantee. These runs establish host-side execution cost only. They provide no estimate of additional pool credits, measured wall energy or sustained mining performance.
