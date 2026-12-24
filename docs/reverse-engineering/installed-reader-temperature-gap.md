# Missing temperature during installed-reader operation

On December 23 at 12:44 UTC the installed pre-beta reader and original G22 reported running, connected and no active fault. The statistics were five seconds old, but the temperature source was missing. Zero was a sentinel. The last UART status was 71 seconds old, and the last fan control decision was 47 seconds old. The four tach readings were four seconds old at 2575/2625/2575/2525 RPM. PWM was reported at 50%. The read-only M33 check stopped at the source check. No second meter reading followed.

A separate welfare check at 12:45 UTC confirmed fresh temperature (58.94 °C, age 6 s), control (age 14 s) and tach readings (age 3 s, 2600/2625/2550/2525 RPM). Status count advanced 3410 to 3414 and accepts 907 to 909. No intervention occurred. No temperature or cooling continuity can be inferred during the gap.

In the installed reader source at 907462c, a previous valid UART temperature can set the fan temperature timestamp while the live sysfs timestamp remains unset. If temperature then disappears, neither the stale sysfs condition nor the never-valid fan condition necessarily selects maximum PWM. The update can return without changing duty. The cached observations are compatible with this path, but do not establish execution of a particular branch. This is a second observed missing-source endpoint after M14. Do not use a running flag or a recent tach alone as evidence of fresh temperature control.

## Descriptive comparison only

M05 B through M33 AE spans 24003 reader seconds. The failed endpoint excludes this run from thermal qualification and matched efficiency scoring. The following numbers use cached counter differences and the first meter reading at each endpoint. Clock and cumulative energy checks passed. No reconnect or difficulty change was counted. The meter mapping was not independently reidentified across the full run.

| Metric | B to M27 Z | Z to AE | Entire interval |
|---|---:|---:|---:|
| Elapsed reader seconds | 12916 | 11087 | 24003 |
| Difficulty-one accepts | 480 | 376 | 856 |
| Accepted difficulty/min | 2.230 | 2.035 | 2.140 |
| Indicated Wh | 365.975 | 314.289 | 680.264 |
| Mean W | 101.99 | 102.07 | 102.03 |
| Difficulty/kWh | 1312 | 1196 | 1258 |
| Duplicate fraction of decoded result frames | 21.29% | 20.75% | 21.06% |
| Resynchronizations/min | 4.49 | 3.22 | 3.90 |

The later rate ratio was 0.913 (conditional 95% interval 0.795–1.047). The data do not establish degradation. Fewer resynchronizations did not coincide with higher accepted work in this split. Across both windows 1097 decoded result frames minus 231 duplicates, 856 accepts, three rejects and three stale suppressions leaves four unclassified by this subtraction. Endpoint counters cannot locate a loss.

Against the historical 249 accepts in 7211.59 seconds the point ratio is 1.033 (0.896–1.194). Intervals invert the conditional binomial test for independent constant-rate Poisson counts. Different operating periods, a failed endpoint and an exploratory split preclude a matched comparison. These figures cannot bound custom firmware throughput.
