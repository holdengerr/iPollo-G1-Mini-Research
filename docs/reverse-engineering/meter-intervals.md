# What the wall meter resolves during short power dips

Use cumulative Wh for sustained efficiency comparisons. A six-second difference of the energy counter cannot by itself confirm shutdown. In the new trace, 173 of 349 overlapping windows implied less than 80 W even though every wattage reading within those windows was at least 80 W.

## Physical observation on December 23, 2026

The second read-only run (M32, 12:22:16 to 12:25:16 UTC) recorded 5.121 Wh in approximately 180 seconds, equivalent to 102.43 W. The displayed power ranged from 50.0 to 111.6 W with a median of 104.2 W. Three separate groups contained indications below 80 W. Both captures produced 39 increments of 0.119 Wh and four of 0.120 Wh each.

| Trace | Mean interval containing a low | Without a low | Intervals ≥4.75 s with / without a low |
|---|---:|---:|---:|
| M21 exploratory | 4.753 s (4) | 4.118 s (38) | 2 / 0 |
| M32 repeat | 4.648 s (3) | 4.143 s (39) | 1 / 1 |

Longer mean intervals repeated. Both M21 intervals lasting at least 4.75 s contained a low. Only one of the two in M32 did. Reversing endpoint inclusion reduced the mean difference from 0.506 to 0.245 s in M32 and from 0.635 to 0.475 s in M21. A single dip can overlap multiple intervals. Neither channel independently identifies an ASIC event.

| Nominal window | M21 counter-derived watts | M32 counter-derived watts | Windows below 80 W despite all readings ≥80 W, M21 / M32 |
|---|---:|---:|---:|
| 6 s | 70.71–144.15 | 70.99–144.35 | 167 / 173 |
| 12 s | 71.26–107.90 | 71.30–107.69 | 23 / 28 |
| 30 s | 99.78–114.46 | 99.88–114.44 | 0 / 0 |
| 60 s | 99.96–107.31 | 99.97–107.27 | 0 / 0 |

No physical stop was attempted. These observations do not measure recovery, proof throughput or the duration of any compute interruption.

## Reproduction

[Earlier trace](meter-m21.csv) and [fresh trace](meter-m32.csv) contain relative read midpoints, indicated watts and cumulative energy above the first reading. The meter supplied both quantities. No commands changed the load. Each trace covers 361 readings, half a second apart nominally. There is no synchronized fan or miner record.

For each row where cumulative energy rose relative to its predecessor, measure the midpoint interval to the next such row. Count a low indication if any reading below 80 W occurs from the first row inclusive to the next exclusive. Repeat including the end instead of the beginning. The split is descriptive, taken from the earlier trace protocol. Longer intervals include more opportunities for a low. The four-second scale of energy updates and half-second polling limit timing resolution.

For the secondary window analysis, take every pair of rows separated by 12, 24, 60 or 120 indices. Compute 3600 times the change in Wh divided by actual midpoint separation in seconds. Check every indicated wattage including both endpoints. Windows overlap and repeated values can come from a single publication. Counts describe these traces and cannot be interpreted as independent trials.

A 0.119 Wh increment contributes 71.4 W to a six-second average. A second increment doubles that estimate even if instantaneous readings stay near 104 W. For a one-hour experiment that same increment contributes 0.119 W. This illustrates sensitivity to the display step alone. It does not bound meter error, publication lag or unobserved load changes.
