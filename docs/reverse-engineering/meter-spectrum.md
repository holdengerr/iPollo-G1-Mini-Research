# Sampling interval can move the apparent power average

Use cumulative Wh between matched endpoints for sustained comparisons. When collecting indicated power for context, keep the full half-second series. In the two archived three-minute runs, selecting one value every 12 seconds could change the mean by up to 4.53 W just by changing which poll came first.

Run `python -B meter-spectrum.py` beside the two meter CSVs. Use the first 360 reads, excluding the closing endpoint. For each spacing take every possible starting offset within one stride, with equal sample counts. These are subsamples of existing observations. They do not predict how the device would behave if polled less often.

| Nominal spacing | M21 mean range W | M32 mean range W |
|---|---:|---:|
| 1 s | 103.00–103.05 | 103.09–103.35 |
| 4 s | 102.18–104.45 | 101.92–103.87 |
| 6 s | 101.38–104.27 | 101.92–104.52 |
| 12 s | 101.23–104.77 | 100.28–104.81 |

## An exploratory pattern

The largest Fourier amplitude among 2 through 84 cycles per 180 seconds fell at 38 cycles in M21 and 37 in M32 (4.74 and 4.86 seconds). After flooring readings below 99 W to 99 W to reduce the influence of dips, the peaks were 40 and 37 cycles (0.763 and 1.219 W amplitude). Omitting those readings instead gave 39 and 37 cycles. Using response midpoints preserved each peak bin. The 12-second component after flooring was only 0.095 and 0.041 W.

These are descriptive peaks selected after seeing both records. Neither record includes synchronized work dispatches. No fixed refresh schedule, source of the fluctuations, duration of ASIC activity or lost work can be inferred. A separate prospective capture stopped at controller preflight before any new measurement. See [energy counter resolution](meter-intervals.md) for short-window limits.
