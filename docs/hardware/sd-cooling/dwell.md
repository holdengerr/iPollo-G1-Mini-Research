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

## Separate short meter recording

This December 26 recording contains only wall-meter observations. The planned simultaneous host observation never started. No claim about fan state, board activity or deployed firmware follows from these samples. The relative CSV contains only elapsed request start and end times, displayed watts and change in cumulative Wh. Run `python3 -B meter_edges.py` beside `meter.csv`.

Across 271 reads the request midpoint span is 135.0036 s. Time-weighted display power is 14.7030 W. Dividing the entire 0.596 Wh change by this span gives 15.8929 W. The earlier 15.85 W estimate used a slightly longer wrapper interval. The first counter increase appears within 1.63 seconds of starting. The final increase appears before 119.63 seconds. Counting all five steps against the recording duration includes an unknown contribution before recording and misses the trailing fraction.

From the first visible increase to the last there are four complete increments totalling 0.476 Wh. Bracketing each update by the previous request start and current request end gives 117.3739 to 118.6199 s, equivalent to 14.4461 to 14.5995 W. This range covers request timing alone. It excludes meter accuracy, counter rounding and variable reporting delay. Even its upper end is below the displayed 14.7 W minimum. The two channels are not interchangeable. The short full-window result cannot establish a physical excursion above 15 W.

At this load a single observed 0.120 Wh step contributes 0.12 W over an hour or 0.10 W over 72 minutes. Use time-aligned full-window energy for matched mining comparisons, retain the update brackets and report boundary sensitivity separately. Never trim energy without matching the work interval. Check the actual step size again under load.
