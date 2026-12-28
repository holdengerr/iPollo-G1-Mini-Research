# G1 Mini operating points: what is measured and what is missing

Offline analysis, December 28, 2026. Sources: 19 July clock runs, June and August status files, and December wall-energy windows. The engine and data are in [custom firmware PR 61](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/61).

## Main results

1. **No recorded setting is shown to beat the installed one.** That is 2100 MHz DDR, second clock 315, 1480 mV Vddr target, 1060 mV Vcore.
2. **Efficiency between mining settings has never been measured.** Every wall-energy record in the archive is at the installed setting. The July power column is zero in all rows.
3. **More clock gives less and less.** From 1848 to 2100 MHz the clock rises 13.6 % and finished graphs rise 7.6 %. At 2112 MHz resets rise about 19 % and speed does not improve.
4. **Shares cannot guide tuning.** They need about 250 hours per setting to show a 2 % gain. The graph counter needs about 22 minutes.

## Profiles

Values are pooled. "±" is one standard error. "-" means not recorded.

| DDR MHz / second clock | Vddr / Vcore mV | Hours | Raw graphs/s | Resets/min | Yield | Accepted/h | Wall W | Accepted/kWh |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1848 / 277 | not recorded | 28.9 | 1.547 ± 0.001 | - | 0.87 ± 0.02 | 110 ± 2 | - | - |
| 1872 / 280 | not recorded | 1.3 | 1.553 ± 0.005 | - | 0.83 ± 0.07 | 100 ± 9 | - | - |
| 1872 / 280 | 1300 / 1080 | 1.0 | - | - | - | 125 ± 11 | - | - |
| 1896 / 284 | not recorded | 1.0 | 1.575 ± 0.005 | - | 0.79 ± 0.08 | 94 ± 10 | - | - |
| 2088 / 315 | 1480 / 1060 | 0.5 | 1.658 ± 0.008 | 1.40 ± 0.22 | 0.68 ± 0.10 | 94 ± 14 | - | - |
| 2100 / 314 | 1480 / 1060 | 1.0 | 1.670 ± 0.006 | 1.46 ± 0.16 | 0.89 ± 0.08 | 125 ± 11 | - | - |
| **2100 / 315, installed** | 1480 / 1060 | 19.1 | 1.665 ± 0.002 | 1.50 ± 0.08 | 0.87 ± 0.02 | 125 ± 3 | 102.0 | 1,287 ± 47 |
| 2100 / 316 | 1480 / 1060 | 1.0 | 1.665 ± 0.006 | 1.47 ± 0.16 | 0.91 ± 0.08 | 128 ± 11 | - | - |
| 2112 / 315 | 1480 / 1060 | 5.5 | 1.662 ± 0.002 | 1.78 ± 0.07 | 0.85 ± 0.03 | 120 ± 5 | - | - |
| 2112 / 316 | 1480 / 1060 | 1.2 | 1.653 ± 0.005 | 1.98 ± 0.17 | 0.83 ± 0.07 | 115 ± 10 | - | - |
| 2208 / 331 | 1480 to 1560 / 1060 | 0.1 | 0.38 to 0.65 | 31 to 39 | - | - | - | - |

- Raw rate comes from the hardware counter in July and December. For June and August it is the host's display average ÷ 0.85. In July, where both exist, they agree within 0.2 % on average and 1.4 % at worst.
- Accepted shares are difficulty 1 where recorded. July did not record difficulty.
- The June host lost some shares for its own reasons, so compare June on graphs, not shares.
- Runs in which the factory governor changed the clock are left out, because they belong to no single setting.

## Which settings can be ruled out

| Setting | Verdict |
|---|---|
| 2208 / 331 | Ruled out. Resets every two seconds, and a quarter to two fifths of normal speed |
| 2112 / 316 | Worse than installed on both speed and resets |
| 2112 / 315 | More resets, no gain in speed |
| 2088, 2100/314, 2100/316 | Cannot be told apart from installed |
| 1848 to 1896 | Slower. **Could still be more efficient**, which is open |

A setting without a power reading cannot be called worse on efficiency. To match the installed setting on graphs per Wh, 1848 MHz must draw under **94.8 W** and 1872 MHz under 95.1 W. These are break-even figures, not measurements.

## Why July shares misled

In the first ten July runs, 2112 MHz had the most shares: 138 an hour against 116. Graph counts showed no gain. In the later matched and long runs it fell to 118, and the installed setting reached 130. Two equal settings compared for 30 minutes will differ by 5 % or more in shares 78 % of the time.

## Recommended tests

Each needs its own hardware review. Run in the order A B B A, with 10 minutes of settling.

| Order | Test | Question | Time |
|---|---|---|---|
| 1 | Second clock 300 against 315 at 2100 MHz | Does it save power at equal speed? | Four 30 min blocks |
| 2 | 1848 / 277 against installed, same voltages | Does it draw under 94.8 W? | Four 30 min blocks |
| 3 | Lower voltage at the better clock | Is the saving larger? | After a separate voltage review |

Two 30 minute blocks per setting are enough to detect a 2 % change in graphs per Wh. Proof yield for a winner needs about 37 hours per setting, if a 5 % loss must be excluded.
