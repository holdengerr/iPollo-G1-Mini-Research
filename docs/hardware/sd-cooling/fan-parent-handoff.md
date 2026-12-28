# Fan readiness before worker startup on the SD host

On December 26, 2026 the physical G1 Mini ran the standby parent's fan checks with the existing fixed cooling service. The parent sampled on turns with a requested 4 ms delay. It forked a heartbeat-only child after the first bounded fan reading. No mining worker, device lease, board callback, MCU transaction or fan command was involved.

**The first usable fan reading took 2.125 seconds.** This exceeded the earlier one-second worker rendezvous allowance by 1.125 seconds and left 1.875 seconds of the independent four-second priming budget. Acquire fan evidence before starting that rendezvous. A single run does not establish worst-case timing.

|Measurement|Observed|
|---|---:|
|Parent turns including priming|3,367|
|Observation after readiness|12.002 s|
|Child heartbeat publications|2,951|
|Longest gap between parent checks|6.353 ms|
|Longest interval between published heartbeats|4.099 ms|
|Oldest nonzero heartbeat sampled by parent|4.065 ms|
|Observed fan publications with usable bounds|12|
|Upper bounds on scan duration|1,076 to 1,088 ms|

All twelve publications cleared the proposed 160 rises/s criterion across all channels. Conservative minima were 166.360, 162.684, 164.522 and 163.603 rises/s using the [elapsed scan method](fan-scan-bounds.md). The weakest margin was 1.68%. These are pulse bounds, without RPM calibration or a thermal qualification. One wall timestamp advanced two seconds across a 1.070-second monotonic interval. Wall timestamps alone cannot count skipped publications.

The observed heartbeat intervals stayed below 20 ms. First-pulse latency was not separately recorded. The test cannot bound delays under board I/O or mining load. Independent 21-sample wall power windows averaged 14.690 W before and 14.714 W after. They exclude the observation itself and establish neither standby cycling nor energy efficiency.
