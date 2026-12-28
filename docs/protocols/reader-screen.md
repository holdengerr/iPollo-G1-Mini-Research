# Distinguishing host serial recovery from pool credit

We compared two temporary Lua readers on one iPollo G1 Mini. The question was whether a corrected UART reader with 12-second work refresh could reduce recovery traffic and increase credited work. Both changes were applied together. This screen cannot separate their effects.

## Measurement

Both readers carry the same in-memory observer. The pending submission binds the selected job header and assigned difficulty to the returned nonce and 42 proof words. The first positive reply for a new tuple contributes its assigned difficulty. An already credited tuple adds zero. Missing attribution or exceeding 4,096 keys invalidates the score. The cache is per process. There is no claim of persistent deduplication across restarts or of independent pool reconciliation.

The service and MCU were restarted for each arm on the same host boot. Both used the fixed 2100 MHz DDR profile with 1480 mV configured Vddr and 1060 mV reported Vcore. DDR voltage was unmeasured. There was no matched wall-energy integral. The observation patches and temporary service wrappers distinguish these builds from their unmodified releases.

Time starts immediately before stopping the previous service. It ends at the target monotonic sample carrying the last captured counters in the scoring interval. The sample can lag the last pool reply. We include an interrupted first launch attempt in the operational result. The second view measures time from launch initiation, including initialization. The readers were screened once each in the order below. Unequal transition costs and the lack of independent repeats preclude a sustained-gain conclusion.

## What these counters establish

A good result reply is a host attempt to acknowledge a decoded frame. A bad result reply can follow a failed frame candidate or a duplicate. Resynchronization counts include multiple message types. None directly observes an MCU slot being freed. A valid result could be copied and cleared inside the MCU without ever appearing in this trace. The [paired queue example](queue-lifecycle.md) illustrates the ambiguity. Conversely, a repeated transmission can produce multiple host frames for one proof.

The first apparent temperature of 42.148 C is consistent with interpreting the two A4 response bytes as a big-endian integer divided by 1,000. We excluded that reading and used subsequent status samples and four independent fan tachometer channels. Peak readings are reported sensor values, without calibration against a physical probe.

## December 21, 2026 screen

| Reader | Unique accepts | Assigned work | Rejects | All-in seconds | Work/min | Seconds from launch | Work/min from launch |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| beta.1 | 28 | 28 | 0 | 1010.83 | 1.662 | 901.22 | 1.864 |
| Corrected + refresh | 28 | 28 | 0 | 900.47 | 1.866 | 891.45 | 1.885 |

| Reader | Result frames | Duplicates | Resyncs | Good reply attempts | Bad reply attempts | Peak °C | Min fan RPM |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| beta.1 | 29 | 1 | 30 | 29 | 19 | 59.13 | 2475 |
| Corrected + refresh | 29 | 1 | 0 | 29 | 0 | 59.09 | 2475 |

The elapsed interval between stop and successful launch was 109.61 seconds for beta.1 and 9.02 seconds for the corrected reader. Two additional beta.1 accepts appeared in cached statistics between its endpoint and the next service stop. They are excluded from both arms.

To reproduce the arithmetic, divide 60 times credited work by the relevant elapsed seconds. Divide the corrected rate by the beta.1 rate. The all-in ratio was 1.123 and the launch-only ratio was 1.011. For these difficulty-one events, multiplying each ratio by exp(±1.96 × sqrt(1/28 + 1/28)) gives approximate 95% count intervals of 0.665 to 1.895 and 0.599 to 1.707, respectively. These diagnostics assume independent Poisson arrivals. The all-in interval includes known downtime when the miner could not submit work. It does not estimate block-to-block variability.

Both intervals include parity. The corrected configuration required fewer serial recovery attempts in this screen. A repeat with fixed-duration scoring and both arm orders is needed to evaluate throughput. The original queue's pre-transmission losses remain unmeasured.

## Interrupted repeat and recovery

A separate beta.1 repeat used 240 seconds of warmup followed by a planned 900-second scoring window. The host saw 26 difficulty-one accepts including three warmup accepts and 23 replies inside the partial window. A guard stopped the reader about 511 seconds into scoring when the core monitor reported 1059 mV. Its check required exactly 1060 mV. The arm has no completed score and must stay outside any matched comparison.

The guard requested host termination and full cooling. A follow-up check found the host gone, no serial owner and four fans above 4400 RPM. The monitor reported 1059 mV a second time, then 1060 before recovery. Similar one-step changes occurred under the unchanged 1060 mV setting on December 3 and 4. Recovery kept that setting and recognized just the two observed codes. This change affects telemetry acceptance only. Independent electrical tolerance remains unknown.

A useful bound applies after decoding. Each first-screen arm had 29 complete results, one classified duplicate and 28 unique pool accepts. The interrupted reader had 26 complete results and 26 unique accepts through its last valid sample. If each positive reply maps to a different correctly bound result from that same reader by its cutoff, and duplicate classification is accurate, re-admitting the already decoded set could add zero unique accepts at each endpoint. This bound says nothing about corrupted frames, repeated READY, results discarded before transmission, execution time or new work produced under a different scheduling policy.

The corrected reader launched with the original MCU profile about 200 seconds after the guard stop. Over 271.34 seconds from the recovery launch request, 18 samples showed the same UART owner and three distinct rail updates at 1060 mV. The pool accepted seven distinct difficulty-one submissions, with no rejects or reader resynchronizations. Peak reported chip temperature was 57.78 °C and minimum fan speed was 2475 RPM.

The two processes recorded 33 units in 1234.81 seconds from the initial service stop to the last recovery sample, or 1.603 units per minute including the outage. This is a mixed operational interval. Duplicate tracking was local to each process. The campaign has no matched wall-energy measurement.

## Two completed recovery windows

Two later runs of the corrected reader with 12-second refresh completed the same 240-second warmup and 900-second scoring schedule. In both cases the preceding beta arm was interrupted. The first interruption involved timing of a rail observation. The second involved an extra UART holder. Neither beta arm has a complete score. These recovery windows are useful for checking accounting and planning sample sizes. They cannot estimate a treatment effect.

| Corrected reader | 15 successive one-minute credits | Fixed credit | Credit/min | Conditional 95% interval per minute |
| --- | --- | ---: | ---: | ---: |
| First recovery | 3, 3, 2, 2, 0, 3, 3, 3, 4, 1, 2, 2, 1, 2, 1 | 32 | 2.133 | 1.459 to 3.012 |
| Second recovery | 3, 3, 3, 1, 2, 1, 0, 1, 5, 3, 1, 2, 2, 4, 2 | 33 | 2.200 | 1.514 to 3.090 |

Both windows had unit weights, no rejects, no unknown or repeated credits, no abandoned submissions and zero pending submissions at either edge. Divide each sum by 15 to reproduce the rate. For a count n the interval endpoints are the 0.025 quantile of a chi-squared distribution with 2n degrees of freedom and the 0.975 quantile with 2n + 2 degrees of freedom, each divided by 30. This assumes independent constant-rate Poisson arrivals. It excludes run-to-run variation. The second window was recovered from the same process's closed counters after a telemetry observation gap.

| Through each fixed end | First recovery | Second recovery |
| --- | ---: | ---: |
| Credits including warmup | 37 | 36 |
| Seconds from launch request | 1147.30 | 1147.32 |
| Seconds from preceding guard stop | 1578.58 | 1302.67 |
| Credits per minute including recovery downtime | 1.406 | 1.658 |

The guard recorded a failed rail check 113.33 seconds after the second fixed endpoint and requested termination. A later core reading of 1060 mV cannot reconstruct the earlier failed value or its age. Both recovery runs have much lower rates once the preceding outage is counted. The fixed windows describe productive intervals only.

### Serial ownership observation

During the second interrupted beta run the controller sampled two processes holding the same serial port. The extra process was absent at the next check about 30 seconds later. The controller had stopped sampling, and the guard later requested termination after a heartbeat timeout. A Linux pseudo-terminal test under ARM emulation showed that the shipped Lua and musl combination left the serial descriptor open in child shells invoked by both Lua command interfaces. Adding close-on-exec to the file mode removed that inheritance after program startup and preserved bidirectional traffic in the parent. This test does not identify the transient process on the physical miner. A child can still hold the descriptor briefly before it starts the new program. An independently opened port would also remain possible. Keep the exclusive ownership check in place.

## Matched reader screen with close-on-exec

One fresh pair ran in beta-first order. Both readers used the same close-on-exec mode on the serial port and the same observer, startup checks, 240-second warmup and 900-second scoring duration. The host boot, MCU profile and guard rules stayed the same. Each arm observed 31 distinct core updates at 1060 mV. The minimum fan speed was 2475 RPM in both. Peak reported chip temperatures were 59.06 and 59.05 °C respectively.

| Reader | Fixed work | Work/min | Work including warmup | Seconds including preparation | Work/min including preparation |
| --- | ---: | ---: | ---: | ---: | ---: |
| Instrumented beta.1 | 25 | 1.667 | 30 | 1193.49 | 1.508 |
| Instrumented corrected + 12 s refresh | 29 | 1.933 | 37 | 1193.89 | 1.859 |

The fixed ratio was **1.160**. The exact conditional 95% interval was **0.656 to 2.065** assuming independent Poisson counts. For equal exposure, condition on 54 events, invert both binomial tails for the corrected fraction p with 29 successes and transform each limit to p/(1−p). Each accepted unit had difficulty one. Both windows had zero rejects, repeats, unknowns, abandoned submissions and pending submissions at either boundary. A single pair leaves block variability and order effects unresolved. It establishes no sustained improvement.

For the preparation-inclusive columns the clock starts before waiting for a fresh rail update and ends at the fixed endpoint. Waiting and cooling can overlap operation of the preceding reader. The two arm exposures exclude 86.47 seconds between the first fixed end and the second preparation start. The beta counter rose from 30 to 32 by the final pre-stop check. These two additional credits appear only in the combined total of 69 observed units over 2473.85 seconds, or 1.674/min. Cross-process uniqueness and credit after the last pre-stop sample are unresolved.

### Delivery observations

| Through final sample of each arm | Complete result frames | Good result replies | Bad result replies | Resyncs | Duplicate classifications | Unique accepts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Beta | 30 | 30 | 13 | 28 | 0 | 30 |
| Corrected | 54 | 54 | 0 | 0 | 17 | 37 |

These are cumulative host counters through the first samples after the fixed endpoints, including warmup. Both recorded zero status CRC errors and zero reconnects. All 17 corrected duplicate classifications appeared in just two intervals between samples. In the first, five more results coincided with four duplicates, one additional accept and one additional work send. In the second, 14 more results coincided with 13 duplicates and one more accept. The work-send counter stayed at 67. These deltas do not identify which results repeated or establish a particular MCU retry, work replacement or acknowledgment failure.

If the mapping and duplicate decisions are correct, all distinct decoded results in these samples already have corresponding credit. Even if all 54 corrected frames were independently eligible for one unit each, the ceiling on this particular decoded set would be 2.714 units/min over the preparation-inclusive exposure. It would take 62 units to reach 3.1075/min in that time. This calculation imposes no upper bound on earlier pipeline stages, different work scheduling, future windows or the physical device.

## Reverse order and the complete four-window screen

The first pair above and a second pair in reverse order used the same host boot and configured 2100 MHz DDR, 1480 mV Vddr target and nominal 1060 mV core. The second pair included a second observed core code of 1059 mV. DDR voltage was not independently measured. Each fresh reader had a 240-second warmup and 15 one-minute bins. The second pair also recorded cumulative duplicate reasons in each sample. Time order was beta, corrected, corrected, beta. The corrected package changes both UART handling and refresh, so the comparison cannot isolate those effects.

| Window | Fixed units | Units through endpoint including warmup | Elapsed seconds from preparation | Decoded frames | Good / bad result replies | Resyncs | Duplicate decisions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Beta 1 | 25 | 30 | 1193.49 | 30 | 30 / 13 | 28 | 0 |
| Corrected 1 | 29 | 37 | 1193.89 | 54 | 54 / 0 | 0 | 17 |
| Corrected 2 | 31 | 39 | 1177.55 | 48 | 48 / 0 | 0 | 8 |
| Beta 2 | 37 | 48 | 1169.20 | 52 | 52 / 42 | 52 | 3 |

Each fixed window was 900 seconds. All credited work had assigned difficulty one. No repeated or unattributed credit, rejected or abandoned submission or pending submission at either scoring boundary appeared in the four fixed windows. These small samples cannot confirm a rejection rate below 1%. Serial counters include warmup through the first captured sample after the endpoint. Bad result replies are UART responses, separate from pool rejections. There were no reconnects. This screen used instrumented readers and temporary supervisors. No wall energy was recorded.

### Throughput and uncertainty

Beta scored **62 units in 30 minutes** (2.067/min) and corrected scored **60** (2.000/min). The corrected/beta ratios were 29/25 and 31/37. Their geometric mean was **0.986**. The exploratory 95% interval across blocks was **0.125–7.789**. For two log ratios, use the mean plus or minus 12.7062 times their sample standard deviation divided by the square root of two, then exponentiate. With one degree of freedom the estimate is very imprecise. The pooled rate ratio was **0.968** with a separate conditional count-only interval of **0.667–1.403** under independent Poisson counts at equal exposure. Neither supports a sustained improvement. An independent matched repeat with more blocks would be required to quantify a small effect.

Including each arm's preparation, transition and warmup, beta scored 78 units in 2362.69 seconds (1.981/min) and corrected scored 76 in 2371.44 seconds (1.923/min). These attributed totals exclude later credit from the preceding process, which can remain active into preparation. There were 804.01 seconds outside those four exposures. Subsequent checks of the prior processes showed another 2, 19 and 4 units beyond their endpoints. Counting these once gives **179 observed units in 5538.14 seconds** (1.939/min) from first preparation through the final endpoint. That time includes transitions, waiting and interruptions within the series. The exact times of the extra credits are unknown. The prior process can also earn credit after its last check. Identity is deduplicated within each process only. This mixed result cannot rank the readers.

### What could be recovered from already decoded frames?

For this arithmetic only, hold all existing credits fixed, allow at most one unit per decoded frame and assign every other decoded frame to the fixed score, even ones outside the scoring window. This deliberately overstates the opportunity. The historical reference of 249 units in 7211.59 seconds requires 75, 94 and 125 units in 30 minutes for gains of 20%, 50% and 100%.

| Reader | Fixed units | Shortfall to the three targets | All decoded minus already credited at the sampled endpoints | Maximum with all extras | Maximum if duplicate decisions are correct |
| --- | ---: | ---: | ---: | ---: | ---: |
| Beta | 62 | 13 / 32 / 63 | 82 − 78 | 66 | 63 |
| Corrected | 60 | 15 / 34 / 65 | 102 − 76 | 86 | 61 |

The last column excludes 3 and 25 classified duplicate frames respectively, assuming they are disjoint from credited frames and carry no distinct additional work. The corrected reader recorded one unclassified result frame in its second run. The second beta run suppressed one stale submission. Neither observation warrants a resubmission. Even the generous bound falls eight units short of +50% for corrected and 28 short for beta. This rules out that gain **only by adding credit from these same decoded frames** under those assumptions. New work, different assignment weights, changes before decoding and different physical schedules fall outside the bound.

In the reverse pair, seven of the eight corrected duplicate decisions used the adjacent path. Five were classified before submission and two had unknown phase. One further decision matched a prior submission key. The second beta run recorded two adjacent decisions before submission and one submission-key repeat. The five and two pre-submission decisions and the same numbers of quarantine hits appeared in the same sampling intervals. These overlapping counters cannot establish an event-by-event match. The two unknown phases are distinct from the unclassified result frame and from missing pool attribution. No receiver counter establishes the number of untransmitted proofs. The next physical comparison needs synchronized MCU generation, extraction, queue, transmission and retirement evidence with valid assignment and submission checks.
