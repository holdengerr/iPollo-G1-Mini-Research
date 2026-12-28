# G22 timer rates across archived clock settings

## Timer2 and the three scalar registers

Five sequential register sweeps on July 5, 2026 returned 175, 200 and 315 at 0x40000108, 0x40000114 and 0x40000120 respectively. The middle value agrees with the loader's literal 0xc8. The sweeps were separate from the following experiment. There is no middle-register readback for every setting.

Six archived runs changed one outer scalar at a time, in order A, B, C, C, B, A. The reconstructed Mini Timer2 interrupt decrements the governor countdown at 0x6dec while above one. Its normal reload is 15,001. Timer2 is programmed with 4,000,000. These counts provide a way to test whether the timer service rate scaled in proportion to either outer setting.

| Profile | Primary | Secondary | Round 1 decrements/s (spans) | Round 2 decrements/s (spans) |
|---|---:|---:|---:|---:|
| A | 175 | 315 | 50.00004 (8) | 49.99084 (7) |
| B | 176 | 315 | 49.99254 (7) | 49.99711 (7) |
| C | 176 | 316 | 50.00033 (4) | 50.00285 (6) |

Each cell is the median of endpoint countdown changes divided by recorded epoch differences across descending spans of at least 120 seconds. The PC recorded wall time after collecting each batch and assigned register responses by position. This assumes comparable batch latency, correctly ordered responses and no wall-clock step. Use measurement rows only. Split at nondecreasing counts, counts outside 2 through 15,001, mismatched settings and gaps outside (0,10) seconds. A hidden reload or an erroneous in-range value can still contaminate a span. In round 2, one B countdown and one C primary read returned the same implausible 47,827,661. The B and C rows are excluded. A separate A countdown fell from 9,605 to 315 and rebounded to 9,032. Retaining that in-range anomaly yields a 131.67/s outlier at the 60-second cutoff. Across cutoffs of 60, 120 and 180 seconds the six run medians all lie between 49.9908 and 50.0043/s.

At 50/s, proportional scaling predicts about +0.286/s for A to B and +0.159/s for B to C. Neither shift appears in the run medians. A nominal 200 million counts/s is consistent with the reload and typical service rate under one service per interval. This does not establish the frequency, the source register, interrupt losses or the pre-bootstrap rate. No change to the middle scalar was tested.

## Timer3 publication timing

Two separate December 4 hybrid V7 captures contain 124 and 50 usable publication brackets. For adjacent valid same-generation observations 220 to 280 ms apart with a single count increment, bracket the publication by the previous read start and the later read return. For each run, ask whether one phase and a constant period can fit all brackets.

| Run | Feasible period in ms | Width of feasible phase at 500 ms |
|---|---:|---:|
| Rescue | 499.908838 to 500.026915 | 21.992776 ms |
| Late proof | 499.986553 to 500.084681 | 1.270212 ms |

For every pair of brackets i and j, divide the later start minus the earlier end and the later end minus the earlier start by the count difference. Intersect these bounds. At a given period, subtract count times period from both ends of every bracket and intersect the resulting phase intervals. 500 ms is feasible in both runs under this model. These are consistency tests assuming coherent markers and uninterrupted count identity. They do not bound individual service jitter or prove oscillator accuracy.

The historical Timer0 service deficit cannot be assigned to a shared frequency error from these separate runs. The current guarded restart application parks before programming Timer0. These data do not qualify any active timebase.
