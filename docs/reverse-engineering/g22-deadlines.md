# Which G22 deadlines require a local clock?

Linux can measure the age of a fresh, matched temperature reply without synchronizing its clock to the G22. The G22 still has to decide whether it may start or restart the ASIC after the last host observation. The December 22 direct application deliberately refuses its first timed rail check because its clock reader is unbound. No direct mining or shutdown performance follows from this audit.

## What the original timers establish

The Mini G-2.54 initializer at loaded PC `0x1d454` writes four values in the block based at `0x4f000000`. The interrupt handler at `0x1d534` checks pending bits at offset `0x54`, masks service through `0x2c`, acknowledges through `0x60` and restores service.

| Channel | Offset and programmed value | Observable work per serviced interrupt |
|---|---|---|
| 0 | `0x30` · 200,000 | Increment RAM word `0x3de4` and update receive, status and watchdog countdowns |
| 1 | `0x38` · 20,000 | Advance result retry handling |
| 2 | `0x40` · 4,000,000 | Update relay and governor countdowns |
| 3 | `0x48` · 100,000,000 | Set RAM notice byte `0x3de8` for foreground service |

The stock delay routine at `0x1d7b4` waits on the RAM word. Interrupt latency and merged pending events can affect that count. The reconstruction establishes no readable live counter at the intervening offsets `0x34`, `0x3c`, `0x44` or `0x4c`. Spacing alone cannot identify those registers or establish that reads are harmless.

Stock startup uses service mask 15. The direct bootstrap loads the same four values with mask 1 and uses Timer0 interrupts during initialization. Foreground entry disables machine interrupts. The RAM word then loses its increment source. The foreground polls Timer3 bit 3, but visibility before the first re-enable under mask 1 remains unverified. The [retention sequence](timer3-control-retention.md) restarts control at offset `0x20` with 0 then 3 and toggles bit 11 at offset `0x04`. Its effect on the phase of other timers is unresolved. The direct code also requires a low observation and 16,384 service checks between successive acknowledgments.

The 500-to-1 ratio of the Timer3 and Timer0 loads would suggest 1 ms per Timer0 event **if** they shared an input, behaved as proportional dividers and every 500 ms Timer3 service represented one period. The [two earlier runs](https://github.com/holdengerr/iPollo-G1-Mini-Research/blob/4788bfc7d3accf7b2525122b6a47d0fbeb722c68/docs/reverse-engineering/g22-clock-evidence.md) bound service publications under assumptions. They do not establish those conditions. Neither a Linux peripheral clock nor the loader scalar of 200 establishes a G22 timer frequency.

## Deadline inventory

These are software limits in the candidate. They have no demonstrated status as thermal limits, electrical shutdown times or worst-case hardware latencies.

| Linux monotonic interval | Candidate rule and purpose |
|---|---|
| Trial and work | At most 60 s or 20 launches. Assignment lifetime 30 s, refresh 12 s. Stop issuing work up to 1,800 ms before the frozen cutoff. A normal STOP reply must leave **more than 300 ms**. |
| Startup | Two pre-work core readings within 10 s. Finish the A4 write within 50 ms of a fresh fan publication. Require the launch-ready marker 400–800 ms from that publication and within 3 s of the second rail reply. This aligns observations with the fan scan. |
| Core monitoring | Wait at least 250 ms after issue before fetching. Each pre-work and active acquisition must finish in under 270 ms. Seek the next regular issue 5–6 s after the preceding reply. The post-arm acquisition has a 2 s budget. The worker waits more than 20 ms after observing arm before preparation. The parent requires issue within 500 ms of its arm observation. |
| Guardian and sensors | Maximum parent renewal interval 20 ms, often shortened by a 10 ms request deadline. Temperature publication polls become eligible 80 ms after completion, with at least 7 ms available and a 10 ms cap. Require a thermal acquisition floor younger than 1 s. All four fans must reach 4,000 RPM and their readings must be younger than 10 s during active supervision. |
| Serial and pool | Query opportunities every 400 ms after work starts. Matched request to host check at most 20 ms including 1 ms for timestamp truncation. Outstanding or last matched request expires at 1 s. ACK allowance 300 ms, pool reply allowance 800 ms. |
| Stop | Normal trip acknowledgement must return in under 10 ms. The guardian checks a 1 s wait for the next message after trip. The separate confirmation call has a 6 s deadline from its invocation. Measure total trip-to-confirmation time separately. An independent six-second physical stop test must include the intervening work. A successful request or returned clock-control write alone cannot establish loss of ASIC load. |

For a tagged reply the host timestamps before sending the first byte. The MCU accepts the session and next request ID, starts a new conversion and echoes that ID. The host checks the matching reply after parsing. This brackets the conversion on one clock if the session is fresh and the producer follows that order.

For unsolicited reports the worker subtracts an **assumed 20 ms delivery bound** from arrival time. A fast tagged exchange cannot validate that assumption for earlier or queued reports. The first report after arm precedes the first tagged query. The preparation delay lets that report clear the requirement that its lower bound be later than arm. In parallel the parent brackets stable RAM generations, retaining the previous stable read start as the next conversion's conservative lower bound. Repeated reads of one generation cannot renew its age. This is a separate measurement and does not establish UART delivery latency.

| G22 decision | Local check and rationale |
|---|---|
| Trial | Start the clock before publishing the arm marker. Stop at 60 s on either clock or before exceeding 20 RUN writes, including rescues. These duplicate the supervised cap if host messages stop. The parent deadline can occur earlier. |
| Host loss after RUN | The first RUN starts a 1,000 ms lease. Only a complete in-order request for the same session can renew it before expiry. At 400 ms spacing this accommodates one missed opportunity with nominal margin of 200 ms. Use the smaller elapsed reading to set expiry and stop on the first clock to reach it. |
| First rail after arm | Both elapsed readings must stay below 500 ms from the first local clock pair through completed service. The host timestamps its observation of the arm marker and its own issue. Neither timestamp establishes the local origin or completion. |
| Active temperature | Trigger another conversion when either clock reaches 500 ms since the previous start, sooner on a fresh query or after 65,535 calls. Before RUN or rescue, reject a sample aged 500 ms or more on either clock. |
| Staging and reset | Recheck across the operation and before RUN. The independent witness may advance at most 50 ms. The local elapsed word may advance at most 54 ms because the signed disagreement at each endpoint can be ±2 ms. Compare the clocks to the same session origin on every check. |
| Terminal observation | Only selected host-loss or limit stops permit up to 60 parked readings at least 100 ms apart, ending before 6 s. This supplies diagnostic temperatures only. |

Partial receive and pending thermal export have 1,024-turn limits. Result retry uses 32,768 turns. Host and rail gaps use 2,097,152 turns, subject to startup accounting. The progress watchdog samples after 131,072 low READY observations and allows three rescues on repeated runs of six equal comparisons. None measures idle time. These counts bound iterations that return. A stalled transaction can consume time without advancing any of them.

The 500 ms cadence targets two acquisition opportunities per second. The 50 ms check limits an observed foreground step to a tenth of that cadence. The 2 ms allowance caps cumulative disagreement, including quantization. These are design margins. Existing traces do not establish a hardware requirement for those exact numbers. The 500 ms first rail budget includes service, so issuing at the host limit cannot guarantee local completion. Keep both limits while measuring actual margin.

## Bounding the first report without another UART message

In the direct application the two initial rail requests precede A4. The third request releases the waiting foreground after arm. The preliminary safety conversions have no UART sequence. The first sequenced conversion starts on turn zero after the third request has been serviced. With a fresh session, exclusive mailbox ownership and this exact firmware, the guardian's monotonic timestamp immediately **before** issuing that request is a lower bound. The worker timestamp after the command returns is too late to serve as the lower bound.

The next host evidence check that sees a selected temperature follows validation of at least the first frame. For a check timestamp rounded down to milliseconds and an issue timestamp in nanoseconds, the conservative interval in nanoseconds is `(check_ms + 1) * 1000000 - issue_ns`. Selection of a later frame widens it. An interval at most 20 ms would cover this first software acquisition through validation. A larger interval is inconclusive. This calculation cannot date the physical ADC aperture, establish later unsolicited delivery or replace an autonomous trip. No direct physical interval is available yet.

## Later unsolicited reports

The [host recorder and reducer](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/tree/16b8a64af0cb77613586fab886bc705614ce539f/experimental/continuous-host/tagged-observations-v1) use sequence and timing evidence from a single uninterrupted session. The direct G22 marks a conversion in progress before sampling and commits an even RAM sequence after validation. Startup readings consume RAM generations without producing UART reports. During active operation each sequenced acquisition adds two to the RAM sequence and one to the UART sequence. Parked readings are excluded.

For example, suppose stable RAM reads show 22 before the first tagged request and 24 after validation of UART sequence 7, which carries that request. The generation for sequence 7 must exceed 22 and cannot exceed 24. This fixes the offset at 10, so sequence 8 corresponds to 26. If a read instead skips a generation, several offsets may remain possible. Matching temperature values or reusing metadata from a busy read cannot resolve the ambiguity.

An earlier stable generation than the smallest possible match establishes a lower bound on acquisition time. A post-parse check establishes an upper bound on validation time. In the opposite direction, a stable generation at least as high as the largest possible match establishes that acquisition already finished by the end of that read. Validation follows the check before parsing the final byte. This can prove a delay above 20 ms even when the exact offset remains unknown.

Report three counts separately. Upper bounds at most 20 ms establish coverage for those reports. Lower bounds above 20 ms demonstrate late software validation. The remaining reports are inconclusive. An 80 ms RAM polling interval can leave many reports inconclusive even with no missed reads. These are conditional bounds and have no role in granting permission to run.

## Direct host checks in the revised ARM build

The earlier worker could replace a RAM reading with a serial word and a timestamp inferred by subtracting 20 ms from arrival. That calculation depends on the very delivery guarantee under study. The revised worker keeps the RAM word and its acquisition floor together through startup and active operation. A changed value on an unchanged floor, a regression, or a gap reaching 1,000 ms stops the attempt. The parent rejects cold words outside the firmware's clear range and an active reading with fewer than three commands. Before the post-arm reply the worker requires both a newer RAM floor and the first serial report. Pool release additionally requires a stable active reading and three completed rail samples.

For the first report the host brackets the entire request through the validated callback. A reservation before the command is conservative. A missing first report also expires on a check at 20 ms. Later reports still have independent alarm, order and silence checks. The serial continuity budget cannot refresh the RAM timestamp. Fresh tagged replies keep their own request-based deadline. Before an active rail transaction the worker requires each of RAM, serial continuity and tagged evidence to be younger than 400 ms.

In a Cortex-A7 emulator, the production parser accepted a valid 24-byte first report with 19 ms between the supplied integer timestamps and stopped at 20 ms. On acceptance the supervisor retained the separate RAM value and timestamp. The per-frame record now uses the immediate post-parse check. The startup summary uses the next evidence check, which can give a wider bound. These are software boundary tests with controlled timestamps. Physical latency, guardian response through a stall and pool performance remain unmeasured for this build.

## Most useful qualification

First establish a documented, non-destructive elapsed counter that remains readable with interrupts disabled. Identify its input, width, rollover, reset conditions and behavior across the Timer3 restart. The current reader contract calls for a 32-bit elapsed millisecond word, a 64-bit independent monotonic witness and a stable reference identity at each check. A second channel of the same timer block would still need evidence of independence.

For a separately protected bench test, bracket both reads on an independent timebase across startup, staging, reset, load and stop. Include acquisition delay, quantization and alignment uncertainty in the 2 ms cumulative limit. Over 60 s that leaves at most 33.3 parts per million for relative drift if all other errors were zero. Check individual 50 ms gaps as well. A steady one-minute average can hide a missed deadline. Finally verify that loss of both software clocks still causes a latched inhibit with cooling retained, using a separately timed load observation. No foreground comparison can enforce expiry while the foreground itself is stalled.
