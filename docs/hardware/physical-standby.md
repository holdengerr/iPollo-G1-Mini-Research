# Stopping compute, regulator access, fans and standby power

Measured on one G1 Mini on December 27, 2026 UTC, in one Linux boot, with community firmware 1.2.1-test5 and its
tuned G22 application (2100 MHz DDR, 1060 mV core). Wall power is a 1 Hz Shelly plug reading. Labels: **measured**,
**datasheet** (Renesas FN8748), **inferred**, **open**.

## Results

| State | Fans | Wall power |
|---|---|---|
| ASIC hashing | 50 % command | about 102 W |
| ASIC hashing | 100 % | 104 to 106 W |
| Both ASIC clocks held | 100 % | 23.4 W |
| Clocks held | lowest command | 19.3 W |
| Clocks held, core 860 mV | 100 % | 19.0 W |
| G22 in reset, core 1060 mV | 100 % | 16.0 W |
| **G22 in reset, core 860 mV** | lowest command, about 1,350 RPM | **9.9 W** |

Linux and the network stayed up in every state. Mining resumed from the last state to a pool-accepted share in 61 s
without a Linux reboot. **Measured.**

## Stopping the mining program does not stop the ASIC

With the mining service gone for half an hour, the miner still drew about 100 W on its last job. The fans kept their last
setting with nothing on Linux controlling them. **Measured.**

## Linux can reach G22 memory and registers while the application runs

The I2C device at `0x7e` takes a four-byte big-endian address, then returns or accepts four big-endian bytes. This works on the live
application for RAM, clock gates and the port that carries the regulator bus. Every write returned `ENXIO`, including the
ones that took effect, so confirm each by reading back. **Measured.**

To hold compute: write 0 to RAM `0x6dec` and `0x6dd8` (the two restart countdowns), then `0x10001` to `0x40000100` and
`0x40000118` (the clock gates). ASIC progress at `0x41000030` stops, and the G22 keeps running. Without the first two writes the
firmware restarts compute by itself after up to 300 s (instruction replay). The RAM addresses belong to this
application build. The hold outlasted that time in this session. **Measured.**

`/sys/class/leds/reset1/brightness` at 0 holds the G22 in reset. The stock-format loader restarts it in 7 s. **Measured.**

## Regulator

All reads below were acknowledged and passed the PMBus checksum. [Full table](../appendices/physical-standby-data.md#regulator-registers).

| Item | Value | Meaning |
|---|---|---|
| IC_DEVICE_ID | `49D22800` | ISL68127 |
| ON_OFF_CONFIG | `0x16` | Outputs follow the enable pin only. OPERATION is ignored |
| WRITE_PROTECT | `0x00` | Writes are open |
| Page 0, DDR | 1480 mV, 0.3 A with clocks held | |
| Page 1, core | 1060 mV, about 9.5 A with clocks held | about 10 W with no compute |
| Core undervoltage trip | 800 mV | Latches the output off until the enable pin cycles (datasheet) |

The G22 is the only route to the regulator found. The host connector's `EN1` contact faces a carrier contact marked `NC`, and only one I2C pair
crosses to the mining side (photo labels, not continuity). With `16h` the OPERATION command does nothing. The datasheet value `1Eh` would make both the
enable pin and OPERATION necessary, which gives each output its own off command. That has not been tried.
[Power domains, control paths and the proposed test](regulator-shutdown-proposal.md).

The core target was lowered live from 1060 to 860 mV in 20 mV steps and returned.
[Steps](../appendices/physical-standby-data.md#core-voltage-steps). Wall power fell from 23.5 to 19.0 W in matching steps, which
is evidence of a real rail change independent of the regulator's own report. **Measured.**

## Repeated cycles

One cycle is: stop from live mining, reach standby, wait 20 s, start, get a pool-accepted share, wait 15 s.
[Every completed cycle](../appendices/physical-standby-data.md#standby-cycles).

| Run | Cycles completed | End |
|---|---|---|
| A | 3 | Cycle 4 left standby correctly, then a race in the control program reported a fault and mining was not started |
| B | 12 | Cycle 13: one regulator transaction was cut short with the clock line low. The retry restored 1060 mV, but the control program treated the latched communication flag as a fault |
| C | 20 | Completed with no fault. The log shows no repeated read and no repeated voltage restore. Repeated voltage writes and repeated line writes were not logged |

In run C, stop to standby took 54 to 73 s and start to first accepted share 54 to 129 s. No share was rejected during the cycles.
Wall power below 12 W averaged 10.0 W. After run C mining continued with 30 accepted and 1 rejected share in the first 16 minutes. Runs A to C were in one Linux boot. **Measured.**

The probable cause in run B is the G22 application rewriting the same port register, which can undo a line change (inferred). The driver used
in run C reads back and repeats each line change. That repair is proven only in an offline test. Run C did not log
repeated line writes or repeated voltage writes, so it is unknown whether any occurred.

### 100-cycle run

Run D repeated the same cycle 100 times with the installed package, in one later Linux boot, over 4 h 40 min.
**All 100 cycles completed, with no fault and no manual step.** [Every cycle](../appendices/physical-standby-data.md#100-cycle-run).

| Measurement | Lowest | Median | Mean | Highest |
|---|---|---|---|---|
| Stop command to both ASIC clocks held | 23.8 s | 24.8 s | 24.7 s | 27.8 s |
| Stop command to standby | 54.1 s | 55.3 s | 58.4 s | 78.4 s |
| Start command to mining service running | 21.8 s | 22.1 s | 22.3 s | 41.2 s |
| Start command to first accepted share | 48.4 s | 67.8 s | 74.3 s | 198.0 s |
| Mean wall power below 12 W, per cycle | 9.49 W | | 9.93 W | 10.51 W |
| Any standby fan | 1,300 RPM | | | 1,400 RPM |

- **Regulator:** 10,201 transactions since boot, 101 per cycle. No retry, repeated line write or failure. So this run did not exercise
  the retry and recovery code on hardware; those paths are still shown only by offline tests, apart from the single event in run B.
- **Shares:** 150 accepted and none rejected in the short mining periods. That is too little mining to give a reject rate.
- **Slowest restart:** cycle 60 waited 174 s for its first share after mining began. Its stop and start steps were normal.
- **Slow start:** in cycle 92 the start command took 41 s instead of about 22 s. The cause was not recorded.
- **Flash:** one flash read error line was in the kernel log from cycle 1 to 47, then no longer counted, most likely because the log had
  scrolled. Its text was not saved. It stopped no cycle, but the run cannot be called free of flash errors.

**Measured**, except where a cause is given as likely.

## Fans

PWM output *n* drives tach input *n* for all four fans. Between 25 % and 100 % speed follows the command, up to about 5,000 RPM
(assuming two tach pulses per revolution). Below 25 % all four stay between about 1,300 and 1,550 RPM, even with the PWM pin parked. When
the command rises again they leave that floor between 25 % and 35 %.
[Curve](../appendices/physical-standby-data.md#fan-curve). The four fans use 4.2 W more at 100 % than at the floor. **Measured.**

**Zero RPM is not available from this board's PWM.** The controller board's solder side labels the supply pin of every fan connector `DC_IN`,
the same label as its 12 V input connector (photo). The eight transistors beside the connectors match four PWM and four tach
signals, and no power switch is visible. So the fans have 12 V whenever the unit does, and they keep their own minimum speed when PWM is parked
(speed floor measured, cause inferred). Stopping them would need a hardware change.

![Fan connectors and 12 V input on the control board's solder side: every fan supply pin is labelled DC_IN](../../assets/crops/host-board-fan-supply-labels.jpg)

## Automatic guard

A service on the miner stops the ASIC when nothing is in charge of it. It uses no Shelly, no other computer and no network.

**The one demonstration.** The mining service was stopped on purpose while the ASIC kept hashing. Nothing else was done. Seconds after that stop:

| Time | Event |
|---|---|
| 0 s | Mining service stopped. The ASIC keeps running |
| 32 s | Guard puts all fans to 100 % |
| 63 s | Guard asks for a stop (`compute_without_miner`) |
| 66 s | Both clocks held and read back. ASIC progress stopped |
| 87 s | Core at 860 mV, cooling, sensor code down from 1636 to 1379 |
| 145 s | Standby: G22 in reset, fans at their floor |

90 regulator transactions, no retries. Mining was started again afterwards without a reboot. **Measured, one run.**

| Condition | Action | Status |
|---|---|---|
| ASIC clocks released and no program owns the G22 serial port | Full fans 30 s, stop 60 s | **Demonstrated once** |
| A fan reading fails while mining | Full fans 30 s, stop 120 s | Not triggered on the miner |
| Miner statistics stop changing | Full fans 180 s, stop 420 s | Not triggered on the miner |
| Sensor code 1850, then 1930 for 10 s | Full fans, then stop | Not triggered on the miner. Installed G22 images only |
| No answer from the G22 for 120 s | Full fans only, no stop | Not triggered on the miner |

It does not cover a hung or crashed Linux, a regulator fault, or anything faster than its 5 s check. During an ordinary reboot wall power was 22 to 26 W, so the ASIC was not hashing (measured). If Linux hung without rebooting, the ASIC would probably keep running (inferred).

## Sensor code

The G22 reports two packed decimal sensor codes every 14.7 s. They read 1680 to 1690 while hashing and about 1200 after cooling. They
have no established conversion to degrees. By reconstruction the firmware computes them in steps of a tenth of a degree with an unknown offset. Software that reads the packed digits as a binary number shows values
such as "57 °C" that are not temperatures.

After 47 minutes in standby and about 10 s after the G22 was reloaded, the code read 1207 while the regulator reported 37 °C and the Linux chip about 29 °C.
If the die was between those two and the reconstructed scale is right, hashing at 1685 would be roughly 77 to 85 °C. This is a model, not a calibration.

## Long standby and restart

| Test | Result |
|---|---|
| 45 minutes in standby | 9.98 W mean, 9.9 to 10.5 W, no drift, fans 1,325 to 1,425 RPM, no fan fault. Accepted share 80 s after the start command |
| Reboot from mining | Mining and guard returned unaided, accepted share 78 s after boot, one run. 22 to 26 W while Linux was down |
| Reboot with standby chosen for power-on | Standby 81 s after boot, miner never started, 9.65 W mean, one run |
| Direct restart, compute held and handed back at 1060 mV | Accepted share after 48 s, one run |
| Mining service stopped with the ASIC still running | The guard service held the clocks 66 s later and reached standby after 145 s, one run |
| Stop, start and restart through the web API | Standby, then accepted shares after 43 s (start) and 48 s (restart), one run each |
| ASIC handed to a stand-in program | Both clocks held and about 24 W throughout, original miner absent at each check, then taken back and mining resumed. The stand-in never ran the ASIC, one run |

Except for the last two rows, the tests in this table ran with retry logging in place: 101 regulator transactions, no retries and no repeated line writes.

## Open

- Which rail feeds the G22's own processor, and whether it survives losing the core rail. If not, only a power cycle recovers the board. No rail was switched off.
- What makes up the remaining 9.9 W. [An estimate](regulator-shutdown-proposal.md#where-the-99-w-goes) puts 2.5 to 3 W in the core rail. Taking three of the four Linux cores offline saved only 0.09 W (10.00 W and 9.99 W with four cores, 9.91 W with one,
  100 s each), so idle cores are not a useful saving. The split between regulator, memory, controller board, fans and supply loss is not measured.
- Temperature while the G22 is in reset. After 100 s in that state the sensor code was unchanged.
