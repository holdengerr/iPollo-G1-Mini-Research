# Alternating timer deadlines on the G1 Mini SD boot

On December 27, 2026 UTC a temporary kernel module scheduled two callbacks per nominal 40 microsecond cycle. It held the cycle boundaries on an absolute monotonic timeline. The existing fixed cooling owner retained all four outputs. This measured callback timestamps without driving GPIO.

The run reached 4,000 cycles in 160,000,834 ns. The final callback arrived 834 ns after the last boundary. Six openings arrived at or beyond their closing deadlines, leaving no interval to schedule. This accounts for 7,994 callbacks instead of 8,000. A small final offset does not establish accurate individual intervals.

| Requested short phase (us) | Attempts | Omitted | Closed | Minimum / mean / maximum closed span (us) |
|---:|---:|---:|---:|---:|
|20|1000|1|999|10.084 / 19.940 / 20.333|
|10|1000|0|1000|8.875 / 9.955 / 10.000|
|4|1000|1|999|3.375 / 3.985 / 5.958|
|2|1000|4|996|1.208 / 1.236 / 1.417|

Each row ran once in the order shown. Means exclude omissions. The 2 us mean was 38.2 percent below its request. Even its longest completed span was short. On the 4 us row one closing callback arrived at least 4 us late. The 10 us row alone had no omission. Fixed order and a single short observation do not establish a reliable duty range.

For a future controller retain full cooling when an opening reaches or passes its closing deadline. Do not replay stale transitions. The 2 us request should not be used as a calibrated 95 percent duty setting. Before reducing any fan, independently establish inactive thermal conditions, automatic full recovery and the physical relationship between the line and the rotor. These data establish neither electrical pulse widths nor fan speed changes.

## Observation record

Header fields are cycles, callback count and elapsed ns. Rows give width in ns, attempts, omissions, completions, closes late by at least the width, peak opening and closing lateness, minimum, maximum and total completed span. All times are nanoseconds.

```text
K2 4000 7994 160000834
20000 1000 1 999 0 27334 2250 10084 20333 19919676
10000 1000 0 1000 0 3250 2125 8875 10000 9954714
4000 1000 1 999 1 7334 4750 3375 5958 3981212
2000 1000 4 996 0 3542 1167 1208 1417 1231251
```

The temporary module SHA256 was b7a1ebe1a9e939bc9de29bb2ae0f6587ba8b5c997032e0a2b9f07a76c8bc5b3d. Normal insertion, read and removal succeeded. The module was absent afterward. The same SD boot, fixed cooling, four advancing tach channels, watchdog descriptor ownership and unchanged bus accounting were verified at the boundaries. Each adjacent 21-reading wall-power window ranged from 14.7 to 14.8 W. These windows cannot measure the energy cost of the timed interval.
