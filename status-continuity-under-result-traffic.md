# Status continuity under result traffic at 2100 MHz

## What the archived hardware runs establish

The historical campaign reported on December 13 includes 14 non-overlapping windows totaling 46,943.47 seconds (13.04 hours). All 1,200 adjacent snapshot intervals in which the valid-result count increased also advanced the status count. These windows therefore demonstrate that this MCU and board can sustain host-visible status reporting while delivering results. This is an interval-level observation. It does not prove that each individual result arrived alongside a status.

The later internal reader recorded two intervals with two additional results each and no new status in 21 and 35 reader seconds. Its retained event log separately contained a 92-second gap. The different host implementations, workloads, boot histories and settings preclude assigning that difference to a particular change.

## Physical evidence

Each row is a within-run difference from the first selected observation to the last sampled one. Traffic intervals require at least one additional result. The last column gives the largest step in the latest recorded status timestamp between successive polls. All poll spacings were at most 22.56 seconds. Totals exclude time between runs.

| Host trial | Seconds | Status frames | Result frames | CRC resyncs | D1 accepted | Traffic intervals | Max stamp step (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| beta-hour | 3611.34 | 708 | 130 | 130 | 123 | 91 | 31 |
| serial-beta2 | 3616.83 | 720 | 179 | 0 | 111 | 86 | 26 |
| serial-guard | 3601.46 | 718 | 197 | 0 | 147 | 103 | 26 |
| ack5 | 1211.62 | 241 | 48 | 0 | 42 | 27 | 21 |
| ack25 | 1215.01 | 242 | 50 | 0 | 39 | 28 | 21 |
| ack50 | 1207.07 | 240 | 99 | 1 | 42 | 31 | 21 |
| ack0 | 3603.02 | 717 | 144 | 0 | 122 | 94 | 25 |
| fast | 3611.83 | 720 | 127 | 0 | 110 | 83 | 25 |
| perf-turnover | 3611.4 | 720 | 163 | 0 | 125 | 96 | 26 |
| perf-native | 3609.31 | 720 | 112 | 0 | 107 | 79 | 25 |
| perf-refresh | 3620.92 | 722 | 155 | 0 | 136 | 93 | 26 |
| perf-control | 3600.25 | 699 | 129 | 125 | 126 | 97 | 26 |
| perf-refresh2 | 3602.42 | 717 | 187 | 0 | 138 | 97 | 26 |
| combined | 7220.99 | 1440 | 258 | 0 | 250 | 195 | 25 |

The combined run used the original MCU with a native ARM serial receiver and Lua mining logic. It reported 250 accepts in 7,220.99 seconds, or 2.077 accepted difficulty/minute. All 195 traffic intervals advanced status. Two separate Lua refresh runs together recorded 274 in 7,223.34 seconds, or 2.276/minute. Their 190 traffic intervals also advanced status. These were sequential experiments on different jobs. No speedup is established by this comparison. Neither implementation is the fully custom host and MCU.

## Method and limitations

The 2,474 snapshots come from 14 selected 2100 MHz series with the same target boot, one primary reader identity within each run, difficulty one, the same archived application pin (6ac8f005…) and corresponding loader CRC evidence. These are historical physical data, not a fresh deployment. Do not join the last snapshot of one run to the first of the next. Compare only consecutive snapshots sorted by target uptime. Compute differences of cumulative result, status and acceptance counters independently. A positive result delta may include duplicates. A pool credit can follow an earlier submission.

Between the first and last recorded status in a run, if event stamps are ordered, any consecutive event gap lies within a pair of observed latest-status stamps. Thus the maximum observed step of 31 integer seconds is incompatible with a 92-second gap in those recorded timestamps under that assumption. Three of the 2,460 intervals showed no status advance, all without new results. Snapshot ages down to −1 second reflect asynchronous sampling. The samples do not reveal individual arrival times. The difference between target epoch and uptime varied by less than 1.1 seconds within each run. Short clock excursions between polls cannot be excluded.

The Lua refresh reader stamps status at decode. The combined receiver uses the last byte's host read timestamp to estimate delivery delay, rounded up in seconds and subtracted from the Lua epoch. These timestamp conventions differ. A status count can advance before validation of usable temperature. No claim of continuous calibrated temperature, MCU transmission times, verified fan response or protection during host loss follows.

The combined receiver's archived rail fields include 225 distinct cache epochs. Of these, 222 reported 1060 mV and three reported 1059 mV. The DDR value was unavailable. No per-field power, stage temperature, PAGE or transaction acknowledgment was retained. These rows cannot distinguish a rail shutdown from a workload drop.
