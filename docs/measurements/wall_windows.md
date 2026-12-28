# Wall energy window length on the G1 Mini

The December 23 M21 observation covered 180.003 seconds of ordinary operation. No shutdown was commanded. The Shelly S4PL-00116US produced 361 observations at nominal half-second spacing. Its cumulative energy increased in 43 steps of 0.119 to 0.120 Wh. The closing identity check passed. There was no synchronized record of fan speed, rail current or accepted work.

## Decision

Use cumulative energy for sustained comparisons. Do not use a six-second difference of cumulative readings to establish a shutdown. Keep wall power, cooling feedback and independent compute-state evidence separate.

At 15 W, 576 seconds would accumulate 20 steps of 0.120 Wh. At 7 W this takes 1234.3 seconds. For the first stable standby characterization, reserve at least 21 minutes after rundown and extend until at least 2.4 Wh has accumulated. Recheck actual step size at low load. This planning rule makes one observed step at most 5% of the total under the stated model. It does not bound conversion delay, endpoint error or meter accuracy. Separate transition energy from the stable dwell. Individual cycle timing needs its own synchronized observations.

## Physical trace analysis

Each overlapping window spans twice the nominal seconds in sample intervals. Both methods use the actual controller read midpoints. Divide the change in energy by elapsed hours and compare with the trapezoidally integrated indicated power divided by duration.

| Nominal seconds | Windows | Counter range W | Integrated range W | Median absolute difference W | Largest difference W |
|---:|---:|---:|---:|---:|---:|
| 6 | 349 | 70.71 to 144.15 | 92.70 to 105.10 | 33.19 | 50.20 |
| 15 | 331 | 85.39 to 114.89 | 99.22 to 104.56 | 12.77 | 18.86 |
| 30 | 301 | 99.78 to 114.46 | 101.75 to 104.27 | 3.93 | 12.52 |
| 60 | 241 | 99.96 to 107.31 | 102.42 to 104.21 | 3.12 | 4.75 |
| 120 | 121 | 100.01 to 103.66 | 102.73 to 103.57 | 0.54 | 3.53 |
| 180 | 1 | 102.42 | 103.03 | 0.61 | 0.61 |

The six-second spans ranged from 5.944 to 6.059 seconds. These windows overlap and both readings come from the same meter. Neither is a calibration reference.

An exploratory check divided the 42 complete intervals between observed energy changes according to whether any indication after the left edge through the right edge fell below the existing 80 W screen. Five intervals had a median duration of 4.51 seconds, versus 4.00 seconds for the other 37. Shifting the power series two reads earlier or later left both medians within 0.01 seconds. Four episodes can straddle multiple intervals. The durations overlap and unknown conversion latency prevents event attribution. No inference of ASIC idle time follows.

## Reproduction

Run `python3 -B wall_windows.py` beside [the relative trace](wall_m21.csv). The columns contain midpoint offsets in half-nanosecond units, cumulative energy changes in milliwatt-hours and indicated power in tenths of a watt. The timestamp unit preserves integer midpoint arithmetic without implying measurement precision. Original device identifiers, absolute timestamps and cumulative starting values are excluded.
