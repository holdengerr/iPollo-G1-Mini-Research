# Settled wall power on the fixed-cooling SD boot

The attended SD boot settled below 15 W on the laboratory meter with fixed cooling requested. All four fan channels showed rotation at both boundaries. This result is for an SD boot without automatic mining. It does not demonstrate a transition from mining to standby, selective rail shutdown or wake without reboot.

## Measurement

On December 26 the Shelly recorded 254 readings over 1,265.019 seconds at nominal five-second spacing. The largest interval was 5.180 seconds. The controller checked the same Linux boot, unchanged kernel cooling request, same fan producer and two advancing four-channel records before and after the window. The boundary readings ranged from 4,400 to 4,575 estimated RPM. No mining process was seen in either process-name snapshot. These checks do not cover every instant in the window.

| Method | Measured result |
|---|---:|
| Displayed range | 14.6 to 14.8 W |
| Time-weighted displayed power | 14.7014 W |
| Integrated displayed power | 5.1660 Wh |
| Meter counter increase | 5.1210 Wh |
| Mean from counter | 14.5734 W |
| First and last approximately five minutes | 14.7042 and 14.7017 W |

The display-based mean was 0.299 W below 15 W and 7.701 W above 7 W. These are two outputs from one meter. Its energy counter advanced in 43 steps of 0.119 to 0.120 Wh. One step over this window represents up to 0.342 W, enough to account for the 0.128 W difference between the two means. Instrument accuracy and reporting delay remain unmeasured. The margin cannot establish a guaranteed power limit.

Neither the earlier 15.288 W window nor the later settled reading isolates the cost of cooling. We did not change the fan setting. The 104 W pre-boot condition included a different runtime and workload, so this comparison gives no estimate of mining efficiency.

## Reproduction

Run `python3 -B dwell.py` alongside [the relative readings](dwell.csv). The integration uses the trapezoid rule on elapsed monotonic midpoint times. The complete-increment sensitivity uses the observations bracketing the first and last visible counter updates. It assumes those updates occurred between their adjacent reads. This range describes sampling resolution only and excludes calibration and reporting latency.

## G22 issue history on the same boot

About 30 minutes after Linux started, two snapshots 5.006 seconds apart showed zero recorded G22 address matches on each of the three adapters. Each adapter retained its own probe timestamp, approximately 1.38 to 1.39 seconds after boot. The observer checked sysfs identity, the device tree route, zero counters and the idle flag. It opened no I2C character device.

The SD kernel counts attempts containing a low-seven-bit address match for 0x7e at the instrumented controller callbacks. The result covers the current adapter instances only. It cannot exclude traffic before probe, external masters, unsupported paths or MCU activity independent of Linux.

The GPIO LED driver reported reset1 requested high at both boundaries, matching the device tree default on PD3. This is cached software intent. A completed low-high pulse would leave the same value. Electrical reset, MCU execution and individual rail states remain unknown.
