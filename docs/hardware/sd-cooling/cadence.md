# SD fan feedback at the supervisor polling interval

On December 26 a RAM-only observer polled the existing four-channel tach reader 241 times over 60.126 seconds. It used the same 250 ms refresh interval and the same active freshness check as the Linux parent. The miner remained in its fixed-cooling SD environment. There was no fan adjustment or mining workload.

The oldest conservative acquisition time at a ready poll was 2,256 ms before that poll, leaving 1,744 ms to the existing 4,000 ms cutoff at that instant. Peak observed poll duration was 0.361 ms. These are unloaded results. Keep the active cutoff unchanged and recheck scheduling under load before relying on the margin.

## What the numbers mean

The producer performs 1,000 sampling iterations with a requested 1 ms sleep after each and multiplies observed rises by 25. That convention omits elapsed scan time. The measured mean publication interval was 1.0704 to 1.0795 seconds. A count per publication cannot be used interchangeably with a count per second.

| Channel | Observed rises | Rises per elapsed second | Mean legacy indication |
|---|---:|---:|---:|
| 1 | 10,029 | 168.91 to 170.35 | 4,558.64 |
| 2 | 9,794 | 164.95 to 166.36 | 4,451.82 |
| 3 | 9,904 | 166.81 to 168.23 | 4,501.82 |
| 4 | 9,857 | 166.01 to 167.43 | 4,480.45 |

These rates describe published rising edges over elapsed time. Physical pulses per revolution, edge loss and mechanical RPM were not calibrated. No channel position or safe minimum speed follows. Longer scans could increase the displayed value at constant speed. Keep raw rise counts and monotonic elapsed time together in future telemetry.

## Reproduce

Run `python3 -B analyze.py` next to [rows.txt](rows.txt). Each P row contains the previous read start and current read end in monotonic ns, the publication epoch and four rise counts. The S row gives polls, records, elapsed ns, peak poll ns, oldest ready acquisition age in ms and observer CPU time in microseconds.

Of 57 records, the first was present before monitoring. The next publication establishes the first observed boundary. Sum the subsequent 55 counts per channel over the 55 intervals from that boundary to the last one. Subtract the latest possible initial time from the earliest final time for the minimum elapsed span and vice versa for the maximum. The resulting bounds cover publication timing only. They assume consecutive publications and do not measure latency between the last GPIO sample and file publication.

## Host overhead and available monitoring

The observer used 68.377 ms CPU time. The separate tach producer gained 111 process ticks while aggregate non-idle counters gained only 65. The two accounting sources disagree. Do not use this run to assign a processor load or wattage to the producer.

The SD boot exposed no matching thermal-zone types, hwmon names or CPU-frequency policy drivers. The registered regulator names were regulator-dummy, vcc3v0, vcc3v3 and vcc5v0. None identifies a measured ASIC rail. Temperature and voltage attributes were not read.
