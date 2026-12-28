# G22 sensor updates while both ASIC clocks are held

On 2026-12-28 UTC the installed tuned G22 application (CRC identifier ffbefa6b) continued scheduling status updates with both compute clocks held. This allows a fresh pre-work observation during a native host handoff.

All 21 samples below come from one 22.08 second window on one G1 Mini. The installed S29 power service released the original miner. An observer used the shared I2C lock and checked the image identifier on both sides of each sample. Each successful sample required both gate words to read 0x10001 and both automatic restart countdowns to read zero. The observer issued no UART work. Four fan readings ranged from 4,500 to 4,700 RPM. The service subsequently reported both clocks held during cooldown, then entered supervised standby with the G22 in reset.

## Reproducing the calculation

Linux uptime brackets each sample in seconds. The counter at 0x3de4 advanced from 652627 to 674675, giving 22048 / 22.08 or approximately 998.6 ticks/s using the start of each endpoint bracket. Uptime is quantized to 10 ms. This short observation cannot bound oscillator drift or exclude brief stalls.

Add the counter to the remaining status delay at 0x6dd4. The sum increased by 5000 ticks across each of five reloads. Five samples fell one tick below the nominal plateau, consistent with separate register reads. Treat these as observations of the scheduler rather than atomic samples. The low half of 0x6fd0 decoded as packed decimal changed from 1544 through 1497, 1459, 1431 and 1406 to 1378. These are uncalibrated codes. The tach timestamp records when the host read the file.

For this installed image, a countdown reload plus a valid code is a useful startup check. The data do not establish ADC conversion age, UART publication cadence, custom interrupt behavior, thermal trip latency or protection during Linux loss. They do not measure mining throughput.

## Observations

All watchdog and governor readings were zero.

| Sample | Uptime bracket (s) | Ticks | Delay | Code | Tach read (s) | RPM 1 / 2 / 3 / 4 |
|---:|---|---:|---:|---:|---:|---|
| 0 | 18700.88–18700.89 | 652627 | 1698 | 1544 | 18700.82 | 4625 / 4550 / 4575 / 4550 |
| 1 | 18701.99–18702.00 | 653729 | 596 | 1544 | 18701.91 | 4650 / 4525 / 4575 / 4525 |
| 2 | 18703.09–18703.10 | 654831 | 4494 | 1497 | 18703.02 | 4625 / 4525 / 4575 / 4525 |
| 3 | 18704.19–18704.20 | 655931 | 3394 | 1497 | 18704.12 | 4700 / 4625 / 4625 / 4600 |
| 4 | 18705.30–18705.31 | 657036 | 2289 | 1497 | 18705.22 | 4625 / 4550 / 4575 / 4550 |
| 5 | 18706.41–18706.42 | 658143 | 1182 | 1497 | 18706.33 | 4650 / 4575 / 4575 / 4550 |
| 6 | 18707.51–18707.52 | 659242 | 83 | 1497 | 18707.43 | 4650 / 4575 / 4575 / 4550 |
| 7 | 18708.61–18708.62 | 660345 | 3980 | 1459 | 18708.54 | 4625 / 4525 / 4575 / 4550 |
| 8 | 18709.72–18709.73 | 661450 | 2875 | 1459 | 18709.64 | 4625 / 4550 / 4550 / 4525 |
| 9 | 18710.82–18710.83 | 662553 | 1771 | 1459 | 18710.75 | 4650 / 4525 / 4575 / 4525 |
| 10 | 18711.93–18711.94 | 663656 | 668 | 1459 | 18711.86 | 4625 / 4525 / 4575 / 4525 |
| 11 | 18713.03–18713.04 | 664758 | 4566 | 1431 | 18712.96 | 4625 / 4525 / 4575 / 4525 |
| 12 | 18714.14–18714.15 | 665865 | 3459 | 1431 | 18714.06 | 4625 / 4575 / 4575 / 4525 |
| 13 | 18715.24–18715.25 | 666965 | 2360 | 1431 | 18715.17 | 4650 / 4550 / 4575 / 4525 |
| 14 | 18716.34–18716.35 | 668064 | 1261 | 1431 | 18716.27 | 4625 / 4500 / 4575 / 4525 |
| 15 | 18717.44–18717.45 | 669169 | 156 | 1431 | 18717.37 | 4625 / 4550 / 4575 / 4525 |
| 16 | 18718.55–18718.56 | 670273 | 4052 | 1406 | 18718.48 | 4700 / 4600 / 4625 / 4575 |
| 17 | 18719.65–18719.66 | 671370 | 2954 | 1406 | 18719.58 | 4625 / 4525 / 4575 / 4550 |
| 18 | 18720.75–18720.76 | 672470 | 1855 | 1406 | 18720.68 | 4650 / 4550 / 4550 / 4525 |
| 19 | 18721.85–18721.86 | 673573 | 752 | 1406 | 18721.78 | 4625 / 4550 / 4575 / 4525 |
| 20 | 18722.96–18722.97 | 674675 | 4650 | 1378 | 18722.88 | 4625 / 4525 / 4575 / 4525 |
