# G22 sensor updates while both ASIC clocks are held

On 2026-12-28 UTC the installed tuned G22 application (CRC identifier ffbefa6b) continued scheduling status updates with both compute clocks held. This allows a fresh pre-work observation during a native host handoff.

[All 21 samples](g22-held-sampling.csv) come from one 22.08 second window on one G1 Mini. The installed S29 power service released the original miner. An observer used the shared I2C lock and checked the image identifier on both sides of each sample. Each successful sample required both gate words to read 0x10001 and both automatic restart countdowns to read zero. The observer issued no UART work. Four fan readings ranged from 4,500 to 4,700 RPM. The service subsequently reported both clocks held during cooldown, then entered supervised standby with the G22 in reset.

## Reproducing the calculation

Linux uptime brackets each sample in seconds. The counter at 0x3de4 advanced from 652627 to 674675, giving 22048 / 22.08 or approximately 998.6 ticks/s using the start of each endpoint bracket. Uptime is quantized to 10 ms. This short observation cannot bound oscillator drift or exclude brief stalls.

Add the counter to the remaining status delay at 0x6dd4. The sum increased by 5000 ticks across each of five reloads. Five samples fell one tick below the nominal plateau, consistent with separate register reads. Treat these as observations of the scheduler rather than atomic samples. The low half of 0x6fd0 decoded as packed decimal changed from 1544 through 1497, 1459, 1431 and 1406 to 1378. These are uncalibrated codes. The tach timestamp records when the host read the file.

For this installed image, a countdown reload plus a valid code is a useful startup check. The data do not establish ADC conversion age, UART publication cadence, custom interrupt behavior, thermal trip latency or protection during Linux loss. They do not measure mining throughput.
