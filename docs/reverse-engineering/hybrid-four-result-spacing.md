# Four-result spacing in the physical hybrid runs

Retain the two-slot scheduling threshold as an experiment. These archives provide no evidence that four results entered a direct MCU queue during one partial status. They also cannot rule it out.

For each run separately, order the independently matched proof frames by host acknowledgment enqueue time. For each set of four consecutive observations subtract the first time from the fourth. Repeat after filtering to positive pool replies. Compare with the interval between host dispatch and the positive work reply.

| Run | Assignments | Observed / credited | Shortest four observations | Shortest four credited | Dispatch to positive reply, min / median / max |
|---|---:|---:|---:|---:|---:|
| V7 initial | 27 | 14 / 7 | 53.69 s | 159.22 s | 120 / 130 / 140 ms |
| V7 later | 25 | 13 / 10 | 45.80 s | 66.83 s | 120 / 130 / 190 ms |
| V8 hour | 149 | 57 / 37 | 12.47 s | 65.79 s | 110 / 120 / 190 ms |

The fastest V8 sequence appeared on assignments 145 through 148 at relative times 0, 4.46, 6.62 and 12.47 seconds. The last two matched earlier work and appeared about 30 and 40 ms after the new work replies. Only the second observation received pool credit. Each run's fastest four included two earlier-work observations at the end.

An exploratory 60-second screen found six overlapping four-observation windows across all three runs. Every one contained earlier work. The hybrid host rearmed between results, which constrains what these records can show. These are host times with roughly 10 ms granularity. The direct scheduler's partial status duration, unsent count, READY arrival times and simultaneous queue depth cannot be estimated from these spans. To justify earlier transmission at depth one, capture depth at status start, distinct extractions before confirmation, first transmission and retirement under the same generation history.
