# When identical host traffic hides a queued result

Two synthetic instruction-replay pairs produced the same sequence of host messages and MCU output bytes within each pair. A second result was absent in one run and copied into a queue slot in the other. Only the internal state distinguished the outcomes. This establishes an observability limit for the original MCU. Physical frequency, valid proof origin and accepted work lost remain unknown.

## Two orderings

| Input order | With no second result | With B already queued behind A |
| --- | --- | --- |
| A sent, positive reply, transmit poll, valid replacement | A retired | A retired. B inherited the remaining retry countdown. Replacement cleared B before its first send. |
| A sent twice, one positive reply for each copy in separate polls | A retired, second reply had no successor | The first reply retired A. The second advanced the consumer over B before its first send. |

The fixture starts a fresh send at timer 1 and reloads 751 after a completed send. Physical tick duration is unknown. A replacement handled before the next transmit poll can clear a result even at timer 1. Neither the result tag nor the queue slot appears in the ordinary [positive reply](ack-nack-behavior.md).

## Accounting across the fixtures

The internal replay supplied 723 probe records and 187 action boundaries. The common trace covered both original and fixed 2100 MHz instruction fixtures. Fifteen scripts began with an empty queue. Their 27 generation rows contained 35 READY reads, 24 copy-and-clear paths, 24 committed slots, 18 first completed sends and four retries. Seventeen slots retired by reply after a send, two by reply before a send, one by replacement after a send and four by replacement before a send. Peak depth was two. These selected cases measure test coverage. Computing a physical loss percentage from them would be misleading.

A separate capacity test began with 63 seeded slots of unknown origin. At full occupancy a copy could overwrite the oldest slot before the capacity check, without a new commit. A commit-only observer misses that case. A READY latch retained across launch also leaves production generation unresolved. Host queue depth measures a different buffer.

## Reproduce the reduced comparison

Run **python3 -B paired_queue.py** from this directory with Python 3.9 or newer. The [standalone model](paired_queue.py) supplies both orderings with and without B. It checks scheduling logic only. The wider instruction-replay totals above require separately archived fixtures.

The tuples show sent tags, unsent retirements by reply, unsent clears and replies applied to the wrong already-sent slot. Only the synthetic oracle knows which result a reply concerns. The scheduler never uses that label.

* Arming the next slot immediately lets B send before replacement in the first ordering. In the repeated-A ordering it lets the second reply for A retire an already-sent B.
* Refusing to retire an unsent slot and retaining the countdown after a retry moves the second loss to replacement. A sufficiently late reply for A can still retire a sent B.
* Replacement before the next poll always wins. No policy here resubmits cleared work, delays clean replacement or sends extra acknowledgments.

The next physical discriminator is a generation and slot ledger covering copy, commitment, completed transmission, retries, actual consumer advancement and replacement. Censor missed records and unresolved concurrent updates. Correlate only independently validated results with pool replies. A quiet progress register cannot establish idle time.

## What a counter window can recover

The [offline counter reader](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/35) targets an experimental four-slot queue with result-specific acknowledgments. The original MCU does not emit these snapshots. The queue model above and this custom protocol answer different questions.

A foreground turn freezes cumulative counters after queue service. Three pages share the same snapshot turn and last event sequence. Compare only two complete, coherent snapshots from a continuous, independently identified session. Record lost packets, source overwrites, expired pages and a missing tail separately. A gap invalidates attribution by individual event across that gap. Complete counter endpoints can still constrain totals.

1. Compute opening and closing depth. Cumulative enqueues less ACK retirements, sent clears and unsent clears must equal depth. Expiry stops normal reporting.
2. Cumulative enqueues less first complete UART handoffs and unsent clears give outstanding unsent depth. The last byte handed to the UART does not prove physical receipt. A partially written first frame is still unsent by this definition.
3. Every unsent slot is immediately due. The transmitter chooses the oldest eligible result ID, clean replacement removes a prefix of generations and an ACK requires a prior complete handoff. Remaining unsent results therefore form a suffix of enqueues. The number of interval enqueues still unsent is exactly the smaller of final unsent depth and interval enqueues. Different arbitration or replacement rules require a new argument.
4. Track blocked positive READY observations separately. A full queue can leave the same latch visible on another poll. Clean cancellation can cause a separate discarded copy before a new launch. A stalled status transmission can separate those events across a counter boundary.

For example, two synthetic foreground replays each covered 163,840 turns between the first and last complete snapshots. There were 163,854 polls, 159 positive observations, 159 normal extractions, 159 enqueues, 159 first handoffs and **161 retirements**. Two previously sent results were still queued at the opening snapshot and nothing remained at the end. Both traces reconciled even with intermediate snapshots omitted from the calculation. The synthetic ACK source supplied no pool evidence. A proof's eligibility still requires its content, applicable assignment and validity at the time of submission.

## Can a second reply retire the wrong result?

A saved instruction replay of the original queue and a coupled replay of the custom controller share one important ordering. Result A is sent, result B is queued, A is sent again and two replies to A arrive while B is unsent. In the original replay the two 186-byte transmissions were identical. Each reply advanced the consumer and the queue emptied without transmitting B. The replay driver knows the source of each reply. That identity is absent from the original reply on the wire.

In the custom replay an acknowledgment names a session, job and result. The first reply retired A. The second was ignored, left the work lease unchanged and left B queued with zero attempts. B was then transmitted and retired by its own reply. The two results came from different archived work headers. A separate test delayed a reply into the middle of a retry. Retirement waited until the complete frame had been handed off. With clean cancellation after A had been submitted, the queue cleared the sent A slot and a late A reply left the already-sent B slot intact.

Five conditions covered prompt delivery, a missing first reply, a reply during retry, a clean cancellation and both replies after retry. Each ran with optional observer transmission enabled and muted. Queue bookkeeping and local tracing stayed active in both. Every retry began 32,768 foreground turns after the first complete handoff. Each of the ten runs produced two correctly attributed submissions to a simulated pool. The output checks matched the synthetic pool job IDs, request IDs and height, plus the archived nonce and all 42 proof words for each work header. A different two-job test confirmed that a queued submission was suppressed when clean replacement arrived before writing. A submission sent without a reply before reconnect remained unknown.

These tests use simulated registers, drain receipts, timing and pool replies. The custom test relay can hold back entire acknowledgment frames while allowing later traffic to pass. That deliberate reordering and synthetic congestion reproduce a specific ordering. They do not estimate its frequency on a physical UART. The two implementations differ in workload, clocks, job history and packet layout. This establishes queue behavior in each replay and cannot quantify a mining gain.

### Can the observer delay a result?

Yes, in a coupled timing model. Four schedules each varied a single READY insertion across 256 consecutive foreground turns near a diagnostic export opportunity. Every offset ran twice with the same offered traffic. One run transmitted the optional diagnostic packets and one muted them. Both retained in-memory tracing. The fixture used eight foreground turns per simulated millisecond. A result occupied 204 bytes and a diagnostic packet occupied 56 bytes.

| UART allowance per turn | Query opportunity after the first notification | Completed pairs | Earlier / same / later last result byte with export | Change in completion turn |
| ---: | ---: | ---: | ---: | ---: |
| 4 bytes | 80 ms | 256 | 0 / 243 / 13 | 0 to +13 |
| 4 bytes | 31 ms | 256 | 0 / 243 / 13 | 0 to +13 |
| 4 bytes | 32 ms | 256 | 6 / 237 / 13 | −6 to +13 |
| 1 byte | 60 ms | 246 | 0 / 191 / 55 | 0 to +55 |

Moving the query from 31 to 32 ms changed which traffic completed. At 32 ms the host skipped the query opportunity in all 256 runs with export and only 10 without it. The trial ended before another opportunity arose. All six apparent speedups displaced a query. They cannot establish faster delivery at equal completed workload. At one byte per turn, the fixture withdrew its independent timing reference in ten pairs when the pending sample age reached 21 ms, exceeding the 20 ms limit. Both arms stopped before delivery. They remain in the failure count and have no paired completion time.

Among 768 completed pairs with the same query outcome, 82 finished later with export and none finished earlier. The native test covered all 1,024 pairs. Cortex-A7 emulation matched 32 selected pairs. This sweep measures contention from transmitting diagnostics under specific synthetic schedules. It does not isolate the CPU cost of collecting counters or establish a physical latency bound. A live comparison would need both timing and missing-observation records.

### Two missed temperature requests

In a two-job replay the host issued a request at time zero and matched its reply at 5 ms. Partial diagnostic packets occupied the receiver at both scheduled renewals, 400 and 800 ms. The host acknowledged both results and the simulated MCU retired them. The ordinary temperature report at 505 ms carried no request number. At 999 ms the host limited its next wait to 1 ms and at 1,000 ms entered HOLD. The last tagged reply had arrived 995 ms earlier. Its conservative age starts before the request write. A separate test placed the last 48 bytes of a diagnostic packet at the deadline. The host stopped with the first eight bytes still pending.

A candidate host scheduler retains one extra opportunity when a diagnostic packet is already in progress at a scheduled renewal. It requires an earlier match and no request in flight. After the packet validates, the sender rechecks the original conditions within 16 ms of detecting the miss, including the boundary. Clean replacement, proof acknowledgments and rail reservations take precedence. The extra check leaves the next regular opportunity and expiry unchanged. The 16 ms allowance is an experimental parameter.

| Synthetic input | New requests after time zero | State at 1,000 ms |
| --- | --- | --- |
| Both opportunities clear | 400 and 800 ms | Active |
| Both blocked, original policy | None | HOLD |
| Both blocked, packets finish 1 ms later, candidate | 401 and 801 ms | Active |
| First packet finishes 16 ms later, second 1 ms later, candidate | 416 and 801 ms | Active |
| Both finish 17 ms later, candidate | None | HOLD |

Native and emulated Cortex-A7 transcripts agreed for six timing controls and 15 candidate cases. The replay used a simulated peer, transport, timing reference and pool. It cannot determine how often this collision occurs on hardware or how much accepted work the change would recover. First-request misses and persistent contention remain unresolved.

### Code generation and receive service

A linked RV32 foreground simulation compared an encoder that builds a 204-byte temporary proof frame with one that computes a 16-byte prefix and two-byte trailer directly over an immutable 186-byte slot. Both send the same packet format. The final variant also shares an unrolled byte-fold CRC routine between capture and transmission. The comparison includes both encoders with the shared checksum and a separate scalar implementation of segmented encoding.

The toolchain mattered. With Espressif GCC 14.2.0, requesting `-march=rv32i_zicsr -mabi=ilp32` selected the default support archive on the tested installation. The application contained compressed instructions and two hardware multiply instructions in linked support code. The foreground replay alone missed this because it substitutes sensor reads and begins after initialization. Querying the compiler with `-march=rv32i_zicsr_zifencei -mabi=ilp32 -print-libgcc-file-name` located a compatible archive. Selecting that archive explicitly at link time kept the application flags unchanged. The corrected control grew from 23,564 to 23,756 bytes. Checking every decoded instruction against the expected base integer, control register and trap-return subset found no outliers in the corrected control or final variant.

| Variant | Burst maximum | Retry head | Paced maximum | First proof byte store through modeled drain |
| --- | ---: | ---: | ---: | ---: |
| Corrected control | 12,115 | 9,568 | 10,534 | 525,283 |
| Segmented encoding, scalar checksum | 12,528 | 8,547 | 11,602 | 526,351 |
| Temporary frame, shared unrolled checksum | 11,256 | 8,795 | 8,454 | 523,203 |
| Segmented encoding, shared unrolled checksum | 11,256 | 7,391 | 8,454 | 523,203 |

All entries count simulated retired instructions. The first three columns measure sampled gaps between receive-service polls, with retry head a subset of the burst schedule. Burst tests cover 67 turns including clean replacement, four occupied slots and acknowledgment during retry. Pacing allows another byte after 320 retired instructions. The proof still occupied 204 turns and replacement reached RUN in 210 turns across all four variants. The initial version helped retries while worsening the largest observed gap. The final version cut the sampled burst maximum by 7.1% and paced maximum by 19.7%, but reduced the proof serialization interval by only 0.4%.

With the shared checksum held fixed, the segmented path cut the retry-head gap by another 1,404 instructions and the sampled paced stack from 384 to 368 bytes. Both maximum gaps and the measured serialization interval were unchanged. The final application used 24,088 bytes of code and 2,536 bytes of persistent runtime state. The conditional stack estimate from boot was 464 bytes including a retained 64-byte caller. The pre-handoff estimate was 304 bytes plus one non-nesting 128-byte trap. These estimates assume the analyzed callbacks, no additional stack use by the external time provider and masked foreground interrupts. The time provider remains unbound outside the simulator. This private integration experiment provides no physical deadline, queue loss or pool throughput result. The [public endpoint tests](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/tree/168b1d3d15b00efd7d010c455e08e2e3ed746af6/experimental/tagged-proof-link) cover packet equivalence, retry and error handling independently.

### Retaining observations while the result queue is full

Repeated checks of one held READY signal can overwrite the start of a diagnostic trace. In a linked foreground replay, TX stayed unavailable until the device had enqueued four results. Another READY assertion then remained pending. A clean replacement cleared all four unsent entries and collected the canceled latch separately. With continued eligibility the first acknowledgment freed one slot before replacement. The model handed off and retired all five IDs under the original generation. Their synthetic payloads establish no proof validity or pool eligibility.

The candidate stores adjacent full-queue observation and blocked pairs together when their turns, job and context match. Up to 64 logical callbacks can share a row. The exporter reconstructs the original individual events. A second poll in one turn, a missed turn or another event breaks the sequence. The existing 32 rows and cumulative snapshots remain in place.

| Extra held polls before replacement input | Replacement | Positive polls | Blocked polls | Logical events | Missing with original history | Missing with packing |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 0 | Clean | 5 | 1 | 21 | 0 | 0 |
| 0 | Retain | 10 | 5 | 37 | 5 | 0 |
| 12 consecutive | Clean | 21 | 17 | 53 | 21 | 0 |
| 12 consecutive | Retain | 26 | 21 | 69 | 37 | 0 |
| 32 consecutive | Clean | 41 | 37 | 93 | 61 | 0 |
| 32 consecutive | Retain | 46 | 41 | 109 | 77 | 0 |
| 32 every other turn | Clean | 41 | 37 | 93 | 61 | 25 |
| 32 every other turn | Retain | 46 | 41 | 109 | 77 | 43 |

Every exported event matched the corresponding suffix of the original logical trace. The model skips intervening turns in the spaced cases and advances to export opportunities after the burst. Missing prefixes remain censored. The separate hosted reader test paused transmission after eight bytes, extended or overwrote the row, and verified the remaining 48 bytes as well as the exact gap in the next packet.

Application state remained 2,536 bytes. Code grew by 512 bytes. The maximum sampled burst gap between RX polls rose from 11,256 to 11,307 retired instructions in the original service benchmark. The history improves retention during the tested bursts. Sustained wire capacity is unchanged. The experiment cannot establish a mining loss rate.

## Sustained export with a slow consumer

A synthetic foreground ran 134,144 turns per case with nine job launches, alternating clean replacement and retained work. At one available byte per turn the regular workload contained 2,081 explicit callbacks. That includes repeated polls of a held result. The uncompressed source trace was the independent reference. Packed fixtures reconstructed each turn from committed records and compared the expanded trace with that reference. The packed overlap case below was the only exception to equality. Eight three-page freezes used 24 of the 56-byte packets. A fixed endpoint prevented an unlimited final drain.

| Recording and export | Received callbacks | Missing before cursor | Still pending | Diagnostic packets |
| --- | ---: | ---: | ---: | ---: |
| Individual rows, two events per packet at most | 257 | 1,824 | 0 | 153 |
| Packed poll history, same packets | 710 | 1,025 | 346 | 381 |
| Packed history with poll runs on the wire | 2,073 | 8 | 0 | 145 |
| Poll runs and paired extraction and enqueue storage | 2,081 | 0 | 0 | 149 |

The last design combines adjacent successful extraction and enqueue callbacks in one internal row only after both have occurred. Job, result ID, turn, rescue count and the depth increment must match. They remain separate events on the wire. A poll run carries explicit endpoints for up to 64 consecutive alternating full-queue observations and blocks. This reduces the regular diagnostic traffic from 21,336 bytes for packed history to 8,344. At eight bytes per turn both designs delivered all 657 callbacks in the corresponding workload. Changing the service rate changes the polling history.

The failure cases matter. One dropped run packet hid 34 callbacks in this trace. Two incomplete freezes left six complete snapshots. A late burst left 458 callbacks pending at the endpoint, including 15 outside the poll pairs. In a separate linked instruction replay, spacing polls two turns apart still lost the first 41 of 109 callbacks on the retained path. In an overlap case the older packed sender had already emitted 36 of 56 bytes on three job arrivals. Completing each frame delayed those launches by 20 turns and changed the source trace. A comparison must retain that observer effect.

Native Linux with sanitizers and emulated Cortex-A7 agreed for all 64 workload, service and recorder combinations. The paired source also passed eight linked RV32I queue cases. All arrivals, acknowledgments, service rates and delays here were synthetic. No measured physical loss rate, pool gain or timing guarantee follows. A real capture needs an independent end watermark, evidence of wire delivery and a matched run with diagnostics disabled.

## Delayed results across host job replacement

The experimental controller accepts a configuration of up to 240 launches. The original receiver retained only 16 launch records. Issuing job 17 overwrote the first record before the new status arrived. A delayed result from job 1 then stopped the receiver before the ACK decision. Another case had already admitted the result, but the final eligibility check suppressed its queued submission after replacement of its assignment metadata.

A bounded host variant retains all 240 launch records, assignments and pool identifiers together. In the paired test the 240th job still allowed an eligible job 1 result to reach the synthetic submission sink exactly once. Repeating the frame returned the same disposition. The queued case also sent once. Clean replacement, expiry, mismatched sensor data, invalid proof data and a conflicting assignment did not produce a new submission. The 241st launch still stopped. The independent storage tests found an extra 75,264 bytes for the enlarged tables. The optional lookup also adds one controller index, subject to structure padding.

At 240 refreshes of one assignment, checking each stored generation separately invoked the same verifier 240 times on one arrival. The revised admission code verifies the selected job, then reuses that result within the same call only for an equal 238-byte header and equal lane byte. The proof is unchanged during the call. Each generation still goes through attribution and eligibility checks. The synchronous case used one verification. The asynchronous writer used two, one before persistence and one during final admission. Different headers still require separate checks. These counts are specific to the pinned verifier inputs and the same-assignment fixture.

The result-ID cache has an independent limit. After 16 newer result IDs displaced a receipt, the original host returned stale on an exact retry. A read-only lookup over final records from the live controller restored the ACK without another submission. Changed bytes caused a stop. A revoked provisional write could not authorize admission. A reopened historical record could not restore a live verdict.

The tests used archived fixtures, synthetic assignments, local storage and simulated transport on native Linux with sanitizers and emulated Cortex-A7. The 240-launch exercise drives the controller API directly. It does not lift the shorter supervisor limit, establish a field loss rate or demonstrate a throughput gain.

## Input arriving during the last send check

A local scheduler replay compared three host variants. It used the original host, the expanded history, and the expanded history with a second input check and retained write deadline. The corrected path was also exercised with a dedicated storage worker. Each variant used the same local pipe and stream socket workload.

At job 17 the original 16-slot receiver stopped on all four delayed-frame cases. For results already admitted behind a full output socket it suppressed both eligible retained cases, as well as both revoked ones. The longer history preserved both eligible submissions and suppressed both revoked ones. In the retained refresh case the host then discarded an incomplete pool message during reconnect, launched a second assignment and received distinct simulated credits of three and five. Notification cases used different pool IDs. Timer cases accelerated refresh to 12 ms to fit the existing bounded test session. These are scheduling tests with scripted replies.

The history change alone left a separate race. The first input poll returned empty, then the evidence callback injected a clean job or its first 14 bytes into the input stream. Both original and expanded hosts wrote the old submission before reading that input. The corrected implementation sent zero bytes immediately, retained the ledger row and processed input first. A complete clean notice suppressed the row. A retained assignment sent once with a fresh request ID. Both outcomes held with a fragmented notice. An idle control still sent immediately.

The last pending row previously advanced past the ledger cursor before the emission callback. That allowed a nested check to clear its write deadline. The fixed host retained the deadline and emitted zero bytes at expiry. A superseded job at the final check stopped before launch. After an attempted 13-byte prefix write, the session stopped with one unknown outcome and no retry. Only a proven pre-write deferral can revisit the row.

Native Linux with sanitizers and emulated Cortex-A7 agreed. The final poll narrows the race window. It cannot make polling and sending atomic, or account for replacement messages still upstream. No physical frequency, rate gain or uptime follows from these tests.

A second replay of the [host scheduler](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/36) used a 12-second refresh and the unchanged 60-second supervisor limit, including startup. It executed six launches, ten active core-read renewals and 110 ordinary temperature reports. The reconnect overlapped a core read. The replacement waited 43 simulated milliseconds for the serial grant without extending its deadline. Two distinct assignments reached scripted receipts. The supervisor entered hold at the exact limit. This exercise used simulated clocks and a local peer. Actual device timing and shutdown remain unverified.

## Production observation beyond two hours

A separate read-only endpoint for the corrected 12-second reader recorded 248 unique unit-difficulty accepts over 7,547.12–7,549.28 seconds including admission. This was 1.9710–1.9716 units per minute. The comparison with a historical 249 in 7,211.59 seconds gives a descriptive ratio of 0.9514–0.9517. Under independent constant-rate Poisson counts, the conditional 95% interval spans 0.795–1.139 across the timing bounds. Long unobserved gaps and unmatched conditions prevent a sustained comparison.

Of 371 decoded result frames, the reader classified 120 duplicates and one unknown. There was one late rejection and a separate stale suppression. Holding elapsed time and unit weight fixed, the historical +20%, +50% and +100% targets would require 313, 391 and 522 units. Even one credit per decoded frame leaves 20 units missing at +50%. This only bounds recovery from the observed frames. It says nothing about extra work available upstream, physical queue loss, or the new scheduler's performance. No wall-energy reading was available.

### Receipt timing during scheduled core reads

A follow-up connected the scheduler to the custom MCU foreground in a local simulation. Each side had four bytes per turn with eight turns per simulated millisecond. At 4,861 ms after first issue we allowed five turns so the 13th temperature request could drain before the core read began. Startup, instruments, archived proof registers, serial drain and pool were scripted. Simulated time paused while the real storage worker finished.

| First proof, ms after issue | Overlapping core read | Overlapping refresh |
|---|---:|---:|
| READY injected and proof queued | 4,862 | 12,004 |
| Frame complete and received | 4,868 | 12,016 |
| Storage requested | 5,112 | 12,016 |
| Acknowledgment sent | 5,113 | 12,017 |
| Acknowledgment drained and proof retired | 5,114 | 12,018 |
| Margin to 300 ms receipt deadline | 54 | 298 |

The core read ended at 5,112 ms. It delayed the start of storage by 244 ms. In the refresh case the host confirmed generation 2 at 12,010 ms and correctly attributed the arriving proof to generation 1. Both cases delivered a second proof on a distinct assignment after reconnect. Native Linux and emulated Cortex-A7 agreed on six launches, ten active core reads, 130 matched temperature queries in 135 opportunities and 16 reconciled diagnostic events. Both entered hold at 60 seconds including startup. The scripted 250 ms core reply had only 1 ms of margin. These times do not establish physical feasibility.

Separately, the live reader recorded a 261-second interval between consecutive host result timestamps. Samples within that interval gained 18 work sets, 18 positive command replies and 48 status frames. This observation cannot locate a delay in production, queueing or delivery. The live reader and simulated pair use different implementations.

### Storage and acknowledgment deadline

For a single proof arriving six simulated milliseconds into a 250 ms core read, the default path waited for the read to finish before requesting storage. An opt-in variant started an asynchronous append on receipt. It still required the original release checks after the core reply. A test barrier controlled completion time. The clock excluded CPU time and the actual duration of disk operations.

| Delay from append request to observed completion | Default | Early append |
|---|---:|---:|
| Last passing integer delay | 54 ms | 298 ms |
| Host stopped before confirming drain | 55 ms | 299 ms |
| Host stopped before acknowledgment | 56 ms | 300 ms |

At the intermediate boundary the MCU retired the proof, but the host reached its 300 ms deadline with one submission of unknown outcome. Both paths kept the same deadline. The 244 ms difference depends on arrival phase. Early append can spend verification work on a proof that is subsequently revoked and leave the row occupying storage.

Native Linux and emulated Cortex-A7 agreed across 21 cases. Six clean replacements revoked the pending proof with no pool submission. An injected storage error and an overlong verification each stopped output. After reopening the file, the row was historical even when the host had never released it. Visibility after a simulated sync error provides no power-loss guarantee.

A separate host replay counted verifier calls for a generation-1 proof received after 1, 10 or 20 distinct launches. The default asynchronous path made 2, 20 or 40 calls after the core read. Early append moved half of each total into the read, with no increase in total calls. Both paths verified again at release. When a clean replacement arrived before release at 19 records, the default made zero calls while early append had already made 19. Neither path submitted the proof. This counts function calls without measuring real CPU time or predicting hardware scheduling.

### Coarse submission ages on the live corrected reader

A later read of the same run reached 279 difficulty-one credits in 8,366.16–8,368.20 seconds including admission. The rate was 2.0004–2.0009 units per minute. There were 403 decoded result frames, including 121 classified repeats. A +50% rate over the historical reference would have required 434 units. Even counting every decoded frame once would leave a gap of 31 at unit difficulty. This bound applies only to this interval and frame set.

The existing reader attributed 191 successful replies to submissions under 10 seconds of age and 84 to ages from 10 to under 20 seconds. Four more referred to previous work. The two bins had 5,867.67 and 2,387.35 seconds of completed residence. Their second-to-first reply rate ratio was 1.081, with a rough independent-count 95% interval of 0.836–1.397. One open work set was excluded from exposure. Replies can cross boundaries, and only work that remains current enters later bins. The bins straddle the 12-second threshold and cannot estimate its effect.

### Two proofs during one core read

One simulated core read spanned 4,831–5,081 ms after the first launch. The first proof was queued before a job change that retained the earlier assignment. The host received the two results at 4,836 and 4,966 ms. The shared acknowledgment deadline stayed at 5,136 ms. With a scripted 100 ms delay for each storage operation, the default path confirmed neither drain, early storage of the first proof confirmed one, and early storage of both confirmed two. The two successful drains occurred at 5,082 and 5,083 ms. These are modeled timings.

Holding the first delay at 100 ms, the last passing second delay moved from 52 to 168 ms. At 169 ms the peer retired the second proof while the host stopped with one unknown submission. Clean replacements revoked either the second proof or both, depending on timing. Four duplicate copies injected at host frame boundaries caused no extra submission. The physical reader recorded a cluster including four duplicates across two adjacent one-second buckets. That evidence cannot establish spacing below 300 ms or identify individual duplicate keys.

The original direct controller test exposed a fault when a failed second sync was already readable. The first row could be released before the controller noticed the error. Checking completion before release stopped both rows in this case. A second sync still in progress allowed the durable first row to proceed. The corrected coupled replay matched across 27 cases on native Linux and emulated Cortex-A7. This does not establish a change in physical mining output.

### What the adjacent-repeat labels measure

At the stopped endpoint, the corrected reader had recorded 534 difficulty-one credits over 16,655.50–16,656.50 seconds from admission to the guard decision. Compared with 249 in 7,211.59 seconds, the unmatched rate ratio was 0.929 with a conditional independent-count 95% interval of 0.797-1.084. The saved 922 decoded frames reconcile with 534 accepts, 381 classified repeats, three rejects, three stale suppressions and one unknown. Even giving one unit to every frame outside the repeat categories yields 541 against the 691 required for +20% over the historical reference. This bound assumes that the repeat classification holds. The final cache could omit an unsaved reply. The guard stopped on an invalid core reading. The actual voltage and cause at that instant remain unknown.

Of 375 adjacent repeats, the reader labeled 328 `before_submit`, 11 `job_rollover` and 36 `unknown`. A separate six were submission-key repeats. The legacy `before_submit` label comes from a pending record created after the local send helper returned true. The helper checks for a Lua exception and ignores ordinary error returns from write and flush. A pool reply updates the signature record while the tail-key cache can retain its pending label. The 328 observations therefore establish neither a pre-submission time nor successful delivery. This caveat applies to earlier phase comparisons using the same reader logic.

[The diagnostic candidate](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/37) retains the legacy policy and adds separate observations for consecutive result frames. The helper fixture under ARM Lua reproduced the old label after both kinds of pool reply and passed 200 synthetic observations. It checks each byte position, job and connection changes and pending-record identity. These counters were absent from the physical run. No retrospective split into pending, accepted and rejected outcomes is available.

### Host evidence at the acknowledgment deadline

A bounded host journal joined result frames accepted by the host receiver, completed acknowledgment writes and MCU reports in the corrected 27-case paired replay above. The instrumented and control transcripts agreed on native Linux and emulated Cortex-A7. All fixtures showed two extractions and two first sends. Four injected host copies in each repeat case produced zero additional MCU retries. Ten deadline stops left eleven open results. In three cases both acknowledgment writes completed while the host saw only one retirement before stopping. The peer fixture can reveal a retirement that never reaches the host. An open journal entry alone cannot establish loss. The hardware cost and physical rate of these events remain unknown.

### Clean replacement at the first transmitted byte

The paired model withheld output capacity as the second result arrived. In one case the host had no bytes of the second proof when it processed the third job. Clean replacement cleared the queued result before its first transmission. A non-clean change at the same time kept it eligible under generation two and both results reached the simulated pool. In the adjacent case one byte had arrived. The host finished the frame and issued a stale verdict after the clean notification. In separate zero-byte trials, withholding one observer packet hid the two events distinguishing clean from non-clean replacement. The journal detected the hole on the next report and kept the second result unresolved. All 20 native and emulated ARM cases agreed. A cleared result alone does not establish recoverable credit.

### A delayed acknowledgment during retry

In a second paired test, the first acknowledgment began arriving after 40 bytes of the retry had left the MCU. The MCU deferred retirement until it finished sending that retry. A delayed copy of the same acknowledgment arrived during the next proof and was ignored. The second proof finished 41 modeled turns later than in the control. The ten paired cases matched on native Linux and emulated Cortex-A7. All five non-clean cases retained both submissions and produced eight synthetic units. With a clean change, delayed acknowledgment preserved the three units already credited. Dropping the first complete proof frame instead left zero units after the clean change. In this case every observer event reached the host, yet the journal detected a missing result frame. These injected faults give no field loss rates.

### Work replies and repeats after recovery

The first 900-second scoring window after recovery yielded 30 difficulty-one credits and zero rejects, with no pending submissions at either boundary. The most recent snapshot of this exercise showed 46 credits since the launch request over 1,608.93–1,611.58 seconds. The historical rate ratio was 0.827–0.828 with a conditional independent-count 95% interval of 0.590–1.138. A stop and restart separate the two production runs. Including the interruption, the total reached 580 in 20,596.64–20,599.29 seconds. No matched gain or wall energy measurement follows.

The reader recorded 118 work commands and 117 good replies. Both rose by 28 between the two latest snapshots. The last eight reply timestamps matched the most recent eight work markers to whole seconds. Those markers precede local writes. The replies carry no generation ID. Replaying three commands with two complete inputs before one foreground poll showed that different skipped commands can give identical replies. Omitting one return frame after three starts also gave two replies. The counts do not justify resending work.

Six adjacent repeat entries in the retained history shared one reader signature. Two fell in one second bucket and four in the next. No retained work marker overlapped these older events. The signature uses a shortened digest. Neither exact frame equality, physical retransmission count nor the originating generation can be established from these timestamps.

### Final stopped-reader counters

The next check found the reader stopped. Its guard had reported an unavailable core reading six seconds old. The one-hour observation was missed. The frozen counters showed 212 unique difficulty-one accepts, zero pool rejects and zero stale submissions suppressed. From restart request through stop the exposure was 6,874.79 to 6,875.79 seconds, or 1.850 units/min. Relative to 249 in 7,211.59 seconds, the unmatched ratio was 0.893 with a conditional independent-count 95% interval of 0.740 to 1.077. Including the outage through the archive read, the rate was 0.293 units/min.

The command counters reached 518 sent and 517 good replies, each up by 400. The reader acknowledged 287 result frames and labeled 75 as duplicates. At unit difficulty the 20%, 50% and 100% targets would have required 285, 357 and 475 accepts through the stop. Even assigning one credit to every decoded frame would miss the two larger targets by 70 and 188 units. This bound has no bearing on losses upstream of decoding.

Three later core publications reported 1,060 mV and four fan readings remained available. Voltage at the fault, chip activity after termination and wall energy are unknown.

### Startup timing before a paired trial

The earlier fixture made a successful core reading available before the first foreground turn. On the proposed hardware path, the host must first observe the armed marker. The MCU needs a valid rail reading before it can export a sequenced temperature sample. Starting that sequence immediately could leave a sample unreported at the next 500 ms trigger or the 1,024-turn limit. The revised startup keeps safety checks running while it waits for the first reading, admits no work during the wait and preserves the 500 ms ceiling. The first sequenced temperature comes from a fresh measurement. This is an offline firmware change.

A stopped-miner capture recorded 20 distinct fan publications in 20.020 seconds across 266 reads. To bound when the measurement behind publication C began, we used the start of the last observed read of A before B. We retained the 10 ms uncertainty of the uptime readings. Across 17 fully bracketed intervals, the largest estimated upper bound for a hypothetical arm event was 2,280 ms. Delaying the voltage request by 750 ms would conflict with the MCU startup ceiling.

The original host schedule allowed only 350–400 ms between the handshake and the latest permitted armed marker. In a saved physical run with earlier custom initialization, the host received the handshake reply at +0.718 ms. A read at +478.298 to +478.671 ms still showed initialization. A later read at +687.964 to +688.351 ms showed the armed marker. All offsets use the same target monotonic clock and start just before the host write. The gap between reads includes host polling delays. It leaves the exact transition time unknown.

The revised host candidate sends the handshake within 50 ms of detecting a new fan publication after the second voltage reply. It still requires the armed marker 400–800 ms after that observation. If the earlier timing carries over, the marker could occur about 478–738 ms after detection. The bootstrap and marker differ between builds. A paired physical test must measure the actual delay.

Conditional on arming 400–800 ms after detection, the largest estimated bound in the 17 stopped-miner groups was 1,810 ms. This leaves 189 ms to a 1,999 ms reply endpoint. The first publication and the last two could not support the full comparison. These figures exclude active-load contention.

The original 251 ms transaction budget came from a replay with an ideal 250 ms reply. The Linux acquisition path needs ten pointer/read pairs and three eight-byte writes. At the stock device tree setting of 400 kHz their 1,143 bus clocks require at least 2.8575 ms in addition to the 250 ms settlement. The candidate allocates 270 ms during active operation and keeps the 300 ms acknowledgment deadline. It defers reservation while an acknowledgment is pending. Actual bus timing, thermal delivery and remaining acknowledgment margin require physical measurement. No throughput gain is attributed to these changes.

### Cooling evidence for a custom Linux boot

A saved driver and a matching user-space helper explain why a reported fan percentage alone is insufficient. The helper applies a period of 40,000 and a duty of 400 times the requested percentage. It can log an error and still return success. In the saved driver, a nonzero duty equal to the period makes the timer callback leave a low GPIO low and switch a high GPIO low. Disabling the timer follows a different path that requests high. The board description uses four non-inverted outputs. This establishes the intended steady logical level under that code. Physical voltage, polarity at the connector and cooling during boot still require measurement.

The legacy device tree groups four outputs under one `gpio-pwms` node. The [Linux 6.12.71 GPIO PWM driver](https://github.com/gregkh/linux/blob/v6.12.71/drivers/pwm/pwm-gpio.c) expects `pwm-gpio` with the GPIO on the device itself. The generic Orange Pi Zero tree also assigns two intended tach inputs to an LED and a regulator.

An offline Vidtoo build reserves the four control outputs at the full-duty level during pin-controller initialization. A read-only attribute checks the pin functions and data registers together. The host requires this reading and separate four-channel tach feedback. A correct register reading cannot establish fan rotation. The build has no physical confirmation of cooling before probe, during controller loss or through shutdown.

### Serial and regulator clocks on the Linux host

On December 22 the installed Linux kernel reported a 600 MHz peripheral PLL and 200 MHz for APB2, UART1 and I²C0 on the same boot. The UART1 enable and prepare counts were both zero. I²C0 had counts of one. Mining was stopped and both ownership checks found no UART holder. These are clock framework readings while idle. They do not establish wire baud, active bus timing or the G22 timebase.

An earlier OpenWrt SD boot registered the ASIC port with base baud 1,500,000 and clamped a request for 4,000,000. With the ordinary 16× UART clock relationship the earlier base baud corresponds to 24 MHz. The [H3 clock driver](https://github.com/gregkh/linux/blob/v6.12.71/drivers/clk/sunxi-ng/ccu-sun8i-h3.c) puts the UART and I²C gates on APB2. Changing this bus after either driver has computed its divisors can invalidate both sets of timings.

A separate offline kernel candidate first divides the 24 MHz source by three, then selects the existing 600 MHz parent before publishing the clock provider. It checks the divider before switching. This avoids an intermediate undivided 600 MHz selection. At 200 MHz, 4 Mbaud needs a divisor of 3.125. With an integer divisor of three the predicted line rate is about 4.167 Mbaud. The [DesignWare driver](https://github.com/gregkh/linux/blob/v6.12.71/drivers/tty/serial/8250/8250_dwlib.c) checks for fractional support. Its availability on this board and the physical bit period remain unmeasured.

For a 400 kHz I²C request the [Linux divider search](https://github.com/gregkh/linux/blob/v6.12.71/drivers/i2c/busses/i2c-mv64xxx.c) predicts about 384.615 kHz with this parent. The ideal minimum for 1,260 bus clocks across fourteen single-word reads would rise from 3.150 to 3.276 ms. Measure the complete operation including software and scheduling before accepting a protection deadline. This build has no physical throughput or energy result.

### Protection temperature across startup

In an earlier stock run, 259 consecutive samples reported the miner alive and the guard healthy. The governor countdown changed across all 258 adjacent pairs. The core reset total changed across 38 pairs. This establishes that Linux could observe changing MCU RAM during that run. It leaves the coherence and cost of a multiword read on the custom firmware unmeasured.

An offline G22 build reserves 24 bytes immediately after its runtime state. The stock firmware uses this same range for part of its result ring. The proposed layout applies only to the custom image. It preserves the loader, startup and fault markers. The main loop publishes the existing protection reading, while the pre-work wait samples that channel separately. A counter also records commands recognized by the MCU. Writes overwritten before service can escape that counter.

The publisher marks the record busy before conversion and commits a new even sequence after validation. The reader compares two complete passes. The first stable generation alone gives no acquisition time. When a later generation appears, the start of the preceding stable read bounds how early the new measurement could have begun, assuming coherent ordering and continuous session identity. A repeated generation never renews the current reading. A new boot or reset requires fresh independent evidence.

A complete check costs fourteen pointer and read pairs, at least 3.15 ms at the configured 400 kHz before software overhead. In two earlier stock runs, 39 of 42 scheduled slots completed. Three missed the lock before transfer. The 78 individual RAM accesses took 303–442 µs each, with a median of 321 µs from pointer write start to data return. These measurements exclude lock acquisition and gaps between helper processes. Fourteen times the median gives 4.50 ms. Fourteen times the observed maximum gives 6.18 ms. Neither projection bounds the time for a contiguous batch.

The proposed parent schedules the next read about 80 ms after the previous one finishes. It reads synchronously when due and enough time remains in a permitted guard check, including during per-byte checks. The paired test used redirected transfers. Physical delivery, the clock reference, cooling through loss of control and an independently observed load drop remain unverified.

### Retrying before a clean change

In the paired simulation, a candidate moved the first retry from 32,768 to 8,192 foreground turns after the first complete transmission. The candidate scheduled the last retry at +65,536 turns and stopped an unresolved result at +98,304, measured from the first completed transmission. Each result had at most three sends. A late first retry could suppress the last one. The simulation used eight turns per millisecond and four bytes per turn. Neither rate has been calibrated on hardware.

**Timing correction.** In 15 of the 24 original single-proof cases a temperature report took 84 simulated ms from acquisition to host selection. The fixture kept asserting a 20 ms maximum. Those cases cannot demonstrate operation within that limit. The earlier retry schedule stayed within 8 ms in all 24 cases.

A separate correction kept the original retry schedule. It limited a new temperature transmission to the earlier of the existing sensor deadline and the nearest queued retry or expiry. In all 24 single-proof cases the largest observed sample delay was at most 8 ms and the recorded submission times, decisions and credits matched the original comparison. The tighter deadline can stop a stalled transmission sooner. Both architectures agreed. The table below uses this corrected control.

With one proof and its entire first frame deliberately lost, submission moved forward by 3,072 simulated milliseconds. In 24 cases per schedule, native Linux and emulated Cortex-A7 agreed. Each row shows the reference submission time with a clean change at 9,250 ms.

| Scripted storage delay | Corrected control | Earlier retry |
| ---: | ---: | ---: |
| 40 ms | 8,979 ms | 5,907 ms |
| 100 ms | 9,039 ms | 5,967 ms |
| 180 ms | 9,119 ms | 6,047 ms |

A clean change at the scheduled submission time or one millisecond before it prevented submission. At 5,900 ms the earlier retry added a storage operation and earned nothing. At 7,500 ms it earned three scripted units, while the original earned zero. These boundaries describe a single injected loss under different schedules.

A separate ten-case comparison moved the two-proof collision to the earlier retry. Delayed acknowledgment after 40 bytes still deferred retirement until the frame completed. A copy after 92 bytes of the next proof did not retire it. Caching the next queue deadlines preserved the observed bidirectional traffic and audited outcomes against the uncached earlier retry. No physical loss frequency, execution-time margin or gain in pool work follows.

The two-proof delayed acknowledgment tests establish ordering only. In a separate two-proof case with the first frame missing, the original schedule delayed a sample by 100 ms. With the simulated evidence source withdrawing its timing assurance on the first overdue millisecond, the host stopped at 8,882 ms before the retry. Holding back the tail after 65 bytes also held back later temperature traffic. A sample captured at 4,961 ms was accepted at 4,981 ms. When still incomplete at 4,982 ms the strict monitor withdrew the assurance and the host stopped without submitting. The simulated monitor has access to acquisition times and cannot serve as the physical clock adapter.
