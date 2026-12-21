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
