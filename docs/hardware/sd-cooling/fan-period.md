# Fan timing on the fixed-cooling SD boot

On December 27 UTC the G1 Mini ran two non-actuating timing measurements with all four onboard fan outputs under the fixed cooling driver. The stock software requests a 40 microsecond period. At 90 percent its two nominal phases would be 36 and 4 microseconds. Neither experiment generated a PWM waveform.

## Results

| Observation | Linux normal task | Kernel high-resolution timer |
|---|---:|---:|
| Elapsed time (ms) | 250.016584 | 250.030333 |
| Reads or callbacks | 6249 reads | 6023 callbacks |
| Maximum lateness (microseconds) | 43.417 | 20.458 |
| At least 40 microseconds late | 1 read | 0 callbacks |

The task read 6250 timerfd expirations. It measured elapsed time after each read relative to the first expiration due in that batch. One read contained an extra expiration. The kernel instead set each next deadline 40000 ns after the current callback timestamp. Delays accumulated. The measured mean interval including launch was 250030333 / 6023 = 41512.6 ns, or about 24.09 kHz. Subtracting 6023 from 6250 does not count missed edges. The two tests differ in scheduling policy and measurement point, so their maxima do not establish a speedup.

Of 6023 callbacks, 18 arrived at least 2 microseconds late, 3 at least 4, and 1 at least 20. These are nested counts. A whole-period test therefore cannot establish the short phase needed near full duty. The next discriminating measurement would schedule alternating phases without driving a pin and separately count late phase boundaries. An electrical waveform and fan response still require independent observation.

## Conditions

Linux 6.12.71 on SD v4, no automatic mining. The kernel measurement ran once via a temporary module, SHA256 82910945a733a4cf46b927f43d8d649c93e831d93d8ceb90460c2fbb2b5293eb. Load, observation and normal removal succeeded. The out-of-tree kernel flag remained set. The fixed cooling status, advancing four tach channels and unchanged bus accounting were checked at the boundaries. PID 1 held the watchdog descriptor at both checks. No watchdog timeout or continuous protection was measured.

The meter reported 14.7 W in both windows around the normal task. Around the kernel test the 21 readings before were 14.7 W and the 21 afterward ranged from 14.6 to 14.7 W. These windows do not measure the energy of either short test. No fan setting changed and no regulator or mining result follows.
